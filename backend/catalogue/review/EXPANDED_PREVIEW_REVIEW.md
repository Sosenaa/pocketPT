# Expanded preview catalogue review

Reviewed on 26 November 2026. This extends the historical sample review; it does not approve dietary exclusions or clinical use. All 24 enabled recipes remain drafts.

## New reference records

Each source snapshot is the original FoodData Central API response. The food record retains its source description, ID, data type, SHA-256 digest, date and per-100g nutrient basis. The generic `yogurt`, `milk` and `peanut_butter` records remain pending; no US milk or mixed-formulation peanut butter was silently substituted.

| Food key | Exact source description | Source |
| --- | --- | --- |
| turkey | Turkey, whole, breast, meat only, raw | [USDA 171098](https://fdc.nal.usda.gov/food-details/171098/nutrients) |
| cod | Fish, cod, Atlantic, raw | [USDA 171955](https://fdc.nal.usda.gov/food-details/171955/nutrients) |
| courgette | Squash, summer, zucchini, includes skin, raw | [USDA 169291](https://fdc.nal.usda.gov/food-details/169291/nutrients) |
| walnuts | Nuts, walnuts, english | [USDA 170187](https://fdc.nal.usda.gov/food-details/170187/nutrients) |
| greek_yogurt_nonfat | Yogurt, Greek, plain, nonfat | [USDA 330137](https://fdc.nal.usda.gov/food-details/330137/nutrients) |

The new yogurt key explicitly means plain fat-free Greek yogurt. Turkey is raw breast meat only; cod is raw Atlantic cod; courgette includes its skin; walnut weights exclude shells. Raw meat/fish weights exclude bones. Oats, rice and quinoa are dry weights. Liquids remain weighed in grams. No raw/cooked yield conversion is inferred.

## Enabled recipes: one base serving

All values below are calculated from the archived ingredient records, not estimates inferred from meal names. Portion optimisation changes these totals for an individual plan.

| ID | Recipe | kcal | Protein g | Carbs g | Fat g |
| --- | --- | ---: | ---: | ---: | ---: |
| breakfast-010 | Savoury Egg and Spinach Oats | 413.0 | 22.5 | 41.8 | 18.0 |
| breakfast-019 | Cottage Cheese with Tomato and Cucumber Toast | 328.2 | 25.5 | 37.5 | 8.8 |
| breakfast-021 | Eggs with Spinach and Wholemeal Toast | 356.8 | 22.3 | 29.2 | 16.9 |
| breakfast-035 | Avocado and Chickpea Toast | 406.4 | 16.6 | 57.9 | 13.9 |
| breakfast-043 | Banana and Oat Pancakes with Fat-Free Greek Yogurt | 455.1 | 24.4 | 61.2 | 13.4 |
| breakfast-051 | Fat-Free Greek Yogurt with Banana, Walnuts and Oats | 422.8 | 28.0 | 52.8 | 12.6 |
| lunch-001 | Chicken with Brown Rice and Broccoli | 516.9 | 42.7 | 63.1 | 10.7 |
| lunch-013 | Turkey and Quinoa Salad | 487.4 | 46.2 | 49.4 | 11.5 |
| lunch-025 | Salmon and Quinoa Salad | 545.3 | 39.7 | 45.4 | 22.8 |
| lunch-031 | Chickpea and Quinoa Salad | 490.3 | 19.9 | 77.3 | 12.8 |
| lunch-040 | Kidney Bean and Brown Rice Bowl | 557.2 | 21.0 | 99.8 | 9.7 |
| lunch-045 | Egg and Avocado Sandwich | 474.4 | 26.2 | 48.5 | 20.3 |
| dinner-004 | Chicken with Quinoa and Courgette | 579.8 | 54.2 | 60.4 | 13.7 |
| dinner-012 | Turkey with Potatoes and Broccoli | 541.9 | 52.3 | 55.3 | 13.5 |
| dinner-021 | Salmon with Potatoes and Broccoli | 605.2 | 44.5 | 56.0 | 23.7 |
| dinner-022 | Salmon with Brown Rice and Spinach | 667.7 | 44.5 | 64.0 | 25.9 |
| dinner-025 | Cod and Chickpea Tomato Bowl | 540.6 | 48.7 | 50.1 | 17.5 |
| dinner-040 | Chickpea and Quinoa Pepper Bowl | 690.2 | 26.2 | 105.6 | 20.5 |
| snack-001 | Cottage Cheese and Banana | 236.0 | 17.8 | 27.9 | 6.8 |
| snack-002 | Avocado on Wholemeal Toast | 164.8 | 5.8 | 20.5 | 7.3 |
| snack-003 | Fat-Free Greek Yogurt with Oats | 167.3 | 18.1 | 19.2 | 1.7 |
| snack-004 | Eggs with Tomato | 161.0 | 13.4 | 4.6 | 9.7 |
| snack-005 | Chickpea and Cucumber Pot | 200.4 | 7.7 | 26.9 | 7.9 |
| snack-006 | Banana and Walnuts | 219.8 | 4.1 | 25.6 | 13.4 |

## Portion review

Every enabled ingredient has positive minimum/maximum/step settings; its base serving lies on that grid. The complete per-recipe grids live in `meals.json` and are checked offline. These are practical prototype limits, not medically reviewed prescriptions. Vegetables and flavourings generally stay at their base amounts; the optimizer varies the protein, starch and fat components.

Examples: turkey dinner 120–280g raw breast and 150–350g raw potato; cod bowl 120–260g raw fish and 120–240g drained chickpeas; yogurt snack 100–200g yogurt and 10–40g dry oats; banana/walnut snack 80–160g peeled banana and 10–30g shelled walnuts. Independent pancake ingredient bounds remain provisional and may later need linked recipe ratios.

The earlier chicken/rice lunch allowed up to 300g dry rice. It now uses 40–120g dry rice, with 3–20g oil. Existing saved plan snapshots are retained unchanged.

## Selection and refresh

The planner keeps target fit ahead of variety, using the existing 10% tolerance. It screens base-serving menus then portion-optimises at most 96 diverse candidates, including earlier preview seeds and coverage of every enabled recipe. This bounded local search does not guarantee the best possible menu. Infeasible targets or eating-occasion counts still receive explicit mismatch flags.

Refresh excludes every recipe already on the selected day. It changes only the selected meal, recalculates nutrition/shopping totals, and uses recent choices to avoid immediately returning to an earlier fitting recipe. Fit and adjacent ingredient variety remain ahead of that history. If no replacement fits, the closest tested unused replacement is reported with its target mismatch.

## Remaining work

Product-specific suitability, allergens, cooking instructions, substitutions, cooking yields, pack sizes and pricing remain pending. Unlisted recipes stay outside the preview selection pool. Temporary photos are decorative placeholders; new dishes do not have matching photos yet.
