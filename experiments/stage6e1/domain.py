"""Permitted choices derived before a provider call from unchanged C2 policy."""
from copy import deepcopy
import hashlib,json,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT/'backend'));sys.path.insert(0,str(ROOT))
from coaching.adapters.bootstrap import default_registry
from coaching.contracts import Request
from coaching.disciplines.hypertrophy_catalogue import candidates
from experiments.stage6c2.strategy import default,availability,validate
from experiments.stage6c2.calibration import history
from experiments.stage6c2.policy import purpose_requirements,MAJOR_LOWER,MAJOR_PUSH,MAJOR_PULL
from experiments.stage6d.contracts import SandboxError,fingerprint
from experiments.stage6c1.suitability import reduce_candidates

def verify_baseline():
    proof=json.loads(Path(__file__).with_name('frozen-baseline.json').read_text(encoding='utf-8'))
    for n,h in proof['sha256'].items():
        if hashlib.sha256((ROOT/n).read_bytes()).hexdigest()!=h:raise SandboxError('baseline_changed','Retained source/evidence changed: '+n)
    return proof

class Domain:
    def __init__(self,input_context):
        verify_baseline();self.input=deepcopy(input_context);module=default_registry().resolve('hypertrophy');request=Request('hypertrophy',deepcopy(input_context))
        concern=module.review_readiness(request,input_context.get('feedback',''))
        if concern:raise SandboxError('essential_information_required',str(concern))
        assessed=module.assess(request,{'schema_version':1,'objective':'build_muscle','priority':'primary','target_date':None,'parameters':{}})
        if assessed['status']!='ready':raise SandboxError('essential_information_required',str(assessed))
        self.context=module.constraints(request)
        if '_experimental_availability' in input_context:self.context['_experimental_availability']=deepcopy(input_context['_experimental_availability'])
        self.entries=candidates(self.context);self.base=default(self.context,self.entries);focus=self.base['focus'];self.times=availability(self.context)
        if focus['unsupported_detail']:raise SandboxError('unsupported_focus','Unsupported saved focus remains unresolved.')
        missing=[r for r in focus['regions'] if not any(r in e['primary'] for e in self.entries)]
        if missing:raise SandboxError('regional_catalogue_conflict','No represented direct regional option: '+','.join(missing))
        days=self.context['profile']['available_days']
        if not days or len(days)!=len(set(days)):raise SandboxError('invalid_context','Unique available days required.')
        self.construction_entries,self.reduction=reduce_candidates(self.entries,self.context,focus)
        self.families={f:[e['key'] for e in self.construction_entries if e['pattern']==f] for f in sorted({e['pattern'] for e in self.construction_entries})}
        self.exercise_options={f+':'+key:{'family':f,'exercise_key':key} for f,keys in self.families.items() for key in keys}
        patterns=set(self.families);self.purposes={};self.special={d:{} for d in days}
        histories={e['key']:history(self.context,e['key']) for e in self.entries}
        for day in days:
            allowed=[]
            for p in self.base['session_purposes'][day]:
                if not all(required&patterns for required in purpose_requirements(p,focus)):continue
                if p=='regional' and not patterns&(MAJOR_LOWER|MAJOR_PUSH|MAJOR_PULL):continue
                allowed.append(p)
            if not allowed:raise SandboxError('context_policy_conflict','No structurally represented purpose on '+day)
            self.purposes[day]=allowed
            if self.times[day]['hard_minutes']<=20 and len(days)>=3:
                for key,h in histories.items():
                    if key not in {e['key'] for e in self.construction_entries}:continue
                    if h['status']!='recent_exact' or not h['reference']:continue
                    item={'exercise_key':key,'purpose':'exact_variant_calibration','evidence_ref':h['reference']};token='cal-'+fingerprint({'day':day,**item})[:16]
                    # The same unchanged semantic guard must accept an offered option.
                    raw={k:deepcopy(v) for k,v in self.base.items() if k not in ('focus','authority')};raw['single_sessions']={day:item};raw['session_purposes'][day]=['calibration'];validate(raw,self.context,self.entries)
                    self.special[day][token]=item
        phase=self.context['workload_budget']['phase'];categories=[]
        if any(t['hard_minutes']<=35 for t in self.times.values()):categories.append('time')
        environment=self.context['body_details'].get('trainingEnvironment')
        if environment and environment!='full_gym':categories.append('equipment')
        if phase=='calibration' or any(self.special.values()):categories.append('calibration')
        if phase=='recovery':categories.append('recovery')
        self.review_categories=categories
        preferences=self.context.get('exercise_preferences') or self.context.get('review_report',{}).get('preferences',{})
        self.facts={'saved_objective':self.context['profile']['primary_goal'],'canonical_focus':deepcopy(focus),'canonical_priority_muscles':deepcopy(self.base['priority_muscles']),'phase':phase,'workload_budget':deepcopy(self.context['workload_budget']),'availability':deepcopy(self.times),'recovery_guard':self.base['recovery'],'recorded_exercise_preferences':deepcopy(preferences),'maintenance_semantics':'No separate maintenance classification/target is defined by this policy; C2 compatibility default stays empty.','eligible_exercise_keys':[e['key'] for e in self.entries],'supported_evidence_references':{k:h['reference'] for k,h in histories.items() if h['status']=='recent_exact' and h['reference']}}
        self.hash=fingerprint(self.snapshot())
    def snapshot(self):return {'input':self.input,'context':self.context,'entries':self.entries,'construction_entries':self.construction_entries,'reduction':self.reduction,'exercise_options':self.exercise_options,'base':self.base,'facts':self.facts,'purposes':self.purposes,'special':self.special,'families':self.families,'review_categories':self.review_categories,'times':self.times}
    def verify(self):
        verify_baseline()
        if fingerprint(self.snapshot())!=self.hash:raise SandboxError('domain_changed','Authoritative domain mutated after assessment.')
