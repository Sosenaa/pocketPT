"""Evidence-informed starting budgets selected BEFORE a resistance prescription.

Ranges/defaults below are conservative product choices, not experimentally proven
individual optima. ACSM/IUSCA guide goal specificity and individualisation. The
10–20 hypertrophy reference is not imposed on strength or every deltoid region.
"""
from datetime import date, timedelta
import re
from exercise_catalogue import BY_KEY

VERSION = 'resistance-budgets-2026-12-07.1'
GROUPS = {'chest': ('chest',), 'back': ('lats', 'upper_back'),
          'shoulders': ('front_delts', 'side_delts', 'rear_delts'),
          **{m: (m,) for m in ('quads', 'hamstrings', 'glutes', 'biceps', 'triceps', 'calves', 'core')}}
ALIASES = {'chest': 'chest', 'pec': 'chest', 'back': 'back', 'lat': 'back', 'upper back': 'back',
           'shoulder': 'shoulders', 'delt': 'shoulders', 'quad': 'quads', 'hamstring': 'hamstrings',
           'glute': 'glutes', 'bicep': 'biceps', 'tricep': 'triceps', 'calf': 'calves', 'calve': 'calves', 'core': 'core'}
MAJOR = ('chest', 'back', 'quads', 'hamstrings', 'glutes')


def reported_baseline(profile, include_generic=True):
    """Only unambiguous weekly set statements; never mistake reps/kg for sets."""
    text = profile.get('baseline', '').lower()
    if not re.search(r'\b(?:weekly|per week|/week)\b', text) or not re.search(r'\bsets\b', text):
        return {}
    number = r'(\d{1,2})(?:\s*[-–]\s*(\d{1,2}))?'
    muscle = r'(upper back|chest|pecs?|back|lats?|shoulders?|delts?|quads?|hamstrings?|glutes?|biceps?|triceps?|calves|calf|core)'
    patterns = [number + r'\s+(?:(?:hard|working)\s+)?(?:sets\s+(?:for\s+)?)?' + muscle + r'\b(?!\s+(?:reps|kg|press|fly))',
                muscle + r'\s*[:=]\s*' + number + r'\s+(?:(?:hard|working)\s+)?sets\b']
    result = {}
    generic = re.search(number + r'\s+(?:(?:hard|working)\s+)?sets\s+per\s+(?:large\s+)?muscle', text)
    if generic and include_generic:
        low, high = int(generic[1]), int(generic[2] or generic[1])
        if 1 <= low <= high <= 40:
            result.update({g: (low, high) for g in MAJOR})
    for i, pattern in enumerate(patterns):
        for match in re.finditer(pattern, text):
            word, low, high = (match[3], match[1], match[2]) if i == 0 else (match[1], match[2], match[3])
            key = ALIASES.get(word, ALIASES.get(word.rstrip('s')))
            low, high = int(low), int(high or low)
            if key and 1 <= low <= high <= 40:
                result[key] = (low, high)
    return result


def priorities(profile):
    text = profile.get('specific_focus', '').lower()
    # "Improve bench while maintaining squat/deadlift" prioritises the bench.
    text = re.split(r'\b(?:while maintaining|while keeping)\b', text)[0]
    result = {group for word, group in ALIASES.items() if re.search(r'\b'+re.escape(word)+r's?\b', text)}
    if 'leg' in text: result.update(('quads', 'hamstrings'))
    if 'arm' in text: result.update(('biceps', 'triceps'))
    if profile['primary_goal'] == 'strength':
        if 'bench' in text: result.add('chest')
        if 'squat' in text: result.add('quads')
        if 'deadlift' in text: result.update(('hamstrings', 'glutes'))
    return result


def phase(context):
    profile = context['profile']
    latest = context.get('checkins', [{}])[0] if context.get('checkins') else {}
    feedback = context.get('feedback', '').lower()
    if latest.get('energy') == 'low' or latest.get('recovery') == 'poor' or re.search(r'\b(low energy|poor recovery)\b', feedback):
        return 'recovery'
    if profile['experience'] == 'beginner' or re.search(r'\b(not sure|skip|no reliable recent)\b', profile.get('baseline', '')+' '+feedback, re.I):
        return 'calibration'
    return 'build'


def make_budget(context):
    profile = context['profile']; stage = phase(context)
    level = profile['experience']; hypertrophy = profile['primary_goal'] == 'hypertrophy'
    baseline = reported_baseline(profile); specific_baseline = reported_baseline(profile, include_generic=False)
    focus = priorities(profile)
    measured = {}
    if context.get('_review_has_evidence'):
        first = (date.fromisoformat(context['effective_from'])-timedelta(days=7)).isoformat()
        sessions = {}
        required_days = {s['date'] for s in context.get('scheduled_history', []) if not s.get('optional')}
        for record in context.get('recent_results', []):
            prescription = record.get('prescription', {})
            if (not first <= record.get('date', '') < context['effective_from'] or record['date'] not in required_days
                    or not record.get('is_complete') or prescription.get('optional') or prescription.get('exercise_key') not in BY_KEY): continue
            planned = [t for t in prescription.get('targets', []) for _ in range(t['repeat'])]
            working = sum(r.get('completed') and i < len(planned) and planned[i].get('set_type') == 'working'
                          for i,r in enumerate(record.get('sets', [])))
            if working:
                sessions.setdefault(record['date'], []).append({**prescription, 'targets':[{'repeat':working,'set_type':'working'}]})
        if sessions:
            measured = {g:c['equivalent_sets'] for g,c in count_groups([{'exercises':rows} for rows in sessions.values()]).items() if c['equivalent_sets']}
    previous = (context.get('previous_programme') or {}).get('strategy', {}).get('workload_budget', {})
    previous_profile = (context.get('previous_programme') or {}).get('coaching_metadata', {}).get('profile', {})
    structural = ('primary_goal','sport','available_days','session_minutes','equipment','limitations','specific_focus','secondary_goal','baseline')
    same_block = (previous.get('anchor_from') and previous_profile and all(previous_profile.get(k) == profile.get(k) for k in structural)
                  and 0 <= (date.fromisoformat(context['effective_from'])-date.fromisoformat(previous['anchor_from'])).days < 28)
    defaults = {'beginner': 6, 'intermediate': 10, 'advanced': 12} if hypertrophy else {'beginner': 4, 'intermediate': 6, 'advanced': 8}
    groups = {}
    for group in GROUPS:
        target = defaults[level] if group in MAJOR else max(4, defaults[level]-4)
        if group in focus and hypertrophy: target += 2
        ceiling = 20 if hypertrophy else 18
        source = 'product_starting_default'
        if group in baseline:
            low, high = baseline[group]
            target = (low+high)/2
            # IUSCA's cautious incremental-volume recommendation informs this
            # product guard. It is NOT automatic earned progression or a law.
            # Broad estimates rarely share our direct/supporting accounting.
            # Only muscle-specific statements establish a precise tolerance cap.
            if group in specific_baseline: ceiling = high*1.20
            source = 'reported_weekly_working_sets' if group in specific_baseline else 'general_reported_volume_estimate'
        if group in measured:
            target = measured[group]; ceiling = measured[group]*1.20; source = 'complete_recent_actuals'
        if same_block and group in previous.get('anchor_groups', {}):
            ceiling = min(ceiling, previous['anchor_groups'][group]*1.20)
            source += ';block_progression_guard'
        ceiling = min(40, ceiling)
        if stage == 'calibration': target = min(target, 6)
        if stage == 'recovery': target *= .65
        groups[group] = {'target_sets': round(target, 1), 'max_sets': round(ceiling, 1),
                         'baseline_sets': list(baseline[group]) if group in baseline else None,
                         'priority': group in focus, 'source': source}
    return {'version': VERSION, 'goal': profile['primary_goal'], 'phase': stage, 'groups': groups,
            'anchor_from': previous['anchor_from'] if same_block else context.get('effective_from'),
            **({'anchor_groups':previous['anchor_groups']} if same_block and previous.get('anchor_groups') else {}),
            'counting': 'Each exercise counts once per muscle group: direct + 0.5 supporting, never both for the same group. Warmups/optional work excluded.',
            'source_ids': ['acsm-2026', 'iusca-2021', 'baz-valle-2022', 'pelland-2026'] if hypertrophy else ['acsm-2026', 'pelland-2026'],
            'limitations': 'Starting targets and ceilings are product guardrails informed by research, not individual biological optima. Short sessions/equipment may require a smaller starting dose; do not fill the timing tolerance with extra work.'}


def credits(key):
    exercise = BY_KEY[key]
    return {group: 1 if set(muscles) & set(exercise['primary']) else .5 if set(muscles) & set(exercise['supporting']) else 0
            for group, muscles in GROUPS.items()}


def count_groups(workouts):
    result = {group: {'direct_sets': 0, 'supporting_sets': 0, 'equivalent_sets': 0, 'frequency': 0} for group in GROUPS}
    for session in workouts:
        touched = set()
        if session.get('optional'): continue
        for exercise in session['exercises']:
            if exercise['kind'] != 'resistance' or exercise.get('optional') or exercise.get('exercise_key') not in BY_KEY: continue
            sets = sum(t['repeat'] for t in exercise['targets'] if t.get('set_type') == 'working')
            for group, factor in credits(exercise['exercise_key']).items():
                if not factor or not sets: continue
                field = 'direct_sets' if factor == 1 else 'supporting_sets'
                result[group][field] += sets
                result[group]['equivalent_sets'] += sets*factor
                if factor == 1: touched.add(group)
        for group in touched: result[group]['frequency'] += 1
    return result


def validate_budget(workouts, budget):
    errors = []
    for session in workouts:
        keys = [e.get('exercise_key') for e in session['exercises'] if e['kind'] == 'resistance']
        if len(keys) != len(set(keys)): errors.append(f"{session['day_name']}: duplicate catalogue exercise.")
    counts = count_groups(workouts)
    for group, actual in counts.items():
        maximum = budget['groups'][group]['max_sets']
        if actual['equivalent_sets'] > maximum+1e-6:
            errors.append(f'{group}: {actual["equivalent_sets"]:g} equivalent weekly sets exceeds the preselected {maximum:g}-set workload budget.')
    return errors, counts
