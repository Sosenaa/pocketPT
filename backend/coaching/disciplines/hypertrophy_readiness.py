"""Conservative preview guards, not a clinical assessment or clearance system.

Free-text restrictions have no validated prescription mapping in this specialist
yet. Clarify them rather than letting a proposal implicitly waive them. Phrase
handling is deliberately bounded; professional assessment remains a rollout gate.
"""
import re

ABSENT={'','none','no','no limitations','no restrictions','no injuries','no pain',
        'no pain or limitations','no injuries or limitations','no known limitations'}
HEALTH_TERMS=r'\b(pain|hurts?|hurting|injur(?:y|ies|ed)|surgery|faint(?:ing|ed)?|dizz(?:y|iness)|illness|unwell)\b'
CURRENT_HEALTH=r'\b(?:current|new|ongoing|worsening|unresolved)\s+(?:pain|injur(?:y|ies)|illness|dizziness|fainting)\b|\b(?:hurts?|hurting|dizz(?:y|iness)|fainting|unwell)\b'
NEGATED=r'\b(?:no|without) (?:new |current |known )?(?:pain|injury|injuries|illness|symptoms|limitations)(?: (?:or|and) (?:pain|injury|injuries|illness|symptoms|limitations))*\b'


def normalise(text):return re.sub(r'\s+',' ',str(text or '').lower().strip().rstrip('.!'))


def readiness_concern(context,feedback=None):
    from coaching.capabilities import limited, questions, eligible
    limitation=normalise(context['profile'].get('limitations',''))
    capability_questions=questions(context.get('capabilities')) if limited(context['profile']) else []
    if limited(context['profile']) and not capability_questions and not eligible(context):
        capability_questions=['No confirmed exercise remains eligible with the recorded limb, balance, transfer and equipment limits. Review individual exercises and accessible setups.']
    unresolved=bool(capability_questions)
    answers=context.get('readiness_answers') or {}
    if limited(context['profile']) and (re.search(CURRENT_HEALTH,limitation) or (re.search(HEALTH_TERMS,limitation) and
            (capability_questions or not answers or any(value!='no' for value in answers.values())))):
        unresolved=True
    reports=[context['profile'].get('baseline',''),context.get('feedback','') if feedback is None else feedback]
    reports.extend(c.get('notes','') for c in context.get('checkins',[]))
    for report in reports:
        # Remove only explicit bounded denials; ambiguous reports still defer.
        text=re.sub(NEGATED,'',normalise(report))
        if re.search(HEALTH_TERMS,text):unresolved=True
    if not unresolved:return None
    followups=capability_questions or ['Has the reported symptom or restriction been assessed, and what current training limits apply?']
    return {'status':'needs_information',
        'assessment':'Clarify the reported symptom or movement restriction before prescribing changes in this preview. The current prescription is unchanged.',
        'questions':followups}


def positive_reported_tolerance(context):
    """An explicit old positive report cannot override current contradictory data."""
    baseline=normalise(context['profile'].get('baseline',''))
    latest=max(context.get('checkins',[]),key=lambda c:c.get('week_end',''),default={})
    if latest.get('recovery')=='poor' or latest.get('energy')=='low' or latest.get('technique')=='unsure':return False
    text=baseline+' '+normalise(context.get('feedback',''))+' '+normalise(latest.get('notes',''))
    negative=(r'\b(?:poor|bad|worse|worsening|impaired|inadequate|insufficient) (?:recovery|tolerance)\b|'
        r'\b(?:not|never) (?:recovering|recovered|tolerating|tolerated|tolerate)\b|'
        r'\b(?:cannot|can\x27t|unable to) (?:recover|tolerate)\b')
    if re.search(negative,text) or readiness_concern(context):return False
    return bool(re.search(r'\b(?:good|normal|adequate) recovery\b|\brecover(?:ing|ed)? well\b|\bwell[- ]tolerated\b|\bgood tolerance\b',baseline))


def progression_evidence_available(context):
    """Necessary review evidence, not proof that any progression is earned."""
    from training_review_policy import sufficient_results,latest_checkin
    checkin=latest_checkin(context)
    return (sufficient_results(context) and checkin.get('technique')=='confident'
        and checkin.get('recovery')=='good' and checkin.get('energy')!='low'
        and checkin.get('difficulty') in ('manageable','easy') and readiness_concern(context) is None)
