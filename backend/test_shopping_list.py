"""Shopping-list API checks using temporary databases and saved-plan fixtures."""
from contextlib import ExitStack, closing
import json
from pathlib import Path
import sqlite3
import tempfile
import unittest
from unittest.mock import patch


class ShoppingListTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory(dir=Path(__file__).resolve().parent, prefix=".shopping-tests-")
        self.patches = ExitStack()
        import database
        self.patches.enter_context(patch.object(database, "get_db_connection", side_effect=self.connection))
        import app
        import shopping_storage
        self.patches.enter_context(patch.object(shopping_storage, "get_db_connection", side_effect=self.connection))
        database.create_tables()
        self.app = app.app
        self.app.config.update(TESTING=True, SECRET_KEY="shopping-offline-tests")
        with closing(self.connection()) as con, con:
            for user_id in (1, 2):
                con.execute("INSERT INTO users (id, username, name, lastname, email, password) VALUES (?, ?, 'Member', 'Test', ?, 'test-only')",
                            (user_id, f"user-{user_id}", f"user-{user_id}@example.invalid"))
        self.client = self.client_for(1)

    def tearDown(self):
        self.patches.close()
        self.directory.cleanup()

    def connection(self):
        con = sqlite3.connect(Path(self.directory.name) / "shopping.db")
        con.row_factory = sqlite3.Row
        return con

    def client_for(self, user_id):
        client = self.app.test_client()
        with client.session_transaction() as session:
            session["id"] = user_id
        return client

    def save_plan(self, user_id=1, grams=700):
        plan = {"plan_name": "Example week", "shopping_list": [
            {"food_key": "rice", "name": "Brown rice", "measurement_state": "dry", "grams": grams},
            {"food_key": "tomato", "name": "Tomatoes", "measurement_state": "raw", "grams": 350},
        ], "totals": {"energy_kcal": 14000}}
        con = self.connection()
        try:
            with con:
                cursor = con.execute("INSERT INTO weekly_diet_plans (user_id, plan_json) VALUES (?, ?)", (user_id, json.dumps(plan)))
            return cursor.lastrowid
        finally:
            con.close()

    def test_all_operations_require_authentication(self):
        guest = self.app.test_client()
        for method, path, payload in (
            ("get", "/api/shoppingList", None),
            ("post", "/api/shoppingList/items", {"name": "Apples"}),
            ("patch", "/api/shoppingList/items/custom:missing", {"in_basket": True}),
            ("delete", "/api/shoppingList/items/custom:missing", None),
        ):
            with self.subTest(method=method):
                self.assertEqual(getattr(guest, method)(path, json=payload).status_code, 401)

    def test_custom_items_work_without_plan_and_survive_reloading(self):
        self.assertEqual(self.client.get("/api/shoppingList").get_json(), {"plan_id": None, "plan_name": None, "items": []})
        added = self.client.post("/api/shoppingList/items", json={"name": "  Apples  ", "quantity": "  6 pieces  "})
        self.assertEqual(added.status_code, 201)
        item = added.get_json()["items"][0]
        self.assertEqual((item["name"], item["quantity"], item["source"], item["in_basket"]), ("Apples", "6 pieces", "custom", False))
        self.assertEqual(self.client.patch(f"/api/shoppingList/items/{item['id']}", json={"in_basket": True}).status_code, 200)
        reloaded = self.client_for(1).get("/api/shoppingList").get_json()
        self.assertTrue(reloaded["items"][0]["in_basket"])
        self.assertEqual(self.client.delete(f"/api/shoppingList/items/{item['id']}").get_json()["items"], [])

    def test_plan_checks_persist_without_changing_saved_nutrition_or_quantities(self):
        plan_id = self.save_plan()
        with closing(self.connection()) as con, con:
            original = con.execute("SELECT plan_json FROM weekly_diet_plans WHERE id = ?", (plan_id,)).fetchone()[0]
        for checked in (True, False, True):
            response = self.client.patch("/api/shoppingList/items/plan:rice", json={"plan_id": plan_id, "in_basket": checked})
            self.assertEqual(response.status_code, 200)
            self.assertEqual(response.get_json()["items"][0]["in_basket"], checked)
        self.client.post("/api/shoppingList/items", json={"name": "Milk", "quantity": "2 litres"})
        reloaded = self.client_for(1).get("/api/shoppingList").get_json()
        self.assertTrue(reloaded["items"][0]["in_basket"])
        self.assertEqual(reloaded["items"][0]["grams"], 700)
        with closing(self.connection()) as con, con:
            self.assertEqual(con.execute("SELECT plan_json FROM weekly_diet_plans WHERE id = ?", (plan_id,)).fetchone()[0], original)

    def test_accounts_cannot_read_tick_or_remove_each_others_items(self):
        other_plan = self.save_plan(2)
        custom = self.client.post("/api/shoppingList/items", json={"name": "Private addition"}).get_json()["items"][0]
        other = self.client_for(2)
        self.assertTrue(all(item["source"] == "plan" for item in other.get("/api/shoppingList").get_json()["items"]))
        path = f"/api/shoppingList/items/{custom['id']}"
        self.assertEqual(other.patch(path, json={"in_basket": True}).status_code, 404)
        self.assertEqual(other.delete(path).status_code, 404)
        self.assertEqual(self.client.patch("/api/shoppingList/items/plan:rice", json={"plan_id": other_plan, "in_basket": True}).status_code, 409)
        self.assertFalse(self.client.get("/api/shoppingList").get_json()["items"][0]["in_basket"])

    def test_new_plan_resets_planned_checks_and_keeps_custom_items(self):
        old_id = self.save_plan()
        self.client.patch("/api/shoppingList/items/plan:rice", json={"plan_id": old_id, "in_basket": True})
        custom = self.client.post("/api/shoppingList/items", json={"name": "Tea"}).get_json()["items"][-1]
        self.client.patch(f"/api/shoppingList/items/{custom['id']}", json={"in_basket": True})
        new_id = self.save_plan(grams=900)
        data = self.client.get("/api/shoppingList").get_json()
        self.assertEqual(data["plan_id"], new_id)
        self.assertEqual(data["items"][0]["grams"], 900)
        self.assertFalse(data["items"][0]["in_basket"])
        self.assertTrue(data["items"][-1]["in_basket"])
        self.assertEqual(self.client.patch("/api/shoppingList/items/plan:rice", json={"plan_id": old_id, "in_basket": True}).status_code, 409)
        self.assertFalse(self.client.get("/api/shoppingList").get_json()["items"][0]["in_basket"])

    def test_invalid_payloads_do_not_create_or_tick_items(self):
        for payload in ([], None):
            self.assertEqual(self.client.post("/api/shoppingList/items", json=payload).status_code, 400)
        for payload in ({}, {"name": " "}, {"name": "x" * 121}, {"name": 4}, {"name": "Tea", "quantity": 2}, {"name": "Tea", "quantity": "x" * 61}):
            with self.subTest(payload=payload):
                self.assertEqual(self.client.post("/api/shoppingList/items", json=payload).status_code, 422)
        plan_id = self.save_plan()
        for checked in (1, "true", None):
            self.assertEqual(self.client.patch("/api/shoppingList/items/plan:rice", json={"plan_id": plan_id, "in_basket": checked}).status_code, 422)
        for invalid_id in (True, "1", None, -1):
            self.assertEqual(self.client.patch("/api/shoppingList/items/plan:rice", json={"plan_id": invalid_id, "in_basket": True}).status_code, 422)
        self.assertEqual(self.client.patch("/api/shoppingList/items/plan:rice", json=[]).status_code, 400)
        self.assertEqual(len(self.client.get("/api/shoppingList").get_json()["items"]), 2)

    def test_unknown_items_and_removing_plan_ingredients_are_rejected(self):
        plan_id = self.save_plan()
        self.assertEqual(self.client.patch("/api/shoppingList/items/plan:unknown", json={"plan_id": plan_id, "in_basket": True}).status_code, 404)
        self.assertEqual(self.client.patch("/api/shoppingList/items/unknown", json={"in_basket": True}).status_code, 404)
        self.assertEqual(self.client.delete("/api/shoppingList/items/plan:rice").status_code, 422)
        self.assertEqual(len(self.client.get("/api/shoppingList").get_json()["items"]), 2)


if __name__ == "__main__":
    unittest.main()
