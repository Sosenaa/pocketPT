"""Frozen Stage8.4 dependency; opt-in isolated alpha, no provider or solver."""

"""Closed manually-authored hybrid strategy contract; no executable dose fields."""
from copy import deepcopy
import math
from .focus import parse_focus
from resistance_policy import GROUPS
PURPOSES=('full','upper','lower','push','pull','regional','restricted','calibration')
from .calibration import history


def availability(context):
    supplied=context.get('_experimental_availability',{})
    days=context['profile']['available_days'];target=context['profile']['session_minutes'];result={}
    if not isinstance(supplied,dict) or set(supplied)-set(days):raise ValueError('Availability must refer to actual available days.')
    for day in days:
        base=min(target,context.get('session_time_limits',{}).get(day,target));row=supplied.get(day,{'mode':'hard','hard_minutes':base})
        if not isinstance(row,dict) or set(row)!={'mode','hard_minutes'} or row['mode'] not in ('hard','preferred','flexible'):raise ValueError('Explicit availability mode and hard limit required, outside AI strategy.')
        hard=row['hard_minutes']
        if isinstance(hard,bool) or not isinstance(hard,(int,float)) or not math.isfinite(hard) or hard<=0:raise ValueError('Finite positive hard minutes required.')
        if hard>(base*1.2 if row['mode']=='flexible' else base):raise ValueError('Hard/preferred time cannot overrun; explicit flexibility is bounded once by existing tolerance.')
        result[day]={'target_minutes':base,'mode':row['mode'],'hard_seconds':math.floor(hard*60),'hard_minutes':hard,'source':'saved assessment + explicit synthetic availability; NOT AI-overridable'}
    return result


def validate(raw,context,entries):
    allowed={'version','objective','weekly_intent','priority_muscles','maintenance_muscles','session_purposes','exercise_rankings','preferred_families','recovery','calibration_requirements','phase_objective','exception_review_requests','single_sessions'}
    if not isinstance(raw,dict) or set(raw)-allowed or type(raw.get('version')) is not int or raw['version']!=2 or raw.get('objective')!='hypertrophy':raise ValueError('Closed hypertrophy strategy v2 required; numerical prescriptions and policy overrides are forbidden.')
    focus=parse_focus(context['profile'].get('specific_focus',''));days=context['profile']['available_days'];eligible={e['key']:e for e in entries};times=availability(context)
    def choices(key,permitted,default):
        values=raw.get(key,default)
        if not isinstance(values,list) or any(not isinstance(v,str) for v in values) or len(values)!=len(set(values)) or set(values)-set(permitted):raise ValueError('Invalid '+key)
        return values
    universe=set(GROUPS)|set(focus['regions'])
    priorities=choices('priority_muscles',universe,focus['groups']+focus['regions'])
    if focus['groups'] and not set(priorities)<=set(focus['groups']+focus['regions']):raise ValueError('Strategy priority contradicts the saved athlete objective.')
    maintenance=choices('maintenance_muscles',GROUPS,[])
    if set(priorities)&set(maintenance):raise ValueError('Priority and maintenance labels must not contradict each other; neither changes a target.')
    intent=raw.get('weekly_intent','balanced')
    if intent not in ('balanced','lower_emphasis','regional_emphasis','time_constrained','calibration','established_tolerance'):raise ValueError('Unsupported weekly intent.')
    if intent=='lower_emphasis' and focus['groups'] and not set(focus['groups'])&{'quads','hamstrings','glutes'}:raise ValueError('Lower emphasis contradicts the saved priority.')
    if intent=='regional_emphasis' and not focus['regions']:raise ValueError('A regional intent requires supported saved regional objectives.')
    phase=context['workload_budget']['phase']
    if intent=='calibration' and phase!='calibration':raise ValueError('Strategy cannot silently switch the assessed phase.')
    if intent=='established_tolerance' and not any(history(context,k)['status']=='recent_exact' for k in eligible):raise ValueError('Established tolerance cannot be asserted without complete recent evidence.')
    if raw.get('recovery','preserve_assessed')!='preserve_assessed':raise ValueError('AI cannot waive assessed recovery constraints.')
    phase_obj=raw.get('phase_objective',{'calibration':'establish_baseline','recovery':'manage_recovery','build':'build_with_evidence'}[phase])
    if phase_obj!={'calibration':'establish_baseline','recovery':'manage_recovery','build':'build_with_evidence'}[phase]:raise ValueError('Phase objective must match the independent assessed phase.')
    families=choices('preferred_families',{e['pattern'] for e in entries},[])
    requests=choices('exception_review_requests',{'time','equipment','calibration','recovery'},[])
    ranks=raw.get('exercise_rankings',{})
    if not isinstance(ranks,dict) or set(ranks)-set(eligible) or any(type(v) is not int or not -3<=v<=3 for v in ranks.values()):raise ValueError('Only eligible identity rankings from -3 to 3 are accepted.')
    calibration=choices('calibration_requirements',{'record_load_reps_effort','verify_technique','record_recovery'},['record_load_reps_effort','verify_technique','record_recovery'])
    singles=raw.get('single_sessions',{})
    if not isinstance(singles,dict) or set(singles)-set(days):raise ValueError('Invalid single-session context.')
    for day,item in singles.items():
        if not isinstance(item,dict) or set(item)!={'exercise_key','purpose','evidence_ref'} or not isinstance(item.get('exercise_key'),str) or item['exercise_key'] not in eligible or item.get('purpose')!='exact_variant_calibration':raise ValueError('Single session needs typed exact-variant calibration context, not prose.')
        h=history(context,item['exercise_key'])
        if h['status']!='recent_exact' or h['reference']!=item['evidence_ref'] or times[day]['hard_minutes']>20 or len(days)<3:raise ValueError('Single-session evidence or actual short appointment is unsupported.')
    purposes=raw.get('session_purposes',{})
    if not isinstance(purposes,dict) or set(purposes)-set(days):raise ValueError('Session purposes must match available days.')
    effective={}
    for day in days:
        default=['full','upper','lower','push','pull']+(['regional'] if focus['regions'] else [])+(['restricted'] if times[day]['hard_minutes']<=35 else [])
        options=purposes.get(day,default)
        if not isinstance(options,list) or not options or any(not isinstance(v,str) for v in options) or len(options)!=len(set(options)) or set(options)-set(PURPOSES):raise ValueError('Supported nonempty purpose choices required.')
        if 'regional' in options and not focus['regions']:raise ValueError('Regional label cannot invent an objective.')
        if 'restricted' in options and times[day]['hard_minutes']>35:raise ValueError('Restricted-time label needs an actual constrained appointment.')
        if 'calibration' in options and day not in singles:raise ValueError('Calibration-only sessions need supported structured evidence.')
        if day in singles and options!=['calibration']:raise ValueError('Single-session context must match its actual purpose.')
        effective[day]=options
    if intent=='time_constrained' and not any(t['hard_minutes']<=35 for t in times.values()):raise ValueError('Time-constrained strategy needs actual limited availability.')
    return {'version':2,'objective':'hypertrophy','weekly_intent':intent,'priority_muscles':priorities,'maintenance_muscles':maintenance,
        'session_purposes':effective,'exercise_rankings':deepcopy(ranks),'preferred_families':families,'recovery':'preserve_assessed',
        'calibration_requirements':calibration,'phase_objective':phase_obj,'exception_review_requests':requests,'single_sessions':deepcopy(singles),'focus':focus,
        'authority':'Manual synthetic strategic input only; no targets, loads, timing, progression, eligibility or acceptance overrides.'}


def default(context,entries):return validate({'version':2,'objective':'hypertrophy'},context,entries)
