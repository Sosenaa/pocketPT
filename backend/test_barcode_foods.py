"""Barcode lookup and private labels; network mocked and every write isolated."""
from contextlib import closing
import unittest
from unittest.mock import patch

import test_daily_tracking as tracking
from test_food_search import PRODUCT
from open_food_facts import normalise_product, FoodSearchUnavailable, FoodSearchBusy

CODE = "5901234123457"
LABEL = {"name": "My oat drink", "brand": "Example brand", "unit": "ml", "serving_amount": 250,
         "nutrition": {"energy_kcal": 47, "protein_g": .5, "carbohydrates_g": 7.6, "fat_g": 1.5}}


class BarcodeFoodTests(unittest.TestCase):
    setUp = tracking.DailyTrackingTests.setUp
    tearDown = tracking.DailyTrackingTests.tearDown
    connection = tracking.DailyTrackingTests.connection
    client_for = tracking.DailyTrackingTests.client_for

    def save(self, body=None, code=CODE, client=None):
        return (client or self.client).put(f"/api/foodBarcode/{code}", json=LABEL if body is None else body)

    def log(self, food, **overrides):
        return self.client.post("/api/foodDiary/food", json={"date": tracking.DAY, "selection_token": food["selection_token"],
            "amount": 250, "unit": "ml", "request_id": "scan-1", **overrides})

    def test_new_barcode_looks_up_provider_and_logs_actual_amount(self):
        product = normalise_product({**PRODUCT, "code": CODE})
        with patch("app.get_uk_food", return_value=product) as provider:
            response = self.client.get(f"/api/foodBarcode/{CODE}")
        provider.assert_called_once_with(CODE)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.headers["Cache-Control"], "private, no-store")
        food = response.get_json()
        for _ in range(2):
            logged = self.log(food, totals={"energy_kcal": 9999})
            self.assertEqual(logged.status_code, 200)
            self.assertEqual(logged.get_json()["totals"]["energy_kcal"], 117.5)
            self.assertEqual(len(logged.get_json()["entries"]), 1)

    def test_label_save_does_not_log_and_next_scan_uses_private_saved_label(self):
        saved = self.save()
        self.assertEqual(saved.status_code, 200)
        self.assertEqual(self.client.get(f"/api/foodDiary?date={tracking.DAY}").get_json()["entries"], [])
        with patch("app.get_uk_food", side_effect=FoodSearchUnavailable("offline")) as provider:
            reloaded = self.client_for(1).get(f"/api/foodBarcode/{CODE}")
            self.assertEqual(reloaded.get_json()["source"], "user_label")
            provider.assert_not_called()
            other = self.client_for(2).get(f"/api/foodBarcode/{CODE}")
        self.assertEqual(other.status_code, 503)
        with closing(self.connection()) as con:
            self.assertEqual(con.execute("SELECT COUNT(*) FROM personal_barcode_foods").fetchone()[0], 1)

    def test_grams_millilitres_and_saved_servings_scale_without_inventing_units(self):
        for unit in ("g", "ml"):
            food = self.save({**LABEL, "unit": unit}).get_json()
            logged = self.log(food, amount=2, unit="serving", request_id=f"two-{unit}")
            self.assertEqual(logged.status_code, 200)
            self.assertEqual(logged.get_json()["entries"][-1]["totals"]["energy_kcal"], 235)
            self.assertEqual(self.log(food, unit="ml" if unit == "g" else "g", request_id="bad-unit").status_code, 422)

    def test_label_corrections_preserve_logged_food_and_earlier_targets(self):
        food = self.save().get_json()
        original = self.log(food).get_json()
        changed = {**LABEL, "nutrition": {**LABEL["nutrition"], "energy_kcal": 100}}
        self.assertEqual(self.save(changed).status_code, 200)
        self.assertEqual(self.client.get(f"/api/foodDiary?date={tracking.DAY}").get_json(), original)
        new_food = self.client.get(f"/api/foodBarcode/{CODE}").get_json()
        new_log = self.log(new_food, request_id="updated-portion").get_json()
        self.assertEqual(new_log["entries"][-1]["totals"]["energy_kcal"], 250)
        with closing(self.connection()) as con:
            self.assertEqual(con.execute("SELECT COUNT(*) FROM personal_barcode_foods").fetchone()[0], 1)

    def test_equivalent_upc_and_ean_barcodes_share_one_private_label(self):
        self.assertEqual(self.save(code="036000291452").status_code, 200)
        with patch("app.get_uk_food") as provider:
            response = self.client.get("/api/foodBarcode/0036000291452")
        self.assertEqual(response.get_json()["name"], LABEL["name"])
        provider.assert_not_called()

    def test_incomplete_new_products_cannot_log_until_label_is_entered(self):
        incomplete = normalise_product({**PRODUCT, "code": CODE, "nutriments": {}})
        with patch("app.get_uk_food", return_value=incomplete):
            food = self.client.get(f"/api/foodBarcode/{CODE}").get_json()
        self.assertFalse(food["can_log"])
        self.assertEqual(self.log(food).status_code, 422)
        self.assertEqual(self.log(self.save().get_json()).status_code, 200)

    def test_provider_down_busy_or_wrong_product_all_have_safe_fallbacks(self):
        for error, status in ((FoodSearchUnavailable("offline"), 503), (FoodSearchBusy("busy"), 429), (ValueError("not found"), 422)):
            with patch("app.get_uk_food", side_effect=error):
                self.assertEqual(self.client.get(f"/api/foodBarcode/{CODE}").status_code, status)
        with patch("app.get_uk_food", return_value=normalise_product(PRODUCT)):
            self.assertEqual(self.client.get(f"/api/foodBarcode/{CODE}").status_code, 422)
        with patch("app.get_uk_food", side_effect=FoodSearchUnavailable("offline")):
            self.assertEqual(self.save().status_code, 200)

    def test_bad_barcodes_and_labels_do_not_write_partial_records(self):
        for code in ("123", "5901234123456", "123456789", "12345678901", "１２３４５６７８"):
            with patch("app.get_uk_food") as provider:
                self.assertEqual(self.client.get(f"/api/foodBarcode/{code}").status_code, 422)
                self.assertEqual(self.save(code=code).status_code, 422)
                provider.assert_not_called()
        bodies = [{**LABEL, "unit": "serving"}, {**LABEL, "name": ""}, {**LABEL, "nutrition": {}},
                  {**LABEL, "serving_amount": True}, {**LABEL, "serving_amount": 0},
                  {**LABEL, "nutrition": {**LABEL["nutrition"], "protein_g": True}},
                  {**LABEL, "nutrition": {**LABEL["nutrition"], "energy_kcal": float("inf")}},
                  {**LABEL, "nutrition": {**LABEL["nutrition"], "energy_kcal": 10001}}]
        for body in bodies:
            self.assertEqual(self.save(body).status_code, 422, body)
        with closing(self.connection()) as con:
            self.assertEqual(con.execute("SELECT COUNT(*) FROM personal_barcode_foods").fetchone()[0], 0)

    def test_authentication_ownership_and_signed_portions_are_enforced(self):
        guest = self.app.test_client()
        self.assertEqual(guest.get(f"/api/foodBarcode/{CODE}").status_code, 401)
        self.assertEqual(guest.put(f"/api/foodBarcode/{CODE}", json=LABEL).status_code, 401)
        own = self.save().get_json()
        other = self.save({**LABEL, "name": "Other member's food"}, client=self.client_for(2)).get_json()
        self.assertEqual(self.client.get(f"/api/foodBarcode/{CODE}").get_json()["name"], LABEL["name"])
        self.assertEqual(self.log(other).status_code, 422)
        self.assertEqual(self.log({**own, "selection_token": own["selection_token"] + "changed"}).status_code, 422)
        self.assertEqual(self.client.put(f"/api/foodBarcode/{CODE}", json=[]).status_code, 400)


if __name__ == "__main__":
    unittest.main()
