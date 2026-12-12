"""Frozen Stage8.4 dependency; opt-in isolated alpha, no provider or solver."""

"""Conservative exact-variant evidence reuse, not inferred starting strength."""
from datetime import date
from coaching.resistance.observations import exposures,comparable
from coaching.resistance.prescriptions import external_load_supported
from exercise_catalogue import resolve


def history(context,key):
    rows=[e for e in exposures(context) if e.exercise_key==key]
    latest=rows[-1] if rows else None
    source=[r for r in context.get('recent_results',[]) if r.get('prescription',{}).get('exercise_key')==key]
    result={'status':'unknown','reference':None,'guidance':'Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test.'}
    if any(resolve(r.get('name','')) and resolve(r['name'])['key']!=key for r in source):
        return {**result,'status':'identity_conflict','guidance':'Recorded name and canonical identity disagree; confirm the exact variant before using this load. History is preserved.'}
    if not latest:
        if source:
            try:old=all((date.fromisoformat(context['effective_from'])-date.fromisoformat(r.get('date',''))).days>14 for r in source)
            except (ValueError,TypeError):old=False
            result.update(status='outdated' if old else 'incomplete',guidance='Exact identity is recorded, but current complete typed targets and actual sets are missing; calibrate before suggesting kg.')
        elif context.get('recent_results'):result['status']='related_or_unmatched_only'
        return result
    age=(date.fromisoformat(context['effective_from'])-date.fromisoformat(latest.observed_on)).days
    result.update(reference=latest.reference,exposure=latest.as_dict(),age_days=age)
    if not latest.complete:result['status']='incomplete';return result
    if age>14:result['status']='outdated';return result
    check=max(context.get('checkins',[]),key=lambda c:c.get('week_end',''),default={})
    if check.get('technique')!='confident' or check.get('recovery')!='good' or check.get('energy')=='low':
        result['status']='recent_exact_requires_context';return result
    if not latest.rpe or any(v is None for v in latest.rpe):result['status']='missing_effort';return result
    result['comparable_exposures']=len([r for r in comparable(rows) if (date.fromisoformat(context['effective_from'])-date.fromisoformat(r.observed_on)).days<=14])
    result['status']='recent_exact';return result


def reuse(raw,context):
    report=[]
    for day,s in raw['workouts'].items():
        for e in s['exercises']:
            h=history(context,e['exercise_key']);working=[t for t in e['sets'] if t['set_type']=='working']
            actual=h.get('exposure',{});n=sum(t['repeat'] for t in working)
            e['load_reference']=None
            for t in working:t['load_kg']=None
            brackets=[(t['reps_min'],t['reps_max']) for t in working for _ in range(t['repeat'])]
            eligible=(external_load_supported(e['exercise_key']) and h['status']=='recent_exact' and context['workload_budget']['phase']!='recovery'
                and len(set(actual['loads_kg']))==1 and actual['loads_kg'][0]>0
                and n<=actual['working_sets'] and brackets==list(zip(actual['planned_min'],actual['planned_max']))[:n]
                and all(t['rir']>=10-min(actual['rpe']) for t in working))
            if eligible:
                load=actual['loads_kg'][0]
                for t in working:t['load_kg']=load
                e['load_reference']=next(r['name'] for r in context['recent_results'] if r.get('prescription',{}).get('exercise_key')==e['exercise_key'] and r.get('date')==actual['observed_on'])
                h.update(status='reused_exact',suggested_kg=load,guidance='Repeat the supported exact-variant load without increment; stop/reassess if technique, effort or recovery differs.')
            else:
                h['guidance']+=' No numeric load transfer or automatic progression.'
                if not external_load_supported(e['exercise_key']):h.update(status='unsupported_load_units',guidance='Assistance, band tension and bodyweight setup need explicit unit contracts; do not treat this record as lifted external kg.')
            report.append({'day':day,'exercise_key':e['exercise_key'],**h})
    return report
