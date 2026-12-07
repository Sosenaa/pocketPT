"""Stable resistance exercise identities and explicit, reviewable muscle mappings.

Mappings are coaching approximations, not measured activation or exact stimulus.
No alternative names in newly prescribed resistance entries.
"""
import re

VERSION = 'resistance-exercises-2026-12-07.1'
MUSCLES = ('chest', 'lats', 'upper_back', 'front_delts', 'side_delts', 'rear_delts',
           'biceps', 'triceps', 'quads', 'hamstrings', 'glutes', 'calves', 'core')


def entry(key, name, pattern, primary, supporting=(), equipment=(), aliases=()):
    return {'key': key, 'name': name, 'pattern': pattern, 'primary': list(primary),
            'supporting': list(supporting), 'equipment': list(equipment), 'aliases': list(aliases)}


EXERCISES = [
    entry('barbell_bench', 'Barbell Bench Press', 'horizontal_push', ['chest'], ['front_delts', 'triceps'], ['barbell', 'bench'], ['Bench press', 'Flat barbell bench press']),
    entry('dumbbell_bench', 'Dumbbell Bench Press', 'horizontal_push', ['chest'], ['front_delts', 'triceps'], ['dumbbells', 'bench'], ['DB bench press']),
    entry('dumbbell_floor_press', 'Dumbbell Floor Press', 'horizontal_push', ['chest'], ['front_delts', 'triceps'], ['dumbbells'], ['DB floor press']),
    entry('incline_barbell_press', 'Incline Barbell Press', 'horizontal_push', ['chest'], ['front_delts', 'triceps'], ['barbell', 'bench']),
    entry('incline_dumbbell_press', 'Incline Dumbbell Press', 'horizontal_push', ['chest'], ['front_delts', 'triceps'], ['dumbbells', 'bench'], ['Incline press', 'Incline DB press']),
    entry('machine_chest_press', 'Machine Chest Press', 'horizontal_push', ['chest'], ['front_delts', 'triceps'], ['chest_press_machine']),
    entry('push_up', 'Push-up', 'horizontal_push', ['chest'], ['front_delts', 'triceps'], aliases=['Push ups', 'Press-up']),
    entry('incline_push_up', 'Incline Push-up', 'horizontal_push', ['chest'], ['front_delts', 'triceps'], ['stable_surface']),
    entry('cable_fly', 'Cable Chest Fly', 'chest_adduction', ['chest'], equipment=['cable'], aliases=['Cable fly']),
    entry('dumbbell_fly', 'Dumbbell Chest Fly', 'chest_adduction', ['chest'], equipment=['dumbbells', 'bench']),
    entry('pec_deck', 'Pec Deck', 'chest_adduction', ['chest'], equipment=['pec_deck_machine']),
    entry('barbell_overhead_press', 'Barbell Overhead Press', 'vertical_push', ['front_delts'], ['side_delts', 'triceps'], ['barbell'], ['Overhead press', 'Military press']),
    entry('dumbbell_shoulder_press', 'Dumbbell Shoulder Press', 'vertical_push', ['front_delts'], ['side_delts', 'triceps'], ['dumbbells'], ['Seated shoulder press', 'DB shoulder press']),
    entry('pike_push_up', 'Pike Push-up', 'vertical_push', ['front_delts'], ['triceps']),
    entry('lateral_raise', 'Dumbbell Lateral Raise', 'shoulder_abduction', ['side_delts'], equipment=['dumbbells'], aliases=['DB lateral raise', 'Lateral raise']),
    entry('cable_lateral_raise', 'Cable Lateral Raise', 'shoulder_abduction', ['side_delts'], equipment=['cable']),
    entry('machine_lateral_raise', 'Machine Lateral Raise', 'shoulder_abduction', ['side_delts'], equipment=['lateral_raise_machine']),
    entry('rear_delt_fly', 'Dumbbell Rear Delt Fly', 'reverse_fly', ['rear_delts'], ['upper_back'], ['dumbbells'], ['Rear delt fly']),
    entry('face_pull', 'Cable Face Pull', 'reverse_fly', ['rear_delts'], ['upper_back'], ['cable'], ['Face pull']),
    entry('pull_up', 'Pull-up', 'vertical_pull', ['lats'], ['biceps', 'upper_back'], ['pull_up_bar'], ['Pull ups']),
    entry('assisted_pull_up', 'Assisted Pull-up', 'vertical_pull', ['lats'], ['biceps', 'upper_back'], ['assisted_pull_up_machine']),
    entry('chin_up', 'Chin-up', 'vertical_pull', ['lats'], ['biceps', 'upper_back'], ['pull_up_bar']),
    entry('lat_pulldown', 'Lat Pulldown', 'vertical_pull', ['lats'], ['biceps', 'upper_back'], ['cable'], ['Lat pull-down']),
    entry('barbell_row', 'Barbell Row', 'horizontal_pull', ['upper_back'], ['lats', 'biceps'], ['barbell'], ['Bent-over row']),
    entry('dumbbell_row', 'Dumbbell Row', 'horizontal_pull', ['upper_back'], ['lats', 'biceps'], ['dumbbells'], ['One-arm dumbbell row']),
    entry('chest_supported_row', 'Chest Supported Dumbbell Row', 'horizontal_pull', ['upper_back'], ['lats', 'biceps'], ['dumbbells', 'bench'], ['Chest supported row']),
    entry('cable_row', 'Seated Cable Row', 'horizontal_pull', ['upper_back'], ['lats', 'biceps'], ['cable'], ['Cable row']),
    entry('machine_row', 'Machine Seated Row', 'horizontal_pull', ['upper_back'], ['lats', 'biceps'], ['row_machine']),
    entry('band_row', 'Resistance Band Row', 'horizontal_pull', ['upper_back'], ['lats', 'biceps'], ['band']),
    entry('band_pulldown', 'Resistance Band Pulldown', 'vertical_pull', ['lats'], ['biceps', 'upper_back'], ['band', 'safe_anchor']),
    entry('inverted_row', 'Inverted Row', 'horizontal_pull', ['upper_back'], ['lats', 'biceps'], ['safe_bar']),
    entry('back_squat', 'Barbell Back Squat', 'squat', ['quads', 'glutes'], equipment=['barbell', 'rack'], aliases=['Squat', 'Back squat']),
    entry('front_squat', 'Barbell Front Squat', 'squat', ['quads', 'glutes'], equipment=['barbell', 'rack']),
    entry('goblet_squat', 'Dumbbell Goblet Squat', 'squat', ['quads', 'glutes'], equipment=['dumbbells'], aliases=['Goblet squat']),
    entry('bodyweight_squat', 'Bodyweight Squat', 'squat', ['quads', 'glutes']),
    entry('split_squat', 'Bodyweight Split Squat', 'squat', ['quads', 'glutes'], aliases=['Split squat']),
    entry('dumbbell_split_squat', 'Dumbbell Split Squat', 'squat', ['quads', 'glutes'], equipment=['dumbbells']),
    entry('leg_press', 'Leg Press', 'squat', ['quads', 'glutes'], equipment=['leg_press_machine']),
    entry('hack_squat', 'Hack Squat', 'squat', ['quads', 'glutes'], equipment=['hack_squat_machine']),
    entry('barbell_rdl', 'Barbell Romanian Deadlift', 'hinge', ['hamstrings', 'glutes'], equipment=['barbell'], aliases=['Romanian deadlift', 'RDL']),
    entry('dumbbell_rdl', 'Dumbbell Romanian Deadlift', 'hinge', ['hamstrings', 'glutes'], equipment=['dumbbells']),
    entry('deadlift', 'Barbell Deadlift', 'hinge', ['glutes', 'hamstrings'], ['quads'], ['barbell'], ['Deadlift']),
    entry('hip_thrust', 'Barbell Hip Thrust', 'hip_extension', ['glutes'], equipment=['barbell', 'bench'], aliases=['Hip thrust']),
    entry('glute_bridge', 'Glute Bridge', 'hip_extension', ['glutes']),
    entry('leg_extension', 'Leg Extension', 'knee_extension', ['quads'], equipment=['leg_extension_machine']),
    entry('seated_leg_curl', 'Seated Leg Curl', 'knee_flexion', ['hamstrings'], equipment=['leg_curl_machine'], aliases=['Leg curl']),
    entry('lying_leg_curl', 'Lying Leg Curl', 'knee_flexion', ['hamstrings'], equipment=['leg_curl_machine']),
    entry('sliding_leg_curl', 'Sliding Leg Curl', 'knee_flexion', ['hamstrings'], equipment=['sliders']),
    entry('standing_calf_raise', 'Standing Calf Raise', 'calf_raise', ['calves']),
    entry('seated_calf_raise', 'Seated Calf Raise', 'calf_raise', ['calves'], equipment=['calf_machine']),
    entry('dumbbell_curl', 'Dumbbell Curl', 'elbow_flexion', ['biceps'], equipment=['dumbbells'], aliases=['DB curl']),
    entry('hammer_curl', 'Dumbbell Hammer Curl', 'elbow_flexion', ['biceps'], equipment=['dumbbells'], aliases=['DB hammer curl', 'Hammer curl']),
    entry('ez_curl', 'EZ Bar Curl', 'elbow_flexion', ['biceps'], equipment=['ez_bar']),
    entry('barbell_curl', 'Barbell Curl', 'elbow_flexion', ['biceps'], equipment=['barbell']),
    entry('cable_curl', 'Cable Curl', 'elbow_flexion', ['biceps'], equipment=['cable']),
    entry('band_curl', 'Resistance Band Curl', 'elbow_flexion', ['biceps'], equipment=['band']),
    entry('triceps_pushdown', 'Triceps Rope Pushdown', 'elbow_extension', ['triceps'], equipment=['cable'], aliases=['Triceps pushdown']),
    entry('dumbbell_triceps_extension', 'Dumbbell Overhead Triceps Extension', 'elbow_extension', ['triceps'], equipment=['dumbbells']),
    entry('close_grip_push_up', 'Close-grip Push-up', 'elbow_extension', ['triceps'], ['chest', 'front_delts']),
    entry('cable_crunch', 'Cable Crunch', 'core_flexion', ['core'], equipment=['cable']),
    entry('reverse_crunch', 'Reverse Crunch', 'core_flexion', ['core']),
    entry('hanging_leg_raise', 'Hanging Leg Raise', 'core_flexion', ['core'], equipment=['pull_up_bar']),
    entry('dead_bug', 'Dead Bug', 'core_stability', ['core']),
]
BY_KEY = {e['key']: e for e in EXERCISES}


def normalise(name):
    return ' '.join(re.findall(r'[a-z0-9]+', name.lower()))


def resolve(name):
    """Exact aliases only. Ambiguous historical alternatives are never merged."""
    matches = [e for e in EXERCISES if normalise(name) in [normalise(n) for n in (e['name'], *e['aliases'])]]
    return matches[0] if len(matches) == 1 else None


def available(context):
    profile = context['profile']
    environment = context.get('body_details', {}).get('trainingEnvironment', 'full_gym')
    text = profile.get('equipment', '').lower()
    if environment == 'full_gym' and not re.search(r'\bonly\b|\bno\b|\bwithout\b', text):
        return EXERCISES
    gear = set()
    if environment == 'basic_gym' and not re.search(r'\bonly\b', text):
        gear.update(('barbell', 'rack', 'bench', 'dumbbells', 'pull_up_bar', 'safe_bar'))
    aliases = {'dumbbells': r'dumbbell|\bdb\b', 'barbell': r'barbell', 'rack': r'\brack\b', 'bench': r'\bbench\b',
               'band': r'\bband', 'pull_up_bar': r'pull.up bar', 'safe_bar': r'inverted row|safe bar',
               'sliders': r'slider|towel', 'cable': r'\bcable', 'safe_anchor': r'anchor', 'stable_surface': r'stable surface|stable bench|sturdy bench'}
    negative = ' '.join(re.findall(r'\b(?:no|without)\s+([^.;]+)', text))
    positive = text
    if re.search(r'\bonly\b', text):
        before, after = re.split(r'\bonly\b', text, maxsplit=1)
        positive = before.strip() or re.split(r'[.;]|\bno\b|\bwithout\b', after, maxsplit=1)[0]
    for key, pattern in aliases.items():
        if re.search(pattern, positive) and not re.search(pattern, negative):
            gear.add(key)
    if environment == 'full_gym' and not re.search(r'\bonly\b', text):
        gear.update(g for e in EXERCISES for g in e['equipment'] if not re.search(aliases.get(g, re.escape(g.replace('_', ' '))), negative)
                    and not (g.endswith('_machine') and re.search(r'machines?', negative)))
    # No assumed bench/pull-up bar for a home user with unspecified equipment.
    return [e for e in EXERCISES if set(e['equipment']) <= gear]
