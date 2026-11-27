"""UK search, unit handling and dated intake; provider calls are mocked."""
from copy import deepcopy
import time
import unittest
from unittest.mock import patch

import httpx
import open_food_facts as off
import test_daily_tracking as tracking

PRODUCT = {"code": "5057753940317", "product_name": "Oat drink", "brands": "Tesco",
           "countries_tags": [off.UK], "nutrition_data_per": "100ml", "serving_size": "1 glass (250 ml)",
           "serving_quantity": 250, "nutriments": {"energy-kcal_100g": 47, "proteins_100g": .5, "fat_100g": 1.5, "carbohydrates_100g": 7.6}}


def response(data, status=200):
    return httpx.Response(status, json=data, request=httpx.Request("GET", "https://example.invalid"))


class FoodProviderTests(unittest.TestCase):
    def setUp(self):
        off._cache.clear()
        for calls in off._requests.values():
            calls.clear()

    def test_search_enforces_uk_and_treats_filter_syntax_as_words(self):
        hits = [{"code": PRODUCT["code"], "product_name": "Oat drink", "brands": ["xx:Tesco"], "countries": [off.UK]},
                {"code": "1234567890123", "product_name": "US food", "countries": ["en:united-states"]}]
        with patch.object(off.httpx, "post", return_value=response({"hits": hits, "page_count": 2})) as fetch:
            data = off.search_uk_foods('oats OR countries:"en:united-states"')
        self.assertEqual([entry["id"] for entry in data["foods"]], [PRODUCT["code"]])
        self.assertEqual(data["foods"][0]["brand"], "Tesco")
        query = fetch.call_args.kwargs["json"]["q"]
        self.assertTrue(query.startswith('countries:"en:united-kingdom" AND ('))
        self.assertNotIn('countries:"en:united-states"', query)
        self.assertIn("PocketPT", fetch.call_args.kwargs["headers"]["User-Agent"])

    def test_cache_avoids_duplicate_calls_and_budget_limits_uncached_searches(self):
        with patch.object(off.httpx, "post", return_value=response({"hits": [], "page_count": 0})) as fetch:
            for _ in range(3):
                off.search_uk_foods("tesco oats")
            self.assertEqual(fetch.call_count, 1)
            for index in range(9):
                off.search_uk_foods(f"tesco {index}")
            with self.assertRaises(off.FoodSearchBusy):
                off.search_uk_foods("other food")
            off.search_uk_foods("tesco oats")  # Cached reads still work.
            self.assertEqual(fetch.call_count, 10)

    def test_outages_and_provider_limits_have_safe_errors(self):
        for outcome in (httpx.ReadTimeout("timeout"), response({}, 500), response([], 200), response({}, 429)):
            self.setUp()
            kwargs = {"side_effect": outcome} if isinstance(outcome, Exception) else {"return_value": outcome}
            with patch.object(off.httpx, "post", **kwargs), self.assertRaises(off.FoodSearchUnavailable):
                off.search_uk_foods("tesco oats")

    def test_suggestions_prefix_only_the_last_word_and_keep_uk_filter(self):
        with patch.object(off.httpx, "post", return_value=response({"hits": [], "page_count": 0})) as fetch:
            off.search_uk_foods("Tesco chick", suggestions=True)
            body = fetch.call_args.kwargs["json"]
            self.assertEqual(body["q"], 'countries:"en:united-kingdom" AND ("tesco" AND chick*)')
            self.assertEqual(body["page_size"], 8)
            off.search_uk_foods("Tesco chick")
            self.assertEqual(fetch.call_count, 2)
            self.assertEqual(fetch.call_args.kwargs["json"]["page_size"], 20)
            off.search_uk_foods('chick* OR countries:"en:united-states"', suggestions=True)
            query = fetch.call_args.kwargs["json"]["q"]
            self.assertTrue(query.startswith('countries:"en:united-kingdom" AND ('))
            self.assertNotIn('countries:"en:united-states"', query)

    def test_product_reads_use_v3_and_reject_non_uk_items(self):
        with patch.object(off.httpx, "get", return_value=response({"product": PRODUCT})) as fetch:
            food = off.get_uk_food(PRODUCT["code"])
        self.assertEqual(food["basis"], {"amount": 100, "unit": "ml"})
        self.assertIn("/api/v3/product/", fetch.call_args.args[0])
        with self.assertRaises(ValueError):
            off.normalise_product({**PRODUCT, "countries_tags": ["en:united-states"]})

    def test_units_missing_macros_and_zero_are_not_guessed(self):
        for per, expected in (("100ml", "ml"), ("100g", "g"), ("serving", "ml"), (None, None)):
            food = off.normalise_product({**PRODUCT, "nutrition_data_per": per})
            self.assertEqual(food["basis"]["unit"], expected)
            self.assertEqual(food["can_log"], expected is not None)
        unknown = deepcopy(PRODUCT)
        del unknown["nutriments"]["proteins_100g"]
        self.assertIsNone(off.normalise_product(unknown)["nutrition"]["protein_g"])
        self.assertFalse(off.normalise_product(unknown)["can_log"])
        unknown["nutriments"]["proteins_100g"] = 0
        self.assertTrue(off.normalise_product(unknown)["can_log"])
        for value in (float("nan"), float("inf"), -1, True):
            unknown["nutriments"]["proteins_100g"] = value
            self.assertFalse(off.normalise_product(unknown)["can_log"])
        self.assertFalse(off.normalise_product({**PRODUCT, "no_nutrition": "on"})["can_log"])

    def test_kilojoules_convert_without_filling_other_missing_values(self):
        food = deepcopy(PRODUCT)
        del food["nutriments"]["energy-kcal_100g"]
        food["nutriments"]["energy-kj_100g"] = 418.4
        self.assertAlmostEqual(off.normalise_product(food)["nutrition"]["energy_kcal"], 100)

    def test_decimal_serving_weights_and_malformed_nutrition_stay_safe(self):
        food = {**PRODUCT, "serving_size": "1 portion (1,5 g)", "serving_quantity": None}
        self.assertEqual(off.normalise_product(food)["serving"]["amount"], 1.5)
        self.assertIsNone(off.normalise_product({**food, "serving_size": "1/2 g"})["serving"])
        self.assertFalse(off.normalise_product({**PRODUCT, "nutriments": "missing"})["can_log"])


class FoodSearchIntegrationTests(unittest.TestCase):
    setUp = tracking.DailyTrackingTests.setUp
    tearDown = tracking.DailyTrackingTests.tearDown
    connection = tracking.DailyTrackingTests.connection
    client_for = tracking.DailyTrackingTests.client_for

    def selection(self, product=None, user_id=1):
        with self.app.app_context():
            return off.sign_selection(off.normalise_product(product or PRODUCT), user_id)

    def payload(self, **overrides):
        return {"date": tracking.DAY, "selection_token": self.selection(), "amount": 250, "unit": "ml", "request_id": "portion-1", **overrides}

    def test_routes_require_authentication_and_validate_queries(self):
        guest = self.app.test_client()
        self.assertEqual(guest.get("/api/foodSearch?query=oats").status_code, 401)
        self.assertEqual(guest.get(f"/api/foodSearch/{PRODUCT['code']}").status_code, 401)
        self.assertEqual(guest.post("/api/foodDiary/food", json={}).status_code, 401)
        for path in ("?query=x", "?query=oats&page=-1", "?query=oats&page=101", "?query=oats&page=bad", "/not-a-barcode"):
            self.assertEqual(self.client.get("/api/foodSearch" + path).status_code, 422)

    def test_details_sign_authoritative_food_and_log_correct_portion_once(self):
        with patch("app.get_uk_food", return_value=off.normalise_product(PRODUCT)):
            detail = self.client.get(f"/api/foodSearch/{PRODUCT['code']}")
        self.assertEqual(detail.status_code, 200)
        body = self.payload(selection_token=detail.get_json()["selection_token"], totals={"energy_kcal": 99999})
        for _ in range(2):
            result = self.client.post("/api/foodDiary/food", json=body)
            self.assertEqual(result.status_code, 200)
            data = result.get_json()
            self.assertEqual(len(data["entries"]), 1)
            self.assertEqual(data["totals"]["energy_kcal"], 117.5)
            self.assertEqual(data["totals"]["protein_g"], 1.25)
            self.assertEqual(data["entries"][0]["source"], "open_food_facts")
        reloaded = self.client.get(f"/api/foodDiary?date={tracking.DAY}").get_json()
        self.assertEqual(reloaded, data)
        other_day = self.client.get("/api/foodDiary?date=2026-11-27").get_json()
        self.assertEqual(other_day["entries"], [])
        self.assertEqual(self.client_for(2).get(f"/api/foodDiary?date={tracking.DAY}").get_json()["entries"], [])
        self.assertEqual(self.client.delete(f"/api/foodDiary/entries/{data['entries'][0]['id']}").get_json()["totals"]["energy_kcal"], 0)

    def test_servings_and_grams_scale_with_source_units(self):
        food = {**PRODUCT, "nutrition_data_per": "100g", "serving_size": "1 pot (150 g)", "serving_quantity": 150}
        result = self.client.post("/api/foodDiary/food", json=self.payload(selection_token=self.selection(food), amount=2, unit="serving")).get_json()
        self.assertEqual(result["totals"]["energy_kcal"], 141)
        result = self.client.post("/api/foodDiary/food", json=self.payload(selection_token=self.selection(food), amount=50, unit="g", request_id="another")).get_json()
        self.assertEqual(result["totals"]["energy_kcal"], 164.5)

    def test_tampered_expired_foreign_incomplete_and_bad_portions_are_rejected(self):
        token = self.selection()
        bodies = [self.payload(selection_token=token + "tampered"), self.payload(selection_token=self.selection(user_id=2)),
                  self.payload(unit="g"), self.payload(amount=0), self.payload(amount=True), self.payload(amount=float("inf")),
                  self.payload(amount=1000001), self.payload(date="bad"), self.payload(request_id=""),
                  self.payload(selection_token=self.selection({**PRODUCT, "nutriments": {}}))]
        for body in bodies:
            self.assertEqual(self.client.post("/api/foodDiary/food", json=body).status_code, 422)
        with patch("itsdangerous.timed.time.time", return_value=time.time() + 3601):
            self.assertEqual(self.client.post("/api/foodDiary/food", json=self.payload(selection_token=token)).status_code, 422)
        self.assertEqual(self.client.get(f"/api/foodDiary?date={tracking.DAY}").get_json()["entries"], [])

    def test_api_surfaces_busy_and_down_states(self):
        for error, status in ((off.FoodSearchBusy("Wait a minute"), 429), (off.FoodSearchUnavailable("Try again"), 503)):
            with patch("app.search_uk_foods", side_effect=error):
                result = self.client.get("/api/foodSearch?query=oats")
            self.assertEqual(result.status_code, status)
            if status == 429:
                self.assertEqual(result.headers["Retry-After"], "60")

    def test_suggestions_endpoint_selects_small_prefix_search(self):
        with patch("app.search_uk_foods", return_value={"foods": [], "page": 1, "total_pages": 0}) as search:
            self.assertEqual(self.client.get("/api/foodSearch?query=chick&suggest=1").status_code, 200)
            search.assert_called_once_with("chick", 1, suggestions=True)


if __name__ == "__main__":
    unittest.main()
