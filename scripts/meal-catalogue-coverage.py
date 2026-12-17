"""Report catalogue coverage without authorising or changing recipes."""
from collections import defaultdict
from pathlib import Path
import json
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'backend'))
from catalog_loader import load_catalogue, SAMPLE_MEAL_POOLS, calculate_catalogue_meal

foods, recipes=load_catalogue()
ingredients={item['food_key']:item for item in foods}
review=defaultdict(lambda:defaultdict(int))
for recipe in recipes:
    counts=review[recipe['category']]
    enabled=recipe['catalogue_id'] in SAMPLE_MEAL_POOLS.get(recipe['category'],())
    counts['enabled' if enabled else 'outside_automatic_pool']+=1
    counts['draft']+=recipe['status']=='draft'
    counts['missing_instructions']+=not recipe.get('instructions')
    counts['missing_time']+=not recipe.get('prep_minutes')
    items=[ingredients.get(part['food_key'],{}) for part in recipe['ingredients']]
    counts['missing_measurement_state']+=any(not item.get('measurement_state') for item in items)
    counts['missing_checked_nutrition']+=any(item.get('nutrition_review_status')!='reference_checked' or not item.get('nutrition') for item in items)
    counts['unclear_serving_limits']+=any(any(part.get(field) is None for field in ('min_grams','max_grams','step_grams')) for part in recipe['ingredients'])
    counts['allergen_review_unresolved']+=not recipe.get('allergen_review_verified',False)
    try:
        calculate_catalogue_meal(recipe['catalogue_id'])
        counts['calculable']+=1
    except ValueError:
        counts['nutrition_unresolved']+=1
print(json.dumps(review,sort_keys=True,indent=2))
