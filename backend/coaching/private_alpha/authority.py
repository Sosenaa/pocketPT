"""Caller-owned actual assessment adapter to the frozen Stage8.4 policy.

No proposal/generation/optimisation. Catalogue derivation is independent of imports.
"""
from copy import deepcopy
from decimal import Decimal
from pathlib import Path
from types import SimpleNamespace
import hashlib,json
from coaching.adapters.bootstrap import default_registry
from coaching.contracts import Request
from coaching.capabilities import eligible as capability_eligible
from training_audit import starting_volume_caps
from . import catalogue,strategy
from .wire import fingerprint
from .timing import duration
from .purposes import purpose_requirements
from .focus import parse_focus
from .screening_contract import screening
from .frozen import VERSION,schema

POLICY='pocketpt.private-alpha.stage84.v1'
RESISTANCE_GOALS = ('hypertrophy', 'strength', 'maintenance', 'mixed')


def supports_profile(profile):
    return profile.get('sport') == 'resistance' and profile.get('primary_goal') in RESISTANCE_GOALS


def programme_supported(profile):
    from training_coach import SPORTS, GOALS
    return supports_profile(profile) or (profile.get('sport') in SPORTS and profile['sport'] != 'resistance'
        and profile.get('primary_goal') in GOALS and profile['primary_goal'] not in ('strength', 'hypertrophy'))

def eligible_catalogue(ctx):
    preferences=ctx.get('exercise_preferences') or ctx.get('review_report',{}).get('preferences',{})
    avoided=set(preferences.get('avoid',[]))
    return sorted((catalogue.enrich(e,catalogue.ALIGNED) for e in capability_eligible(ctx) if e['key'] not in avoided),key=lambda e:e['key'])

def full_contract(ctx,entries):
    contract=catalogue.contract(ctx,catalogue.ALIGNED)
    contract.update(entries_sha256=fingerprint(entries),selection='all_eligible_except_explicit_avoids')
    return contract

def verify_frozen():
    root=Path(__file__).parent
    inventory=json.loads((root/'frozen_provenance.json').read_text(encoding='utf-8'))
    for name,digest in inventory['runtime_sha256'].items():
        if Path(name).name!=name or hashlib.sha256((root/name).read_bytes()).hexdigest()!=digest:
            raise ValueError('Frozen experimental policy source changed; review a new version before importing.')

class Authority:
    def __init__(self,input_context,roadmap,screen,*,flexibility=False,full_catalogue=False,initial_contract=False):
        verify_frozen();self.input=deepcopy(input_context)
        profile = input_context['profile']
        if not supports_profile(profile) or (not initial_contract and profile['primary_goal'] != 'hypertrophy'):
            raise ValueError('Choose a supported resistance training goal.')
        if profile['primary_goal'] == 'hypertrophy':
            module=default_registry().resolve('hypertrophy')
            ctx=module.constraints(Request('hypertrophy',deepcopy(input_context)))
        else:
            from training_audit import planning_context
            ctx=planning_context(deepcopy(input_context))
        domain=None if initial_contract else strategy.default(ctx,catalogue.historical.candidates(ctx))
        focus=parse_focus(ctx['profile'].get('specific_focus','') if profile['primary_goal']=='hypertrophy' else '') if initial_contract else domain['focus']
        if focus['unsupported_detail'] and not initial_contract:raise ValueError('The requested regional detail requires review: '+str(focus['unsupported_detail']))
        # Retain the sealed historical catalogue for old candidates and replays.
        # Current initial generation applies eligibility and explicit avoids only.
        self.full_catalogue=full_catalogue
        entries=eligible_catalogue(ctx) if full_catalogue else catalogue.pool(ctx,focus,catalogue.ALIGNED)[0]
        patterns={e['pattern'] for e in entries} if not initial_contract else set()
        purposes=({} if initial_contract else {d:[p for p in domain['session_purposes'][d] if all(required & patterns for required in purpose_requirements(p,focus))]
                  for d in ctx['profile']['available_days']})
        if not initial_contract and any(not p for p in purposes.values()):raise ValueError('Equipment does not represent the selected session purposes.')
        data={'matched_catalogue':entries,'catalogue_contract':full_contract(ctx,entries) if full_catalogue else catalogue.contract(ctx,catalogue.ALIGNED),
              'purposes':purposes,'roadmap':deepcopy(roadmap)}
        self.base=SimpleNamespace(context=ctx,data=data,p={'domain':SimpleNamespace(base={'focus':focus})})
        self.initial_contract=initial_contract
        self._base_hash=fingerprint({'context':ctx,'data':data})
        self.base.verify=self.verify_base
        self.times={}
        for day in ctx['profile']['available_days']:
            explicit=ctx.get('session_time_limits',{}).get(day)
            saved=ctx['profile'].get('session_minutes')
            if not flexibility and saved is not None:
                explicit=min(explicit,saved) if explicit is not None else saved
            if initial_contract and saved is None:
                timing={'explicit_strict_minutes':explicit,
                    'maximum_seconds':str(Decimal(str(explicit))*60) if explicit is not None else None}
            else:
                timing=duration(saved,explicit)
                if initial_contract:
                    # Match the sealed authority of candidates generated from old assessments.
                    timing.update(maximum_seconds=str(Decimal(str(explicit))*60) if explicit is not None else None,
                        mode='explicit_athlete_maximum' if explicit is not None else 'preferred_duration_advisory',
                        source='Saved assessment; only explicit maximum or refusal of flexibility is mandatory.')
            self.times[day]=timing
        self.screen=screening(ctx,screen)
        self.safeguards={'group_maxima':{g:s['max_sets'] for g,s in ctx['workload_budget']['groups'].items()},
            'direct_muscle_maxima':starting_volume_caps(ctx)}
        self.token=fingerprint(self.state())
    def verify_base(self):
        if self._base_hash!=fingerprint({'context':self.base.context,'data':self.base.data}):raise ValueError('Athlete authority changed.')
        if self.full_catalogue:
            expected=eligible_catalogue(self.base.context)
            if self.base.data['matched_catalogue']!=expected or self.base.data['catalogue_contract']!=full_contract(self.base.context,expected):
                raise ValueError('Eligible catalogue changed.')
        else:catalogue.verify(self.base.context,catalogue.ALIGNED,self.base.data['catalogue_contract'])
    def state(self):
        state={'adapter':POLICY,'policy':VERSION,'input':self.input,'base':self._base_hash,'times':self.times,'screen':self.screen,'safeguards':self.safeguards}
        if self.initial_contract:state['initial_contract']='initial-prescription.3'
        return state
    def verify(self):
        self.verify_base()
        if fingerprint(self.state())!=self.token:raise ValueError('Caller-owned alpha authority changed.')
    def export(self):
        self.verify()
        return {'policy_version':POLICY,'assessment':deepcopy(self.input),'authority_fingerprint':self.token,
            'catalogue_fingerprint':fingerprint(self.base.data['catalogue_contract']),
            'catalogue':deepcopy(self.base.data['matched_catalogue']),'schema':schema(self),
            'times':self.times,'screening':self.screen,'coaching_brief':Path(__file__).with_name('coaching_brief.txt').read_text(encoding='utf-8'),
            'generation_enabled':False,'automatic_progression':False}

def units_for(key):
    from exercise_catalogue import BY_KEY
    gear=set(BY_KEY[key]['equipment'])
    if key=='assisted_pull_up':return ('kg_assistance',)
    # Apparatus supports the movement; it does not make bodyweight a stack/barbell
    # load. Canonical variants retain their own measured loading convention.
    if key in {'push_up','incline_push_up','pike_push_up','close_grip_push_up',
               'pull_up','chin_up','inverted_row','hanging_leg_raise',
               'bodyweight_squat','split_squat','glute_bridge','sliding_leg_curl',
               'standing_calf_raise','reverse_crunch','dead_bug'}:
        return ('bodyweight','kg_added')
    if 'band' in gear:return ('band_setup',)
    if 'dumbbells' in gear:return ('kg_per_hand','kg_total')
    if not gear:return ('bodyweight','kg_added')
    if 'cable' in gear or any('machine' in g for g in gear):return ('kg_stack','kg_total')
    return ('kg_total',)
