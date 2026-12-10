"""Hypertrophy generation worksheet. Arithmetic, not an exercise/set allocator.

No model, repository or validator imports. The model owns split, order, variants
and individual doses. This layer makes their resource accounting explicit;
the existing independent programme validator still decides acceptance.
"""
from copy import deepcopy
import math
from ..contracts import CoachingError
from exercise_catalogue import BY_KEY
from resistance_policy import GROUPS,credits
from resistance_structure import session_seconds

VERSION='hypertrophy-allocation-1'
DAYS=('Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday')


def capacity_bounds(context,entries):
    """Necessary bounds only: never claim a complete programme is feasible.

    Use the existing timer's cheapest schema-permitted set (1 rep, no rest),
    warmup/transition overhead and allocation contract's 10 rows/30 sets. These
    deliberately optimistic bounds cannot replace practical timing/review.
    Group bounds are NOT summed, since exercises overlap.
    """
    n=len(context['profile']['available_days']);seconds=context['profile']['session_minutes']*60
    rows={};infeasible=[]
    for group,spec in context['workload_budget']['groups'].items():
        target=spec['target_sets'];factor=max((credits(e['key'])[group] for e in entries),default=0)
        if target>spec['max_sets']:infeasible.append(group+': target exceeds its independent ceiling')
        if not factor:
            rows[group]={'available_credit':0,'status':'equipment trade-off requires existing exception review'};continue
        sets=math.ceil(target/factor);exercises=math.ceil(sets/30);active=math.ceil(exercises/10)
        lower=3*sets+300*active+60*max(0,exercises-active)
        rows[group]={'minimum_working_sets':sets,'optimistic_seconds_lower_bound':lower}
        if active>n or lower>n*seconds*1.2:
            infeasible.append(group+': exceeds even the optimistic contract/time capacity')
    return {'status':'provably_infeasible' if infeasible else 'not_proven_infeasible',
        'findings':infeasible,'groups':rows,'requested_week_seconds':n*seconds,
        'hard_week_upper_seconds':n*seconds*1.2,
        'limitation':'Necessary bounds only, not a solver or realistic prescription. No summed muscle credits, repeated tolerance, or target changes.'}


def information_contract(context):
    p=context['profile'];missing=[]
    from .hypertrophy_readiness import readiness_concern
    if readiness_concern(context):missing.append('assessed movement or symptom restrictions')
    if not p.get('available_days'):missing.append('available training days')
    minutes=p.get('session_minutes')
    # Preserve the existing validate_profile contract; do not narrow availability.
    if type(minutes) is not int or not 10<=minutes<=360:missing.append('time per training day')
    if not context.get('body_details',{}).get('trainingEnvironment') and not p.get('equipment','').strip():
        missing.append('available training facilities or equipment')
    return {'version':1,'essential_missing':missing,
        'optional_personalisation':['recent routine and tolerated weekly workload','prior response and exercise preferences'],
        'calibrate_during_training':['variant-specific working load','actual repetitions and effort at that load'],
        'calibration_permitted':not missing,
        'load_policy':'Unknown loads stay null. Establish manageable effort and record actual sets; no max test or invented weight is required.',
        'budget_policy':'Calibration permission does not change the independently selected workload targets or phase.',
        'clarification_policy':'Ask only for essential unresolved constraints. Missing exact kg or per-muscle baseline alone does not block an explained initial prescription.'}


def planning_brief(context,entries):
    p=context['profile'];budget=context['workload_budget'];n=len(p['available_days'])
    groups={}
    for g,spec in budget['groups'].items():
        target=spec['target_sets'];ceiling=spec['max_sets']
        if any(type(v) not in (int,float) or not math.isfinite(v) or v<0 for v in (target,ceiling)) or target>ceiling:
            raise CoachingError('invalid_input','Workload targets must fit their independent ceilings; clarification is required, not a smaller invented target.')
        groups[g]={'target_equivalent_sets':target,'ceiling_equivalent_sets':ceiling,'priority':spec['priority'],
            'direct_frequency_review_minimum':2 if spec['priority'] and n>=2 else 1 if spec['priority'] else 0,
            'equivalent_averages_by_credit_day_count':[round(target/k,3) for k in range(1,n+1)],
            'available_direct_patterns':sorted({e['pattern'] for e in entries if credits(e['key'])[g]==1})}
    return {'version':VERSION,'phase':budget['phase'],'groups':groups,'capacity_screen':capacity_bounds(context,entries),
        'credit_day_count_options':list(range(1,n+1)),
        'available_days':list(p['available_days']),'requested_seconds_per_day':p['session_minutes']*60,
        'counting':'Working sets only. Direct=1; supporting=0.5; a group receives one credit per exercise, never both. Regional totals are not additional group targets.',
        'sequence':['Allocate weekly group work and feasible direct frequencies.','Select complementary variants and assign individual working sets by day.',
            'Account for overlap, neighbouring fatigue, warmups, rest and transitions.','Write the detailed prescriptions matching that allocation; state justified deviations.'],
        'choice_policy':'Distribution options are arithmetic alternatives, not a mandatory split, frequency for every group or exercise dose.',
        'time_policy':'Aim at requested time; do not spend the duration tolerance as extra training capacity.',
        'uncertainty':'Credits, timing and fatigue labels are engineering bookkeeping, not measured physiological stimulus or an individual optimum.'}


def candidate_matrix(entries):
    # Preserve the whole justified candidate pool; eliminate repeated prose and
    # expose the exact group mapping rather than asking the model to infer it.
    fields=('key','pattern','primary','supporting','role_options','stability','skill','lumbar_demand','systemic_demand')
    columns=(*fields,'group_credits','prescription_examples')
    rows=[{**{k:e[k] for k in fields},'group_credits':{g:v for g,v in credits(e['key']).items() if v},
        'prescription_examples':{k:e['prescription_preferences'][k] for k in ('rep_examples','rest_example_seconds')}} for e in entries]
    return {'format':'columns-and-rows-v1','columns':list(columns),'rows':[[row[k] for k in columns] for row in rows]}


def allocation_schema(context,object_schema):
    row=object_schema({'exercise_key':{'type':'string','enum':[e['key'] for e in context]},
        'working_sets':{'type':'integer','minimum':0,'maximum':30}})
    return object_schema({d:{'type':'array','items':{'$ref':'#/$defs/allocation_row'},'maxItems':10} for d in DAYS}),row


def from_raw(workouts):
    """Explicit offline/legacy conversion; never used to invent model intent."""
    return {d:[{'exercise_key':e['exercise_key'],'working_sets':sum(t['repeat'] for t in e['sets'] if t['set_type']=='working')}
        for e in workouts[d]['exercises']] for d in DAYS}


def compile_allocation(allocation,workouts,allowed,available_days):
    if not isinstance(allocation,dict) or set(allocation)!=set(DAYS):
        raise CoachingError('invalid_block','Allocation must explicitly cover every weekday.')
    per_day={};week={g:{'direct_sets':0,'supporting_sets':0,'equivalent_sets':0,'direct_days':[]} for g in GROUPS};regions={}
    by_day={s['day_name']:s for s in workouts}
    for day in DAYS:
        rows=allocation[day]
        if not isinstance(rows,list) or len(rows)>10 or rows and day not in available_days:
            raise CoachingError('invalid_block','Allocate bounded work only on available days.')
        expected=[];seen=set();counts={g:{'direct_sets':0,'supporting_sets':0,'equivalent_sets':0} for g in GROUPS}
        for row in rows:
            if not isinstance(row,dict) or set(row)!={'exercise_key','working_sets'}:
                raise CoachingError('invalid_block','Allocation rows require canonical exercise and integer working sets.')
            key=row['exercise_key'];sets=row['working_sets']
            if key not in allowed or key in seen or type(sets) is not int or not 0<=sets<=30:
                raise CoachingError('invalid_block','Allocation has unavailable/duplicate exercises or invalid arithmetic.')
            seen.add(key);expected.append((key,sets))
            e=BY_KEY[key]
            for muscle in set(e['primary'])|set(e['supporting']):
                reg=regions.setdefault(muscle,{'direct_sets':0,'supporting_sets':0})
                reg['direct_sets' if muscle in e['primary'] else 'supporting_sets']+=sets
            for g,factor in credits(key).items():
                if factor:
                    counts[g]['direct_sets' if factor==1 else 'supporting_sets']+=sets
                    counts[g]['equivalent_sets']+=sets*factor
        actual=[(e['exercise_key'],sum(t['repeat'] for t in e['targets'] if t['set_type']=='working')) for e in by_day[day]['exercises']]
        if expected!=actual:
            raise CoachingError('invalid_block','Detailed exercise order or working sets differ from the declared allocation; warmups cannot fill working-set intent.')
        for g,values in counts.items():
            for field,value in values.items():week[g][field]+=value
            if values['direct_sets']:week[g]['direct_days'].append(day)
        per_day[day]={'exercises':deepcopy(rows),'groups':counts,'calculated_seconds':session_seconds(by_day[day])}
    return {'version':VERSION,'scope':'original generation intent; adaptive current ledgers are separate',
        'sessions':per_day,'groups':week,'regions':regions,'acceptance':'Requires existing independent full-programme validation and qualitative review.'}
