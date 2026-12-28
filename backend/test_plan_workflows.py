"""Initial generation, returning profiles, and reviewed future nutrition updates."""
from contextlib import closing
from copy import deepcopy
import json
import sqlite3
from types import SimpleNamespace
import unittest
from unittest.mock import patch

from openai import OpenAIError
from werkzeug.security import generate_password_hash
import test_progress as progress_tests
from nutrition_targets import calculate_nutrition_targets
from catalog_loader import generate_catalogue_week

PLAN = {"plan_name": "Starter", "workouts": [
    {"day_name": "Monday", "focus": "Full body", "exercise_duration": "45 Min", "exercises": [
        {"name": "Squat", "sets": "3", "reps": "8–12"}, {"name": "Plank", "sets": "2", "reps": "30 seconds"}]},
    {"day_name": "Tuesday", "focus": "Rest", "exercise_duration": "0 Min", "exercises": []}]}
PROFILE = {"age": "30", "weight": "85", "height": "178", "gender": "male", "goal": "lose_weight",
           "trainingEnvironment": "full_gym", "activity": "medium_activity"}


class PlanWorkflowTests(unittest.TestCase):
    connection = progress_tests.ProgressTests.connection
    tearDown = progress_tests.ProgressTests.tearDown
    client_for = progress_tests.ProgressTests.client_for

    def setUp(self):
        progress_tests.ProgressTests.setUp(self)
        self.patches.enter_context(patch("diet_storage.get_db_connection", side_effect=self.connection))

    def use_supported_general_activity(self):
        from training_coach import default_profile
        self.assertEqual(self.client.put('/api/trainingCoach/profile', json={**default_profile(PROFILE), 'sport':'other'}).status_code, 200)

    def counts(self):
        with closing(self.connection()) as con:
            return tuple(con.execute(f"SELECT count(*) FROM {table}").fetchone()[0] for table in
                         ("training_plans", "workouts", "exercises", "weekly_diet_plans", "user_details"))

    def provider(self, plan=PLAN):
        return patch("app.OpenAI", return_value=SimpleNamespace(responses=SimpleNamespace(
            create=lambda **kwargs: SimpleNamespace(output_text=json.dumps(plan)))) )

    def seed_week(self, mode="automatic"):
        import diet_storage
        calculation = calculate_nutrition_targets(PROFILE)
        if mode == "manual":
            calculation = {"mode": "manual", "targets": {"energy_kcal": 2000, "protein_g": 130, "carbohydrates_g": 210, "fat_g": 70}}
        week = generate_catalogue_week(calculation["targets"], meal_ids=("breakfast-021", "lunch-031", "dinner-021"))
        week["target_calculation"] = calculation
        return diet_storage.save_weekly_plan(1, week), week

    def review(self, **settings):
        response = self.client.post("/api/nutritionTargets/review", json=settings)
        self.assertEqual(response.status_code, 200, response.get_json())
        return response.get_json()

    def test_initial_plan_accepts_rep_ranges_timed_exercises_and_rest_days(self):
        self.use_supported_general_activity()
        from training_plan_validation import validate_training_plan
        self.assertEqual(validate_training_plan(deepcopy(PLAN))['workouts'][0]['exercises'][1]['reps'], '30 seconds')
        before=self.counts()
        with self.provider(), patch('coaching.private_alpha.normal.begin_training', return_value={'id':'fixture-job','status':'queued'}) as shared:
            response = self.client.post("/api/generateTrainingPlan", json={})
        self.assertEqual(response.status_code, 202)
        self.assertEqual(response.json['status'], 'queued')
        shared.assert_called_once()
        self.assertEqual(self.counts(),before)

    def test_invalid_generation_propagates_on_all_routes_without_partial_writes(self):
        self.use_supported_general_activity()
        routes = ("generateTrainingPlan", "regenerateWorkout", "generateFullPlan")
        with patch('app.OpenAI') as legacy, patch('coaching.private_alpha.normal.begin_training', side_effect=ValueError('Readiness required')) as shared:
            for route in routes:
                before=self.counts()
                self.assertEqual(self.client.post('/api/'+route,json={}).status_code,422)
                self.assertEqual(self.counts(),before)
            self.assertEqual(shared.call_count,3)
            legacy.assert_not_called()

    def test_structurally_bad_or_nonsensical_plans_are_rejected(self):
        from training_plan_validation import validate_training_plan
        cases = [None, [], {}, {"plan_name": "Empty", "workouts": []},
                 {**PLAN, "workouts": [PLAN["workouts"][0]] * 2}]
        for field, value in (("sets", True), ("sets", "11"), ("reps", "0"), ("reps", "12–8"), ("reps", "0 seconds"), ("name", "")):
            bad = deepcopy(PLAN)
            bad["workouts"][0]["exercises"][0][field] = value
            cases.append(bad)
        for bad in cases:
            with self.subTest(plan=bad), self.assertRaises(ValueError):
                validate_training_plan(bad)

    def test_legacy_generation_route_does_not_write_when_readiness_missing(self):
        self.use_supported_general_activity()
        before = self.counts()
        with patch('coaching.private_alpha.normal.begin_training',side_effect=ValueError('Readiness required')):
            self.assertEqual(self.client.post('/api/generateTrainingPlan',json={}).status_code,422)
        self.assertEqual(self.counts(), before)

    def test_missing_profile_and_guest_cannot_generate(self):
        with patch("app.OpenAI") as provider:
            self.assertEqual(self.client_for(2).post("/api/generateTrainingPlan", json={}).status_code, 422)
            provider.assert_not_called()
        self.assertEqual(self.app.test_client().post("/api/generateTrainingPlan", json={}).status_code, 401)
        self.assertEqual(self.app.test_client().post("/trainingPlanGen", json={}).status_code, 404)

    def test_login_distinguishes_new_and_returning_profiles(self):
        with closing(self.connection()) as con, con:
            con.execute("UPDATE users SET password=?", (generate_password_hash("test-password"),))
        for username, expected in (("u1", True), ("u2", False)):
            response = self.app.test_client().post("/api/login", json={"username": username, "password": "test-password"})
            self.assertEqual(response.status_code, 200)
            self.assertEqual(response.get_json()["has_profile"], expected)

    def test_profile_preloads_latest_owned_details_and_manual_preferences(self):
        self.seed_week("manual")
        self.client.put("/api/progress/weight", json={"date": "2026-12-01", "weight_kg": 83})
        data = self.client.get("/api/userDetails").get_json()
        self.assertEqual(data["profile"]["weight"], 83)
        self.assertEqual(data["diet_settings"]["target_mode"], "manual")
        other = self.client_for(2).get("/api/userDetails").get_json()
        self.assertIsNone(other["profile"])
        self.assertIsNone(other["diet_settings"]["targets"])
        self.assertEqual(self.app.test_client().get("/api/userDetails").status_code, 401)

    def test_save_details_does_not_generate_or_replace_plans(self):
        before = self.counts()
        with patch("app.OpenAI") as provider:
            self.assertEqual(self.client.post("/api/userDetails", json={**PROFILE, "weight": "83"}).status_code, 200)
            provider.assert_not_called()
        self.assertEqual(self.counts()[:4], before[:4])
        for field, value in (("age", 2), ("height", float("inf")), ("trainingEnvironment", "unknown")):
            before = self.counts()
            self.assertEqual(self.client.post("/api/userDetails", json={**PROFILE, field: value}).status_code, 422)
            self.assertEqual(self.counts(), before)

    def test_nutrition_review_is_explicit_and_only_changes_future_meals(self):
        original_id, original = self.seed_week()
        self.client.post("/api/foodDiary/meal", json={"date": "2026-12-01", "plan_id": original_id, "day_name": "Tuesday", "slot_id": "breakfast"})
        history = self.client.get("/api/foodDiary?date=2026-12-01").get_json()
        self.client.put("/api/progress/weight", json={"date": "2026-12-01", "weight_kg": 83})
        counts = self.counts()
        review = self.review(target_mode="automatic")
        self.assertEqual(self.counts(), counts)
        self.assertEqual(review["before"], original["targets"])
        self.assertLess(review["after"]["energy_kcal"], review["before"]["energy_kcal"])
        self.assertEqual([[m["catalogue_id"] for m in d["meals"]] for d in review["plan"]["days"]],
                         [[m["catalogue_id"] for m in d["meals"]] for d in original["days"]])
        applied = self.client.post("/api/nutritionTargets/apply", json={"review_token": review["review_token"]})
        self.assertEqual(applied.status_code, 201, applied.get_json())
        for day in ("2026-11-30", "2026-12-01"):
            saved = self.client.get(f"/api/weeklyDietPlan?date={day}").get_json()
            self.assertEqual(saved["id"], original_id)
            self.assertEqual(saved["scheduled"], {"id": applied.get_json()["id"], "effective_from": "2026-12-02"})
        self.assertEqual(self.client.get("/api/weeklyDietPlan?date=2026-12-02").get_json()["id"], applied.get_json()["id"])
        self.assertEqual(self.client.get("/api/foodDiary?date=2026-12-01").get_json(), history)
        self.assertEqual(self.client.get("/api/foodDiary?date=2026-12-02").get_json()["targets"], review["after"])
        self.assertEqual(self.client.post("/api/foodDiary/meal", json={"date": "2026-12-02", "day_name": "Wednesday", "slot_id": "lunch", "plan_id": original_id}).status_code, 422)
        self.assertEqual(self.client.post("/api/foodDiary/meal", json={"date": "2026-12-01", "day_name": "Tuesday", "slot_id": "lunch", "plan_id": applied.get_json()["id"]}).status_code, 422)
        self.assertEqual(self.client.post("/api/nutritionTargets/apply", json={"review_token": review["review_token"]}).status_code, 409)

    def test_stale_tampered_and_other_user_reviews_are_rejected(self):
        self.seed_week()
        review = self.review(target_mode="manual", targets={"energy_kcal": 2000, "protein_g": 130, "carbohydrates_g": 210, "fat_g": 70})
        token = review["review_token"]
        self.assertEqual(self.client_for(2).post("/api/nutritionTargets/apply", json={"review_token": token}).status_code, 409)
        self.assertEqual(self.client.post("/api/nutritionTargets/apply", json={"review_token": token + "bad"}).status_code, 409)
        self.client.put("/api/progress/weight", json={"date": "2026-12-01", "weight_kg": 83})
        before = self.counts()
        self.assertEqual(self.client.post("/api/nutritionTargets/apply", json={"review_token": token}).status_code, 409)
        self.assertEqual(self.counts(), before)

    def test_manual_targets_stay_manual_and_existing_future_logs_block_changes(self):
        original_id, original = self.seed_week("manual")
        self.client.put("/api/progress/weight", json={"date": "2026-12-01", "weight_kg": 83})
        self.assertEqual(self.client.post("/api/nutritionTargets/review", json={}).status_code, 422)
        review = self.review(target_mode="manual", targets={**original["targets"], "energy_kcal": 2100})
        self.assertEqual(review["plan"]["target_calculation"]["mode"], "manual")
        response = self.client.post("/api/foodDiary/meal", json={"date": "2026-12-02", "plan_id": original_id, "day_name": "Wednesday", "slot_id": "breakfast"})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(self.client.post("/api/nutritionTargets/apply", json={"review_token": review["review_token"]}).status_code, 409)
        self.assertEqual(self.client.get("/api/foodDiary?date=2026-12-02").get_json(), response.get_json())

    def test_dated_views_use_latest_settings_without_reverting_scheduled_targets(self):
        original_id, original = self.seed_week("manual")
        review = self.review(plan_id=original_id, target_mode="automatic")
        applied = self.client.post("/api/nutritionTargets/apply", json={"review_token": review["review_token"]}).get_json()
        for day in ("2026-11-30", "2026-12-01", "2026-12-02"):
            data = self.client.get(f"/api/weeklyDietPlan?date={day}").get_json()
            self.assertEqual(data["plan_settings"]["plan_id"], applied["id"])
            self.assertEqual(data["plan_settings"]["targets"], applied["plan"]["targets"])
            self.assertEqual(data["plan_settings"]["target_calculation"]["mode"], "automatic")
            if day < "2026-12-02":
                self.assertEqual(data["plan"]["targets"], original["targets"])
        # The untouched UI settings now point to the reviewed source and are a no-op.
        settings = data["plan_settings"]
        unchanged = self.client.post("/api/nutritionTargets/review", json={"plan_id": settings["plan_id"], "target_mode": settings["target_calculation"]["mode"]})
        self.assertEqual(unchanged.status_code, 422)
        self.assertIn("already match", unchanged.get_json()["error"])
        self.assertEqual(self.client.post("/api/nutritionTargets/review", json={"plan_id": original_id, "target_mode": "automatic"}).status_code, 409)

    def test_new_week_supersedes_pending_schedule_and_supplies_new_settings(self):
        original_id, original = self.seed_week("manual")
        review = self.review(plan_id=original_id, target_mode="automatic")
        self.client.post("/api/nutritionTargets/apply", json={"review_token": review["review_token"]})
        self.assertIn("scheduled", self.client.get("/api/weeklyDietPlan?date=2026-12-01").get_json())
        with patch("app.generate_catalogue_week", return_value=deepcopy(original)):
            response = self.client.post("/api/weeklyDietPlan", json={"target_mode": "manual", "targets": original["targets"]})
        self.assertEqual(response.status_code, 201)
        for day in ("2026-12-01", "2026-12-02"):
            data = self.client.get(f"/api/weeklyDietPlan?date={day}").get_json()
            self.assertNotIn("scheduled", data)
            self.assertEqual(data["id"], response.get_json()["id"])
            self.assertEqual(data["plan_settings"]["plan_id"], data["id"])

    def test_historical_refresh_is_rejected_without_mutating_the_plan(self):
        plan_id, original = self.seed_week("manual")
        before = self.counts()
        response = self.client.post("/api/weeklyDietPlan/refreshMeal", json={"plan_id": plan_id, "date": "2026-11-30", "day_name": "Monday", "slot_id": "breakfast"})
        self.assertEqual(response.status_code, 422)
        self.assertIn("Past meal plans", response.get_json()["error"])
        self.assertEqual(self.counts(), before)
        self.assertEqual(self.client.get("/api/weeklyDietPlan").get_json()["plan"], original)
        mismatch = self.client.post("/api/weeklyDietPlan/refreshMeal", json={"plan_id": plan_id, "date": "2026-12-01", "day_name": "Monday", "slot_id": "breakfast"})
        self.assertEqual(mismatch.status_code, 422)

    def test_latest_settings_are_available_before_the_first_plan_start_date(self):
        import diet_storage
        _, week = self.seed_week("manual")
        week["effective_from"] = "2026-12-01"
        with closing(self.connection()) as con, con:
            con.execute("DELETE FROM weekly_diet_plans WHERE user_id=1")
        latest_id = diet_storage.save_weekly_plan(1, week)
        response = self.client.get("/api/weeklyDietPlan?date=2026-11-30")
        self.assertEqual(response.status_code, 404)
        self.assertEqual(response.get_json()["plan_settings"]["plan_id"], latest_id)
        self.assertEqual(response.get_json()["plan_settings"]["targets"], week["targets"])
        self.assertIsNone(self.client_for(2).get("/api/weeklyDietPlan?date=2026-11-30").get_json()["plan_settings"])


if __name__ == "__main__":
    unittest.main()
