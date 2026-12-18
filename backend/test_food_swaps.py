"""Automatic substitutions and measured quantity edits preserve diary state."""
from contextlib import closing
from datetime import date
import json
import unittest
from unittest.mock import patch
import test_ingredient_diary as base
from test_daily_tracking import DAY
from catalog_loader import load_catalogue
from nutrition import calculate_portion
from food_diary import NUTRIENTS


class FoodSwapTests(unittest.TestCase):
    connection = base.IngredientDiaryTests.connection
    setUp = base.IngredientDiaryTests.setUp
    tearDown = base.IngredientDiaryTests.tearDown
    client_for = base.IngredientDiaryTests.client_for
    view = base.IngredientDiaryTests.view
    change = base.IngredientDiaryTests.change
    save_plan = base.IngredientDiaryTests.save_plan

    def plan(self, unknown=False):
        plan_id = self.save_plan()
        foods = {f['food_key']: f for f in load_catalogue()[0]}
        with closing(self.connection()) as con, con:
            plan = json.loads(con.execute('SELECT plan_json FROM weekly_diet_plans WHERE id=?', (plan_id,)).fetchone()[0])
            for day in plan['days']:
                meal = day['meals'][0]
                meal['ingredients'] = [{'food_key': key, 'name': foods[key]['name'], 'measurement_state': foods[key]['measurement_state'], 'portion': calculate_portion(foods[key]['nutrition'], amount)} for key, amount in [('oats', 60), ('banana', 100)]]
                if unknown:
                    meal['ingredients'][0].update(food_key='unknown', name='My special recipe')
                meal['totals'] = {k: sum(i['portion'][k] for i in meal['ingredients']) for k in NUTRIENTS}
            con.execute('UPDATE weekly_diet_plans SET plan_json=? WHERE id=?', (json.dumps(plan), plan_id))
        return plan_id

    def refresh(self, row, **changes):
        return self.client.post('/api/foodDiary/ingredients/refresh', json={'date': DAY, 'reference': row['reference'], 'expected_revision': row['revision'], 'request_id': 'swap-'+str(row['revision']), **changes})

    def test_automatic_swap_keeps_proposal_unticked_neighbour_and_origin_and_retries(self):
        self.plan()
        old, neighbour = self.view()['rows']
        response = self.refresh(old)
        self.assertEqual(response.status_code, 200, response.get_json())
        changed = response.get_json()
        new = changed['rows'][0]
        self.assertNotEqual(new['name'], old['name'])
        self.assertFalse(new['eaten'])
        self.assertEqual(changed['totals']['energy_kcal'], 0)
        self.assertEqual(changed['rows'][1]['totals'], neighbour['totals'])
        self.assertEqual(new['source_plan_id'], old['source_plan_id'])
        self.assertLessEqual(abs(new['totals']['energy_kcal'] - old['totals']['energy_kcal']), old['totals']['energy_kcal'] * .2)
        self.assertEqual(self.refresh(old).get_json(), changed)
        self.assertEqual(self.refresh(old, request_id='stale').status_code, 409)
        logged = self.change(new, eaten=True).get_json()
        self.assertEqual(logged['totals'], new['totals'])
        self.assertEqual(self.change(logged['rows'][0], remove=True).status_code, 200)
        self.assertEqual(len(self.view()['rows']), 1)

    def test_refresh_rotates_alternatives_and_avoids_food_already_on_day(self):
        self.plan()
        old = self.view()['rows'][0]
        self.client.post('/api/foodDiary/manual', json={'date': DAY, 'name': 'Shredded wheat', 'quantity': '60 g', 'occasion': 'snacks', 'request_id': 'other-cereal', 'totals': {'energy_kcal': 200, 'protein_g': 8, 'carbohydrates_g': 38, 'fat_g': 2}})
        names = [old['name']]
        for _ in range(2):
            response = self.refresh(old)
            self.assertEqual(response.status_code, 200, response.get_json())
            old = next(r for r in response.get_json()['rows'] if r.get('ingredient_index') == 0)
            self.assertNotIn(old['name'], names + ['Shredded wheat'])
            names.append(old['name'])

    def test_unknown_food_failure_is_atomic_and_auth_and_owner_are_checked(self):
        self.plan(unknown=True)
        old = self.view()['rows'][0]
        self.assertEqual(self.refresh(old).status_code, 422)
        self.assertEqual(self.view()['rows'][0], old)
        with closing(self.connection()) as con:
            self.assertEqual(con.execute('SELECT COUNT(*) FROM food_diary_entries').fetchone()[0], 0)
        self.assertEqual(self.app.test_client().post('/api/foodDiary/ingredients/refresh', json={}).status_code, 401)
        # A concrete captured entry cannot be refreshed by another user.
        captured = self.change(old, eaten=True).get_json()['rows'][0]
        self.assertEqual(self.client_for(2).post('/api/foodDiary/ingredients/refresh', json={'date': DAY, 'reference': captured['reference'], 'expected_revision': captured['revision'], 'request_id': 'cross-user'}).status_code, 404)

    def test_direct_grams_recalculate_saved_nutrition_and_do_not_tick_proposal(self):
        self.plan()
        original = self.view()['rows'][1]
        saved = self.change(original, amount=60, unit='g', request_id='grams-60')
        self.assertEqual(saved.status_code, 200, saved.get_json())
        item = saved.get_json()['rows'][1]
        self.assertEqual(item['amount'], 60)
        self.assertFalse(item['eaten'])
        for key in NUTRIENTS:
            self.assertAlmostEqual(item['totals'][key], original['totals'][key] * .6)
        self.assertEqual(self.change(original, amount=60, unit='g', request_id='grams-60').get_json(), saved.get_json())
        self.assertEqual(self.change(item, amount=-1, unit='g').status_code, 422)
        self.assertEqual(self.change(item, amount=60, unit='ml').status_code, 422)

    def test_measured_edit_and_swap_stay_unticked_in_future(self):
        self.plan()
        with patch('progress_storage.current_day', return_value=date(2026, 11, 25)):
            row = self.view()['rows'][0]
            result = self.change(row, amount=40, unit='g').get_json()
            new = result['rows'][0]
            result = self.refresh(new)
            self.assertEqual(result.status_code, 200, result.get_json())
            self.assertFalse(result.get_json()['rows'][0]['eaten'])
            self.assertEqual(result.get_json()['totals']['energy_kcal'], 0)

    def test_eaten_swap_replaces_existing_intake_and_reopens_confirmation(self):
        self.plan()
        row = self.change(self.view()['rows'][0], eaten=True).get_json()['rows'][0]
        self.client.put('/api/foodDiary/status', json={'date': DAY, 'completed': True})
        response = self.refresh(row)
        self.assertEqual(response.status_code, 200, response.get_json())
        new = response.get_json()['rows'][0]
        self.assertTrue(new['eaten'])
        self.assertEqual(response.get_json()['totals'], new['totals'])
        self.assertFalse(response.get_json()['logging_complete'])

    def test_signed_swap_preview_leaves_diary_unchanged_and_replays_once(self):
        self.plan()
        before=self.view()
        shopping_url=f'/api/shoppingList?date={DAY}&through={DAY}'
        shopping=self.client.get(shopping_url).json
        self.assertTrue(shopping['items'])
        old=before['rows'][0]
        payload={'date':DAY,'reference':old['reference'],'expected_revision':old['revision'],
                 'request_id':'synthetic-preview-confirm'}
        preview=self.client.post('/api/foodDiary/ingredients/swap-preview',json=payload)
        self.assertEqual(preview.status_code,200,preview.get_json())
        self.assertEqual(self.view(),before)
        self.assertEqual(self.client.get(shopping_url).json,shopping)
        payload['preview']=preview.json['preview']
        foreign=self.client_for(2).post('/api/foodDiary/ingredients/swap-commit',json=payload)
        self.assertEqual(foreign.status_code,404)
        committed=self.client.post('/api/foodDiary/ingredients/swap-commit',json=payload)
        self.assertEqual(committed.status_code,200,committed.json)
        self.assertEqual(committed.json['rows'][0]['name'],preview.json['after']['name'])
        self.assertEqual(committed.json['totals']['energy_kcal'],0)
        revised=self.client_for(1).get(shopping_url).json
        self.assertNotEqual(revised['revision'],shopping['revision'])
        self.assertEqual({(item['name'],item['amount']) for item in revised['items']},
                         {(item['name'],item['amount']) for item in committed.json['rows']})
        retried=self.client.post('/api/foodDiary/ingredients/swap-commit',json=payload)
        self.assertEqual(retried.json,committed.json)
        self.assertEqual(self.client.get(shopping_url).json,revised)
