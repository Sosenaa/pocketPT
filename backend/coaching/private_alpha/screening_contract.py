"""Frozen Stage8.4 dependency; opt-in isolated alpha, no provider or solver."""
from copy import deepcopy
from coaching.disciplines.hypertrophy_readiness import readiness_concern

def screening(context,receipt):
    required={'version','status','source','evidence_ref','reported_restrictions'}
    if not isinstance(receipt,dict) or set(receipt)!=required or receipt['version']!=1 or receipt['status'] not in ('completed_passed','incomplete','reported_restrictions'):
        raise ValueError('Explicit caller-owned screening status required.')
    if not all(isinstance(receipt[k],str) for k in ('source','evidence_ref','reported_restrictions')) or not receipt['source'].strip():raise ValueError('Screening provenance required.')
    concern=readiness_concern(context)
    if receipt['status']=='completed_passed' and (not receipt['evidence_ref'].strip() or receipt['reported_restrictions'].strip() or concern):raise ValueError('A completed screen cannot erase reported restrictions or invent evidence.')
    restriction=bool(receipt['reported_restrictions'].strip() or concern or receipt['status']=='reported_restrictions')
    return {'status':'reported_restrictions' if restriction else receipt['status'],
        'diagnostic_draft_permitted':not restriction,'private_alpha_screening_passed':receipt['status']=='completed_passed' and not restriction,
        'nonessential_missing':['actual_performance' for _ in [0] if not context.get('recent_results')]+['recovery_observations' for _ in [0] if not context.get('checkins')],
        'interpretation':'Incomplete screening permits only provisional diagnostic research drafts, never client activation. Reported restrictions require clarification/review before prescribing. Missing load/recovery history is not a fabricated failed screen; unknown loads remain unknown and progression holds.',
        'receipt':deepcopy(receipt),'medical_certification':False}
