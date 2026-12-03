"""Device authentication and dated macro targets, using isolated databases."""
from contextlib import closing
from datetime import date
import hashlib
import json
import unittest
from unittest.mock import patch
from werkzeug.security import generate_password_hash
import test_progress as progress
from test_daily_tracking import TARGETS, FOOD


class MobileAPITests(unittest.TestCase):
    connection = progress.ProgressTests.connection
    tearDown = progress.ProgressTests.tearDown
    client_for = progress.ProgressTests.client_for
    save_plan = progress.ProgressTests.save_plan
    def setUp(self):
        progress.ProgressTests.setUp(self)
        self.patches.enter_context(patch("diet_storage.get_db_connection", side_effect=self.connection))
        with closing(self.connection()) as con, con:
            con.execute("UPDATE users SET password=?", (generate_password_hash("Test-device-password1!"),))

    def login(self, username="u1"):
        response = self.app.test_client().post("/api/mobile/login", json={"username": username, "password": "Test-device-password1!"})
        self.assertEqual(response.status_code, 200)
        self.assertNotIn("Set-Cookie", response.headers)
        return response.get_json()["token"]

    def test_device_authentication_hashes_tokens_and_revokes_only_this_device(self):
        token, other = self.login(" U1 "), self.login()
        headers = {"Authorization": f"Bearer {token}"}
        with closing(self.connection()) as con:
            rows = con.execute("SELECT token_hash,expires_at FROM mobile_sessions").fetchall()
            self.assertEqual(len(rows), 2)
            self.assertIn(hashlib.sha256(token.encode()).hexdigest(), [r["token_hash"] for r in rows])
            self.assertTrue(all(r["token_hash"] != token for r in rows))
        client = self.app.test_client()
        me = client.get("/api/mobile/me", headers=headers)
        self.assertEqual(me.get_json()["user"]["id"], 1)
        self.assertNotIn("Set-Cookie", me.headers)
        self.assertEqual(client.get("/api/checkAuth").status_code, 401)
        self.assertEqual(client.post("/api/logout", headers=headers).status_code, 200)
        self.assertEqual(client.get("/api/mobile/me", headers=headers).status_code, 401)
        self.assertEqual(client.get("/api/mobile/me", headers={"Authorization": f"Bearer {other}"}).status_code, 200)

    def test_invalid_or_expired_bearer_never_falls_back_to_browser_cookie(self):
        token = self.login()
        for invalid in ("Bearer invalid", "Basic abc", "", f"Bearer {token}x"):
            self.assertEqual(self.client.get("/api/mobile/me", headers={"Authorization": invalid}).status_code, 401)
        with closing(self.connection()) as con, con:
            con.execute("UPDATE mobile_sessions SET expires_at=0")
        self.assertEqual(self.client.get("/api/mobile/me", headers={"Authorization": f"Bearer {token}"}).status_code, 401)
        # A failed bearer request does not change an existing browser session.
        self.assertEqual(self.client.get("/api/checkAuth").status_code, 200)

    def test_bearer_owns_food_and_training_and_does_not_modify_browser_identity(self):
        token = self.login("u2")
        headers = {"Authorization": f"Bearer {token}"}
        self.assertEqual(self.client.put("/api/trainingDiary/exercises/11", headers=headers, json={"date": "2026-12-01"}).status_code, 404)
        self.assertEqual(self.client.put("/api/trainingDiary/exercises/21", headers=headers, json={"date": "2026-12-01"}).status_code, 200)
        self.assertEqual(self.client.get("/api/trainingDiary?date=2026-12-01").get_json()["day_totals"]["completed_exercises"], 0)
        self.assertEqual(self.client.get("/api/mobile/me").get_json()["user"]["id"], 1)

    def test_invalid_login_creates_no_sessions(self):
        for body in ({"username": "u1", "password": "wrong"}, {"username": "missing", "password": "wrong"}, [], None, {"username": {}, "password": "x"}):
            self.assertIn(self.app.test_client().post("/api/mobile/login", json=body).status_code, (400, 401))
        with closing(self.connection()) as con:
            self.assertEqual(con.execute("SELECT COUNT(*) FROM mobile_sessions").fetchone()[0], 0)

    def save_preferences(self, targets=TARGETS, **extra):
        return self.client.put("/api/nutritionPreferences", json={"mode": "macros", "target_mode": "manual", "targets": targets, **extra})

    def test_macros_only_setup_needs_no_meal_plan_and_preserves_dated_targets(self):
        first = self.save_preferences()
        self.assertEqual(first.status_code, 200)
        self.assertEqual(first.get_json()["effective_from"], "2026-12-01")
        self.assertEqual(self.client.get("/api/foodDiary?date=2026-12-01").get_json()["targets"], TARGETS)
        self.assertEqual(self.client.get("/api/weeklyDietPlan").status_code, 404)
        self.client.post("/api/foodDiary/manual", json={"date": "2026-12-01", "name": "Lunch", "totals": FOOD, "request_id": "mobile-test"})
        changed = {**TARGETS, "energy_kcal": 2100}
        second = self.save_preferences(changed).get_json()
        self.assertEqual(second["effective_from"], "2026-12-02")
        self.assertEqual(self.client.get("/api/foodDiary?date=2026-12-01").get_json()["targets"], TARGETS)
        self.assertEqual(self.client.get("/api/foodDiary?date=2026-12-02").get_json()["targets"], changed)
        self.assertEqual(self.save_preferences(changed).get_json()["id"], second["id"])
        self.assertNotEqual(self.client_for(2).get("/api/nutritionPreferences").get_json()["targets"], changed)

    def test_manual_macro_targets_survive_weigh_in_and_are_used_by_progress(self):
        self.save_preferences()
        self.client.put("/api/progress/weight", json={"date": "2026-12-01", "weight_kg": 80})
        self.assertEqual(self.client.get("/api/nutritionPreferences").get_json()["targets"], TARGETS)
        data = self.client.get("/api/progress?days=30&end=2026-12-01").get_json()
        self.assertEqual(data["targets"]["mode"], "manual")
        self.assertEqual(data["targets"]["saved"], TARGETS)
        self.assertIsNone(data["targets"]["suggested"])

    def test_target_estimate_does_not_save_profile_and_bad_preferences_write_nothing(self):
        response = self.client.post("/api/nutritionTargets/estimate", json={"age": 35, "weight": 90, "height": 180, "gender": "male", "goal": "lose_weight", "activity": "medium_activity"})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(float(self.client.get("/api/userDetails").get_json()["profile"]["weight"]), 85)
        for body in ({}, {"mode": "macros", "target_mode": "manual", "targets": {**TARGETS, "fat_g": -1}}, {"mode": "macros", "target_mode": "automatic", "meals_per_day": True}):
            self.assertEqual(self.client.put("/api/nutritionPreferences", json=body).status_code, 422)
        with closing(self.connection()) as con:
            self.assertEqual(con.execute("SELECT COUNT(*) FROM nutrition_preferences").fetchone()[0], 0)

    def test_explicit_meal_generation_activates_its_targets_for_macro_user(self):
        self.save_preferences()
        from diet_storage import save_weekly_plan
        # This module imports its connection directly, as do the existing tests.
        with patch("diet_storage.get_db_connection", side_effect=self.connection):
            plan = {"targets": {**TARGETS, "energy_kcal": 2200}, "target_calculation": {"mode": "manual"}, "effective_from": "2026-12-02", "meals_per_day": 4, "days": []}
            save_weekly_plan(1, plan, activate=True)
        prefs = self.client.get("/api/nutritionPreferences").get_json()
        self.assertEqual(prefs["mode"], "meal_plan")
        self.assertEqual(prefs["targets"], plan["targets"])
        self.assertEqual(self.client.get("/api/foodDiary?date=2026-12-01").get_json()["targets"], TARGETS)
        self.assertEqual(self.client.get("/api/foodDiary?date=2026-12-02").get_json()["targets"], plan["targets"])


if __name__ == "__main__":
    unittest.main()
