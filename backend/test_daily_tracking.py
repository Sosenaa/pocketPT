"""Daily food/exercise integration checks; every write uses a temporary DB."""
from contextlib import ExitStack, closing
import json
from pathlib import Path
import sqlite3
import tempfile
import unittest
from unittest.mock import patch

DAY = "2026-11-26"
TARGETS = {"energy_kcal": 2000, "protein_g": 130, "carbohydrates_g": 210, "fat_g": 70}
FOOD = {"energy_kcal": 400, "protein_g": 25, "carbohydrates_g": 45, "fat_g": 13}


class DailyTrackingTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory(dir=Path(__file__).resolve().parent, prefix=".tracking-tests-")
        self.patches = ExitStack()
        import database
        self.patches.enter_context(patch.object(database, "get_db_connection", side_effect=self.connection))
        import diet_storage
        self.patches.enter_context(patch.object(diet_storage, "get_db_connection", side_effect=self.connection))
        import app
        self.patches.enter_context(patch.object(app, "get_db_connection", side_effect=self.connection))
        database.create_tables()
        database.create_tables()  # Additive startup migrations are repeatable.
        self.app = app.app
        self.app.config.update(TESTING=True, SECRET_KEY="daily-tracking-tests")
        with closing(self.connection()) as con, con:
            for user_id in (1, 2):
                con.execute("INSERT INTO users (id, username, name, lastname, email, password) VALUES (?, ?, 'Member', 'Test', ?, 'test')", (user_id, f"u{user_id}", f"u{user_id}@example.invalid"))
                con.execute("INSERT INTO training_plans (id, user_id, plan_name) VALUES (?, ?, 'Example')", (user_id, user_id))
                con.execute("INSERT INTO workouts (id, plan_id, day_name, focus, exercise_duration) VALUES (?, ?, 'Thursday', 'Full body', '45 Min')", (user_id, user_id))
            for exercise_id, workout_id in ((11, 1), (12, 1), (21, 2)):
                con.execute("INSERT INTO exercises (id, workout_id, exercise_name, sets, reps) VALUES (?, ?, 'Squat', '3', '8')", (exercise_id, workout_id))
        self.client = self.client_for(1)

    def tearDown(self):
        self.patches.close()
        self.directory.cleanup()

    def connection(self):
        con = sqlite3.connect(Path(self.directory.name) / "tracking.db")
        con.row_factory = sqlite3.Row
        return con

    def client_for(self, user_id):
        client = self.app.test_client()
        with client.session_transaction() as session:
            session["id"] = user_id
        return client

    def save_plan(self, user_id=1, name="Original meal", energy=400):
        meal = {"meal_name": name, "catalogue_id": "breakfast-021", "meal_type": "breakfast", "slot_id": "breakfast",
                "totals": {**FOOD, "energy_kcal": energy}, "ingredients": [{"food_key": "egg", "portion": {"portion_grams": 100, **FOOD}}]}
        plan = {"targets": TARGETS, "days": [{"day_name": "Thursday", "meals": [meal]}, {"day_name": "Wednesday", "meals": [meal]}]}
        with closing(self.connection()) as con, con:
            cursor = con.execute("INSERT INTO weekly_diet_plans (user_id, plan_json) VALUES (?, ?)", (user_id, json.dumps(plan)))
            return cursor.lastrowid

    def meal_payload(self, plan_id):
        return {"date": DAY, "plan_id": plan_id, "day_name": "Thursday", "slot_id": "breakfast"}

    def test_tracking_requires_authentication(self):
        guest = self.app.test_client()
        for method, path, body in (("get", f"/api/foodDiary?date={DAY}", None), ("post", "/api/foodDiary/meal", {}), ("post", "/api/foodDiary/manual", {}), ("delete", "/api/foodDiary/entries/1", None), ("get", f"/api/trainingDiary?date={DAY}", None), ("put", "/api/trainingDiary/exercises/11", {}), ("delete", f"/api/trainingDiary/exercises/11?date={DAY}", None), ("put", "/api/trainingDiary/workouts/1", {})):
            self.assertEqual(getattr(guest, method)(path, json=body).status_code, 401)

    def test_plans_are_not_intake_and_meal_logging_is_idempotent_and_undoable(self):
        plan_id = self.save_plan()
        empty = self.client.get(f"/api/foodDiary?date={DAY}").get_json()
        self.assertEqual(empty["totals"]["energy_kcal"], 0)
        for _ in range(2):
            response = self.client.post("/api/foodDiary/meal", json={**self.meal_payload(plan_id), "totals": {"energy_kcal": 9999}})
            self.assertEqual(response.status_code, 200)
            data = response.get_json()
            self.assertEqual(len(data["entries"]), 1)
            self.assertEqual(data["totals"], FOOD)
            self.assertEqual(data["remaining"]["energy_kcal"], 1600)
        reloaded = self.client_for(1).get(f"/api/foodDiary?date={DAY}").get_json()
        self.assertEqual(reloaded, data)
        undone = self.client.delete(f"/api/foodDiary/entries/{data['entries'][0]['id']}").get_json()
        self.assertEqual(undone["totals"]["energy_kcal"], 0)

    def test_logged_meal_and_targets_survive_refresh_and_catalogue_changes(self):
        first = self.save_plan()
        original = self.client.post("/api/foodDiary/meal", json=self.meal_payload(first)).get_json()
        second = self.save_plan(name="Different meal", energy=900)
        duplicate = self.client.post("/api/foodDiary/meal", json=self.meal_payload(second)).get_json()
        self.assertEqual(duplicate, original)
        with closing(self.connection()) as con, con:
            changed = {"targets": {key: 3000 for key in TARGETS}, "days": []}
            con.execute("UPDATE weekly_diet_plans SET plan_json = ? WHERE id = ?", (json.dumps(changed), first))
            con.execute("UPDATE weekly_diet_plans SET plan_json = ? WHERE id = ?", (json.dumps(changed), second))
        self.assertEqual(self.client.get(f"/api/foodDiary?date={DAY}").get_json(), original)

    def test_manual_food_works_without_plan_and_retry_does_not_double_count(self):
        body = {"date": DAY, "name": "My lunch", "quantity": "1 bowl", "totals": FOOD, "request_id": "retry-1"}
        for _ in range(2):
            response = self.client.post("/api/foodDiary/manual", json=body)
            self.assertEqual(response.status_code, 200)
            data = response.get_json()
            self.assertEqual(len(data["entries"]), 1)
            self.assertEqual(data["totals"], FOOD)
            self.assertIsNone(data["targets"])
        self.assertEqual(self.client.post("/api/foodDiary/manual", json={**body, "request_id": "second-serving"}).get_json()["totals"]["energy_kcal"], 800)

    def test_food_dates_and_user_ownership_are_enforced(self):
        own = self.save_plan()
        other = self.save_plan(2)
        self.assertEqual(self.client.post("/api/foodDiary/meal", json=self.meal_payload(other)).status_code, 404)
        logged = self.client.post("/api/foodDiary/meal", json=self.meal_payload(own)).get_json()
        self.assertEqual(self.client_for(2).get(f"/api/foodDiary?date={DAY}").get_json()["entries"], [])
        self.assertEqual(self.client_for(2).delete(f"/api/foodDiary/entries/{logged['entries'][0]['id']}").status_code, 404)
        self.assertEqual(self.client.get("/api/foodDiary?date=2026-11-25").get_json()["entries"], [])
        mismatch = {**self.meal_payload(own), "date": "2026-11-25"}
        self.assertEqual(self.client.post("/api/foodDiary/meal", json=mismatch).status_code, 422)

    def test_invalid_food_data_is_rejected_and_excess_is_not_clamped(self):
        self.save_plan()
        for day in ("2026-02-30", "26-11-2026", "2026-1-01", None):
            self.assertEqual(self.client.get("/api/foodDiary", query_string={"date": day}).status_code, 422)
        body = {"date": DAY, "name": "Lunch", "totals": FOOD, "request_id": "invalid"}
        for totals in ({"energy_kcal": 400}, {**FOOD, "protein_g": -1}, {**FOOD, "fat_g": True}, {**FOOD, "energy_kcal": float("nan")}):
            self.assertEqual(self.client.post("/api/foodDiary/manual", json={**body, "totals": totals}).status_code, 422)
        data = self.client.post("/api/foodDiary/manual", json={**body, "totals": {**FOOD, "energy_kcal": 2300}}).get_json()
        self.assertEqual(data["remaining"]["energy_kcal"], -300)

    def test_exercise_completion_persists_by_day_and_undo_updates_volume(self):
        body = {"date": DAY, "weight": 60, "reps": 8, "sets_completed": 3}
        for _ in range(2):
            response = self.client.put("/api/trainingDiary/exercises/11", json=body)
            self.assertEqual(response.status_code, 200)
            data = response.get_json()
            self.assertEqual(data["day_totals"]["logged_volume_kg"], 1440)
            self.assertEqual(data["day_totals"]["completed_exercises"], 1)
        with closing(self.connection()) as con:
            self.assertEqual(con.execute("SELECT count(*) FROM exercise_logs").fetchone()[0], 1)
        self.assertEqual(self.client_for(1).get(f"/api/trainingDiary?date={DAY}&workout_id=1").get_json(), data)
        self.assertEqual(self.client.get("/api/trainingDiary?date=2026-11-25").get_json()["day_totals"]["completed_exercises"], 0)
        undone = self.client.delete(f"/api/trainingDiary/exercises/11?date={DAY}").get_json()
        self.assertEqual(undone["day_totals"]["logged_volume_kg"], 0)
        self.assertEqual(undone["day_totals"]["completed_exercises"], 0)

    def test_whole_workout_completion_records_all_exercises_without_inventing_loads(self):
        self.client.put("/api/trainingDiary/exercises/11", json={"date": DAY, "weight": 60, "reps": 8, "sets_completed": 3})
        for _ in range(2):
            data = self.client.put("/api/trainingDiary/workouts/1", json={"date": DAY}).get_json()
            self.assertEqual(data["day_totals"]["completed_exercises"], 2)
            self.assertEqual(data["day_totals"]["unmeasured_exercises"], 1)
            self.assertEqual(data["day_totals"]["logged_volume_kg"], 1440)
            self.assertEqual(data["completed_workout_ids"], [1])
        undone = self.client.delete(f"/api/trainingDiary/exercises/12?date={DAY}").get_json()
        self.assertEqual(undone["completed_workout_ids"], [])
        self.assertEqual(undone["day_totals"]["completed_exercises"], 1)

    def test_last_completed_exercise_finishes_workout_and_multiple_days_are_independent(self):
        self.client.put("/api/trainingDiary/exercises/11", json={"date": DAY})
        data = self.client.put("/api/trainingDiary/exercises/12", json={"date": DAY}).get_json()
        self.assertEqual(data["completed_workout_ids"], [1])
        self.assertEqual(data["day_totals"]["unmeasured_exercises"], 2)
        self.client.put("/api/trainingDiary/workouts/1", json={"date": "2026-11-25"})
        self.client.delete(f"/api/trainingDiary/exercises/11?date={DAY}")
        previous = self.client.get("/api/trainingDiary?date=2026-11-25&workout_id=1").get_json()
        self.assertEqual(previous["completed_workout_ids"], [1])

    def test_exercises_and_workouts_are_user_owned_and_validate_performance(self):
        self.assertEqual(self.client.put("/api/trainingDiary/exercises/21", json={"date": DAY}).status_code, 404)
        self.assertEqual(self.client.put("/api/trainingDiary/workouts/2", json={"date": DAY}).status_code, 404)
        self.assertEqual(self.client.get(f"/api/trainingDiary?date={DAY}&workout_id=2").status_code, 404)
        self.assertEqual(self.client.delete(f"/api/trainingDiary/exercises/21?date={DAY}").status_code, 404)
        for perf in ({"weight": 50}, {"weight": -1, "reps": 8, "sets_completed": 3}, {"weight": 50, "reps": 8.5, "sets_completed": 3}, {"weight": 50, "reps": 8, "sets_completed": True}):
            self.assertEqual(self.client.put("/api/trainingDiary/exercises/11", json={"date": DAY, **perf}).status_code, 422)
        self.assertEqual(self.client.get(f"/api/trainingDiary?date={DAY}").get_json()["day_totals"]["completed_exercises"], 0)

    def test_legacy_workout_completion_and_timed_exercises_preserve_unknown_volume(self):
        with closing(self.connection()) as con, con:
            con.execute("INSERT INTO completed_workouts (user_id, workout_id, create_at) VALUES (1, 1, ?)", (DAY + " 12:00:00",))
            con.execute("UPDATE exercises SET reps = '30 seconds' WHERE id = 12")
        data = self.client.get(f"/api/trainingDiary?date={DAY}&workout_id=1").get_json()
        self.assertEqual(data["workout_totals"]["completed_exercises"], 2)
        self.assertEqual(data["workout_totals"]["unmeasured_exercises"], 2)
        data = self.client.delete(f"/api/trainingDiary/exercises/11?date={DAY}").get_json()
        self.assertEqual(data["workout_totals"]["completed_exercises"], 1)
        self.assertEqual(data["completions"][0]["exercise_id"], 12)
        self.assertEqual(self.client.put("/api/trainingDiary/exercises/12", json={"date": DAY, "weight": 20, "reps": 30, "sets_completed": 3}).status_code, 422)


if __name__ == "__main__":
    unittest.main()
