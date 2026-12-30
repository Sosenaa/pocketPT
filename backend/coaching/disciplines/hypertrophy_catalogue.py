"""Versioned metadata overlays preserve canonical IDs and legacy behaviour.

Fatigue/skill/stability labels are reviewable engineering heuristics, not measured
physiology or specialist certification. They guide comparison, never a blanket ban.
"""
from copy import deepcopy
from exercise_catalogue import BY_KEY, resolve
from coaching.capabilities import eligible as capability_eligible

VERSION='hypertrophy-candidates-2026-12-09.1'
COMPOUNDS={'squat','hinge','horizontal_push','horizontal_pull','vertical_push','vertical_pull','hip_extension'}
LUMBAR_HIGH={'back_squat','front_squat','deadlift','barbell_rdl','barbell_row'}


def enrich(entry):
    e=deepcopy(entry); key=e['key']; pattern=e['pattern']
    machine=any(g.endswith('_machine') for g in e['equipment'])
    compound=pattern in COMPOUNDS
    e.update(role_options=['primary_compound','secondary_compound'] if compound else ['accessory'] if pattern.startswith('core') or pattern=='calf_raise' else ['isolation','accessory'],
        stability='supported' if machine or key in ('chest_supported_row','dumbbell_floor_press') else 'self_stabilised',
        skill='higher' if key in LUMBAR_HIGH else 'moderate' if compound else 'lower',
        lumbar_demand='higher' if key in LUMBAR_HIGH else 'moderate' if pattern=='hinge' else 'lower',
        systemic_demand='higher' if key=='deadlift' else 'moderate' if compound else 'lower',
        local_demand=list(e['primary']), angle='incline' if 'incline' in key else 'floor' if 'floor' in key else 'standard',
        unilateral='split' in key or key=='dumbbell_row',
        grip='neutral' if key in ('hammer_curl','chin_up') else 'standard',
        suitability_note=('Compare RDL/curl alternatives and established tolerance for a pure muscle-growth goal; retain when specifically justified.'
                          if key=='deadlift' else 'Compare against goal, facilities, prior response and complementary movements.'),
        metadata_version=VERSION,metadata_status='engineering_heuristic; specialist_review_pending')
    e['alternatives']=[other['key'] for other in BY_KEY.values() if other['pattern']==pattern and other['key']!=key]
    e['prescription_preferences']={'rep_examples':[6,10] if compound else [10,15],
        'rest_example_seconds':120 if compound else 75,'status':'existing_product_examples_not_mandatory_ranges'}
    return e


def candidates(context):
    profile=context['profile']; focus=profile.get('specific_focus','').lower()
    preferences=context.get('exercise_preferences') or context.get('review_report',{}).get('preferences',{})
    avoid=set(preferences.get('avoid',[]));prefer=set(preferences.get('prefer',[]))
    known={r.get('prescription',{}).get('exercise_key') or (resolve(r.get('name','')) or {}).get('key')
           for r in context.get('recent_results',[])}
    entries=[enrich(e) for e in capability_eligible(context) if e['key'] not in avoid]
    def rank(e):
        requested=e['key'] in prefer or e['name'].lower() in focus or e['key'].replace('_',' ') in focus
        novice=profile['experience']=='beginner'
        return (not requested,e['key'] not in known,
                e['key']=='deadlift',novice and e['skill']=='higher',
                e['stability']!='supported',e['lumbar_demand']=='higher',e['key'])
    entries.sort(key=rank)
    # Retain distinct equipment/angle/stability/unilateral/grip options, plus
    # explicitly familiar/requested variants. No arbitrary first-four shortlist.
    seen=set(); selected=[]
    for e in entries:
        signature=(e['pattern'],tuple(e['equipment']),e['angle'],e['stability'],e['unilateral'],e['grip'],e['systemic_demand'])
        if signature in seen and e['key'] not in known and e['key'] not in prefer and e['name'].lower() not in focus: continue
        seen.add(signature); selected.append(e)
    return selected


def compact(entries):
    fields=('key','pattern','primary','supporting','role_options','stability','skill','lumbar_demand','systemic_demand','suitability_note')
    return [{k:e[k] for k in fields} for e in entries]
