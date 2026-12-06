"""Instant ingredient substitutions from local, sourced nutrition references."""
from functools import lru_cache
import math
import re
from catalog_loader import load_catalogue
from uk_reference_foods import get_reference_food
from food_diary import NUTRIENTS

# Culinary roles avoid e.g. replacing porridge with uncooked rice, fruit with
# avocado, or a vegetarian protein with meat. Units/preparation stay explicit.
ROLES = {
    'cereal': ('oats',), 'dry_starch': ('rice', 'white_rice', 'quinoa', 'pasta', 'couscous', 'buckwheat'),
    'bread': ('bread', 'sourdough', 'wrap'), 'roots': ('potato', 'sweet_potato'),
    'meat': ('chicken', 'turkey', 'chicken_thigh', 'turkey_mince', 'beef', 'beef_mince', 'pork'),
    'lean_fish': ('cod', 'prawns', 'tuna'), 'oily_fish': ('salmon', 'sardines', 'smoked_salmon'),
    'beans': ('chickpeas', 'kidney_beans', 'lentils', 'black_beans', 'white_beans', 'edamame'),
    'egg': ('egg', 'egg_white'), 'plant_protein': ('tofu',),
    'dairy_protein': ('greek_yogurt_nonfat', 'yogurt', 'cottage', 'quark'),
    'milk': ('milk',), 'plant_milk': ('soy_milk',),
    'fruit': ('banana', 'apple', 'pear', 'blueberry', 'strawberry', 'raspberry', 'orange', 'kiwi', 'mango', 'pineapple'),
    'savoury_fat': ('avocado',), 'nuts': ('walnuts', 'almonds', 'pumpkin_seeds', 'sunflower_seeds'),
    'oil': ('olive_oil',), 'citrus': ('lemon',),
    'vegetable': ('spinach', 'broccoli', 'tomato', 'pepper', 'courgette', 'lettuce', 'cucumber', 'carrot', 'cauliflower', 'green_beans', 'cabbage', 'kale', 'mushroom'),
    'canned_tomato': ('tinned_tomato',), 'spice': ('cumin',),
}
# Exact locally installed CoFID records, not food-label values invented by AI.
REFERENCES = (
    ('11-775', 'Shredded wheat', 'cereal', 'shredded_wheat', 'dry'),
    ('11-774', 'Wheat biscuits', 'cereal', 'wheat_biscuits', 'dry'),
    ('11-763', 'Bran flakes', 'cereal', 'bran_flakes', 'dry'),
    ('11-857', 'White basmati rice', 'dry_starch', 'white_rice', 'dry'),
    ('11-718', 'Wholewheat pasta', 'dry_starch', 'pasta', 'dry'),
    ('11-901', 'Couscous', 'dry_starch', 'couscous', 'dry'),
    ('11-974', 'Pitta bread', 'bread', 'pitta', 'as sold'),
    ('18-468', 'Lean beef', 'meat', 'beef', 'raw'),
    ('18-510', 'Pork fillet', 'meat', 'pork', 'raw'),
    ('16-375', 'Haddock', 'lean_fish', 'haddock', 'raw'),
    ('16-395', 'Rainbow trout', 'oily_fish', 'trout', 'raw'),
    ('16-393', 'Mackerel', 'oily_fish', 'mackerel', 'raw'),
    ('13-666', 'Cannellini beans', 'beans', 'white_beans', 'drained'),
    ('13-559', 'Butter beans', 'beans', 'butter_beans', 'drained'),
    ('13-570', 'Tofu', 'plant_protein', 'tofu', 'steamed'),
    ('13-667', 'Edamame beans', 'plant_protein', 'edamame', 'boiled'),
    ('12-174', 'Quark', 'dairy_protein', 'quark', 'as sold'),
    ('12-550', 'Reduced-fat cottage cheese', 'dairy_protein', 'cottage', 'as sold'),
    ('12-307', 'Skimmed milk', 'milk', 'skimmed_milk', 'as sold'),
    ('12-313', 'Semi-skimmed milk', 'milk', 'milk', 'as sold'),
    ('14-319', 'Apple', 'fruit', 'apple', 'raw edible portion'),
    ('14-321', 'Pear', 'fruit', 'pear', 'raw edible portion'),
    ('14-325', 'Blueberries', 'fruit', 'blueberry', 'raw'),
    ('14-324', 'Strawberries', 'fruit', 'strawberry', 'raw'),
    ('14-375', 'Raspberries', 'fruit', 'raspberry', 'raw'),
    ('14-327', 'Orange', 'fruit', 'orange', 'raw edible portion'),
    ('14-378', 'Mango', 'fruit', 'mango', 'raw edible portion'),
    ('13-556', 'Houmous', 'savoury_fat', 'houmous', 'as sold'),
    ('14-340', 'Green olives', 'savoury_fat', 'olives', 'drained'),
    ('14-896', 'Almonds', 'nuts', 'almonds', 'as sold'),
    ('14-811', 'Cashews', 'nuts', 'cashews', 'as sold'),
    ('14-874', 'Hazelnuts', 'nuts', 'hazelnuts', 'as sold'),
    ('17-041', 'Rapeseed oil', 'oil', 'rapeseed_oil', 'as sold'),
    ('17-045', 'Sunflower oil', 'oil', 'sunflower_oil', 'as sold'),
    ('17-033', 'Corn oil', 'oil', 'corn_oil', 'as sold'),
    ('14-279', 'Lime juice', 'citrus', 'lime', 'raw'),
)
BOUNDS = {'cereal': (15, 150), 'dry_starch': (20, 180), 'bread': (20, 200), 'roots': (50, 500),
          'meat': (40, 350), 'lean_fish': (40, 350), 'oily_fish': (40, 300), 'beans': (40, 350),
          'egg': (25, 300), 'plant_protein': (40, 350), 'dairy_protein': (40, 350),
          'milk': (50, 500), 'plant_milk': (50, 500), 'fruit': (30, 350),
          'savoury_fat': (15, 180), 'nuts': (5, 70), 'oil': (1, 40), 'citrus': (5, 50),
          'vegetable': (30, 400), 'canned_tomato': (30, 400), 'spice': (1, 10)}


def normalise(text):
    return ' '.join(re.findall(r'[a-z0-9]+', str(text).lower()))


@lru_cache(maxsize=1)
def pool():
    foods, _ = load_catalogue()
    roles = {key: role for role, keys in ROLES.items() for key in keys}
    result, aliases = [], {}
    for food in foods:
        key = food['food_key']
        if key not in roles:
            continue
        for name in (key.replace('_', ' '), food['name'], food['name'].split(',')[0]):
            aliases[normalise(name)] = (roles[key], key)
        if food.get('nutrition_review_status') != 'reference_checked':
            continue
        result.append({'key': key, 'identity': key, 'role': roles[key], 'name': food['name'],
                       'state': food['measurement_state'], 'nutrition': {k: food['nutrition'][k] for k in NUTRIENTS},
                       'source': food['source'], 'source_food_id': food['source_food_id'], 'source_url': food.get('source_url'), 'unit': 'g'})
    for code, label, role, identity, state in REFERENCES:
        f = get_reference_food(code)
        result.append({'key': 'cofid:' + code, 'identity': identity, 'role': role, 'name': label, 'state': state,
                       'nutrition': f['nutrition'], 'source': 'cofid', 'source_food_id': code,
                       'source_url': f['source_url'], 'licence': f['licence'], 'unit': f['basis']['unit']})
        for name in (f['name'], label):
            aliases[normalise(name)] = (role, identity)
    for food in result:
        if any(isinstance(food['nutrition'].get(k), bool) or not isinstance(food['nutrition'].get(k), (int, float)) or not math.isfinite(food['nutrition'][k]) or food['nutrition'][k] < 0 for k in NUTRIENTS):
            raise ValueError('A food substitution reference needs nutrition review.')
    return result, aliases, roles


def identity(snapshot):
    foods, aliases, roles = pool()
    key = str(snapshot.get('food_key', '')).lower()
    if key in roles:
        return roles[key], key
    for food in foods:
        if key == food['key'] or (snapshot.get('source') == food['source'] and str(snapshot.get('source_food_id')) == food['source_food_id']):
            return food['role'], food['identity']
    name = normalise(snapshot.get('name', ''))
    return aliases.get(name)


def choose_swap(old, neighbours):
    classified = identity(old)
    if classified is None:
        raise ValueError('No suitable automatic swap was found for this food. You can remove it and add your own.')
    role, current = classified
    excluded = {found[1] for row in neighbours if (found := identity(row))}
    excluded.add(current)
    history = old.get('auto_swap_history', [current])
    # Egg alternatives remain vegetarian; plant foods never swap to egg/dairy/meat.
    allowed = {role, 'plant_protein'} if role == 'egg' else {'vegetable', 'canned_tomato'} if role in ('vegetable', 'canned_tomato') else {'roots', 'dry_starch'} if role in ('roots', 'dry_starch') else {role}
    choices = []
    target = old['totals']
    for food in pool()[0]:
        if food['role'] not in allowed or food['identity'] in excluded:
            continue
        low, high = BOUNDS[food['role']]
        for amount in range(low, high + 1, 1 if high <= 50 else 5):
            totals = {k: food['nutrition'][k] * amount / 100 for k in NUTRIENTS}
            if abs(totals['energy_kcal'] - target['energy_kcal']) > max(15, target['energy_kcal'] * .2):
                continue
            score = sum((3 if k == 'energy_kcal' else 1) * ((totals[k] - target[k]) / max(target[k], 50 if k == 'energy_kcal' else 8)) ** 2 for k in NUTRIENTS)
            if score > 1:
                continue
            choices.append(((food['identity'] in history, score, food['key'], amount), food, amount, totals))
    if not choices:
        raise ValueError('No suitable automatic swap fits this portion. You can remove it and add your own food.')
    _, food, amount, totals = min(choices, key=lambda choice: choice[0])
    return {
        'kind': 'planned_ingredient', 'name': food['name'], 'food_key': food['key'], 'amount': amount,
        'unit': food['unit'], 'quantity': f"{amount:g} {food['unit']} · {food['state']}", 'measurement_state': food['state'],
        'source': food['source'], 'source_food_id': food['source_food_id'], 'source_url': food['source_url'],
        **({'licence': food['licence']} if food.get('licence') else {}),
        'nutrition_per_100': food['nutrition'], 'nutrition_basis': {'amount': 100, 'unit': food['unit']},
        'totals': totals, 'ingredients': [], 'occasion': old.get('occasion'),
        'auto_swap_history': (history + [food['identity']])[-20:],
    }
