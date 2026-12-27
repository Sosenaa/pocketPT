"""Calculated resistance audits. AI supplies intent; code owns the workload ledger."""
from copy import deepcopy
from datetime import date, timedelta
from functools import lru_cache
import json
from pathlib import Path
import re
from statistics import median
from exercise_catalogue import BY_KEY, MUSCLES, VERSION, available, resolve
from training_timing import estimated_limit_minutes, OVERRUN_FRACTION


@lru_cache(maxsize=1)
def evidence():
    return json.loads(Path(__file__).with_name('training_evidence.json').read_text(encoding='utf-8'))


def enabled(context):
    return context['profile']['sport'] == 'resistance' and context['profile']['primary_goal'] in ('strength', 'hypertrophy')


def focus_muscles(profile):
    text = profile.get('specific_focus', '').lower()
    groups = {'chest': ('chest',), 'back': ('lats', 'upper_back'), 'shoulder': ('front_delts', 'side_delts', 'rear_delts'),
              'arm': ('biceps', 'triceps'), 'leg': ('quads', 'hamstrings', 'glutes'), 'quad': ('quads',),
              'hamstring': ('hamstrings',), 'glute': ('glutes',), 'calf': ('calves',), 'core': ('core',)}
    result = {m for word, muscles in groups.items() if word in text for m in muscles}
    if profile['primary_goal'] == 'strength':
        result.update(m for word, muscles in {'bench': ['chest'], 'squat': ['quads', 'glutes'], 'deadlift': ['hamstrings', 'glutes']}.items() if word in text for m in muscles)
    return sorted(result)


def needs_baseline(context):
    p = context['profile']
    return enabled(context) and p['experience'] == 'advanced' and not p.get('baseline', '').strip() and not re.search(r'\b(skip|not sure)\b', context.get('feedback',''), re.I) and not any(
        any(s.get('completed') for s in r.get('sets', [])) for r in context.get('recent_results', []))


def continuity_reference(context):
    from training_review_policy import exercise_preferences_changed
    previous = context.get('previous_programme')
    if not previous or not previous.get('weeks'):
        return None
    snapshot = previous.get('coaching_metadata', {}).get('profile')
    keys = ('primary_goal', 'sport', 'available_days', 'session_minutes', 'equipment', 'limitations', 'specific_focus', 'secondary_goal', 'event_date', 'event_type')
    changed = snapshot and (any(snapshot.get(k) != context['profile'].get(k) for k in keys)
                            or previous.get('coaching_metadata', {}).get('training_environment') != context.get('body_details', {}).get('trainingEnvironment'))
    text = context.get('feedback', '').lower()
    redesign = re.search(r'\b(?:new|different|change|redesign)\s+(?:the |my |a )?(?:split|routine|programme|program|exercises)\b', text)
    # A report of an unavailable exercise is a legitimate request for a targeted substitution.
    constraint_report = re.search(r'\b(unavailable|no longer available|cannot access|can\x27t access|new equipment|injured|sharp pain|new pain)\b', text)
    if changed or redesign or constraint_report or exercise_preferences_changed(context):
        return None
    start = date.fromisoformat(context['effective_from'])
    old_start = context.get('previous_programme_start') or previous.get('coaching_metadata', {}).get('effective_from')
    old_start = date.fromisoformat(old_start) if old_start else start
    sessions = {}
    substitutions = context.get('exercise_substitutions', [])
    for offset in range(7):
        day = start + timedelta(days=offset)
        week_index = min(len(previous['weeks'])-1, max(0, (day-old_start).days//7))
        old = next((w for w in previous['weeks'][week_index]['workouts'] if w['day_name'] == day.strftime('%A')), None)
        if old:
            keys_for_day = []
            for exercise in old['exercises']:
                if exercise['kind'] != 'resistance' or all(t.get('set_type') == 'warmup' for t in exercise['targets']):
                    continue
                found = BY_KEY.get(exercise.get('exercise_key')) or resolve(exercise['name'])
                # A dated swap is not a permanent split redesign. Reuse the latest matching
                # variant when this exercise was explicitly unavailable in the previous block.
                swaps = [s for s in substitutions if s.get('prescription_json') and
                         json.loads(s['prescription_json']).get('replaces_exercise_key') == exercise.get('exercise_key')]
                if swaps:
                    swapped = json.loads(sorted(swaps, key=lambda s: s['date'])[-1]['prescription_json'])
                    found = BY_KEY.get(swapped.get('exercise_key')) or found
                if not found:
                    # Do not turn an unresolved historical choice into a fabricated identity.
                    return None
                keys_for_day.append(found['key'])
            sessions[old['day_name']] = keys_for_day
    return sessions


def check_other_sport_continuity(programme, context):
    """Preserve named main activities on routine reviews; event phases may change structure."""
    if enabled(context) or not context.get('previous_programme') or not context['previous_programme'].get('coaching_metadata'):
        return
    previous = context['previous_programme']
    old = previous['coaching_metadata']['profile']
    current = context['profile']
    structural = ('primary_goal', 'sport', 'available_days', 'session_minutes', 'specific_focus', 'secondary_goal', 'equipment', 'limitations', 'event_date', 'event_type')
    text = context.get('feedback', '').lower()
    if any(old.get(k) != current.get(k) for k in structural) or re.search(r'\b(unavailable|new routine|change my routine|new pain|sharp pain)\b', text):
        return
    if current.get('event_date') and abs((date.fromisoformat(current['event_date'])-date.fromisoformat(context['effective_from'])).days) <= 28:
        return
    def signature(session):
        return [(e['kind'], e['name'].casefold()) for e in session['exercises'] if e['kind'] != 'timed'
                and not re.search(r'warm.?up|cool.?down', e['name'], re.I)]
    old_start = date.fromisoformat(context.get('previous_programme_start') or previous['coaching_metadata']['effective_from'])
    start = date.fromisoformat(context['effective_from'])
    for week in programme['weeks']:
        for session in week['workouts']:
            day = start+timedelta(days=(week['week']-1)*7+(list(('Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday')).index(session['day_name'])-start.weekday())%7)
            old_week = previous['weeks'][min(len(previous['weeks'])-1,max(0,(day-old_start).days//7))]
            reference = next(w for w in old_week['workouts'] if w['day_name'] == session['day_name'])
            if signature(session) != signature(reference):
                raise ValueError(f"{session['day_name']}: retain previous main activity names and order on a routine check-in. Adjust targets and recovery, not the activity structure, unless constraints, goals or event phase require it.")


def planning_context(context):
    from resistance_policy import make_budget
    return {**context, 'evidence_policy': evidence(), 'exercise_catalogue': available(context),
            'workload_budget': make_budget(context),
            'priority_muscles': focus_muscles(context['profile']),
            'continuity_reference': continuity_reference(context),
            'baseline_status': 'missing_advanced_baseline' if needs_baseline(context) else 'history_or_self_report_available'}


def starting_volume_caps(context):
    """Conservative product review ceilings, not scientific individual optima.

Only extract explicit muscle-adjacent weekly set counts, never reps or loads. Unknown
tolerance uses 20 direct sets; a declared baseline allows at most 25% initial increase.
"""
    caps={m:20 for m in MUSCLES}
    text=context['profile'].get('baseline','').lower()
    if not re.search(r'\b(weekly|per week)\b',text) or 'sets' not in text: return caps
    groups={'chest':['chest'],'back':['lats','upper_back'],'quad':['quads'],'hamstring':['hamstrings'],'glute':['glutes'],
            'calf':['calves'],'calves':['calves'],'bicep':['biceps'],'tricep':['triceps']}
    for match in re.finditer(r'\b(\d{1,2})(?:\s*[-–]\s*(\d{1,2}))?\s+(?:hard\s+|working\s+)?(chest|back|quads?|hamstrings?|glutes?|calves|biceps?|triceps?)\b(?!\s+reps)',text):
        number=int(match[2] or match[1]); word=match[3].rstrip('s')
        if not 1<=number<=40: continue
        muscles=groups.get(word,groups.get(match[3],[]))
        for muscle in muscles: caps[muscle]=number*1.25
    return caps


def audit_programme(programme, context, strict=True):
    """Recalculate from prescriptions, never trust model-supplied totals or muscle labels."""
    strategy = programme.get('strategy')
    if not isinstance(strategy, dict):
        raise ValueError('Provide a resistance training strategy before prescribing sessions.')
    if strategy.get('phase') not in ('build', 'calibration', 'recovery'):
        raise ValueError('Choose build, calibration or recovery phase.')
    if not isinstance(strategy.get('rationale'), str) or len(strategy['rationale'].strip()) < 20:
        raise ValueError('Explain the starting workload and its relationship to the client baseline.')
    if context['profile']['experience'] == 'advanced' and re.search(r'\b(not sure|skip)\b', context['profile'].get('baseline','') + ' ' + context.get('feedback',''), re.I) and not context.get('recent_results') and strategy['phase'] != 'calibration':
        raise ValueError('An unknown advanced baseline needs a labelled calibration phase before assuming habitual workload.')
    source_ids = {s['id'] for s in evidence()['sources']}
    if not strategy.get('source_ids') or any(s not in source_ids for s in strategy['source_ids']):
        raise ValueError('Choose evidence IDs from the supplied evidence policy.')
    progression = strategy.get('progression', {})
    if set(progression) != {'increase', 'hold', 'reduce'} or any(not isinstance(v, str) or len(v.strip()) < 15 for v in progression.values()):
        raise ValueError('Provide actionable increase, hold and reduce conditions for this block.')
    target_rows = strategy.get('muscle_targets', [])
    if len(target_rows) != len(MUSCLES) or {t.get('muscle') for t in target_rows} != set(MUSCLES):
        raise ValueError('Provide one weekly target range for every audited muscle.')
    targets = {t['muscle']: t for t in target_rows}
    for t in target_rows:
        if any(isinstance(t.get(k), bool) or not isinstance(t.get(k), int) or not 0 <= t[k] <= 40 for k in ('min_sets', 'max_sets')) or t['min_sets'] > t['max_sets']:
            raise ValueError('Check weekly muscle target ranges.')
        if not isinstance(t.get('rationale'), str) or len(t['rationale'].strip()) < 12:
            raise ValueError('Each muscle target needs an individualised rationale.')
    allowed = {e['key'] for e in available(context)}
    continuity = continuity_reference(context)
    priorities = focus_muscles(context['profile'])
    volume_caps=starting_volume_caps(context)
    workload_budget = context.get('workload_budget') or strategy.get('workload_budget')
    if context.get('workload_budget') and strategy.get('workload_budget') and any(
            strategy['workload_budget']['groups'][g]['max_sets'] != spec['max_sets'] for g,spec in context['workload_budget']['groups'].items()):
        raise ValueError('The prescription cannot change its preselected workload budget.')
    blueprint = {s['day_name']: s['exercise_keys'] for s in strategy.get('sessions', [])}
    weeks, errors = [], []
    for week in programme['weeks']:
        muscles = {m: {'direct_sets': 0, 'supporting_sets': 0, 'equivalent_sets': 0, 'days': set()} for m in MUSCLES}
        sessions, warnings = [], []
        for session in week['workouts']:
            seconds = 0
            working_keys = []
            resistance_count = 0
            for exercise in session['exercises']:
                is_optional = session.get('optional', False) or exercise.get('optional', False)
                if exercise['kind'] != 'resistance':
                    for t in exercise['targets']:
                        seconds += (t['seconds'] or 0)*t['repeat'] + t['rest_seconds']*max(0, t['repeat']-1)
                    continue
                entry = BY_KEY.get(exercise.get('exercise_key'))
                if not entry or entry['key'] not in allowed:
                    errors.append(f"{exercise['name']}: choose an available catalogue exercise.")
                    continue
                if exercise['name'] != entry['name']:
                    errors.append(f"{exercise['name']}: use the single canonical name {entry['name']}.")
                count = 0
                flat = [t for t in exercise['targets'] for _ in range(t['repeat'])]
                for index, t in enumerate(flat):
                    if t.get('set_type') not in ('working', 'warmup'):
                        errors.append(f"{entry['name']}: mark each set as working or warmup.")
                    seconds += t['reps_max']*3 + (t['rest_seconds'] if index < len(flat)-1 else 0)
                    if t.get('set_type') == 'working':
                        count += 1
                if count:
                    resistance_count += 1
                    working_keys.append(entry['key'])
                if count and not is_optional:
                    for m in entry['primary']:
                        muscles[m]['direct_sets'] += count
                        muscles[m]['days'].add(session['day_name'])
                    for m in entry['supporting']:
                        muscles[m]['supporting_sets'] += count
            if resistance_count:
                seconds += 300 + max(0, len(session['exercises'])-1)*60
                # Explicit preparation counts toward the five-minute allowance, not on top of it.
                preparation = sum((t['seconds'] or 0)*t['repeat'] for e in session['exercises'] if e['kind'] != 'resistance' for t in e['targets'] if t.get('set_type') == 'warmup')
                seconds -= min(300, preparation)
            estimated_minutes = round(seconds/60, 1)
            working_doses = [sum(t['repeat'] for t in e['targets'] if t.get('set_type') == 'working') for e in session['exercises'] if e['kind'] == 'resistance' and not e.get('optional')]
            # Product review heuristic, not a physiological minimum for any exercise.
            if not workload_budget and continuity is None and strategy['phase'] == 'build' and len(working_doses) >= 5 and sum(n == 1 for n in working_doses) > len(working_doses)/2:
                errors.append(f"Week {week['week']} {session['day_name']}: consolidate excessive single-set exercise variety into fewer complementary exercises. One-set work may be useful, but do not build most of a session from it without an established baseline.")
            if resistance_count > 8:
                warnings.append(f"{session['day_name']}: many exercise changes; review redundancy, setup demands and whether fewer complementary exercises would serve the goal better.")
            allocated = context.get('session_time_limits', {}).get(session['day_name']) if session.get('session_type') != 'event' else None
            allowed_minutes = estimated_limit_minutes(session['duration_minutes'], context['profile'].get('session_minutes'), allocated)
            if allowed_minutes is not None and seconds > allowed_minutes*60 + 1e-6:
                errors.append(f"Week {week['week']} {session['day_name']}: calculated work/rest/preparation/transition estimate {estimated_minutes} min exceeds the {allowed_minutes:g} min limit including 20% timing tolerance (labelled {session['duration_minutes']} min).")
            if continuity is not None and working_keys != continuity.get(session['day_name'], []):
                errors.append(f"Week {week['week']} {session['day_name']}: preserve the successful split and exercise identities {continuity.get(session['day_name'], [])}. Adjust targets, not the routine, unless the client requests structural changes or their saved constraints change.")
            if blueprint and working_keys != blueprint.get(session['day_name'], []):
                errors.append(f"Week {week['week']} {session['day_name']}: preserve blueprint exercise keys {blueprint.get(session['day_name'], [])} in order.")
            sessions.append({'day_name': session['day_name'], 'estimated_minutes': estimated_minutes, 'planned_minutes': session['duration_minutes'], 'allowed_minutes': allowed_minutes})
        for m, counts in muscles.items():
            counts['equivalent_sets'] = counts['direct_sets'] + .5*counts['supporting_sets']
            counts['frequency'] = len(counts.pop('days'))
            target = targets[m]
            if not target['min_sets'] <= counts['equivalent_sets'] <= target['max_sets']:
                errors.append(f"Week {week['week']} {m}: {counts['equivalent_sets']:g} calculated equivalent working sets is outside the justified range {target['min_sets']}–{target['max_sets']}.")
            if not workload_budget and context['profile']['primary_goal'] == 'hypertrophy' and m not in ('front_delts','side_delts','rear_delts') and counts['equivalent_sets'] < 10:
                warnings.append(f'{m}: below the broad hypertrophy benchmark; review the recorded rationale, available time and baseline.')
            if not workload_budget and counts['equivalent_sets'] > 20:
                warnings.append(f'{m}: high workload requires an established tolerance and recovery rationale.')
            if not workload_budget and continuity is None and context['profile']['primary_goal']=='hypertrophy' and counts['direct_sets']>volume_caps[m]:
                errors.append(f"Week {week['week']} {m}: {counts['direct_sets']} direct sets exceeds the conservative starting-block review ceiling {volume_caps[m]:g}. Respect the stated current weekly tolerance; reduce or redistribute work. This is a product review guard, not an optimal-dose claim.")
        groups = None
        if workload_budget:
            from resistance_policy import validate_budget
            budget_errors, groups = validate_budget(week['workouts'], workload_budget)
            errors.extend(f"Week {week['week']}: {error}" for error in budget_errors)
            for group, actual in groups.items():
                if actual['equivalent_sets']+.5 < workload_budget['groups'][group]['target_sets']:
                    warnings.append(f'{group}: below the reference starting target because the plan must respect time, equipment, experience and recovery; review response before increasing.')
        if not workload_budget and context['profile']['primary_goal'] == 'hypertrophy' and strategy['phase'] == 'build' and continuity is None:
            major = [muscles[m]['direct_sets'] for m in ('chest', 'lats', 'upper_back', 'quads', 'hamstrings', 'glutes')]
            for m in priorities:
                if m in ('front_delts','side_delts','rear_delts'):
                    continue
                if muscles[m]['direct_sets'] < median(major):
                    errors.append(f"Week {week['week']}: requested {m} priority lacks direct-set emphasis relative to the other large muscles.")
                if len(context['profile']['available_days']) >= 3 and muscles[m]['frequency'] < 2:
                    errors.append(f"Week {week['week']}: distribute priority {m} work across at least two days, or use a justified calibration/recovery phase.")
            if any(m in priorities for m in ('front_delts','side_delts','rear_delts')):
                # Deltoid heads are regional bookkeeping, not three independent
                # large-muscle volume prescriptions. Review their combined emphasis.
                total=sum(muscles[m]['direct_sets'] for m in ('front_delts','side_delts','rear_delts'))
                if total<median(major):
                    errors.append(f"Week {week['week']}: requested shoulder priority lacks combined deltoid working-set emphasis.")
        weeks.append({'week': week['week'], 'muscles': muscles, 'groups': groups, 'sessions': sessions, 'warnings': warnings})
    if errors and strict:
        raise ValueError(' '.join(errors[:16]))
    return {'policy_version': evidence()['version'], 'catalogue_version': VERSION, 'source_ids': strategy['source_ids'],
            'sources': [{k:s[k] for k in ('id','title','url')} for s in evidence()['sources'] if s['id'] in strategy['source_ids']],
            'review_status': evidence()['review_status'], 'counting_note': 'Equivalent sets = direct + 0.5 supporting. This is a planning estimate; warmups and optional work are excluded.',
            'time_note': 'Estimated with 3 seconds per rep, prescribed rest, 60 seconds per exercise transition and at least 5 minutes preparation; actual duration varies. Calculated timing allows up to 20% over the planned/available session time.',
            'time_overrun_tolerance_percent': int(OVERRUN_FRACTION*100),
            'continuity_preserved': continuity is not None and not any('preserve the successful' in e for e in errors), 'issues': errors, 'weeks': weeks}


def attach_metadata(programme, context, audit=None):
    from training_models import training_model
    result = deepcopy(programme)
    result['coaching_metadata'] = {'engine_version': 3 if programme.get('strategy',{}).get('workload_budget') else 2 if audit else 1, 'profile': deepcopy(context['profile']),
                                   'model': training_model(),
                                   'repeat_stable_template': bool(programme.get('strategy',{}).get('workload_budget')
                                       and not context['profile'].get('event_date') and all(w['workouts'] == programme['weeks'][0]['workouts'] for w in programme['weeks'])),
                                   'training_environment': context.get('body_details', {}).get('trainingEnvironment'),
                                   'effective_from': context['effective_from'], 'evidence_version': evidence()['version'] if audit else None,
                                   'audit': audit}
    return result


def profile_status(programme, profile, environment):
    metadata = programme.get('coaching_metadata')
    if not metadata or not metadata.get('profile'):
        return 'unknown'
    return 'current' if metadata['profile'] == profile and metadata.get('training_environment') == environment else 'changed'
