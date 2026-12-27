"""Frozen Stage8.4 dependency; opt-in isolated alpha, no provider or solver."""

"""Conservative exact-variant evidence reuse, not inferred starting strength."""
from datetime import date
from coaching.resistance.observations import exposures,comparable
from coaching.resistance.prescriptions import external_load_supported
from exercise_catalogue import resolve


def history(context,key):
    rows=[e for e in exposures(context) if e.exercise_key==key]
    latest=rows[-1] if rows else None
    source=[r for r in context.get('recent_results',[]) if (r.get('prescription') or {}).get('exercise_key')==key]
    result={'status':'unknown','reference':None,'guidance':'Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test.'}
    if any((r.get('exercise_key') is not None and r['exercise_key'] != key)
           or (resolve(r.get('name', '')) and resolve(r['name'])['key'] != key) for r in source):
        return {**result,'status':'identity_conflict','guidance':'Recorded name and canonical identity disagree; confirm the exact variant before using this load. History is preserved.'}
    if not latest:
        if source:
            try:old=all((date.fromisoformat(context['effective_from'])-date.fromisoformat(r.get('date',''))).days>14 for r in source)
            except (ValueError,TypeError):old=False
            result.update(status='outdated' if old else 'incomplete',guidance='Exact identity is recorded, but current complete typed targets and actual sets are missing; calibrate before suggesting kg.')
        elif context.get('recent_results'):result['status']='related_or_unmatched_only'
        return result
    age=(date.fromisoformat(context['effective_from'])-date.fromisoformat(latest.observed_on)).days
    actual = latest.as_dict()
    if all(value is None for value in latest.rir):
        actual.pop('rir')
    result.update(reference=latest.reference, exposure=actual, age_days=age)
    if not latest.complete:result['status']='incomplete';return result
    if age>14:result['status']='outdated';return result
    check=max(context.get('checkins',[]),key=lambda c:c.get('week_end',''),default={})
    if check.get('technique')!='confident' or check.get('recovery')!='good' or check.get('energy')=='low':
        result['status']='recent_exact_requires_context';return result
    if not latest.rir or any(v is None for v in latest.rir):
        result['status'] = ('incompatible_effort_scale' if latest.rpe and all(v is not None for v in latest.rpe)
                            else 'missing_effort')
        return result
    result['comparable_exposures']=len([r for r in comparable(rows) if (date.fromisoformat(context['effective_from'])-date.fromisoformat(r.observed_on)).days<=14])
    result['status']='recent_exact';return result


def reuse(exercise, context, unit):
    """Apply only a supported exact load to the proposed working sets."""
    from .authority import units_for

    key = exercise['exercise_key']
    evidence = history(context, key)
    working = [target for target in exercise['sets'] if target['set_type'] == 'working']
    exercise['load_reference'] = None
    for target in working:
        target['load_kg'] = None

    if not external_load_supported(key) or unit not in ('kg_total', 'kg_per_hand', 'kg_stack'):
        evidence.update(status='unsupported_load_units', guidance='Assistance, band tension and bodyweight setup need explicit unit contracts; do not treat this record as lifted external kg.')
    elif evidence['status'] == 'recent_exact':
        actual = evidence['exposure']
        sources = [row for row in context['recent_results']
                   if (row.get('prescription') or {}).get('exercise_key') == key
                   and f"exercise_completion:{row.get('exercise_id', 'unknown')}:{row.get('date')}:{key}" == actual['reference']]
        if len(sources) != 1:
            evidence.update(status='ambiguous_exposure', guidance='Confirm which recorded exposure supports the load.')
            return evidence
        source = sources[0]
        if (unit not in units_for(key) or source['prescription'].get('measurement_unit') != unit
                or source.get('measurement_unit', unit) != unit):
            evidence.update(status='incompatible_measurement_convention',
                            guidance='Confirm the same measurement convention before reusing the recorded load.')
        elif any(str(s.get('setup_note') or '').strip() for s in source['sets'] if s.get('set_type', 'working') == 'working'):
            # The proposed prescription has no field for matching a recorded custom setup.
            evidence.update(status='unconfirmed_equipment_setup',
                            guidance='Confirm the recorded equipment setup before reusing the load.')
        else:
            brackets = [(target['reps_min'], target['reps_max'])
                        for target in working for _ in range(target['repeat'])]
            if (context['workload_budget']['phase'] != 'recovery'
                    and len(set(actual['loads_kg'])) == 1 and actual['loads_kg'][0] > 0
                    and len(brackets) <= actual['working_sets']
                    and brackets == list(zip(actual['planned_min'], actual['planned_max']))[:len(brackets)]
                    and all(target['rir'] >= max(actual['rir']) for target in working)):
                load = actual['loads_kg'][0]
                for target in working:
                    target['load_kg'] = load
                exercise['load_reference'] = source['name']
                evidence.update(status='reused_exact', suggested_kg=load,
                                guidance='Repeat the supported exact-variant load without increment; stop/reassess if technique, effort or recovery differs.')
                return evidence
    if evidence['status'] != 'unsupported_load_units':
        evidence['guidance'] += ' No numeric load transfer or automatic progression.'
    return evidence
