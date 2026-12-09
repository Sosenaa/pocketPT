"""Versioned reported review inputs. No free-text medical clearance inference."""
from copy import deepcopy
from datetime import date
from ..contracts import CoachingError
from .observations import number
from exercise_catalogue import BY_KEY


def validate_report(raw,today):
    allowed={'schema_version','observed_on','recovery','technique','difficulty','energy','sleep',
        'interruption_days','limitations','exercise_feedback','phase_review_requested','preferences','notes'}
    if not isinstance(raw,dict) or set(raw)-allowed or type(raw.get('schema_version')) is not int or raw['schema_version']!=1:
        raise CoachingError('invalid_assessment','Use resistance review report version 1.')
    try:observed=date.fromisoformat(raw['observed_on'])
    except (TypeError,ValueError,KeyError):raise CoachingError('invalid_assessment','Provide the observed date.') from None
    if observed>today:raise CoachingError('invalid_assessment','A future report is not an observation.')
    result={'schema_version':1,'observed_on':observed.isoformat(),'source':'user_report'}
    choices={'recovery':('good','mixed','poor','unknown'),'technique':('confident','unsure','unknown'),
        'difficulty':('easy','manageable','hard','unknown'),'energy':('good','low','unknown'),
        'sleep':('adequate','disrupted','unknown')}
    for field,values in choices.items():
        value=raw.get(field,'unknown')
        if value not in values:raise CoachingError('invalid_assessment',f'Check {field}.')
        result[field]=value
    interrupted=raw.get('interruption_days',0)
    if type(interrupted) is not int or not 0<=interrupted<=730:
        raise CoachingError('invalid_assessment','Report known interruption days, not an inferred absence.')
    result['interruption_days']=interrupted
    if type(raw.get('phase_review_requested',False)) is not bool:
        raise CoachingError('invalid_assessment','Check the explicit phase-review request.')
    result['phase_review_requested']=raw.get('phase_review_requested',False)
    limitations=raw.get('limitations',{'status':'unknown','avoid_exercises':[]})
    if (not isinstance(limitations,dict) or set(limitations)!={'status','avoid_exercises'}
        or limitations['status'] not in ('none','active','unknown') or not isinstance(limitations['avoid_exercises'],list)
        or len(limitations['avoid_exercises'])>20 or any(k not in BY_KEY for k in limitations['avoid_exercises'])
        or limitations['status']=='none' and limitations['avoid_exercises']):
        raise CoachingError('invalid_assessment','Declare limitations and exact unavailable/restricted variants.')
    result['limitations']=deepcopy(limitations)
    if 'preferences' in raw:
        preferences=raw['preferences']
        if not isinstance(preferences,dict) or set(preferences)!={'avoid','prefer'}:
            raise CoachingError('invalid_assessment','Declare explicit exercise preferences.')
        for field in ('avoid','prefer'):
            values=preferences[field]
            if not isinstance(values,list) or len(values)>30 or any(k not in BY_KEY for k in values) or len(values)!=len(set(values)):
                raise CoachingError('invalid_assessment','Use unique canonical exercise preferences.')
        if set(preferences['avoid'])&set(preferences['prefer']):raise CoachingError('invalid_assessment','A preference cannot both include and exclude the same variant.')
        result['preferences']=deepcopy(preferences)
    items=raw.get('exercise_feedback',[])
    if not isinstance(items,list) or len(items)>60:raise CoachingError('invalid_assessment','Provide bounded exercise feedback.')
    seen=set();result['exercise_feedback']=[]
    for item in items:
        if not isinstance(item,dict) or set(item)-{'exercise_key','effort','load_increment_kg','plateau_reviewed'}:
            raise CoachingError('invalid_assessment','Check exercise feedback fields.')
        key=item.get('exercise_key');effort=item.get('effort','unknown');increment=item.get('load_increment_kg')
        if key not in BY_KEY or key in seen or effort not in ('too_easy','appropriate','too_hard','unknown'):
            raise CoachingError('invalid_assessment','Use one known exercise and reported effort.')
        if increment is not None and not number(increment,.1,10):
            raise CoachingError('invalid_assessment','Declare the actual available load increment in kg.')
        if type(item.get('plateau_reviewed',False)) is not bool:raise CoachingError('invalid_assessment','Check plateau review status.')
        result['exercise_feedback'].append({'exercise_key':key,'effort':effort,'load_increment_kg':increment,
            'plateau_reviewed':item.get('plateau_reviewed',False)})
        seen.add(key)
    notes=raw.get('notes','')
    if not isinstance(notes,str) or len(notes)>2000:raise CoachingError('invalid_assessment','Keep report notes concise.')
    result['notes']=notes
    return result
