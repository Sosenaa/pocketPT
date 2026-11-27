# Daily food and training tracking

Food eaten and exercise completion belong to a user and a calendar date.
Clients send an explicit `YYYY-MM-DD` date using their local calendar; the API
does not derive a food-log date from a UTC timestamp. Creation timestamps remain
separate. GET requests do not add food or mark exercise complete.

## Food diary

| Route | Behaviour |
| --- | --- |
| `GET /api/foodDiary?date=...` | Entries, consumed totals, daily targets and signed remaining amounts. |
| `POST /api/foodDiary/meal` | Log a whole saved meal serving with `date`, `plan_id`, `day_name`, `slot_id`. |
| `POST /api/foodDiary/manual` | Log `date`, `name`, optional `quantity`, four `totals` and a stable `request_id`. |
| `POST /api/foodDiary/food` | Log a signed UK search selection with measured amount, unit, date and request ID. See [FOOD_SEARCH.md](FOOD_SEARCH.md). |
| `DELETE /api/foodDiary/entries/<id>` | Undo an owned entry and return the updated date. |

A planned entry copies the selected meal's recorded ingredient quantities and
nutrition from the user's saved plan. Caller-supplied nutrition is ignored for
that endpoint. The meal weekday must match the requested date. Historical owned
plans may be logged; they do not need to be the latest plan.

The unique planned slot/date key makes repeated clicks idempotent, including
after a meal refresh creates another plan snapshot. An existing slot entry is
kept intact. The UI labels a changed recipe/portion as "Earlier meal logged";
the food log shows what was actually recorded. Undo that entry before logging a
different serving for the same planned occasion. Extra food can be added as a
manual entry. This first version logs whole planned servings; ingredient edits,
ingredient-level portion edits and camera barcode entry remain future work.
UK product search with measured portions is documented in FOOD_SEARCH.md.

Manual totals describe the **amount eaten**, not automatically per 100g. All
four nonnegative finite values are required, so unknown macros are not silently
filled with zero. A manual item can be logged without a meal plan or saved body
details. The same request ID/date does not add it twice; use a new request ID for
a separate serving. Amount text retains user units without converting ml to g.

Known daily targets are frozen with the first entry for a date. Before that,
the latest meal-plan targets are used, falling back to calculated body-detail
targets; unavailable targets stay null. Later plan/catalogue changes do not
rewrite consumed snapshots. Deleting all food entries retains that day's saved
target. Remaining amounts can be negative; the UI shows "over target".

## Training diary

| Route | Behaviour |
| --- | --- |
| `GET /api/trainingDiary?date=...&workout_id=...` | Selected-workout progress, day totals, completion IDs and latest logs. `workout_id` is optional for a day summary. |
| `PUT /api/trainingDiary/exercises/<id>` | Mark complete for `date`; optionally include `weight`, `reps`, `sets_completed` together. |
| `DELETE /api/trainingDiary/exercises/<id>?date=...` | Undo exercise completion for that date. |
| `PUT /api/trainingDiary/workouts/<id>` | Mark all exercises in an owned workout complete for `date`. |

Performance saves record weight, reps per set and completed sets atomically with
exercise completion. Repeating the same save does not duplicate its log or daily
volume. Subsequent changes replace that exercise's daily completion snapshot,
while keeping performance-log history.

Logged volume is **added weight × reps per set × completed sets** in kg. Zero
added weight is valid. A simple Done tick does not invent performance: it uses
an already recorded performance for that date if present, otherwise leaves the
details unknown. Timed exercises support completion but reject rep-based volume.
Unmeasured exercises are counted and reported separately; partial totals are
labelled "Logged volume". Calories burned are not calculated or added to food
allowances.

The final completed exercise also records workout completion. Undoing one
exercise removes that workout's completion for the date and recalculates totals.
Undo keeps its performance log, so marking it complete again can reuse that
day's entry. Older whole-workout records are honoured without inventing loads,
reps or set counts. New `completed_on`/`logged_on` columns separate calendar dates
from creation times; legacy records fall back to their recorded timestamp date.

All reads/mutations are authenticated and scoped to the session user, including
the ownership chain exercise → workout → training plan. Mutations use SQLite
transactions. The startup table creation adds the new tables/columns without
rewriting meal plans or deleting training history. Tests use temporary databases.
