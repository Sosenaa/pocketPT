"""Real bundled-source checks plus isolated dated-diary integration."""
import json
import math
import unittest
from unittest.mock import patch

import test_daily_tracking as tracking
from uk_reference_foods import _foods, search_reference_foods, get_reference_food, DATA_PATH


class UKReferenceTests(unittest.TestCase):
    def test_import_retains_all_usable_rows_and_provenance(self):
        data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
        self.assertEqual(len(data["foods"]), 2853)
        self.assertEqual(len(data["excluded_missing_macros"]), 34)
        self.assertEqual(len(_foods()), len(data["foods"]))
        self.assertEqual(len(data["source_sha256"]), 64)
        self.assertEqual(data["licence"], "OGL-3.0")
        for food in data["foods"]:
            self.assertEqual(set(food["nutrition"]), set(tracking.FOOD))
            self.assertTrue(all(math.isfinite(value) and value >= 0 for value in food["nutrition"].values()))

    def test_common_foods_and_partial_names_have_usable_matches_without_network(self):
        with patch("httpx.get", side_effect=AssertionError("No provider call expected")), patch("httpx.post", side_effect=AssertionError("No provider call expected")):
            for query in ("chicken breast", "eggs", "brown rice", "oats", "potatoes", "banana", "milk", "salmon", "yogurt"):
                with self.subTest(query=query):
                    results = search_reference_foods(query)
                    self.assertTrue(results["foods"])
                    for item in results["foods"]:
                        self.assertTrue(get_reference_food(item["id"])["can_log"])
            result = search_reference_foods("chick", suggestions=True)
            self.assertEqual(len(result["foods"]), 8)
            self.assertTrue(any("Chicken" in item["name"] for item in result["foods"]))

    def test_plain_foods_rank_before_containing_dishes(self):
        self.assertEqual(search_reference_foods("banana")["foods"][0]["name"], "Bananas, flesh only")
        self.assertTrue(search_reference_foods("chicken breast")["foods"][0]["name"].startswith("Chicken, breast,"))
        self.assertTrue(search_reference_foods("eggs")["foods"][0]["name"].startswith("Eggs, chicken, whole"))
        milk = search_reference_foods("milk")["foods"][0]["name"]
        self.assertTrue(milk.startswith("Milk,"))
        self.assertNotIn("human", milk.lower())

    def test_raw_and_cooked_and_gram_and_volume_bases_are_distinct(self):
        raw = search_reference_foods("brown rice raw")["foods"][0]
        cooked = search_reference_foods("brown rice boiled")["foods"][0]
        self.assertNotEqual(raw["id"], cooked["id"])
        self.assertNotEqual(get_reference_food(raw["id"])["nutrition"], get_reference_food(cooked["id"])["nutrition"])
        # Never fill a missing preparation with another preparation's nutrition.
        self.assertEqual(search_reference_foods("chicken breast raw")["foods"], [])
        for query, unit in (("milk", "g"), ("salmon", "g"), ("wine red", "ml"), ("beer bitter", "ml")):
            item = search_reference_foods(query)["foods"][0]
            self.assertEqual(get_reference_food(item["id"])["basis"]["unit"], unit)

    def test_trace_values_and_duplicate_source_code_remain_disclosed(self):
        duplicate = [food for food in _foods().values() if food["code"] == "13-669"]
        self.assertEqual(len(duplicate), 2)
        self.assertNotEqual(duplicate[0]["id"], duplicate[1]["id"])
        self.assertNotEqual(duplicate[0]["name"], duplicate[1]["name"])
        trace = next(food for food in _foods().values() if food["trace_nutrients"])
        detail = get_reference_food(trace["id"])
        self.assertTrue(any("Trace amounts" in note for note in detail["notes"]))
        self.assertTrue(any("monosaccharide" in note for note in detail["notes"]))
        for nutrient in trace["trace_nutrients"]:
            self.assertEqual(detail["nutrition"][nutrient], 0)

    def test_pagination_unknown_and_invalid_inputs(self):
        first = search_reference_foods("chicken")
        second = search_reference_foods("chicken", 2)
        self.assertTrue(second["foods"])
        self.assertFalse(set(item["id"] for item in first["foods"]) & set(item["id"] for item in second["foods"]))
        self.assertEqual(search_reference_foods("notarealfoodxyz")["foods"], [])
        for query, page in (("x", 1), ("milk", 0), ("milk", True), ("milk", 101)):
            with self.assertRaises(ValueError):
                search_reference_foods(query, page)
        with self.assertRaises(ValueError):
            get_reference_food("../anything")


class UKReferenceDiaryTests(unittest.TestCase):
    setUp = tracking.DailyTrackingTests.setUp
    tearDown = tracking.DailyTrackingTests.tearDown
    connection = tracking.DailyTrackingTests.connection
    client_for = tracking.DailyTrackingTests.client_for

    def test_local_search_selection_and_dated_logging_work_without_provider(self):
        with patch("httpx.get", side_effect=AssertionError("No network")), patch("httpx.post", side_effect=AssertionError("No network")):
            result = self.client.get("/api/foodSearch?query=chicken%20breast%20grilled&source=cofid").get_json()
            self.assertTrue(result["foods"])
            food_id = result["foods"][0]["id"]
            detail = self.client.get(f"/api/foodSearch/{food_id}?source=cofid").get_json()
            body = {"date": tracking.DAY, "selection_token": detail["selection_token"], "amount": 150, "unit": "g", "request_id": "uk-reference-1", "totals": {"energy_kcal": 99999}}
            for _ in range(2):
                response = self.client.post("/api/foodDiary/food", json=body)
                self.assertEqual(response.status_code, 200)
                data = response.get_json()
                self.assertEqual(len(data["entries"]), 1)
                for key, value in detail["nutrition"].items():
                    self.assertAlmostEqual(data["totals"][key], value * 1.5)
            entry = data["entries"][0]
            self.assertEqual(entry["source"], "cofid")
            self.assertEqual(entry["licence"], "OGL-3.0")
            self.assertTrue(entry["source_food_code"])
            self.assertEqual(entry["source_notes"], detail["notes"])
            self.assertEqual(self.client.get(f"/api/foodDiary?date={tracking.DAY}").get_json(), data)
            self.assertEqual(self.client_for(2).get(f"/api/foodDiary?date={tracking.DAY}").get_json()["entries"], [])
            self.assertEqual(self.client.delete(f"/api/foodDiary/entries/{entry['id']}").get_json()["totals"]["energy_kcal"], 0)

    def test_local_endpoints_keep_authentication_and_source_validation(self):
        guest = self.app.test_client()
        self.assertEqual(guest.get("/api/foodSearch?query=rice&source=cofid").status_code, 401)
        self.assertEqual(self.client.get("/api/foodSearch?query=rice&source=unknown").status_code, 422)
        self.assertEqual(self.client.get("/api/foodSearch/no-food?source=cofid").status_code, 422)
        suggestions = self.client.get("/api/foodSearch?query=chick&suggest=1&source=cofid").get_json()
        self.assertEqual(len(suggestions["foods"]), 8)


if __name__ == "__main__":
    unittest.main()
