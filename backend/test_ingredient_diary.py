"""Ingredient intake and legacy history tests use isolated databases."""
from contextlib import closing
from datetime import date
import json
import unittest
from unittest.mock import patch
import test_daily_tracking as baseline
from test_daily_tracking import DAY, FOOD


class IngredientDiaryTests(unittest.TestCase):
    connection = baseline.DailyTrackingTests.connection
    tearDown = baseline.DailyTrackingTests.tearDown
    client_for = baseline.DailyTrackingTests.client_for
    save_plan = baseline.DailyTrackingTests.save_plan
    meal_payload = baseline.DailyTrackingTests.meal_payload

    def setUp(self):
        baseline.DailyTrackingTests.setUp(self)
        self.patches.enter_context(patch('progress_storage.current_day', return_value=date(2026, 12, 5)))

    def view(self, client=None):
        result = (client or self.client).get(f'/api/foodDiary/ingredients?date={DAY}')
        self.assertEqual(result.status_code, 200, result.get_json())
        return result.get_json()

    def change(self, row, **values):
        return self.client.put('/api/foodDiary/ingredients', json={'date': DAY, 'reference': row['reference'], 'expected_revision': row['revision'], **values})

    def plan(self):
        plan_id = self.save_plan()
        with closing(self.connection()) as con, con:
            plan = json.loads(con.execute('SELECT plan_json FROM weekly_diet_plans WHERE id=?', (plan_id,)).fetchone()[0])
            for day in plan['days']:
                meal = day['meals'][0]
                meal['ingredients'] = [{'food_key': key, 'name': key, 'portion': {'portion_grams': 100, **{k: v / 2 for k, v in FOOD.items()}}} for key in ('Banana', 'Oats')]
            con.execute('UPDATE weekly_diet_plans SET plan_json=? WHERE id=?', (json.dumps(plan), plan_id))
        return plan_id

    def test_generated_rows_are_unticked_and_only_selected_ingredient_counts(self):
        self.plan()
        data = self.view()
        self.assertEqual(len(data['rows']), 2)
        self.assertTrue(all(not row['eaten'] for row in data['rows']))
        self.assertEqual(data['totals']['energy_kcal'], 0)
        first = self.change(data['rows'][0], eaten=True).get_json()
        self.assertEqual(first['totals']['energy_kcal'], 200)
        self.assertEqual(len(first['entries']), 1)
        self.assertEqual(self.view(), first)
        repeated = self.change(data['rows'][0], eaten=True).get_json()
        self.assertEqual(repeated, first)
        self.assertEqual(self.change(data['rows'][0], eaten=False).status_code, 409)
        undone = self.change(first['rows'][0], eaten=False).get_json()
        self.assertEqual(undone['totals']['energy_kcal'], 0)
        self.assertEqual(len(undone['rows']), 2)
        self.assertEqual(self.client.get(f'/api/progress?end={DAY}').get_json()['nutrition']['logged_days'], 0)

    def test_legacy_meal_splits_without_double_counting_or_changing_other_ingredients(self):
        plan_id = self.plan()
        self.client.post('/api/foodDiary/meal', json=self.meal_payload(plan_id))
        data = self.view()
        self.assertEqual(len(data['rows']), 2)
        self.assertTrue(all(row['eaten'] for row in data['rows']))
        changed = self.change(data['rows'][0], eaten=False).get_json()
        self.assertEqual(changed['totals']['energy_kcal'], 200)
        self.assertTrue(changed['rows'][1]['eaten'])
        retried = self.change(data['rows'][0], eaten=False).get_json()
        self.assertEqual(retried, changed)
        old_client = self.client.post('/api/foodDiary/meal', json=self.meal_payload(plan_id)).get_json()
        self.assertEqual(old_client['totals']['energy_kcal'], 200)

    def test_manual_food_starts_ticked_and_can_be_undone_edited_and_restored(self):
        self.client.post('/api/foodDiary/manual', json={'date': DAY, 'name': 'My food', 'quantity': '1 bowl', 'totals': FOOD, 'occasion': 'lunch', 'request_id': 'manual'})
        row = self.view()['rows'][0]
        self.assertTrue(row['eaten'])
        unchecked = self.change(row, eaten=False).get_json()['rows'][0]
        edited = self.change(unchecked, occasion='snacks', portion_multiplier=.5, request_id='edit-portion').get_json()
        self.assertEqual(edited['totals']['energy_kcal'], 0)
        self.assertEqual(edited['rows'][0]['totals']['energy_kcal'], 200)
        self.assertEqual(self.change(unchecked, occasion='snacks', portion_multiplier=.5, request_id='edit-portion').get_json(), edited)
        restored = self.change(edited['rows'][0], eaten=True).get_json()
        self.assertEqual(restored['totals']['energy_kcal'], 200)
        self.assertEqual(restored['rows'][0]['occasion'], 'snacks')

    def test_capture_preserves_original_proposal_and_rejects_stale_or_cross_user_rows(self):
        self.plan()
        old = self.view()['rows'][0]
        self.save_plan(name='Different')
        self.assertEqual(self.change(old, eaten=True).status_code, 409)
        captured = self.change(self.view()['rows'][0], eaten=True).get_json()['rows'][0]
        self.save_plan(name='Third')
        self.assertEqual(self.view()['rows'][0]['name'], captured['name'])
        self.assertEqual(self.client_for(2).put('/api/foodDiary/ingredients', json={'date': DAY, 'reference': captured['reference'], 'expected_revision': captured['revision'], 'eaten': False}).status_code, 404)
        self.assertEqual(self.client.put('/api/foodDiary/ingredients', json={'date': '2026-12-06', 'reference': captured['reference'], 'expected_revision': 0, 'eaten': True}).status_code, 422)
        self.assertEqual(self.app.test_client().get(f'/api/foodDiary/ingredients?date={DAY}').status_code, 401)

    def test_scanned_food_is_ticked_and_removing_a_proposed_row_does_not_recreate_it(self):
        from test_food_search import PRODUCT
        from open_food_facts import normalise_product
        with patch('app.get_uk_food', return_value=normalise_product(PRODUCT)):
            food = self.client.get(f"/api/foodBarcode/{PRODUCT['code']}").get_json()
        result = self.client.post('/api/foodDiary/food', json={'date': DAY, 'occasion': 'snacks', 'amount': 250, 'unit': 'ml', 'selection_token': food['selection_token'], 'request_id': 'scan-one'})
        self.assertEqual(result.status_code, 200, result.get_json())
        row = self.view()['rows'][0]
        self.assertTrue(row['eaten'])
        self.assertEqual(row['totals']['energy_kcal'], 117.5)
        self.plan()
        proposal = next(row for row in self.view()['rows'] if row['name'] == 'Banana')
        removed = self.change(proposal, remove=True).get_json()
        self.assertNotIn('Banana', [row['name'] for row in removed['rows']])
        self.assertEqual(self.view(), removed)
        self.assertEqual(removed['totals']['energy_kcal'], 117.5)

    def replace(self, row, **changes):
        return self.client.post('/api/foodDiary/ingredients/replace', json={
            'date': DAY, 'replacement': {'reference': row['reference'], 'expected_revision': row['revision']},
            'name': 'My toast', 'quantity': '2 slices', 'totals': FOOD, 'occasion': 'breakfast',
            'request_id': 'replace-one', **changes})

    def test_replacement_is_atomic_preserves_neighbours_and_retries_without_duplicates(self):
        plan_id = self.plan()
        original = self.view()['rows'][0]
        replaced = self.replace(original)
        self.assertEqual(replaced.status_code, 200, replaced.get_json())
        data = replaced.get_json()
        self.assertEqual([r['name'] for r in data['rows']], ['My toast', 'Oats'])
        self.assertTrue(data['rows'][0]['eaten'])
        self.assertFalse(data['rows'][1]['eaten'])
        self.assertEqual(data['totals']['energy_kcal'], FOOD['energy_kcal'])
        self.assertEqual(self.replace(original).get_json(), data)
        self.assertEqual(self.view(), data)
        legacy = self.client.post('/api/foodDiary/meal', json=self.meal_payload(plan_id)).get_json()
        self.assertEqual(legacy['totals']['energy_kcal'], FOOD['energy_kcal'])
        self.assertEqual(self.replace(original, request_id='different').status_code, 409)
        self.assertEqual(self.view(), data)

    def test_invalid_replacement_does_not_capture_or_remove_proposed_food(self):
        self.plan()
        before = self.view()
        self.assertEqual(self.replace(before['rows'][0], totals={'energy_kcal': -10}).status_code, 422)
        self.assertEqual(self.view(), before)
        with closing(self.connection()) as con:
            self.assertEqual(con.execute('SELECT count(*) FROM food_diary_entries').fetchone()[0], 0)

    def test_scanned_replacement_has_new_nutrition_and_removal_stays_removed(self):
        from test_food_search import PRODUCT
        from open_food_facts import normalise_product
        self.plan()
        original = self.change(self.view()['rows'][0], eaten=True).get_json()['rows'][0]
        with patch('app.get_uk_food', return_value=normalise_product(PRODUCT)):
            product = self.client.get(f"/api/foodBarcode/{PRODUCT['code']}").get_json()
        result = self.replace(original, selection_token=product['selection_token'], amount=250, unit='ml')
        self.assertEqual(result.status_code, 200, result.get_json())
        row = result.get_json()['rows'][0]
        self.assertEqual(row['kind'], 'searched_food')
        self.assertEqual(row['totals']['energy_kcal'], 117.5)
        self.assertEqual(result.get_json()['totals']['energy_kcal'], 117.5)
        self.assertEqual(self.client_for(2).post('/api/foodDiary/ingredients/replace', json={
            'date': DAY, 'replacement': {'reference': row['reference'], 'expected_revision': row['revision']},
            'name': 'Other', 'quantity': '', 'totals': FOOD, 'occasion': 'lunch', 'request_id': 'other'}).status_code, 404)
        self.change(row, remove=True)
        self.assertEqual([r['name'] for r in self.view()['rows']], ['Oats'])
        self.assertEqual(self.view()['totals']['energy_kcal'], 0)

    def test_future_suggestion_can_be_replaced_or_removed_without_logging_future_intake(self):
        self.plan()
        future = DAY
        self.patches.enter_context(patch('progress_storage.current_day', return_value=date(2026, 11, 25)))
        row = self.client.get(f'/api/foodDiary/ingredients?date={future}').get_json()['rows'][0]
        result = self.replace(row, date=future)
        self.assertEqual(result.status_code, 200, result.get_json())
        data = result.get_json()
        self.assertFalse(data['rows'][0]['eaten'])
        self.assertEqual(data['totals']['energy_kcal'], 0)
        response = self.client.put('/api/foodDiary/ingredients', json={
            'date': future, 'reference': data['rows'][0]['reference'], 'expected_revision': data['rows'][0]['revision'], 'remove': True})
        self.assertEqual(response.status_code, 200)
        self.assertEqual([r['name'] for r in response.get_json()['rows']], ['Oats'])


if __name__ == '__main__':
    unittest.main()
