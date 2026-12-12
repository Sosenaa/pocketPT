"""Independent athlete facts and matched numerical/catalogue domain."""
from copy import deepcopy
from experiments.stage6d.contracts import fingerprint
from experiments.stage6e2.schedule import plan
from experiments.stage6c.roadmap import make_roadmap
from experiments.stage6c import optimizer as base
from experiments.stage6c2.strategy import availability
from experiments.stage6c2.calibration import history
from experiments.stage7b2 import catalogue,policy
from experiments.stage7c.adapter import unknowns

def readiness(input_context,schedule):
    profile=input_context.get('profile',{}) if isinstance(input_context,dict) else {}
    required=('primary_goal','experience','available_days','session_minutes','weekly_minutes','specific_focus','baseline','equipment','limitations')
    missing=[k for k in required if k not in profile]
    if missing:return {'status':'clarification_required','missing_profile_fields':missing,'provider_calls':0}
    try:return {'status':'ready','plan':plan(input_context,schedule)}
    except ValueError as e:
        code=getattr(e,'code','invalid_assessment')
        return {'status':'hold' if code=='existing_programme_maintained' else 'clarification_required','code':code,'reason':str(e),'provider_calls':0}

class Authority:
    def __init__(self,input_context,schedule,reference,*,version=catalogue.ALIGNED):
        gate=readiness(input_context,schedule)
        if gate['status']!='ready':raise ValueError('No prescription request: '+gate['status']+' '+gate.get('reason',''))
        if version not in catalogue.VERSIONS:raise ValueError('Unknown catalogue version.')
        self.p=gate['plan'];ctx=self.p['domain'].context;self.context=deepcopy(ctx)
        entries,_=catalogue.pool(ctx,self.p['domain'].base['focus'],version)
        cap=reference.get('cap')
        if cap is not None and (type(cap) is not int or cap<1 or not reference.get('verified_before')):raise ValueError('Trusted independently verified before-reference required.')
        self.data={'version':'stage7c1.authority.1','input':deepcopy(input_context),'schedule':deepcopy(schedule),
            'context':deepcopy(ctx),'catalogue_version':version,'catalogue_contract':catalogue.contract(ctx,version),
            'matched_catalogue':entries,'options':{e['key']:base.prescription_options(e,ctx['workload_budget']['phase']) for e in entries},
            'dose_envelopes':{e['key']:policy.dose_envelope(e,ctx,base.prescription_options(e,ctx['workload_budget']['phase'])[0]) for e in entries},
            'purposes':deepcopy(self.p['domain'].purposes),'reference':deepcopy(reference),'roadmap':make_roadmap(ctx),
            'hard_time':availability(ctx),'unknowns':unknowns(ctx)}
        self.token=fingerprint(self.data)
    def verify(self):
        if fingerprint(self.data)!=self.token or self.context!=self.data['context']:raise ValueError('Authoritative facts changed.')
        self.p['domain'].verify();catalogue.verify(self.context,self.data['catalogue_version'],self.data['catalogue_contract'])
    def payload(self):
        self.verify();d=self.data;ctx=self.context
        fields=('key','pattern','primary','supporting','equipment','role_options','angle','grip','execution_position','skill','stability','lumbar_demand','systemic_demand')
        return {'version':d['version'],'authority_fingerprint':self.token,'catalogue_fingerprint':fingerprint(d['catalogue_contract']),
            'athlete':{'profile':deepcopy(ctx['profile']),'body_details':deepcopy(ctx['body_details']),
                'preferences':deepcopy(ctx.get('exercise_preferences',{})),'recent_results':deepcopy(ctx.get('recent_results',[])),
                'recovery':deepcopy(ctx.get('checkins',[])),'limitations':ctx['profile'].get('limitations',''),'unknowns':d['unknowns']},
            'requirements':{'phase':ctx['workload_budget']['phase'],'focus':self.p['domain'].base['focus'],'budget':ctx['workload_budget'],
                'committed_days':self.p['committed_days'],'available_days':d['schedule']['available_days'],'selected_rest_days':self.p['selected_rest_days'],
                'hard_availability':d['hard_time'],'allowed_purposes':d['purposes'],'matched_reference_cap':d['reference']['cap'],
                'reference_status':'comparative restriction, not physiological requirement','current_roadmap':d['roadmap']},
            'matched_domain':{'version':'stage7c1-matched-1','catalogue_version':d['catalogue_version'],
                'exercises':[{**{k:e[k] for k in fields if k in e},'options':d['options'][e['key']],
                    'routine_dose_envelope':d['dose_envelopes'][e['key']]['routine_upper'],
                    'history':history(ctx,e['key'])} for e in d['matched_catalogue']],
                'interpretation':'Demand/dose labels are retained engineering comparison/review rules, not measured physiology or professionally certified individual limits.'},
            'mechanical_derivations':'Python adds disclosed preparation based on actual prior order, independently times sessions, counts credits and reuses only supported exact-variant loads. It never changes chosen identities, working doses or order.',
            'calibration_progression':'Unknown loads stay unknown; no numerical load output or automatic progression. Existing calibration/exact-unit guards remain.'}
