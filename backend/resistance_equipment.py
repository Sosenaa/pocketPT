"""Preserve a routine while replacing only exercises affected by equipment changes."""
from copy import deepcopy
import re
from exercise_catalogue import BY_KEY, available, resolve
from resistance_policy import credits
from resistance_structure import PREFERRED


def clarify(question):
    return {'decision':'needs_information','plan_name':'Equipment for your routine',
            'assessment':'Your current plan is unchanged while we clarify the available equipment.',
            'questions':[question],'weeks':[]}


def adapt_equipment(base, context):
    effective = deepcopy(context)
    report = context.get('feedback','').lower()
    missing = []
    for phrase in ('cables?', 'dumbbells?', 'barbells?', 'rack', 'bench', 'pull.up bar', 'leg press', 'leg curl', 'pec deck'):
        if re.search(r'\b(?:no|without)\s+'+phrase+r'\b|\b'+phrase+r'(?:\s+machines?)?\s+(?:(?:is|are)\s+)?(?:unavailable|broken|no longer available|not available)\b',report):
            missing.append({'cables?':'cable','dumbbells?':'dumbbells','barbells?':'barbell','pull.up bar':'pull-up bar',
                            'leg press':'leg press machine','leg curl':'leg curl machine','pec deck':'pec deck machine'}.get(phrase,phrase))
    if missing:
        effective['profile']['equipment'] += '; '+'. '.join('no '+name for name in missing)
    elif re.search(r'\b(unavailable|no longer available)\b',report) and context['profile'].get('equipment') == context['previous_programme']['coaching_metadata']['profile'].get('equipment'):
        return clarify('Which equipment or exercise is unavailable?'), effective
    allowed = {e['key']:e for e in available(effective)}
    result = deepcopy(base); changes = []
    for week in result['weeks']:
        for session in week['workouts']:
            used = {e.get('exercise_key') for e in session['exercises'] if e.get('exercise_key') in allowed}
            for index, exercise in enumerate(session['exercises']):
                if exercise['kind'] != 'resistance': continue
                original = BY_KEY.get(exercise.get('exercise_key')) or resolve(exercise['name'])
                if not original: return clarify(f'Which exact exercise do you use for {exercise["name"]}?'), effective
                if original['key'] in allowed: continue
                focus = context['profile'].get('specific_focus','').lower()
                if context['profile']['primary_goal']=='strength' and any(word in focus and original['key']==key for word,key in [('bench','barbell_bench'),('squat','back_squat'),('deadlift','deadlift')]):
                    return clarify(f'Your specific strength goal uses {original["name"]}. Can you access its equipment, or would you like to adapt that goal?'),effective
                candidates = [e for e in allowed.values() if e['key'] not in used and
                              credits(e['key']) == credits(original['key']) and
                              (e['pattern']==original['pattern'] or {e['pattern'],original['pattern']} <= {'vertical_pull','horizontal_pull'})]
                if not candidates: return clarify(f'What alternative equipment can you access for {original["name"]}?'),effective
                preferred=PREFERRED.get(original['pattern'],[])
                candidates.sort(key=lambda e:(e['pattern'] != original['pattern'],preferred.index(e['key']) if e['key'] in preferred else len(preferred)))
                replacement = candidates[0]; used.add(replacement['key'])
                changed = {**exercise,'name':replacement['name'],'exercise_key':replacement['key'],
                           'replaces_exercise_key':original['key'],'load_reference':None,
                           'instructions':'Use a manageable starting load for this alternative, keeping the prescribed reps in reserve. Previous weights from a different exercise do not transfer.'}
                changed['targets']=[{**target,'load_kg':None} for target in exercise['targets']]
                session['exercises'][index]=changed
                if week['week']==1: changes.append({'from':original['key'],'to':replacement['key']})
    if not result.get('strategy'): return clarify('Please confirm the exact exercises and equipment in your existing routine.'), effective
    result['assessment']='Keep your established routine and working-set targets. Only exercises affected by the reported equipment change have been replaced; choose new loads for the alternatives.'
    result['strategy']['equipment_changes']=changes
    result['strategy']['sessions']=[{'day_name':s['day_name'],'focus':s['focus'],
        'exercise_keys':[e['exercise_key'] for e in s['exercises'] if e['kind']=='resistance' and any(t.get('set_type')=='working' for t in e['targets'])]} for s in result['weeks'][0]['workouts']]
    if context.get('workload_budget'): result['strategy']['workload_budget']=deepcopy(context['workload_budget'])
    return result,effective
