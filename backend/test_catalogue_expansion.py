"""Offline checks for enabled recipes, source evidence and bounded search."""
from copy import deepcopy
import hashlib
from itertools import product
import json
import math
from pathlib import Path
import unittest
from unittest.mock import patch

import catalog_loader as catalogue
from nutrition import calculate_portion, extract_nutrition

TARGETS = {"energy_kcal": 2000, "protein_g": 130, "carbohydrates_g": 210, "fat_g": 70}


class CatalogueExpansionTests(unittest.TestCase):
    def test_every_enabled_recipe_has_checked_nutrition_valid_bounds_and_base_totals(self):
        foods, meals = catalogue.load_catalogue()
        foods = {food["food_key"]: food for food in foods}
        meals = {meal["catalogue_id"]: meal for meal in meals}
        enabled = [mid for pool in catalogue.SAMPLE_MEAL_POOLS.values() for mid in pool]
        self.assertEqual(len(set(enabled)), 24)
        for category, pool in catalogue.SAMPLE_MEAL_POOLS.items():
            self.assertEqual(len(pool), 6)
            for mid in pool:
                with self.subTest(recipe=mid):
                    template = meals[mid]
                    self.assertEqual(template["category"], category)
                    self.assertEqual(template["status"], "draft")
                    self.assertEqual(template["allergen_review_status"], "pending")
                    self.assertEqual(template["nutrition_review"]["status"], "calculated")
                    choices = 1
                    for ingredient in template["ingredients"]:
                        food = foods[ingredient["food_key"]]
                        self.assertEqual(food["nutrition_review_status"], "reference_checked")
                        self.assertEqual(food["nutrition_basis"], {"quantity": 100, "unit": "g"})
                        self.assertTrue(all(math.isfinite(food["nutrition"][key]) and food["nutrition"][key] >= 0 for key in TARGETS))
                        catalogue.validate_portion(ingredient, ingredient["base_grams"])
                        options = catalogue.get_portion_options(ingredient)
                        catalogue.validate_portion(ingredient, options[-1])
                        choices *= len(options)
                    self.assertLessEqual(choices, 100000)
                    calculated = catalogue.calculate_catalogue_meal(mid)
                    for key in TARGETS:
                        self.assertAlmostEqual(calculated["totals"][key], template["base_nutrition"][key])
        rice = next(i for i in meals["lunch-001"]["ingredients"] if i["food_key"] == "rice")
        self.assertEqual(rice["max_grams"], 120)
        self.assertIsNone(foods["milk"]["nutrition"])
        self.assertIsNone(foods["peanut_butter"]["nutrition"])
        self.assertIsNone(foods["yogurt"]["nutrition"])

    def test_source_snapshots_match_hash_identity_and_extracted_macros(self):
        foods, _ = catalogue.load_catalogue()
        enabled_keys = {i["food_key"] for mid in sum(catalogue.SAMPLE_MEAL_POOLS.values(), ())
                        for i in catalogue.calculate_catalogue_meal(mid)["ingredients"]}
        for food in foods:
            if food["food_key"] not in enabled_keys:
                continue
            with self.subTest(food=food["food_key"]):
                raw = (catalogue.CATALOGUE_DIR / food["source_snapshot"]).read_bytes()
                self.assertEqual(hashlib.sha256(raw).hexdigest(), food["source_snapshot_sha256"])
                source = json.loads(raw)
                self.assertEqual(str(source["fdcId"]), food["source_food_id"])
                self.assertEqual(source["description"], food["source_description"])
                self.assertEqual(extract_nutrition(source), food["nutrition"])

    def test_shortlist_has_a_bound_and_covers_every_recipe_in_every_slot(self):
        for count in (2, 3, 4, 5):
            candidates = catalogue._shortlist_meal_combinations(TARGETS, count)
            self.assertLessEqual(len(candidates), catalogue.MAX_OPTIMISED_DAY_CANDIDATES)
            self.assertEqual(len(set(candidates)), len(candidates))
            for index, slot in enumerate(catalogue.get_meal_slots(count)):
                self.assertEqual({ids[index] for ids in candidates}, set(catalogue.SAMPLE_MEAL_POOLS[slot["category"]]))

    def test_precomputed_search_matches_exhaustive_scoring(self):
        _, templates = catalogue.load_catalogue()
        template = next(meal for meal in templates if meal["catalogue_id"] == "snack-005")
        calculated = catalogue.calculate_catalogue_meal(template["catalogue_id"])
        fixed = {"energy_kcal": 1760, "protein_g": 110, "carbohydrates_g": 180, "fat_g": 62}
        portions = catalogue._optimise_against_fixed_totals(template, calculated, fixed, TARGETS)
        chosen = catalogue.calculate_catalogue_meal(template["catalogue_id"], portions)
        chosen_score = catalogue.score_day({"totals": {key: fixed[key] + chosen["totals"][key] for key in TARGETS}}, TARGETS)
        foods = {i["food_key"]: i for i in calculated["ingredients"]}
        best = math.inf
        for grams in product(*(catalogue.get_portion_options(i) for i in template["ingredients"])):
            totals = dict(fixed)
            for ingredient, amount in zip(template["ingredients"], grams):
                values = calculate_portion(foods[ingredient["food_key"]]["nutrition"], amount)
                for key in totals:
                    totals[key] += values[key]
            best = min(best, catalogue.score_day({"totals": totals}, TARGETS))
        self.assertAlmostEqual(chosen_score, best, places=12)

    def test_generation_reloads_catalogue_per_request_but_reads_it_only_once_inside(self):
        reads = []
        original_open = Path.open
        def traced_open(path, *args, **kwargs):
            if path.name in ("foods.json", "meals.json"):
                reads.append(path.name)
            return original_open(path, *args, **kwargs)
        with patch.object(Path, "open", traced_open):
            first = catalogue.generate_catalogue_week(TARGETS)
            second = catalogue.generate_catalogue_week(TARGETS)
        self.assertEqual(reads.count("foods.json"), 2)
        self.assertEqual(reads.count("meals.json"), 2)
        self.assertEqual(first, second)
        first["days"][0]["meals"][0]["meal_name"] = "Changed locally"
        self.assertNotEqual(first, second)

    def test_expanded_three_and_five_meal_weeks_are_fitting_and_varied(self):
        for count in (3, 5):
            week = catalogue.generate_catalogue_week(TARGETS, meals_per_day=count)
            self.assertTrue(all(day["within_target_tolerance"] for day in week["days"]))
            self.assertEqual(len({catalogue._daily_menu_key(day) for day in week["days"]}), 7)
            for day in week["days"]:
                self.assertEqual(catalogue._day_repetition_details(day)["penalty"][:2], (0, 0))
            dinners = {day["meals"][-1]["catalogue_id"] for day in week["days"]}
            self.assertGreaterEqual(len(dinners), 3)

    def test_refresh_explores_more_than_two_fitting_dinners_and_preserves_other_slots(self):
        week = catalogue.generate_catalogue_week(TARGETS)
        original = deepcopy(week)
        seen = {week["days"][0]["meals"][-1]["catalogue_id"]}
        for _ in range(3):
            previous = deepcopy(week)
            week = catalogue.refresh_catalogue_meal(week, "Monday", "dinner")
            day = week["days"][0]
            self.assertTrue(day["within_target_tolerance"])
            self.assertNotEqual(day["meals"][-1]["catalogue_id"], previous["days"][0]["meals"][-1]["catalogue_id"])
            self.assertEqual(week["days"][1:], original["days"][1:])
            self.assertEqual(day["meals"][:-1], original["days"][0]["meals"][:-1])
            seen.add(day["meals"][-1]["catalogue_id"])
        self.assertGreaterEqual(len(seen), 3)


if __name__ == "__main__":
    unittest.main()
