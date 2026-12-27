"""Pure comparable-set evidence; ticks, missing values and variants stay distinct."""
from dataclasses import dataclass,asdict
from datetime import date,timedelta
import math
from exercise_catalogue import BY_KEY


def number(value,minimum=0,maximum=2000):
    return (not isinstance(value,bool) and isinstance(value,(int,float))
            and math.isfinite(value) and minimum<=value<=maximum)


@dataclass(frozen=True)
class Exposure:
    reference: str
    exercise_key: str
    observed_on: str
    complete: bool
    working_sets: int
    loads_kg: tuple
    reps: tuple
    planned_min: tuple
    planned_max: tuple
    rpe: tuple
    quality: str
    phase_id: str|None=None
    rir: tuple=()

    def as_dict(self):return asdict(self)


def exposures(context,days=42):
    end=date.fromisoformat(context['effective_from']);start=end-timedelta(days=days)
    result=[];seen=set()
    for row in context.get('recent_results',[]):
        p=row.get('prescription') or {};key=p.get('exercise_key')
        if p.get('kind')!='resistance' or key not in BY_KEY or p.get('optional'):continue
        try:observed=date.fromisoformat(row.get('date',''))
        except (ValueError,TypeError):continue
        if not start<=observed<end:continue
        ref=f"exercise_completion:{row.get('exercise_id','unknown')}:{observed.isoformat()}:{key}"
        if ref in seen:continue
        seen.add(ref)
        targets=[];valid=True
        for t in p.get('targets',[]):
            if not isinstance(t,dict) or type(t.get('repeat',1)) is not int or not 1<=t.get('repeat',1)<=30:
                valid=False;continue
            targets.extend([t]*t.get('repeat',1))
        actual=row.get('sets') or [];working=[]
        valid=valid and len(actual)==len(targets) and len(targets)<=30
        for index,t in enumerate(targets):
            if t.get('set_type','working')!='working':continue
            s=actual[index] if index<len(actual) else {}
            okay=(s.get('completed') is True and number(s.get('weight'))
                and type(s.get('reps')) is int and 1<=s['reps']<=100
                and type(t.get('reps_min')) is int and type(t.get('reps_max')) is int
                and 1<=t['reps_min']<=t['reps_max']<=100)
            valid=valid and okay
            if okay:working.append((s['weight'],s['reps'],t['reps_min'],t['reps_max'],
                s.get('rpe') if number(s.get('rpe'),1,10) else None,
                s.get('rir') if number(s.get('rir'),0,10) else None))
        expected=sum(t.get('set_type','working')=='working' for t in targets)
        complete=bool(expected and valid and row.get('is_complete') is True and len(working)==expected)
        result.append(Exposure(ref,key,observed.isoformat(),complete,len(working),
            tuple(x[0] for x in working),tuple(x[1] for x in working),tuple(x[2] for x in working),
            tuple(x[3] for x in working),tuple(x[4] for x in working),
            'recorded_working_sets' if complete else 'incomplete_or_invalid_measurement',p.get('lifecycle_phase_id'),
            tuple(x[5] for x in working)))
    return sorted(result,key=lambda e:(e.observed_on,e.reference))


def comparable(rows):
    """Same canonical variant, set count, loads and rep bracket; no e1RM guesses."""
    if not rows:return []
    latest=rows[-1]
    return [r for r in rows if r.complete and r.exercise_key==latest.exercise_key
        and r.phase_id==latest.phase_id
        and r.working_sets==latest.working_sets and r.loads_kg==latest.loads_kg
        and r.planned_min==latest.planned_min and r.planned_max==latest.planned_max]


def matches_prescription(exercise,row):
    targets=[t for t in exercise['targets'] for _ in range(t['repeat']) if t.get('set_type','working')=='working']
    return bool(row.complete and len(targets)==row.working_sets and all(
        (t['reps_min'],t['reps_max'])==(lo,hi) and (t['load_kg'] is None or t['load_kg']==load)
        for t,lo,hi,load in zip(targets,row.planned_min,row.planned_max,row.loads_kg)))


def trend(rows):
    same=comparable(rows)
    if len(same)<2:return {'status':'insufficient','references':[r.reference for r in same]}
    totals=[sum(r.reps) for r in same[-3:]]
    direction='improving' if totals[-1]>totals[0] else 'declining' if totals[-1]<totals[0] else 'unchanged'
    return {'status':direction,'comparable_exposures':len(same),'rep_totals':totals,
        'references':[r.reference for r in same[-3:]],'meaning':'descriptive same-variant performance; no physiological inference'}
