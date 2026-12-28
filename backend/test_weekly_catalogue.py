"""Offline integration checks. All writes use a temporary database."""
import math
from collections import Counter
from copy import deepcopy
import sqlite3
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from catalog_loader import (
    generate_catalogue_week, get_meal_slots, load_catalogue, validate_portion, validate_targets,
    score_day,
    _day_repetition_details, _select_varied_week, calculate_catalogue_meal,
)
from nutrition_targets import calculate_nutrition_targets

TARGETS = {"energy_kcal": 2000, "protein_g": 130, "fat_g": 70, "carbohydrates_g": 210}


class IngredientVarietyTests(unittest.TestCase):
    def candidate(self, meal_ids, fits=True, score=0):
        meals = []
        snack_count = 0
        for meal_id in meal_ids:
            meal = calculate_catalogue_meal(meal_id)
            meal["meal_type"] = meal["category"]
            if meal["category"] == "snack":
                snack_count += 1
                meal["slot_id"] = f"snack_{snack_count}"
            else:
                meal["slot_id"] = meal["category"]
            meals.append(meal)
        return {"meal_ids": tuple(meal_ids), "day": {"meals": meals},
                "within_target_tolerance": fits, "score": score}

    def test_avocado_and_toast_are_detected_between_adjacent_meals(self):
        candidate = self.candidate(("breakfast-035", "snack-002"))
        details = _day_repetition_details(candidate["day"])
        self.assertEqual(details["penalty"][0], 2)
        self.assertEqual(len(details["adjacent_names"]), 2)

    def test_shared_oil_seasoning_and_vegetable_do_not_penalise_main_food_variety(self):
        day = self.candidate(("lunch-001", "dinner-021"))["day"]
        for meal in day["meals"]:
            meal["ingredients"].extend([
                {"food_key": "olive_oil", "name": "Olive oil", "role": "fat", "food_group": "oils_fats"},
                {"food_key": "lemon", "name": "Lemon", "role": "flavouring", "food_group": "sauces_seasonings"},
            ])
        self.assertEqual(_day_repetition_details(day)["penalty"], (0, 0, 0))

    def test_clean_day_beats_back_to_back_toast_despite_better_nutrition_score(self):
        repetitive = self.candidate(("breakfast-035", "snack-002", "lunch-001", "dinner-021"), score=0)
        clean = self.candidate(("breakfast-035", "snack-001", "lunch-001", "dinner-021"), score=0.02)
        week = _select_varied_week([repetitive, clean])
        self.assertTrue(all(tuple(m["catalogue_id"] for m in day["meals"]) == clean["meal_ids"] for day in week))

    def test_two_different_snacks_are_preferred_when_both_days_avoid_adjacent_overlap(self):
        repeated = self.candidate(("breakfast-021", "snack-001", "lunch-001", "snack-001", "dinner-021"))
        different = self.candidate(("breakfast-021", "snack-001", "lunch-001", "snack-002", "dinner-021"), score=0.02)
        week = _select_varied_week([repeated, different])
        self.assertTrue(all(tuple(m["catalogue_id"] for m in day["meals"]) == different["meal_ids"] for day in week))

    def test_ingredient_preference_does_not_override_target_fit(self):
        fitting = self.candidate(("breakfast-035", "snack-002", "lunch-001", "dinner-021"))
        failing = self.candidate(("breakfast-035", "snack-001", "lunch-001", "dinner-021"), fits=False)
        week = _select_varied_week([fitting, failing])
        self.assertTrue(all(tuple(m["catalogue_id"] for m in day["meals"]) == fitting["meal_ids"] for day in week))

    def test_legacy_metadata_lookup_does_not_rewrite_saved_meals(self):
        day = self.candidate(("breakfast-035", "snack-002"))["day"]
        for meal in day["meals"]:
            for ingredient in meal["ingredients"]:
                ingredient.pop("role")
                ingredient.pop("food_group")
        original = deepcopy(day)
        self.assertEqual(_day_repetition_details(day)["penalty"][0], 2)
        self.assertEqual(day, original)


class WeekVarietyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.candidates = []
        for meal_ids in (
            ("breakfast-021", "lunch-001", "dinner-021"),
            ("breakfast-035", "lunch-001", "dinner-021"),
            ("breakfast-035", "lunch-031", "dinner-021"),
            ("breakfast-035", "lunch-031", "dinner-022"),
        ):
            day = generate_catalogue_week(TARGETS, meal_ids=meal_ids)["days"][0]
            cls.candidates.append({
                "meal_ids": meal_ids, "day": day, "score": score_day(day, TARGETS),
                "within_target_tolerance": day["within_target_tolerance"],
            })

    def test_variety_keeps_target_fit_and_ranks_only_once(self):
        candidates = deepcopy(self.candidates)
        self.assertEqual([c["within_target_tolerance"] for c in candidates], [True, True, False, False])
        with patch("catalog_loader.rank_sample_meal_combinations", return_value=candidates) as ranking:
            week = generate_catalogue_week(TARGETS)
        ranking.assert_called_once_with(TARGETS, 3)
        menus = [tuple(m["catalogue_id"] for m in day["meals"]) for day in week["days"]]
        self.assertEqual(set(menus), {c["meal_ids"] for c in candidates[:2]})
        self.assertTrue(all(day["within_target_tolerance"] for day in week["days"]))
        self.assertTrue(all(current != previous for current, previous in zip(menus[1:], menus)))
        uses = Counter(menus)
        self.assertLessEqual(max(uses.values()) - min(uses.values()), 1)
        self.assertIn("2 different daily menus", week["notice"])
        # Changing a saved day cannot mutate another day or its ranked source.
        original = candidates[0]["day"]["meals"][0]["ingredients"][0]["portion"]["portion_grams"]
        week["days"][0]["meals"][0]["ingredients"][0]["portion"]["portion_grams"] = -1
        self.assertEqual(candidates[0]["day"]["meals"][0]["ingredients"][0]["portion"]["portion_grams"], original)

    def test_only_one_suitable_menu_is_repeated(self):
        with patch("catalog_loader.rank_sample_meal_combinations", return_value=[self.candidates[2], self.candidates[0]]):
            week = generate_catalogue_week(TARGETS)
        self.assertTrue(all(day["within_target_tolerance"] for day in week["days"]))
        self.assertTrue(all(tuple(m["catalogue_id"] for m in day["meals"]) == self.candidates[0]["meal_ids"]
                            for day in week["days"]))
        self.assertIn("One daily menu repeats", week["notice"])

    def test_no_suitable_menu_repeats_closest_result_with_warning(self):
        failed = self.candidates[2:]
        best = min(failed, key=lambda candidate: candidate["score"])
        with patch("catalog_loader.rank_sample_meal_combinations", return_value=list(reversed(failed))):
            week = generate_catalogue_week(TARGETS)
        self.assertTrue(all(not day["within_target_tolerance"] for day in week["days"]))
        self.assertTrue(all(tuple(m["catalogue_id"] for m in day["meals"]) == best["meal_ids"]
                            for day in week["days"]))
        self.assertIn("No tested combination meets every daily target within 10%", week["notice"])

    def test_snack_order_changes_do_not_count_as_menu_variety(self):
        meal_ids = ("breakfast-021", "snack-001", "lunch-001", "snack-002", "dinner-021")
        day = generate_catalogue_week(TARGETS, meal_ids=meal_ids, meals_per_day=5)["days"][0]
        self.assertTrue(day["within_target_tolerance"])
        swapped = deepcopy(day)
        swapped["meals"][1], swapped["meals"][3] = swapped["meals"][3], swapped["meals"][1]
        swapped["meals"][1]["slot_id"] = "snack_1"
        swapped["meals"][3]["slot_id"] = "snack_2"
        candidates = [{
            "meal_ids": tuple(m["catalogue_id"] for m in entry["meals"]),
            "day": entry, "score": score_day(entry, TARGETS), "within_target_tolerance": True,
        } for entry in (day, swapped)]
        with patch("catalog_loader.rank_sample_meal_combinations", return_value=candidates):
            week = generate_catalogue_week(TARGETS, meals_per_day=5)
        self.assertIn("One daily menu repeats", week["notice"])


class WeeklyCatalogueTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        workspace = Path(__file__).resolve().parent
        cls.directory = tempfile.TemporaryDirectory(dir=workspace, prefix=".diet-tests-")
        assert Path(cls.directory.name).resolve().parent == workspace
        import database
        cls.connection_patch = patch.object(database, "get_db_connection", side_effect=cls.connection)
        cls.connection_patch.start()
        database.create_tables()
        import app as app_module
        # Patch imported connection aliases too, so test suites can run in any order.
        cls.imported_connection_patches = [
            patch("app.get_db_connection", side_effect=cls.connection),
            patch("diet_storage.get_db_connection", side_effect=cls.connection),
        ]
        for connection_patch in cls.imported_connection_patches:
            connection_patch.start()
        cls.module = app_module
        cls.app = app_module.app
        cls.app.config.update(TESTING=True, SECRET_KEY="offline-test-only")
        cls.app.logger.disabled = True

    @classmethod
    def tearDownClass(cls):
        cls.app.logger.disabled = False
        for connection_patch in reversed(cls.imported_connection_patches):
            connection_patch.stop()
        cls.connection_patch.stop()
        cls.directory.cleanup()

    @classmethod
    def connection(cls):
        connection = sqlite3.connect(Path(cls.directory.name) / "test.db")
        connection.row_factory = sqlite3.Row
        return connection

    def signed_in_client(self, user_id):
        client = self.app.test_client()
        with client.session_transaction() as session:
            session["id"] = user_id
        return client

    def test_dashboard_profile_returns_only_current_users_latest_details(self):
        con = self.connection()
        try:
            with con:
                for user_id, name in ((90, "Member A"), (91, "Member B")):
                    con.execute("INSERT INTO users (id, username, name, lastname, email, password) VALUES (?, ?, ?, ?, ?, ?)",
                                (user_id, f"dashboard-{user_id}", name, "Test", f"dashboard-{user_id}@example.invalid", "test-only"))
                for user_id, weight, goal in ((90, 89, "lose_weight"), (91, 101, "gain_muscle"), (90, 87.6, "maintain_weight")):
                    con.execute("""INSERT INTO user_details
                        (user_id, age, weight, height, gender, goal, trainingEnvironment, activity)
                        VALUES (?, 30, ?, 180, 'male', ?, 'full_gym', 'low_activity')""", (user_id, weight, goal))
        finally:
            con.close()
        response = self.signed_in_client(90).get("/api/dashboardProfile")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json(), {"name": "Member A", "weight": 87.6, "goal": "maintain_weight"})

    def test_dashboard_profile_requires_auth_and_handles_missing_details(self):
        con = self.connection()
        try:
            with con:
                con.execute("INSERT INTO users (id, username, name, lastname, email, password) VALUES (92, ?, ?, ?, ?, ?)",
                            ("dashboard-empty", "New member", "Test", "dashboard-empty@example.invalid", "test-only"))
        finally:
            con.close()
        self.assertEqual(self.app.test_client().get("/api/dashboardProfile").status_code, 401)
        response = self.signed_in_client(92).get("/api/dashboardProfile")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json(), {"name": "New member", "weight": None, "goal": None})
        self.assertEqual(self.signed_in_client(93).get("/api/dashboardProfile").status_code, 404)

    def saved_refresh_fixture(self, user_id, meals_per_day=3, meal_ids=None, legacy=False):
        from diet_storage import save_weekly_plan
        ids = meal_ids or ("breakfast-035", "lunch-001", "dinner-021")
        plan = generate_catalogue_week(TARGETS, meal_ids=ids, meals_per_day=meals_per_day)
        plan["target_calculation"] = {"mode": "manual", "targets": dict(TARGETS)}
        if legacy:
            plan.pop("meals_per_day")
            plan.pop("meal_slots")
            plan["schema_version"] = 1
            for day in plan["days"]:
                for meal in day["meals"]:
                    meal.pop("slot_id")
                    for ingredient in meal["ingredients"]:
                        ingredient.pop("role")
                        ingredient.pop("food_group")
        return self.signed_in_client(user_id), save_weekly_plan(user_id, plan), plan

    def test_single_meal_refresh_saves_only_one_changed_slot_and_correct_totals(self):
        client, plan_id, original = self.saved_refresh_fixture(30)
        response = client.post("/api/weeklyDietPlan/refreshMeal", json={
            "plan_id": plan_id, "day_name": "Monday", "slot_id": "breakfast",
            "targets": {key: 1 for key in TARGETS},
        })
        self.assertEqual(response.status_code, 200)
        saved = response.get_json()
        refreshed = saved["plan"]
        self.assertNotEqual(saved["id"], plan_id)
        self.assertEqual(client.get("/api/weeklyDietPlan").get_json()["plan"], refreshed)
        self.assertEqual(refreshed["days"][1:], original["days"][1:])
        self.assertEqual(refreshed["days"][0]["meals"][1:], original["days"][0]["meals"][1:])
        self.assertNotIn(refreshed["days"][0]["meals"][0]["catalogue_id"],
                         {m["catalogue_id"] for m in original["days"][0]["meals"]})
        self.assertEqual(refreshed["targets"], original["targets"])
        self.assertEqual(refreshed["target_calculation"], original["target_calculation"])
        self.assertEqual(refreshed["meals_per_day"], original["meals_per_day"])
        shopping = {}
        for day in refreshed["days"]:
            for meal in day["meals"]:
                for ingredient in meal["ingredients"]:
                    shopping[ingredient["food_key"]] = shopping.get(ingredient["food_key"], 0) + ingredient["portion"]["portion_grams"]
            for nutrient in TARGETS:
                self.assertAlmostEqual(day["totals"][nutrient], sum(m["totals"][nutrient] for m in day["meals"]))
            self.assertEqual(day["within_target_tolerance"],
                all(abs(day["totals"][key] - target) / target <= .10 for key, target in TARGETS.items()))
        for nutrient in TARGETS:
            self.assertAlmostEqual(refreshed["totals"][nutrient], sum(day["totals"][nutrient] for day in refreshed["days"]))
        self.assertEqual(shopping, {i["food_key"]: i["grams"] for i in refreshed["shopping_list"]})
        con = self.connection()
        try:
            import json
            historical = json.loads(con.execute("SELECT plan_json FROM weekly_diet_plans WHERE id = ?", (plan_id,)).fetchone()[0])
            self.assertEqual(historical, original)
        finally:
            con.close()

    def test_refresh_rejects_recipe_already_in_other_snack_slot(self):
        client, plan_id, original = self.saved_refresh_fixture(31, 5, (
            "breakfast-021", "snack-001", "lunch-001", "snack-002", "dinner-021",
        ))
        # Exhausted-pool fallback still applies to a deliberately limited pool.
        with patch("catalog_loader.SAMPLE_MEAL_POOLS", {"snack": ("snack-001", "snack-002")}):
            response = client.post("/api/weeklyDietPlan/refreshMeal", json={
                "plan_id": plan_id, "day_name": "Monday", "slot_id": "snack_1",
            })
            self.assertEqual(response.status_code, 409)
            self.assertIn("No unused snack", response.get_json()["error"])
        current = client.get("/api/weeklyDietPlan").get_json()
        self.assertEqual(current["id"], plan_id)
        self.assertEqual(current["plan"], original)

    def test_refresh_changes_one_of_two_identical_snacks_independently(self):
        client, plan_id, original = self.saved_refresh_fixture(32, 5, (
            "breakfast-021", "snack-001", "lunch-001", "snack-001", "dinner-021",
        ))
        response = client.post("/api/weeklyDietPlan/refreshMeal", json={
            "plan_id": plan_id, "day_name": "Monday", "slot_id": "snack_1",
        })
        self.assertEqual(response.status_code, 200)
        refreshed = response.get_json()["plan"]
        self.assertNotEqual(refreshed["days"][0]["meals"][1]["catalogue_id"], "snack-001")
        self.assertEqual(refreshed["days"][0]["meals"][3], original["days"][0]["meals"][3])
        self.assertEqual(refreshed["days"][0]["meals"][1]["refresh_history"], ["snack-001"])

    def test_expanded_snack_pool_can_replace_one_of_two_distinct_snacks(self):
        client, plan_id, original = self.saved_refresh_fixture(37, 5, (
            "breakfast-021", "snack-001", "lunch-001", "snack-002", "dinner-021",
        ))
        response = client.post("/api/weeklyDietPlan/refreshMeal", json={
            "plan_id": plan_id, "day_name": "Monday", "slot_id": "snack_1",
        })
        self.assertEqual(response.status_code, 200)
        day = response.get_json()["plan"]["days"][0]
        self.assertNotIn(day["meals"][1]["catalogue_id"], {meal["catalogue_id"] for meal in original["days"][0]["meals"]})
        self.assertEqual(day["meals"][3], original["days"][0]["meals"][3])

    def test_refresh_is_authenticated_isolated_validated_and_rejects_stale_plan(self):
        client, plan_id, original = self.saved_refresh_fixture(33)
        payload = {"plan_id": plan_id, "day_name": "Monday", "slot_id": "breakfast"}
        self.assertEqual(self.app.test_client().post("/api/weeklyDietPlan/refreshMeal", json=payload).status_code, 401)
        self.assertEqual(self.signed_in_client(34).post("/api/weeklyDietPlan/refreshMeal", json=payload).status_code, 404)
        self.assertEqual(client.post("/api/weeklyDietPlan/refreshMeal").status_code, 400)
        for invalid in ({**payload, "plan_id": True}, {**payload, "plan_id": "1"},
                        {**payload, "day_name": "Unknown"}, {**payload, "slot_id": "snack_9"},
                        {**payload, "slot_id": None}):
            self.assertEqual(client.post("/api/weeklyDietPlan/refreshMeal", json=invalid).status_code, 422)
        self.assertEqual(client.post("/api/weeklyDietPlan/refreshMeal", json={**payload, "plan_id": plan_id + 1000}).status_code, 409)
        self.assertEqual(client.get("/api/weeklyDietPlan").get_json()["plan"], original)

    def test_refresh_save_detects_a_plan_changed_while_refresh_was_running(self):
        from diet_storage import save_weekly_plan, save_weekly_plan_if_latest
        client, plan_id, original = self.saved_refresh_fixture(35)
        newer = deepcopy(original)
        newer["plan_name"] = "Saved from another tab"
        def competing_save(user_id, expected_id, plan):
            save_weekly_plan(user_id, newer)
            return save_weekly_plan_if_latest(user_id, expected_id, plan)
        with patch.object(self.module, "save_weekly_plan_if_latest", side_effect=competing_save):
            response = client.post("/api/weeklyDietPlan/refreshMeal", json={
                "plan_id": plan_id, "day_name": "Monday", "slot_id": "breakfast",
            })
        self.assertEqual(response.status_code, 409)
        self.assertEqual(client.get("/api/weeklyDietPlan").get_json()["plan"], newer)

    def test_refresh_legacy_plan_preserves_other_meal_snapshots(self):
        client, plan_id, original = self.saved_refresh_fixture(36, legacy=True)
        response = client.post("/api/weeklyDietPlan/refreshMeal", json={
            "plan_id": plan_id, "day_name": "Monday", "slot_id": "breakfast",
        })
        self.assertEqual(response.status_code, 200)
        refreshed = response.get_json()["plan"]
        self.assertEqual(refreshed["days"][1:], original["days"][1:])
        self.assertEqual(refreshed["days"][0]["meals"][1:], original["days"][0]["meals"][1:])

    def test_save_reload_and_user_isolation(self):
        client = self.signed_in_client(1)
        self.assertEqual(client.get("/api/weeklyDietPlan").status_code, 404)
        response = client.post("/api/weeklyDietPlan", json={"targets": TARGETS})
        self.assertEqual(response.status_code, 201)
        saved = response.get_json()
        reloaded = client.get("/api/weeklyDietPlan").get_json()
        self.assertEqual(reloaded["id"], saved["id"])
        self.assertEqual(reloaded["plan"], saved["plan"])
        self.assertEqual(saved["plan"]["meals_per_day"], 3)
        self.assertGreater(len({tuple(m["catalogue_id"] for m in day["meals"])
                                for day in saved["plan"]["days"]}), 1)
        self.assertEqual(self.signed_in_client(2).get("/api/weeklyDietPlan").status_code, 404)

    def test_authentication(self):
        client = self.app.test_client()
        self.assertEqual(client.get("/api/weeklyDietPlan").status_code, 401)
        self.assertEqual(client.post("/api/weeklyDietPlan", json={"targets": TARGETS}).status_code, 401)

    def test_bad_targets_do_not_create_plan(self):
        client = self.signed_in_client(3)
        self.assertEqual(client.post("/api/weeklyDietPlan").status_code, 422)
        invalid = [None, {}, {**TARGETS, "fat_g": 0}, {**TARGETS, "protein_g": True},
                   {**TARGETS, "energy_kcal": float("nan")}, {**TARGETS, "fat_g": "70"}]
        for targets in invalid:
            with self.subTest(targets=targets):
                with self.assertRaises(ValueError):
                    validate_targets(targets)
                self.assertEqual(client.post("/api/weeklyDietPlan", json={"targets": targets}).status_code, 422)
        self.assertEqual(client.get("/api/weeklyDietPlan").status_code, 404)

    def test_day_totals_bounds_and_shopping_weights(self):
        week = generate_catalogue_week(TARGETS)
        self.assertEqual(len(week["days"]), 7)
        self.assertEqual(len({d["day_name"] for d in week["days"]}), 7)
        self.assertEqual(week["status"], "draft")
        _, templates = load_catalogue()
        templates = {meal["catalogue_id"]: meal for meal in templates}
        shopping = {}
        for day in week["days"]:
            self.assertEqual(len(day["meals"]), 3)
            for meal in day["meals"]:
                limits = {i["food_key"]: i for i in templates[meal["catalogue_id"]]["ingredients"]}
                for ingredient in meal["ingredients"]:
                    key = ingredient["food_key"]
                    grams = ingredient["portion"]["portion_grams"]
                    validate_portion(limits[key], grams)
                    shopping[key] = shopping.get(key, 0) + grams
                for nutrient in TARGETS:
                    self.assertAlmostEqual(meal["totals"][nutrient], math.fsum(i["portion"][nutrient] for i in meal["ingredients"]))
            for nutrient in TARGETS:
                self.assertAlmostEqual(day["totals"][nutrient], math.fsum(m["totals"][nutrient] for m in day["meals"]))
        for nutrient in TARGETS:
            self.assertAlmostEqual(week["totals"][nutrient], math.fsum(d["totals"][nutrient] for d in week["days"]))
        self.assertEqual(shopping, {i["food_key"]: i["grams"] for i in week["shopping_list"]})
        self.assertTrue(week["days"][0]["within_target_tolerance"])
        week["days"][0]["meals"][0]["ingredients"][0]["portion"]["portion_grams"] = -1
        self.assertGreater(week["days"][1]["meals"][0]["ingredients"][0]["portion"]["portion_grams"], 0)

    def test_impossible_targets_are_not_claimed_as_met(self):
        week = generate_catalogue_week({key: 10000 for key in TARGETS})
        self.assertFalse(week["days"][0]["within_target_tolerance"])

    def test_existing_generation_routes_and_combined_flow(self):
        client = self.signed_in_client(4)
        for endpoint, count in (("/api/dailyDietPlan", 4), ("/api/generateDietPlan", 2)):
            result = client.post(endpoint, json={"targets": TARGETS, "meals_per_day": count})
            self.assertEqual(result.status_code, 201)
            plan = result.get_json()["plan"]
            self.assertEqual(len(plan["days"]), 7)
            self.assertEqual(plan["meals_per_day"], count)
            self.assertTrue(all(len(day["meals"]) == count for day in plan["days"]))
        with patch.object(self.module, "start_hypertrophy_training", return_value=({"id": "fixture-job", "status": "queued"}, 202)) as training:
            result = client.post("/api/generateFullPlan", json={"targets": TARGETS, "meals_per_day": 5})
            self.assertEqual(result.status_code, 202)
            self.assertEqual(result.get_json()["meal_plan"]["plan"]["meals_per_day"], 5)
            self.assertEqual(result.get_json()["training_job"]["id"], "fixture-job")
            training.assert_called_once()
        with patch.object(self.module, "start_hypertrophy_training") as training:
            result = client.post("/api/generateFullPlan", json={"targets": {**TARGETS, "fat_g": 0}})
            self.assertEqual(result.status_code, 422)
            training.assert_not_called()

    def test_meal_counts_save_reload_totals_and_shopping(self):
        client = self.signed_in_client(20)
        _, templates = load_catalogue()
        templates = {meal["catalogue_id"]: meal for meal in templates}
        for count in (2, 4, 5):
            with self.subTest(count=count):
                result = client.post("/api/weeklyDietPlan", json={
                    "targets": TARGETS, "meals_per_day": count,
                })
                self.assertEqual(result.status_code, 201)
                plan = result.get_json()["plan"]
                self.assertEqual(plan["meals_per_day"], count)
                self.assertEqual(plan["targets"], TARGETS)
                self.assertEqual(client.get("/api/weeklyDietPlan").get_json()["plan"], plan)
                if count in (4, 5):
                    self.assertGreater(len({tuple(m["catalogue_id"] for m in day["meals"])
                                            for day in plan["days"]}), 1)
                    self.assertTrue(all(day["within_target_tolerance"] for day in plan["days"]))
                expected_slots = get_meal_slots(count)
                shopping = {}
                for day in plan["days"]:
                    self.assertEqual(len(day["meals"]), count)
                    self.assertEqual([m["slot_id"] for m in day["meals"]],
                                     [slot["slot_id"] for slot in expected_slots])
                    self.assertEqual([m["meal_type"] for m in day["meals"]],
                                     [slot["category"] for slot in expected_slots])
                    for meal in day["meals"]:
                        limits = {i["food_key"]: i for i in templates[meal["catalogue_id"]]["ingredients"]}
                        for ingredient in meal["ingredients"]:
                            key = ingredient["food_key"]
                            grams = ingredient["portion"]["portion_grams"]
                            validate_portion(limits[key], grams)
                            shopping[key] = shopping.get(key, 0) + grams
                        for nutrient in TARGETS:
                            self.assertAlmostEqual(meal["totals"][nutrient],
                                math.fsum(i["portion"][nutrient] for i in meal["ingredients"]))
                    for nutrient in TARGETS:
                        self.assertAlmostEqual(day["totals"][nutrient],
                            math.fsum(m["totals"][nutrient] for m in day["meals"]))
                    expected_fit = all(abs(day["totals"][key] - target) / target <= 0.10
                                       for key, target in TARGETS.items())
                    self.assertEqual(day["within_target_tolerance"], expected_fit)
                for nutrient in TARGETS:
                    self.assertAlmostEqual(plan["totals"][nutrient],
                        math.fsum(d["totals"][nutrient] for d in plan["days"]))
                for ingredient in plan["shopping_list"]:
                    self.assertAlmostEqual(ingredient["grams"], shopping.pop(ingredient["food_key"]))
                self.assertEqual(shopping, {})

    def test_invalid_meal_counts_have_no_side_effects(self):
        client = self.signed_in_client(21)
        for count in (None, True, False, 1, 6, 3.0, "4", [], {}):
            with self.subTest(count=count):
                payload = {"targets": TARGETS, "meals_per_day": count}
                self.assertEqual(client.post("/api/weeklyDietPlan", json=payload).status_code, 422)
                with patch.object(self.module, "start_hypertrophy_training") as training:
                    self.assertEqual(client.post("/api/generateFullPlan", json=payload).status_code, 422)
                    training.assert_not_called()
        self.assertEqual(client.get("/api/weeklyDietPlan").status_code, 404)

    def test_two_snacks_can_use_the_same_recipe_independently(self):
        plan = generate_catalogue_week(TARGETS, meals_per_day=5, meal_ids=(
            "breakfast-021", "snack-001", "lunch-001", "snack-001", "dinner-021",
        ))
        snacks = [meal for meal in plan["days"][0]["meals"] if meal["meal_type"] == "snack"]
        self.assertEqual([meal["slot_id"] for meal in snacks], ["snack_1", "snack_2"])
        first_weight = snacks[1]["ingredients"][0]["portion"]["portion_grams"]
        snacks[0]["ingredients"][0]["portion"]["portion_grams"] = -1
        self.assertEqual(snacks[1]["ingredients"][0]["portion"]["portion_grams"], first_weight)

    def test_legacy_saved_plans_are_not_rewritten(self):
        from diet_storage import save_weekly_plan
        legacy = generate_catalogue_week(TARGETS, meal_ids=("breakfast-021", "lunch-001", "dinner-021"))
        legacy.pop("meals_per_day")
        legacy.pop("meal_slots")
        legacy["schema_version"] = 1
        for day in legacy["days"]:
            for meal in day["meals"]:
                meal.pop("slot_id")
        save_weekly_plan(22, legacy)
        self.assertEqual(self.signed_in_client(22).get("/api/weeklyDietPlan").get_json()["plan"], legacy)

    def test_equation_goal_and_activity_effects(self):
        profile = {"age": "30", "weight": "80", "height": "180", "gender": "male",
                   "activity": "low_activity", "goal": "maintain_weight"}
        maintenance = calculate_nutrition_targets(profile)
        self.assertEqual(maintenance["resting_kcal"], 1780)
        self.assertEqual(maintenance["targets"]["energy_kcal"], 2136)
        loss = calculate_nutrition_targets({**profile, "goal": "lose_weight"})
        gain = calculate_nutrition_targets({**profile, "goal": "gain_muscle"})
        self.assertEqual(loss["targets"]["energy_kcal"], 1816)
        self.assertEqual(gain["targets"]["energy_kcal"], 2350)
        female = calculate_nutrition_targets({**profile, "gender": "female"})
        self.assertEqual(female["resting_kcal"], 1614)
        active = calculate_nutrition_targets({**profile, "activity": "high_activity"})
        self.assertGreater(active["targets"]["energy_kcal"], maintenance["targets"]["energy_kcal"])
        for result in (maintenance, loss, gain, female, active):
            macros = result["targets"]
            self.assertAlmostEqual(macros["protein_g"] * 4 + macros["fat_g"] * 9 + macros["carbohydrates_g"] * 4,
                                   macros["energy_kcal"], delta=1)

    def test_invalid_body_details(self):
        profile = {"age": 30, "weight": 80, "height": 180, "gender": "male",
                   "activity": "low_activity", "goal": "maintain_weight"}
        invalid = [None, {}, {**profile, "age": 16}, {**profile, "weight": True},
                   {**profile, "height": float("inf")}, {**profile, "weight": "bad"},
                   {**profile, "gender": ""}, {**profile, "activity": "unknown"},
                   {**profile, "goal": "unknown"},
                   {**profile, "goal": "lose_weight", "weight": 45, "height": 180}]
        for details in invalid:
            with self.subTest(details=details):
                with self.assertRaises(ValueError):
                    calculate_nutrition_targets(details)

    def test_automatic_targets_use_latest_saved_profile(self):
        con = self.connection()
        try:
            with con:
                for weight in (90, 80):
                    con.execute("""INSERT INTO user_details
                        (user_id, age, weight, height, gender, goal, trainingEnvironment, activity)
                        VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",
                        (5, 30, weight, 180, "male", "lose_weight", "full_gym", "low_activity"))
        finally:
            con.close()
        client = self.signed_in_client(5)
        preview = client.get("/api/nutritionTargets")
        self.assertEqual(preview.status_code, 200)
        estimate = preview.get_json()
        self.assertEqual(estimate["profile"]["weight"], 80)
        self.assertEqual(estimate["targets"]["energy_kcal"], 1816)
        result = client.post("/api/weeklyDietPlan", json={"target_mode": "automatic", "meals_per_day": 4})
        self.assertEqual(result.status_code, 201)
        saved = client.get("/api/weeklyDietPlan").get_json()["plan"]
        self.assertEqual(saved["targets"], estimate["targets"])
        self.assertEqual(saved["target_calculation"], estimate)
        self.assertEqual(saved["meals_per_day"], 4)
        manual = client.post("/api/weeklyDietPlan", json={"target_mode": "manual", "targets": TARGETS})
        self.assertEqual(manual.get_json()["plan"]["targets"], TARGETS)
        self.assertEqual(manual.get_json()["plan"]["target_calculation"]["mode"], "manual")
        with patch.object(self.module, "start_hypertrophy_training", return_value=({"id": "fixture-job", "status": "queued"}, 202)) as training:
            combined = client.post("/api/generateFullPlan", json={"target_mode": "automatic"})
            self.assertEqual(combined.status_code, 202)
            self.assertEqual(combined.get_json()["meal_plan"]["plan"]["targets"], estimate["targets"])
            training.assert_called_once()

    def test_missing_profile_is_actionable_and_not_another_users(self):
        client = self.signed_in_client(6)
        response = client.get("/api/nutritionTargets")
        self.assertEqual(response.status_code, 422)
        self.assertIn("personal details", response.get_json()["error"])
        self.assertEqual(client.post("/api/weeklyDietPlan", json={"target_mode": "automatic"}).status_code, 422)
        self.assertEqual(client.get("/api/weeklyDietPlan").status_code, 404)
        self.assertEqual(self.app.test_client().get("/api/nutritionTargets").status_code, 401)


if __name__ == "__main__":
    unittest.main()
