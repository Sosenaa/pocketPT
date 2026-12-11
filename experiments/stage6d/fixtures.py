"""Manually selected synthetic response templates; never live model reasoning."""
from copy import deepcopy
from coaching.adapters.provider import MockProvider
from .provider import wire


def strategy_provider(recorded):
    def respond(task):
        if isinstance(recorded,dict) and recorded.get('$mock_error'):raise RuntimeError(recorded['$mock_error'])
        return deepcopy(recorded)
    return MockProvider(respond)


def critique_provider(template):
    def respond(task):
        if template.get('$mock_error'):raise RuntimeError(template['$mock_error'])
        result=deepcopy(template)
        if result.get('prescription_fingerprint')=='$REQUEST_FINGERPRINT':result['prescription_fingerprint']=task.payload['prescription_fingerprint']
        return result
    return MockProvider(respond)


APPROVE={'version':1,'prescription_fingerprint':'$REQUEST_FINGERPRINT','decision':'approve','assessment':'Recorded synthetic favourable response for orchestration testing; not a judgement by an AI or qualified coach.','issues':[],'change_requests':[]}
REVISE={'version':1,'prescription_fingerprint':'$REQUEST_FINGERPRINT','decision':'revise','assessment':'Recorded synthetic concern tests explicit bounded reconsideration; it does not establish this programme is professionally unsuitable.','issues':[{'area':'session_coherence','day':'','exercise_key':'','reason':'Please reconsider whether the complete weekly organisation is practical for this synthetic athlete.'}],'change_requests':[{'kind':'reconsider_strategy','reason':'Evaluate a separately validated alternative day-purpose strategy without altering any numeric prescription directly.'}]}
from .critique import AREAS
APPROVE['checks']=[{'area':a,'judgement':'no_material_concern','rationale':'Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area.'} for a in AREAS]
REVISE['checks']=[{'area':a,'judgement':'concern' if a=='session_coherence' else 'no_material_concern','rationale':'Synthetic recorded concern used to test revision routing.' if a=='session_coherence' else 'Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area.'} for a in AREAS]
