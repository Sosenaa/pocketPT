import json
from pathlib import Path
from nutrition import calculate_portion
import math
from itertools import product
from copy import deepcopy
from collections import Counter
from contextvars import ContextVar
from functools import wraps
CATALOGUE_DIR = Path(__file__).resolve().parent / "catalogue"
SAMPLE_MEAL_POOLS = {
    "breakfast": ("breakfast-010", "breakfast-019", "breakfast-021", "breakfast-035", "breakfast-043", "breakfast-051"),
    "lunch": ("lunch-001", "lunch-013", "lunch-025", "lunch-031", "lunch-040", "lunch-045"),
    "dinner": ("dinner-004", "dinner-012", "dinner-021", "dinner-022", "dinner-025", "dinner-040"),
    "snack": ("snack-001", "snack-002", "snack-003", "snack-004", "snack-005", "snack-006"),
}
_LEGACY_PREVIEW_POOLS = {
    "breakfast": ("breakfast-021", "breakfast-035"), "lunch": ("lunch-001", "lunch-031"),
    "dinner": ("dinner-021", "dinner-022"), "snack": ("snack-001", "snack-002"),
}
MAX_OPTIMISED_DAY_CANDIDATES = 96
_NUTRIENTS = ("protein_g", "fat_g", "carbohydrates_g", "energy_kcal")
_catalogue_context = ContextVar("catalogue_search", default=None)


def _catalogue_session(function):
    """Reuse immutable search inputs only for this call, never across requests."""
    @wraps(function)
    def wrapped(*args, **kwargs):
        if _catalogue_context.get() is not None:
            return function(*args, **kwargs)
        token = _catalogue_context.set({})
        try:
            return function(*args, **kwargs)
        finally:
            _catalogue_context.reset(token)
    return wrapped


class NoAlternativeMealError(ValueError):
    pass


def load_catalogue():
    context = _catalogue_context.get()
    if context is not None and "catalogue" in context:
        return context["catalogue"]
    with (CATALOGUE_DIR / "foods.json").open(encoding="utf-8") as file:
        foods = json.load(file)["foods"]

    with (CATALOGUE_DIR / "meals.json").open(encoding="utf-8") as file:
        meals = json.load(file)["meals"]

    if context is not None:
        context["catalogue"] = (foods, meals)
    return foods, meals


def _catalogue_maps():
    context = _catalogue_context.get()
    if context is not None and "maps" in context:
        return context["maps"]
    foods, meals = load_catalogue()
    maps = ({food["food_key"]: food for food in foods}, {meal["catalogue_id"]: meal for meal in meals})
    if context is not None:
        context["maps"] = maps
    return maps

def validate_portion(ingredient, grams):
    minimum = ingredient.get("min_grams")
    maximum = ingredient.get("max_grams")
    step = ingredient.get("step_grams")

    values = (grams, minimum, maximum, step)

    if any(
        isinstance(value, bool)
        or not isinstance(value, (int, float))
        or not math.isfinite(value)
        or value <= 0
        for value in values
    ):
        raise ValueError("Quantity and portion limits must be positive numbers")

    if maximum < minimum:
        raise ValueError("Maximum grams cannot be below minimum grams")

    if not minimum <= grams <= maximum:
        raise ValueError(
            f"{ingredient['food_key']} must be between "
            f"{minimum}g and {maximum}g"
        )

    steps = (grams - minimum) / step

    if not math.isclose(steps, round(steps), rel_tol=0, abs_tol=1e-8):
        raise ValueError(
            f"{ingredient['food_key']} must change in "
            f"{step}g steps starting from {minimum}g"
        )

    return grams

def calculate_catalogue_meal(catalogue_id, portion_overrides=None):
    foods_by_key, meals = _catalogue_maps()
    meal = meals.get(catalogue_id)

    if meal is None:
        raise ValueError(f"Meal not found: {catalogue_id}")

    if portion_overrides is None:
        portion_overrides = {}

    ingredient_keys = {
        ingredient["food_key"] for ingredient in meal["ingredients"]
    }

    unknown_keys = set(portion_overrides) - ingredient_keys

    if unknown_keys:
        raise ValueError(f"Ingredients not in this meal: {sorted(unknown_keys)}")
    

    totals = {
        "protein_g": 0, 
        "fat_g": 0,
        "carbohydrates_g": 0,
        "energy_kcal": 0,
    }

    ingredients = []

    for ingredient in meal["ingredients"]:
        food = foods_by_key[ingredient["food_key"]]
        nutrition = food.get("nutrition")

        if(food.get ("nutrition_review_status") != "reference_checked" or nutrition is None):
            raise ValueError(f"Nutrition needs review: {food["name"]}")

        food_key = ingredient["food_key"]
        grams = ingredient["base_grams"]

        if food_key in portion_overrides:
            grams = validate_portion(
                ingredient,
                portion_overrides[food_key],
            )

        portion = calculate_portion(nutrition, grams)

        ingredients.append({
            "food_key":food["food_key"],
            "name": food["name"],
            "measurement_state": food["measurement_state"],
            "source": food.get("source"),
            "source_food_id": food.get("source_food_id"),
            "source_version": food.get("source_snapshot_sha256"),
            "basis_quantity": 100,
            "basis_unit": "g",
            "role": ingredient["role"],
            "food_group": food["food_group"],
            "nutrition": nutrition,
            "portion": portion
        })

        for nutrients in totals:
            if portion[nutrients] is None:
                raise ValueError(f"Missing {nutrients}: {food["name"]}")

            totals[nutrients] += portion[nutrients]

    return {
        "catalogue_id": meal["catalogue_id"],
        "meal_name": meal["name"],
        "status": meal["status"],
        "ingredients": ingredients,
        "category": meal["category"],
        "totals": totals
    }

def build_catalogue_day(breakfast_id, lunch_id, dinner_id, portion_overrides=None,):
    selections = [
        {"slot_id": category, "category": category, "catalogue_id": catalogue_id}
        for category, catalogue_id in zip(
            ("breakfast", "lunch", "dinner"),
            (breakfast_id, lunch_id, dinner_id),
        )
    ]
    return _build_selected_day(selections, portion_overrides)


def _build_selected_day(selections, portion_overrides=None):
    meals = []
    totals = {
        "protein_g": 0,
        "fat_g": 0,
        "carbohydrates_g": 0,
        "energy_kcal": 0,
    }

    if portion_overrides is None:
        portion_overrides = {}

    slot_ids = {selection["slot_id"] for selection in selections}
    unknown_meal_types = set(portion_overrides) - slot_ids

    if unknown_meal_types:
        raise ValueError(
            f"Unknown meal types: {sorted(unknown_meal_types)}"
        )

    for selection in selections:
        slot_id = selection["slot_id"]
        catalogue_id = selection["catalogue_id"]
        meal = calculate_catalogue_meal(
            catalogue_id,
            portion_overrides=portion_overrides.get(slot_id),
        )

        if meal["category"] != selection["category"]:
            raise ValueError(f"{catalogue_id} is not a {selection['category']} meal")

        meal["slot_id"] = slot_id
        meal["meal_type"] = selection["category"]
        meals.append(meal)

        for nutrient in totals:
            totals[nutrient] += meal["totals"][nutrient]

    return {
        "status": "draft",
        "meals": meals,
        "totals": totals,
    }

def build_catalogue_week(selections):
    weekdays = (
        "Monday", "Tuesday", "Wednesday", "Thursday",
        "Friday", "Saturday", "Sunday",
    )

    if set(selections) != set(weekdays):
        raise ValueError("Provide meal selections for all seven days")

    days = []
    totals = {
        "protein_g": 0,
        "fat_g": 0,
        "carbohydrates_g": 0,
        "energy_kcal": 0,
    }

    for weekday in weekdays:
        day = build_catalogue_day(**selections[weekday])
        day["day_name"] = weekday
        days.append(day)

        for nutrient in totals:
            totals[nutrient] += day["totals"][nutrient]

    return {
        "status": "draft",
        "days": days,
        "totals": totals,
    }

def build_shopping_list(week):
    combined = {}

    for day in week["days"]:
        for meal in day["meals"]:
            for ingredient in meal["ingredients"]:
                food_key = ingredient["food_key"]

                if food_key not in combined:
                    combined[food_key] = {
                        "food_key": food_key,
                        "name": ingredient["name"],
                        "measurement_state": ingredient["measurement_state"],
                        "grams": 0,
                    }

                combined[food_key]["grams"] += (
                    ingredient["portion"]["portion_grams"]
                )

    return sorted(
        combined.values(),
        key=lambda ingredient: ingredient["name"].lower(),
    )

def compare_day_to_targets(day, targets):
    comparison = {}

    for nutrient, planned in day["totals"].items():
        target = targets[nutrient]

        comparison[nutrient] = {
            "target": target,
            "planned": planned,
            "difference": planned - target,
        }

    return comparison

def score_day(day, targets):
    score = 0

    for nutrient, planned in day["totals"].items():
        target = targets[nutrient]

        if (
            isinstance(target, bool)
            or not isinstance(target, (int, float))
            or not math.isfinite(target)
            or target <= 0
        ):
            raise ValueError(f"Target must be positive: {nutrient}")

        relative_difference = (planned - target) / target
        score += relative_difference ** 2

    return score

def get_portion_options(ingredient):
    minimum = validate_portion(
        ingredient,
        ingredient.get("min_grams"),
    )

    maximum = ingredient["max_grams"]
    step = ingredient["step_grams"]

    number_of_steps = math.floor((maximum - minimum) / step)

    return [
        minimum + index * step
        for index in range(number_of_steps + 1)
    ]


@_catalogue_session
def optimise_meal_portions(
    breakfast_id,
    lunch_id,
    dinner_id,
    targets,
    meal_type="lunch",
    portion_overrides=None,
):
    selections = [
        {"slot_id": category, "category": category, "catalogue_id": catalogue_id}
        for category, catalogue_id in zip(
            ("breakfast", "lunch", "dinner"),
            (breakfast_id, lunch_id, dinner_id),
        )
    ]
    return _optimise_slot_portions(
        selections, targets, meal_type, portion_overrides,
    )


def _optimise_slot_portions(selections, targets, slot_id, portion_overrides=None):
    base_day = _build_selected_day(selections, portion_overrides)

    # Validate targets before searching.
    score_day(base_day, targets)

    meal_ids = {selection["slot_id"]: selection["catalogue_id"] for selection in selections}

    if slot_id not in meal_ids:
        raise ValueError(f"Unknown meal type: {slot_id}")

    _, templates = _catalogue_maps()
    template = templates[meal_ids[slot_id]]

    selected_meal = next(
        meal for meal in base_day["meals"]
        if meal["slot_id"] == slot_id
    )

    # Other meals stay unchanged.
    fixed_totals = {
        nutrient: sum(
            meal["totals"][nutrient]
            for meal in base_day["meals"]
            if meal["slot_id"] != slot_id
        )
        for nutrient in base_day["totals"]
    }
    return _optimise_against_fixed_totals(template, selected_meal, fixed_totals, targets)


def _optimise_against_fixed_totals(template, selected_meal, fixed_totals, targets):
    """Adjust one recipe while preserving the other meals' nutrition snapshots."""
    keys, variants = _meal_portion_candidates(template, selected_meal)
    p_target, f_target, c_target, e_target = (targets[key] for key in _NUTRIENTS)
    p_fixed, f_fixed, c_fixed, e_fixed = (fixed_totals[key] for key in _NUTRIENTS)
    best_score, best_grams = math.inf, None
    for grams, (protein, fat, carbs, energy) in variants:
        score = (((p_fixed + protein - p_target) / p_target) ** 2
                 + ((f_fixed + fat - f_target) / f_target) ** 2
                 + ((c_fixed + carbs - c_target) / c_target) ** 2
                 + ((e_fixed + energy - e_target) / e_target) ** 2)
        if score < best_score:
            best_score, best_grams = score, grams
    return dict(zip(keys, best_grams))


def _meal_portion_candidates(template, selected_meal):
    context = _catalogue_context.get()
    cache = context.setdefault("portion_options", {}) if context is not None else {}
    cache_key = template["catalogue_id"]
    if cache_key in cache:
        return cache[cache_key]
    foods = {ingredient["food_key"]: ingredient for ingredient in selected_meal["ingredients"]}

    keys = []
    options = []

    for ingredient in template["ingredients"]:
        key = ingredient["food_key"]
        keys.append(key)

        options.append([
            (grams, calculate_portion(foods[key]["nutrition"], grams))
            for grams in get_portion_options(ingredient)
        ])

    if math.prod(len(choices) for choices in options) > 100_000:
        raise ValueError("Too many combinations for this prototype search")

    variants = []
    for combination in product(*options):
        grams = tuple(grams for grams, _ in combination)
        totals = tuple(sum(portion[key] for _, portion in combination) for key in _NUTRIENTS)
        variants.append((grams, totals))
    cache[cache_key] = (keys, variants)
    return keys, variants


def validate_targets(targets):
    nutrients = ("protein_g", "fat_g", "carbohydrates_g", "energy_kcal")
    if not isinstance(targets, dict) or set(targets) != set(nutrients):
        raise ValueError("Provide daily calorie, protein, carbohydrate and fat targets")
    score_day({"totals": dict.fromkeys(nutrients, 0)}, targets)


def get_meal_slots(meals_per_day):
    """Return ordered eating occasions, counting snacks toward the total."""
    layouts = {
        2: ("lunch", "dinner"),
        3: ("breakfast", "lunch", "dinner"),
        4: ("breakfast", "lunch", "snack_1", "dinner"),
        5: ("breakfast", "snack_1", "lunch", "snack_2", "dinner"),
    }

    if (
        isinstance(meals_per_day, bool)
        or not isinstance(meals_per_day, int)
        or meals_per_day not in layouts
    ):
        raise ValueError("Choose between 2 and 5 meals per day")

    return [
        {
            "slot_id": slot,
            "category": "snack" if slot.startswith("snack_") else slot,
        }
        for slot in layouts[meals_per_day]
    ]


def get_sample_meal_combinations(meals_per_day=3):
    # Explicit preview pool: these remain drafts with provisional portion limits.
    return list(product(*(SAMPLE_MEAL_POOLS[slot["category"]] for slot in get_meal_slots(meals_per_day))))


def _optimise_catalogue_day(targets, meal_ids, meals_per_day):
    validate_targets(targets)
    slots = get_meal_slots(meals_per_day)
    if len(meal_ids) != len(slots):
        raise ValueError("Provide one meal selection for each eating occasion")
    selections = [
        {**slot, "catalogue_id": catalogue_id}
        for slot, catalogue_id in zip(slots, meal_ids)
    ]
    day = _build_selected_day(selections)
    best_score = score_day(day, targets)
    overrides = {}

    # Improve one meal at a time, retaining the other meals' adjustments.
    # This is a bounded local search, not a guarantee of an exact target match.
    for _ in range(3):
        previous_score = best_score
        for slot in slots:
            slot_id = slot["slot_id"]
            portions = _optimise_slot_portions(
                selections, targets, slot_id, portion_overrides=overrides,
            )
            candidate_overrides = {**overrides, slot_id: portions}
            candidate = _build_selected_day(selections, candidate_overrides)
            candidate_score = score_day(candidate, targets)
            if candidate_score < best_score:
                overrides = candidate_overrides
                day, best_score = candidate, candidate_score
        if previous_score - best_score < 1e-10:
            break

    return _finalise_day(day, targets)


def _day_repetition_details(day):
    # Older saved plans lack ingredient roles/groups. Resolve only that metadata;
    # their recorded amounts and nutrient snapshots must remain unchanged.
    foods_by_key, roles_by_meal = {}, {}
    if any("role" not in ingredient or "food_group" not in ingredient
           for meal in day["meals"] for ingredient in meal["ingredients"]):
        foods, templates = load_catalogue()
        foods_by_key = {food["food_key"]: food for food in foods}
        roles_by_meal = {meal["catalogue_id"]: {i["food_key"]: i["role"] for i in meal["ingredients"]}
                         for meal in templates}

    main_foods = []
    names = {}
    for meal in day["meals"]:
        keys = set()
        for ingredient in meal["ingredients"]:
            key = ingredient["food_key"]
            role = ingredient.get("role", roles_by_meal.get(meal["catalogue_id"], {}).get(key))
            group = ingredient.get("food_group", foods_by_key.get(key, {}).get("food_group"))
            if role in {"protein", "carbohydrate", "fat", "fruit"} and group not in {"oils_fats", "sauces_seasonings"}:
                keys.add(key)
                names[key] = ingredient["name"]
        main_foods.append(keys)
    adjacent = [left & right for left, right in zip(main_foods, main_foods[1:])]
    snacks = Counter(meal["catalogue_id"] for meal in day["meals"] if meal["meal_type"] == "snack")
    repeats = Counter(key for keys in main_foods for key in keys)
    return {
        "penalty": (
            sum(len(keys) for keys in adjacent),
            sum(count - 1 for count in snacks.values()),
            sum(count - 1 for count in repeats.values()),
        ),
        "adjacent_names": sorted({names[key] for keys in adjacent for key in keys}),
    }


def _finalise_day(day, targets):
    day["totals"] = {key: sum(meal["totals"][key] for meal in day["meals"]) for key in targets}
    day["target_comparison"] = compare_day_to_targets(day, targets)
    day["within_target_tolerance"] = all(
        abs(day["totals"][key] - targets[key]) / targets[key] <= 0.10
        for key in targets
    )
    repetition = _day_repetition_details(day)
    notices = []
    if repetition["adjacent_names"]:
        notices.append("Consecutive meals share main ingredients: " + ", ".join(repetition["adjacent_names"]) + ".")
    if repetition["penalty"][1]:
        notices.append("The same snack recipe appears more than once today.")
    if notices:
        notices.append("Available meal choices limit variety for this day.")
    day["variety_notice"] = " ".join(notices)
    return day


def _daily_menu_key(day):
    # Swapping the order of two snacks does not create a different daily menu.
    return tuple(sorted((meal["meal_type"], meal["catalogue_id"]) for meal in day["meals"]))


def _select_varied_week(candidates):
    if not candidates:
        raise ValueError("No sample meal combinations are available")

    suitable = [candidate for candidate in candidates if candidate["within_target_tolerance"]]
    # Preserve target fit: when none fit, repeat the closest tested result.
    eligible = suitable or [min(candidates, key=lambda candidate: candidate["score"])]
    eligible = [{**candidate, "variety_penalty": _day_repetition_details(candidate["day"])["penalty"]}
                for candidate in eligible]
    # Ingredient-level variety comes before rotating whole daily menus. Otherwise
    # a poor day would eventually be chosen just because it has not been used yet.
    best_repetition = min(candidate["variety_penalty"][:2] for candidate in eligible)
    eligible = [candidate for candidate in eligible if candidate["variety_penalty"][:2] == best_repetition]
    menus = {}
    for candidate in sorted(eligible, key=lambda candidate: (candidate["variety_penalty"], candidate["score"])):
        menus.setdefault(_daily_menu_key(candidate["day"]), candidate)

    menu_uses = Counter()
    recipe_uses = Counter()
    previous_ids = ()
    days = []
    for weekday in (
        "Monday", "Tuesday", "Wednesday", "Thursday",
        "Friday", "Saturday", "Sunday",
    ):
        chosen = min(menus.values(), key=lambda candidate: (
            menu_uses[_daily_menu_key(candidate["day"])],
            sum(current == previous for current, previous in zip(candidate["meal_ids"], previous_ids)),
            sum(recipe_uses[recipe_id] for recipe_id in candidate["meal_ids"]),
            candidate["variety_penalty"][2],
            candidate["score"],
            candidate["meal_ids"],
        ))
        entry = deepcopy(chosen["day"])
        entry["day_name"] = weekday
        days.append(entry)
        menu_uses[_daily_menu_key(entry)] += 1
        recipe_uses.update(chosen["meal_ids"])
        previous_ids = chosen["meal_ids"]
    return days


@_catalogue_session
def generate_catalogue_week(targets, meal_ids=None, meals_per_day=3):
    """Build a varied draft week, preferring days within target tolerance."""
    validate_targets(targets)
    slots = get_meal_slots(meals_per_day)
    if meal_ids is None:
        candidates = rank_sample_meal_combinations(targets, meals_per_day)
    else:
        day = _optimise_catalogue_day(targets, meal_ids, meals_per_day)
        candidates = [{
            "meal_ids": tuple(meal_ids),
            "day": day,
            "score": score_day(day, targets),
            "within_target_tolerance": day["within_target_tolerance"],
        }]
    days = _select_varied_week(candidates)
    no_fit_candidates = not any(candidate["within_target_tolerance"] for candidate in candidates)

    week = {
        "schema_version": 2,
        "plan_name": "Weekly Meal Plan",
        "status": "draft",
        "plan_kind": "catalogue_sample_week",
        "notice": _week_notice(days, meals_per_day, no_fit_candidates),
        "meals_per_day": meals_per_day,
        "meal_slots": slots,
        "targets": dict(targets),
        "days": days,
    }
    return _recalculate_week(week)


@_catalogue_session
def refit_catalogue_week(week, targets):
    """Retain recipe choices and re-fit portions within the catalogue bounds."""
    from copy import deepcopy
    validate_targets(targets)
    result = deepcopy(week)
    count = week.get("meals_per_day", 3)
    days = []
    for original in week["days"]:
        fitted = _optimise_catalogue_day(targets, [meal["catalogue_id"] for meal in original["meals"]], count)
        fitted["day_name"] = original["day_name"]
        days.append(fitted)
    result.update(targets=dict(targets), days=days, notice=_week_notice(days, count))
    return _recalculate_week(result)


def _week_notice(days, meals_per_day, no_fit_candidates=False):
    menu_count = len({_daily_menu_key(day) for day in days})
    variety_notice = (
        f"{menu_count} different daily menus across the week. Some meals may repeat. "
        if menu_count > 1 else "One daily menu repeats across the week because suitable choices are limited. "
    )
    if no_fit_candidates:
        variety_notice = (
            "No tested combination meets every daily target within 10%. "
            "The closest tested menu repeats across the week. "
        )
    elif any(not day["within_target_tolerance"] for day in days):
        variety_notice += "Some days are outside the 10% daily target tolerance; check their totals. "
    return (
        f"Preview with {meals_per_day} eating occasions per day, including snacks. "
        f"{variety_notice}"
        "Portion limits are provisional; dietary suitability and allergens "
        "have not been approved. Targets may not be met within these limits."
    )


def _recalculate_week(week):
    week["totals"] = {
        key: sum(day["totals"][key] for day in week["days"])
        for key in week["targets"]
    }
    week["shopping_list"] = build_shopping_list(week)
    return week


@_catalogue_session
def refresh_catalogue_meal(week, day_name, slot_id):
    """Replace one slot with an unused recipe, preserving every other meal."""
    if not isinstance(day_name, str) or not isinstance(slot_id, str):
        raise ValueError("Choose a valid day and meal to refresh")
    day_index = next((index for index, day in enumerate(week["days"])
                      if day["day_name"] == day_name), None)
    if day_index is None:
        raise ValueError("Choose a day in your saved plan")
    original = week["days"][day_index]
    meal_index = next((index for index, meal in enumerate(original["meals"])
                       if meal.get("slot_id", meal["meal_type"]) == slot_id), None)
    if meal_index is None:
        raise ValueError("Choose a meal in your saved day")

    targets = week["targets"]
    validate_targets(targets)
    selected = original["meals"][meal_index]
    category = selected.get("category", selected["meal_type"])
    used = {meal["catalogue_id"] for meal in original["meals"]}
    # Persist recent choices per slot so repeated refreshes explore fitting
    # alternatives instead of immediately bouncing back to the previous recipe.
    history = [meal_id for meal_id in selected.get("refresh_history", [])
               if isinstance(meal_id, str) and meal_id != selected["catalogue_id"]]
    history.append(selected["catalogue_id"])
    history = list(dict.fromkeys(history))[-len(SAMPLE_MEAL_POOLS.get(category, ())):]
    alternatives = [meal_id for meal_id in SAMPLE_MEAL_POOLS.get(category, ()) if meal_id not in used]
    if not alternatives:
        raise NoAlternativeMealError(
            f"No unused {category} recipe is available for this day. Your meal has not changed."
        )

    _, templates = load_catalogue()
    templates = {meal["catalogue_id"]: meal for meal in templates}
    fixed_totals = {
        key: sum(meal["totals"][key] for index, meal in enumerate(original["meals"]) if index != meal_index)
        for key in targets
    }
    candidates = []
    for meal_id in alternatives:
        replacement = calculate_catalogue_meal(meal_id)
        portions = _optimise_against_fixed_totals(templates[meal_id], replacement, fixed_totals, targets)
        replacement = calculate_catalogue_meal(meal_id, portions)
        replacement["refresh_history"] = history
        replacement["slot_id"] = slot_id
        replacement["meal_type"] = category
        day = deepcopy(original)
        day["meals"][meal_index] = replacement
        _finalise_day(day, targets)
        candidates.append((day, _day_repetition_details(day)["penalty"]))
    chosen, _ = min(candidates, key=lambda candidate: (
        not candidate[0]["within_target_tolerance"],
        candidate[1] if candidate[0]["within_target_tolerance"] else (0, 0, 0),
        ((history.index(candidate[0]["meals"][meal_index]["catalogue_id"])
          if candidate[0]["meals"][meal_index]["catalogue_id"] in history else -1)
         if candidate[0]["within_target_tolerance"] else 0),
        score_day(candidate[0], targets),
        candidate[1],
    ))
    refreshed = deepcopy(week)
    refreshed["days"][day_index] = chosen
    refreshed["notice"] = _week_notice(refreshed["days"], week.get("meals_per_day", len(original["meals"])))
    return _recalculate_week(refreshed)


def _shortlist_meal_combinations(targets, meals_per_day):
    """Bound expensive portion searches while retaining broad recipe coverage."""
    combinations = get_sample_meal_combinations(meals_per_day)
    if len(combinations) <= MAX_OPTIMISED_DAY_CANDIDATES:
        return combinations
    slots = get_meal_slots(meals_per_day)
    base_meals = {meal_id: calculate_catalogue_meal(meal_id) for pool in SAMPLE_MEAL_POOLS.values() for meal_id in pool}
    main_keys = {meal_id: {i["food_key"] for i in meal["ingredients"]
                          if i["role"] in {"protein", "carbohydrate", "fat", "fruit"}
                          and i["food_group"] not in {"oils_fats", "sauces_seasonings"}}
                 for meal_id, meal in base_meals.items()}
    ranked = []
    for ids in combinations:
        totals = {key: sum(base_meals[mid]["totals"][key] for mid in ids) for key in targets}
        adjacent = sum(len(main_keys[left] & main_keys[right]) for left, right in zip(ids, ids[1:]))
        snacks = [mid for mid, slot in zip(ids, slots) if slot["category"] == "snack"]
        duplicates = len(snacks) - len(set(snacks))
        ranked.append((score_day({"totals": totals}, targets), (adjacent, duplicates), ids))
    ranked.sort()
    selected = dict.fromkeys(ids for _, _, ids in ranked[:24])
    # Keep the previously supported menus as seeds, including their known fits.
    for ids in product(*(_LEGACY_PREVIEW_POOLS[slot["category"]] for slot in slots)):
        if all(mid in SAMPLE_MEAL_POOLS[slot["category"]] for mid, slot in zip(ids, slots)):
            selected[ids] = None
    # Each enabled recipe gets a chance even if its base serving is a poor match.
    for index, slot in enumerate(slots):
        for recipe_id in SAMPLE_MEAL_POOLS[slot["category"]]:
            best = next(ids for _, _, ids in ranked if ids[index] == recipe_id)
            selected[best] = None
    for _, _, ids in sorted(ranked, key=lambda entry: (entry[1], entry[0], entry[2])):
        if len(selected) >= MAX_OPTIMISED_DAY_CANDIDATES:
            break
        selected[ids] = None
    return list(selected)[:MAX_OPTIMISED_DAY_CANDIDATES]


@_catalogue_session
def rank_sample_meal_combinations(targets, meals_per_day=3):
    validate_targets(targets)
    candidates = []

    for meal_ids in _shortlist_meal_combinations(targets, meals_per_day):
        day = _optimise_catalogue_day(targets, meal_ids, meals_per_day)

        candidates.append({
            "meal_ids": meal_ids,
            "day": day,
            "score": score_day(day, targets),
            "within_target_tolerance": day["within_target_tolerance"],
            "variety_penalty": _day_repetition_details(day)["penalty"],
        })

    candidates.sort(
        key=lambda candidate: (
            not candidate["within_target_tolerance"],
            candidate["variety_penalty"] if candidate["within_target_tolerance"] else (0, 0, 0),
            candidate["score"],
        )
    )

    return candidates

if __name__ == "__main__":
    # Example targets for testing.
    targets = {
        "protein_g": 130,
        "fat_g": 70,
        "carbohydrates_g": 210,
        "energy_kcal": 2000,
    }

    best_portions = optimise_meal_portions(
        "breakfast-021",
        "lunch-001",
        "dinner-021",
        targets,
        meal_type="lunch",
    )

    weekdays = (
        "Monday", "Tuesday", "Wednesday", "Thursday",
        "Friday", "Saturday", "Sunday",
    )

    selections = {
        weekday: {
            "breakfast_id": "breakfast-021",
            "lunch_id": "lunch-001",
            "dinner_id": "dinner-021",
            "portion_overrides": {
                "lunch": dict(best_portions),
            },
        }
        for weekday in weekdays
    }

    week = build_catalogue_week(selections)
    shopping_list = build_shopping_list(week)

    print("Optimised lunch portions:")
    print(json.dumps(best_portions, indent=2))

    for day in week["days"]:
        print(
            f"{day['day_name']}: "
            f"{day['totals']['energy_kcal']:.1f} kcal"
        )

    print("\nWeekly totals:")
    print(json.dumps(week["totals"], indent=2))

    print("\nWeekly shopping list:")

    for ingredient in shopping_list:
        print(
            f"{ingredient['name']}: "
            f"{ingredient['grams']:.0f}g "
            f"({ingredient['measurement_state']})"
        )
