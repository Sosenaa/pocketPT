# PocketPT starter catalogue

This is catalogue content, not an application-code or database migration.
It contains **151 draft main meals: 51 breakfasts, 50 lunches and 50 dinners**,
plus six draft snacks, referencing 98 reusable draft food records. No cooking
instructions are included. The enabled preview has six choices per category,
using source-checked nutrition and provisional portion limits. Product
suitability and allergens remain pending.

## Files

- `CATALOGUE.md`: human-readable catalogue for reviewing meals and quantities.
- `meals.json`: machine-readable meal templates and ingredient quantities.
- `foods.json`: reusable ingredient identities, measurement states and provisional
  dietary suitability. `food_key` joins these records to meal ingredients.
- `review/SAMPLE_REVIEW.md`: review of three meals per category, including six
  complete base-serving nutrition calculations and three pending samples.
- `review/EXPANDED_PREVIEW_REVIEW.md`: the 24 enabled preview recipes, five
  additional food references, serving limits and search limitations.
- `review/sources/`: original USDA records used to check 28 food references.

## Meaning of quantities

Mobile 0.3.2 supports direct gram/millilitre edits from the saved diary snapshot. The per-row refresh action uses `food_swaps.py`: 28 source-checked catalogue foods plus 36 explicit local CoFID references, grouped by culinary role. It selects a practical portion with similar energy/macros, avoids foods already on the date and cycles alternatives before repeating. Calculations run locally without an AI or supplier request. Full nutrition/source/measurement snapshots are retained. Proposals stay unticked; an already-eaten row retains its consumed state. A failed match leaves the original untouched. Unknown branded foods and some seasonings may have no suitable automatic substitute; this is not a universal product substitution or allergen-suitability engine. Existing dietary/allergen limitations still apply.

Each meal has one base serving. Quantities are grams of the ingredient in the
measurement state specified by its food record: raw edible portion, dry, drained,
frozen, cooked, dried or as sold. Meat/fish entries exclude bones and eggs exclude
shells. Fruit quantities exclude inedible parts as described in each record.
Milk and other liquids are also weighed in grams in this initial catalogue;
do not interpret their quantities as millilitres.

These base servings are drafts. They have not been fitted to a person's calorie
or macro targets or reviewed as complete nutritional prescriptions. A full day
or week must be validated separately from an individual meal.

## Approval requirements

All meals and foods remain drafts. Before allowing a meal into the planner:

1. Resolve its food keys to reviewed source records, retaining source IDs and the
   original source descriptions. Verify preparation state, product identity and
   nutritional basis. Select a specific fat content for meat and dairy where
   needed; names alone do not establish that match.
2. Populate actual source nutrition values. `nutrition: null` is unknown, not
   zero. Calculate meal totals from the verified ingredient values.
3. Review dietary suitability against the actual foods/products. Generic flags
   are provisional; no-preference users may use any otherwise eligible meal.
   Some cheeses and packaged foods deliberately remain unknown until their
   formulation/suitability is checked.
4. Review allergens separately. A pending allergen review is not an allergen-free
   claim. None of these draft meals is approved for an exclusion-based plan yet.
5. Review realistic serving sizes. Set ingredient `min_grams`, `max_grams` and
   `step_grams`, including which ingredients may be varied independently. Null
   bounds do not grant unrestricted scaling.
6. Define permitted substitution groups and meal compatibility. A shared food
   group or role alone does not approve every possible substitution.

## Prices, substitutions and saved plans

Retailer prices are not invented or embedded in generic foods. Add product/pack
price records separately with currency, source and checked date. Derive price
per 100g from pack weight and pack price. Unpriced ingredients remain unknown;
whole-pack purchasing and confirmed stock determine the shopping budget.

User substitutions should refer to verified replacement foods and override the
user's saved plan, preserving the shared catalogue template. Recalculate portions,
nutrition and cost after a change. Source-backed serving weights will be needed
for count-based displays such as eggs and bananas.

The app offers an explicitly labelled **preview week** with a choice of 2–5
eating occasions per day, including snacks. Two means lunch and dinner; three
adds breakfast; four adds one snack; five includes two separately identified
snack slots. Generation ranks combinations once for the entire week
from six breakfasts (010, 019, 021, 035, 043, 051), six lunches
(001, 013, 025, 031, 040, 045), six dinners (004, 012, 021, 022, 025, 040),
and six snacks (001–006). Combinations within the 10% tolerance are ranked first.
Within that group, prefer fewer shared main ingredients between consecutive
eating occasions, then fewer repeated snack recipes, then fewer ingredient
repeats across the day and a lower nutrition-error score. Main ingredients use
the recipe's protein, carbohydrate, fat and fruit roles; oils, seasonings and
vegetable garnishes do not count. Calculated ingredients snapshot their role and
food group. For older saved meals, only missing classification metadata is looked
up; stored quantities and nutrient snapshots are preserved.

The week uses only tested combinations that meet the tolerance when any are available.
Before weekly rotation, it keeps the combinations with the least adjacent
ingredient overlap and repeated snacks, so unused but repetitive days do not
re-enter the plan just to increase the menu count. It favours the least-used daily menus,
then fewer same-slot repeats from the previous day, less-used recipes and a lower
nutrition-error score. Swapping two snacks is not counted as a new daily menu.
Selection is deterministic; target and portion constraints can still require repetition.
If only one suitable menu exists, it repeats. If none fit, the closest tested
menu repeats and both the plan notice and day flags report the mismatch.
Supplying explicit `meal_ids` keeps that chosen menu throughout the week.
Per-day `variety_notice` text identifies unavoidable adjacent main-ingredient
repeats or duplicate snacks. Both diet displays show these notices. Nutrition
tolerance remains unchanged.
All selected entries use source-checked
nutrition and provisional test portion limits; they remain drafts, not approved
for dietary/allergen exclusions. Other catalogue entries are not automatically
selected. No claim of full catalogue approval is made.

`catalog_loader.generate_catalogue_week(targets, meals_per_day=3)` adjusts one eating occasion at a time,
retaining the other meals' changes, for at most three passes. It is a local search,
not a guarantee of a global optimum or an exact target match. It reports whether
each nutrient is within 10% of the requested daily targets. Targets are explicitly
calculated from the latest saved body details and goal by default; manual values
are an optional override. See `TARGETS.md` for the equation, app policy and limits.

GET/POST `/api/weeklyDietPlan` saves/loads the week and its combined shopping list
as a user-owned JSON snapshot in `weekly_diet_plans`. The diet page, today's diet
card and shopping page use this same saved plan. The JSON snapshot includes
`meals_per_day`, ordered `meal_slots`, and unique per-meal `slot_id` values.
Both snacks contribute independently to totals and shopping quantities, even
when they use the same recipe. Meal count does not change the daily targets.
Changing the selector applies to the next generated plan. Missing meal count
defaults to three for existing API clients; saved older plans are not rewritten.
The weekly, compatibility diet, and combined generation routes accept an integer
`meals_per_day` from 2 through 5; invalid values return 422 before generation.
Old daily-plan records are kept.
Diet generation makes no AI or USDA requests. Existing training generation still
uses its original flow.

## Search size

Six choices at five eating occasions create 7,776 possible ordered menus.
Cheap base-serving scores screen those menus; expensive portion optimisation is
limited to 96 candidates. The shortlist includes the best 24 base-serving scores,
the earlier preview menus as seeds, at least one candidate for every enabled
recipe in each applicable slot, then low-repetition candidates. Smaller pools
are searched in full. Explicit `meal_ids` bypass the shortlist.

The shortlist is a heuristic: an untested menu may fit better. Only tested menus
are labelled as meeting targets. Each call loads the catalogue once and reuses
compiled portion combinations within that call. No global result cache or new
numeric dependency is required; later calls read fresh catalogue data.

## Refresh one meal

Each meal on the weekly diet page has a refresh button. POST
`/api/weeklyDietPlan/refreshMeal` accepts `plan_id`, `day_name` and `slot_id`.
It uses the saved plan's targets and excludes every recipe already present on
that day, including the current recipe. Only replacement portions are optimised;
the other meal snapshots and all other days remain unchanged. The day and week
totals, target comparison, variety feedback and shopping list are recalculated.
Fitting replacements are preferred, followed by ingredient variety. Among fitting
choices, per-slot recent refresh history favours alternatives not recently shown,
then nutrition score breaks ties. If none
fit, use the closest unused replacement and report the target mismatch through
the usual day flag. A new latest plan snapshot is saved; historical rows remain.

No unused recipe returns 409 without saving a new plan. With six snack choices,
a five-occasion day using two different snacks has four unused alternatives.
Stale plan IDs also return 409 with reload guidance. A transaction checks the
latest user-owned plan again while saving, preventing concurrent refreshes from
overwriting each other. Bad day/slot/count inputs and other users' plans cannot
be used to change a saved plan. The frontend serialises generation and refresh
requests and replaces its saved plan ID after each success.

The historical 3 November review of nine meals is recorded in `review/SAMPLE_REVIEW.md`: six have
complete base-serving totals; three await suitable milk, peanuts-only peanut
butter or canned drained lentil references. Prices and pack counts remain deferred.

Offline integration checks (temporary database, no API calls):

```powershell
backend\.venv\Scripts\python.exe -m unittest discover -s backend -p test_weekly_catalogue.py -v
```
