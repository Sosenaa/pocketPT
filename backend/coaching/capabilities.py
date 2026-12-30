"""Individual, self-reported movement eligibility for limited training contexts.

No diagnosis or mobility aid is used as a proxy for ability. A limited athlete
must confirm each exact catalogue movement and its setup. Unknown facts hold
generation; this is not clinical clearance or an exercise suitability claim.
"""
import re

from exercise_catalogue import BY_KEY, available

ABSENT = {'', 'none', 'no', 'no limitations', 'no restrictions', 'no injuries',
          'no pain', 'no pain or limitations', 'no injuries or limitations',
          'no known limitations'}
SIDES = ('left_arm', 'right_arm', 'left_leg', 'right_leg')
FIELDS = {'version', 'duration', 'mobility', 'weight_bearing', 'range_of_motion',
          'balance', 'grip', 'transfer', 'accessible_equipment',
          'confirmed_exercises', 'avoid_exercises', 'setup_confirmed'}
LOWER = {'quads', 'hamstrings', 'glutes', 'calves'}
UPPER = {'chest', 'lats', 'upper_back', 'front_delts', 'side_delts',
         'rear_delts', 'biceps', 'triceps'}
STANDING = {'back_squat', 'front_squat', 'goblet_squat', 'bodyweight_squat',
            'split_squat', 'dumbbell_split_squat', 'barbell_rdl', 'dumbbell_rdl',
            'deadlift', 'standing_calf_raise', 'barbell_row', 'barbell_overhead_press',
            'pike_push_up', 'inverted_row'}
TRANSFER = {'barbell_bench', 'dumbbell_bench', 'incline_barbell_press',
            'incline_dumbbell_press', 'dumbbell_floor_press', 'push_up',
            'incline_push_up', 'close_grip_push_up', 'pull_up', 'assisted_pull_up',
            'chin_up', 'hanging_leg_raise', 'dead_bug', 'reverse_crunch',
            'glute_bridge', 'sliding_leg_curl', 'hip_thrust'} | STANDING


def limited(profile):
    text=re.sub(r'\s+',' ',str(profile.get('limitations', '')).strip().casefold().rstrip('.!'))
    return text not in ABSENT


def validate(raw):
    if not isinstance(raw, dict) or set(raw) != FIELDS or type(raw['version']) is not int or raw['version'] != 1:
        raise ValueError('Complete the current individual capability questions.')
    if raw['duration'] not in ('temporary', 'permanent', 'unknown') or raw['mobility'] not in ('full', 'limited', 'unknown'):
        raise ValueError('Describe the duration and mobility limits.')
    if raw['balance'] not in ('stable', 'limited', 'unknown') or raw['transfer'] not in ('independent', 'assisted', 'unavailable', 'unknown'):
        raise ValueError('Describe balance and transfer ability.')
    for field, keys, values in (
        ('weight_bearing', ('left_leg', 'right_leg'), ('yes', 'no', 'unknown')),
        ('range_of_motion', SIDES, ('full', 'limited', 'none', 'unknown')),
        ('grip', ('left', 'right'), ('yes', 'no', 'unknown')),
    ):
        value = raw[field]
        if not isinstance(value, dict) or set(value) != set(keys) or any(value[key] not in values for key in keys):
            raise ValueError('Complete the individual ' + field.replace('_', ' ') + ' questions.')
    for field, maximum in (('accessible_equipment', 100), ('confirmed_exercises', len(BY_KEY)), ('avoid_exercises', len(BY_KEY))):
        items = raw[field]
        if not isinstance(items, list) or len(items) > maximum or any(not isinstance(item, str) or not item or len(item) > 80 for item in items) or len(set(items)) != len(items):
            raise ValueError('Choose distinct ' + field.replace('_', ' ') + '.')
    if (any(key not in BY_KEY for key in raw['confirmed_exercises'] + raw['avoid_exercises'])
            or set(raw['confirmed_exercises']) & set(raw['avoid_exercises'])):
        raise ValueError('Choose valid, non-conflicting catalogue exercises.')
    if type(raw['setup_confirmed']) is not bool:
        raise ValueError('Confirm whether the selected exercise setups were individually checked.')
    return raw


def questions(raw):
    if raw is None:
        return ['Describe your current mobility, left and right limb capacity, balance, grip, transfers and accessible equipment.',
                'Which exact exercises and setups can you perform comfortably?']
    value = validate(raw)
    questions = []
    if value['duration'] == 'unknown': questions.append('Is this limitation temporary or permanent?')
    if value['mobility'] == 'unknown': questions.append('Which positions and movements are currently possible?')
    if any(v == 'unknown' for v in value['weight_bearing'].values()): questions.append('Can each leg bear weight independently?')
    if any(v == 'unknown' for v in value['range_of_motion'].values()): questions.append('What range of motion is available for each arm and leg?')
    if value['balance'] == 'unknown': questions.append('What balance or support is required during exercise?')
    if any(v == 'unknown' for v in value['grip'].values()): questions.append('Can each hand grip the relevant equipment?')
    if value['transfer'] == 'unknown': questions.append('Can you transfer to equipment independently, with assistance, or not currently?')
    if not value['setup_confirmed'] or not value['confirmed_exercises']:
        questions.append('Confirm each exact exercise and accessible setup you can perform comfortably.')
    return questions


def eligible(context):
    """Intersect equipment and individual confirmations with conservative demands."""
    entries = available(context)
    if not limited(context['profile']):
        return entries
    cap = context.get('capabilities')
    if questions(cap):
        return []
    confirmed, avoided = set(cap['confirmed_exercises']), set(cap['avoid_exercises'])
    accessible = set(cap['accessible_equipment'])
    result = []
    for exercise in entries:
        key = exercise['key']
        if key not in confirmed or key in avoided or not set(exercise['equipment']) <= accessible:
            continue
        muscles = set(exercise['primary']) | set(exercise['supporting'])
        legs = bool(muscles & LOWER)
        arms = bool(muscles & UPPER) or key in {'cable_crunch', 'hanging_leg_raise', 'dead_bug'} or bool(set(exercise['equipment']) & {'barbell','dumbbells'})
        if legs and (any(cap['range_of_motion'][side] != 'full' for side in ('left_leg', 'right_leg'))
                     or any(cap['weight_bearing'][side] != 'yes' for side in ('left_leg', 'right_leg'))):
            continue
        if arms and (any(cap['range_of_motion'][side] != 'full' for side in ('left_arm', 'right_arm'))
                     or any(cap['grip'][side] != 'yes' for side in ('left', 'right'))):
            continue
        if key in STANDING and cap['balance'] != 'stable':
            continue
        if key in TRANSFER and cap['transfer'] == 'unavailable':
            continue
        result.append(exercise)
    return result
