"""Separate experimental coaching policy. Shared validators remain unchanged."""
from copy import deepcopy
from decimal import Decimal,InvalidOperation
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[2]
sys.path[:0]=[str(ROOT),str(ROOT/'backend')]
from experiments.stage6d.contracts import fingerprint
from experiments.stage7c1.authority import Authority as OriginalAuthority
from experiments.stage7c4.contracts import screening
from experiments.stage7c1.evidence import read,save,sha

OUT=ROOT/'.training-evaluation/stage8-simplified-hypertrophy'
VERSION='hypertrophy-simplified-experimental-8.1'
ORDER=('BALANCED','LOWER','REGIONAL','BEGINNER')

def preserve():
    b=read(OUT/'baseline.json')
    for group in ('sources','historical_evidence','journals'):
        for n,h in b[group].items():
            if sha((ROOT/n).read_bytes())!=h:raise ValueError('Historical bytes changed: '+n)
    return {k:len(b[k]) for k in ('sources','historical_evidence','journals')}

def duration(target,strict=None):
    if type(target) is not int or target<=0:raise ValueError('Positive whole preferred minutes required.')
    hard=Decimal(target)*Decimal('1.2')*60
    if strict is not None:
        if isinstance(strict,bool):raise ValueError('Invalid explicit maximum.')
        try:value=Decimal(str(strict))
        except InvalidOperation:raise ValueError('Invalid explicit maximum.') from None
        if not value.is_finite() or value<=0:raise ValueError('Invalid explicit maximum.')
        hard=min(hard,value*60)
    return {'preferred_minutes':target,'maximum_seconds':str(hard),'explicit_strict_minutes':strict,
        'mode':'owner-authorised synthetic Stage8 preferred-plus20pct scenario',
        'source':'Latest Stage8 instruction explicitly applies flexibility to new experimental profiles only; historical hard limits unchanged.',
        'no_minimum_duration':True,'target_is_not_maximum':True}

class Authority:
    def __init__(self,row,strict_limits=None):
        self.original=deepcopy(row);self.id=row['id'];self.base=OriginalAuthority(row['input'],row['schedule'],{'cap':None})
        # No historical input or base catalogue/target/ceiling is mutated.
        self.times={}
        for d in self.base.p['committed_days']:
            explicit=[v for v in (row['input'].get('session_time_limits',{}).get(d),(strict_limits or {}).get(d)) if v is not None]
            saved=row['input'].get('_experimental_availability',{}).get(d,{})
            if saved.get('mode') in ('hard','preferred') and saved.get('hard_minutes') is not None:explicit.append(saved['hard_minutes'])
            self.times[d]=duration(self.base.context['profile']['session_minutes'],min(explicit) if explicit else None)
        self.screen=screening(self.base.context,{'version':1,'status':'incomplete','source':'Frozen synthetic input contains no completed readiness-screen observation.','evidence_ref':'','reported_restrictions':''})
        from training_audit import starting_volume_caps
        self.safeguards={'group_maxima':{g:s['max_sets'] for g,s in self.base.context['workload_budget']['groups'].items()},
            'direct_muscle_maxima':starting_volume_caps(self.base.context),
            'meaning':'Existing versioned review ceilings/anchors, not proven biological safety thresholds. No new numerical limit; excess blocks this experimental candidate pending policy/athlete review.'}
        self.token=fingerprint(self.state())
    def state(self):return {'version':VERSION,'original':self.original,'base_authority':self.base.token,'times':self.times,'screening':self.screen,'safeguards':self.safeguards}
    def verify(self):
        self.base.verify()
        if fingerprint(self.state())!=self.token:raise ValueError('Trusted Stage8 authority changed.')
    def payload(self):
        self.verify();from resistance_policy import credits
        fields=('key','name','pattern','primary','supporting','equipment','role_options','angle','grip','execution_position','skill','stability','lumbar_demand','systemic_demand')
        return {'policy':VERSION,'authority_fingerprint':self.token,'catalogue_fingerprint':fingerprint(self.base.data['catalogue_contract']),
            'athlete':deepcopy(self.original['input']),'committed_days':self.base.p['committed_days'],'screening':self.screen,
            'new_experimental_duration_scenario':self.times,'mandatory_existing_workload_ceilings':self.safeguards,
            'duration_interpretation':'The retained profile weekly_minutes is the derived sum of preferred sessions, not an independently reported hard weekly limit in these frozen synthetic profiles. This NEW scenario explicitly permits per-session20percent flexibility; structured explicit day maxima remain binding. Historical hard-duration experiments are unchanged. Never infer such consent for an actual user.',
            'roadmap':self.base.data['roadmap'],'current_phase':self.base.context['workload_budget']['phase'],
            'catalogue':[dict({k:e[k] for k in fields if k in e},group_credits=credits(e['key'])) for e in self.base.data['matched_catalogue']],
            'accounting':'Primary muscle1.0/supporting0.5, reported separately; parent group counted once. Warmups excluded from working volume. Credits approximate stimulus, not physiological truth.',
            'numerical_representation':{'working_repeat':[1,30],'total_sets_per_exercise_maximum':30,'reps_min_and_max':[1,100],'rest_seconds':[0,3600],'rir':[0,10],
                'interpretation':'Existing data-representation bounds, not recommended doses; reps_min<=reps_max. No fixed tuple or routine per-exercise allocation ceiling. Numerical loads omitted and remain unknown.'},
            'guidance':'About10–20weekly sets is a broad discussion reference, not a per-group minimum or universal optimum. Adapt starting volume to experience, priorities, actual baseline, indirect work and unknown recovery. Three–four sets is a conventional starting choice, not a constraint; fewer or five–six may be appropriate. Rest sufficiently; do not add redundant work to fill time. Give priorities meaningful direct attention; supporting credits do not prove it.',
            'timing':'Python derives order-specific mechanical warmups; session_seconds adds300base seconds,60between exercises, reps_max*3 per repeated set, and rest except final set of each exercise. Includes preparation, excludes queues and uncertain setup/unilateral real-world effects. No minimum time or reward for more work.'}

def cases():
    rows=read(ROOT/'.training-evaluation/stage7c1-ai-led-benchmark/cohort.json')['profiles']
    return [Authority(next(r for r in rows if r['id']==slot)) for slot in ORDER]
