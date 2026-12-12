"""Real adapter path with recorded transport; never genuine AI generation."""
from .evidence import OUT, PREVIOUS, read, verify
from .manifest import Manifest, build, approval_template, authority, CAP, ORDER
from .requirements import validation_contract, request
from .ledger import Ledger, LIVE
from .adapter import dispatch
from experiments.stage7c1.pilot import RESERVE, cost, MODEL, OUTPUT
from experiments.stage6e.fixtures import RecordedClient, RecordedFactory
from experiments.stage6d.contracts import canonical, fingerprint
from copy import deepcopy
from datetime import datetime, timedelta, timezone
from unittest.mock import patch
from contextlib import ExitStack
import json, unittest, uuid


def usage(i=4000, o=500, reason=100, writes=0, ttl='ttl_30m_tokens'):
    return {'input_tokens': i, 'output_tokens': o, 'total_tokens': i+o,
            'input_tokens_details': {'cached_tokens': 0, 'cache_write_tokens': writes,
                                    'cache_write_tokens_details': {'ttl_30m_tokens': writes if ttl=='ttl_30m_tokens' else 0,
                                                                  'ttl_12h_tokens': writes if ttl=='ttl_12h_tokens' else 0}},
            'output_tokens_details': {'reasoning_tokens': reason}}


def envelope(slot='BALANCED', effort='low'):
    wire = read(PREVIOUS / 'B-final' / (slot + '.json'))['initial']['raw_response']
    return {'id': 'resp_transport_free_' + slot, 'model': MODEL, 'status': 'completed', 'error': None,
            'incomplete_details': None, 'reasoning': {'effort': effort}, 'max_output_tokens': OUTPUT,
            'service_tier': 'default', 'usage': usage(),
            'output': [{'type': 'reasoning', 'summary': []}, {'type': 'message', 'role': 'assistant',
                       'status': 'completed', 'content': [{'type': 'output_text', 'text': canonical(wire)}]}]}


class Base(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.low = build('low'); cls.medium = build('medium')
    def m(self, effort='low'): return Manifest(self.low if effort=='low' else self.medium)
    def grant(self, m, **changes):
        a = approval_template(m, offline=True)
        a.update(approved=True, approval_id='stage7c2-test-' + uuid.uuid4().hex,
                 owner_attestation='SYNTHETIC transport-free test only. No paid authority.',
                 expires_utc=(datetime.now(timezone.utc)+timedelta(hours=1)).isoformat())
        a.update(changes); return a
    def ledger(self): return Ledger(OUT / 'simulated-ledgers' / uuid.uuid4().hex, offline=True)
    def factory(self, value=None, **kw): return RecordedFactory(RecordedClient(value if value is not None else envelope(), **kw))


class RequirementTests(Base):
    def test_eight_requests_same_substantive_prompt(self):
        for l, m in zip(self.low['requests'], self.medium['requests']):
            left=deepcopy(l['prepared_request']); right=deepcopy(m['prepared_request'])
            self.assertEqual(left.pop('reasoning'), {'effort':'low'}); self.assertEqual(right.pop('reasoning'), {'effort':'medium'})
            self.assertEqual(left,right); self.assertNotEqual(l['request_sha256'],m['request_sha256'])
    def test_caps_inputs_and_controls_preserved(self):
        self.assertEqual([r['reference']['cap'] for r in self.low['requests']], [53,56,56,34])
        self.assertEqual([r['input'] for r in self.low['requests']], [r['input'] for r in read(PREVIOUS/'cohort.json')['profiles']])
        verify()
    def test_rules_authoritative_and_tuple_unchanged(self):
        from resistance_policy import credits, GROUPS
        from experiments.stage7b2 import policy
        from experiments.stage6c import optimizer as base
        for row in self.low['requests']:
            a=authority(row); v=validation_contract(a); p=json.loads(row['prepared_request']['input'])
            self.assertEqual(v['accounting']['parent_groups'],GROUPS)
            for g,s in a.context['workload_budget']['groups'].items():
                t=v['accounting']['targets'][g]; self.assertEqual(t['minimum_equivalent'],max(0,s['target_sets']-.5)); self.assertEqual(t['maximum_equivalent'],s['max_sets'])
                self.assertEqual(t['minimum_direct_days'],min(2,len(a.context['profile']['available_days'])) if s['priority'] else 0)
            for e in p['authoritative']['matched_domain']['exercises']:
                self.assertEqual(e['group_credits'],{g:c for g,c in credits(e['key']).items() if c})
                self.assertEqual(e['options'],[list(x) for x in base.prescription_options(next(x for x in a.data['matched_catalogue'] if x['key']==e['key']),a.context['workload_budget']['phase'])])
    def test_no_A_solution_or_duplicate_requested_totals(self):
        for row in self.low['requests']:
            p=json.loads(row['prepared_request']['input'])
            self.assertNotIn('compiled_A',canonical(p)); self.assertNotIn('workouts',canonical(p))
            props=row['prepared_request']['text']['format']['schema']['properties']
            self.assertNotIn('workload',props); self.assertNotIn('duration',props)
    def test_previous_requests_retained_new_identities(self):
        for row in self.low['requests']:
            self.assertNotEqual(row['measurement']['previous_request_sha256'],row['request_sha256'])
            self.assertEqual(row['request_sha256'],fingerprint(row['prepared_request']))
    def test_reference_cap_not_physiological(self):
        self.assertIn('comparison restriction',validation_contract(authority(self.low['requests'][0]))['accounting']['reference_cap_meaning'])
    def test_region_siblings_and_parent_not_cumulative(self):
        v=validation_contract(authority(self.low['requests'][2])); self.assertEqual(v['regional']['requested_regions'],['side_delts'])
        self.assertIn('strictly exceed',v['regional']['rule']); self.assertIn('Do not add',v['regional']['rule'])
    def test_warmup_and_timing_formula_against_actual_artifact(self):
        from experiments.stage7c1.independent import assess
        for row in self.low['requests']:
            a=authority(row); v=validation_contract(a); w=read(PREVIOUS/'B-final'/(row['slot']+'.json'))['initial']['raw_response']; judged=assess(a,w)
            for s in judged['block']['weeks'][0]['workouts']:
                if not s['exercises']: continue
                seconds=v['timing']['session_base_seconds']+v['timing']['between_exercise_seconds']*(len(s['exercises'])-1)
                for e in s['exercises']:
                    flat=[t for t in e['targets'] for _ in range(t['repeat'])]
                    seconds+=sum(t['reps_max']*v['timing']['seconds_per_rep']+(t['rest_seconds'] if j<len(flat)-1 else 0) for j,t in enumerate(flat))
                self.assertEqual(seconds/60,judged['actual_minutes'][s['day_name']])
    def test_output_budget_and_strict_configuration(self):
        for d in (self.low,self.medium):
            for row in d['requests']:
                r=row['prepared_request']; self.assertEqual(r['max_output_tokens'],25000); self.assertTrue(r['text']['format']['strict']); self.assertFalse(r['store']); self.assertEqual(r['tools'],[])
    def test_invalid_effort(self):
        with self.assertRaises(ValueError): build('high')


class AccountingTests(unittest.TestCase):
    def test_reviewed_reserve_unchanged(self): self.assertEqual(RESERVE,598125000)
    def test_known_30m_writes(self): self.assertEqual(cost(usage(writes=2000))['standard_usage_derived_nano'],700000)
    def test_known_12h_writes(self): self.assertEqual(cost(usage(writes=2000,ttl='ttl_12h_tokens'))['standard_usage_derived_nano'],950000)
    def test_reasoning_not_charged_twice(self): self.assertEqual(cost(usage(reason=400))['accounted_upper_nano'],cost(usage(reason=0))['accounted_upper_nano'])
    def test_zero_write_without_optional_ttl(self):
        u=usage(); del u['input_tokens_details']['cache_write_tokens_details']; self.assertGreater(cost(u)['accounted_upper_nano'],0)
    def test_unknown_ttl_rejected(self):
        u=usage(writes=1); u['input_tokens_details']['cache_write_tokens_details']={'ttl_1h_tokens':1}
        with self.assertRaises(ValueError): cost(u)
    def test_conflicting_usage_rejected(self):
        u=usage(); u['total_tokens']+=1
        with self.assertRaises(ValueError): cost(u)
    def test_reasoning_within_output(self):
        with self.assertRaises(ValueError): cost(usage(reason=501))
    def test_full_window_reservation_bound(self):
        u=usage(i=1050000,o=25000,writes=1050000,ttl='ttl_12h_tokens'); self.assertEqual(cost(u)['accounted_upper_nano'],RESERVE)


class AdapterTests(Base):
    def test_exact_dispatch_and_full_candidate_retention(self):
        m=self.m(); l=self.ledger(); f=self.factory()
        with l.claim(m,self.grant(m)) as s:
            r=dispatch(s,'BALANCED',factory=f)
            self.assertEqual(r['status'],'valid_pending_qualitative_review'); self.assertFalse(r['accepted'])
            self.assertEqual(f.client.calls,[m.row('BALANCED')['prepared_request']]); self.assertTrue(f.client.closed)
            self.assertEqual((s.folder/'BALANCED-response.raw').read_bytes(),json.dumps(envelope()).encode())
            events=[json.loads(b)['event'] for b in l.path.read_bytes().splitlines()]
            self.assertLess(events.index('reservation_fsynced_before_dispatch'),events.index('raw_response_retained_before_interpretation'))
            self.assertLess(events.index('raw_response_retained_before_interpretation'),events.index('validated_usage_reconciled'))
    def test_no_optimizer_or_constructor_on_live_path(self):
        m=self.m(); l=self.ledger()
        with patch('scipy.optimize.milp',side_effect=AssertionError('No optimiser')),patch('experiments.stage6c2.engine.optimise',side_effect=AssertionError('No optimiser')),patch('experiments.stage7b2.engine.construct',side_effect=AssertionError('No constructor')):
            with l.claim(m,self.grant(m)) as s: self.assertEqual(dispatch(s,'BALANCED',factory=self.factory())['status'],'valid_pending_qualitative_review')
    def test_candidate_rejection_then_next_initial(self):
        m=self.m(); l=self.ledger(); e=envelope(); w=json.loads(e['output'][1]['content'][0]['text']); w['sessions']['Monday']['exercises']=[]; e['output'][1]['content'][0]['text']=canonical(w)
        with l.claim(m,self.grant(m)) as s:
            self.assertEqual(dispatch(s,'BALANCED',factory=self.factory(e))['status'],'prescription_rejected')
            self.assertEqual(s.run['status'],'active'); self.assertTrue(s.run['requests'][0]['cost'])
            self.assertEqual(dispatch(s,'LOWER',factory=self.factory(envelope('LOWER')))['status'],'valid_pending_qualitative_review')
    def test_complete_all_four_serial_with_valid_reconciliation(self):
        m=self.m('medium'); l=self.ledger()
        with l.claim(m,self.grant(m)) as s:
            for slot in ORDER: dispatch(s,slot,factory=self.factory(envelope(slot,'medium')))
            self.assertEqual(s.run['status'],'complete_awaiting_review'); self.assertEqual(len(s.run['requests']),4)
    def stopped(self, change, *, raw=None, status=200, error=None):
        m=self.m(); l=self.ledger(); e=envelope(); change(e); f=self.factory(raw if raw is not None else e,status=status,error=error)
        with l.claim(m,self.grant(m)) as s:
            with self.assertRaises(BaseException): dispatch(s,'BALANCED',factory=f)
            self.assertEqual(s.run['status'],'stopped')
            with self.assertRaises(ValueError): dispatch(s,'LOWER',factory=self.factory(envelope('LOWER')))
            self.assertEqual(len(s.run['requests']),1)
        return l,s
    def test_provider_error_stops(self): self.stopped(lambda e:e.update(error={'code':'invalid_json_schema'}),status=400)
    def test_refusal_stops(self): self.stopped(lambda e:e['output'][1].update(content=[{'type':'refusal','refusal':'No'}]))
    def test_incomplete_stops(self): self.stopped(lambda e:e.update(status='incomplete',incomplete_details={'reason':'max_output_tokens'}))
    def test_ambiguous_envelope_stops(self): self.stopped(lambda e:None,raw=b'{"model":"x","model":"y"}')
    def test_malformed_prescription_stops(self): self.stopped(lambda e:e['output'][1]['content'][0].update(text='{"broken":'))
    def test_duplicate_prescription_json_stops(self): self.stopped(lambda e:e['output'][1]['content'][0].update(text='{"x":1,"x":2}'))
    def test_nonfinite_prescription_stops(self): self.stopped(lambda e:e['output'][1]['content'][0].update(text='{"x":NaN}'))
    def test_changed_provider_model_stops(self): self.stopped(lambda e:e.update(model='gpt-4o-mini'))
    def test_changed_provider_effort_stops(self): self.stopped(lambda e:e.update(reasoning={'effort':'medium'}))
    def test_changed_provider_output_allowance_stops(self): self.stopped(lambda e:e.update(max_output_tokens=900))
    def test_unknown_accounting_stops_keeps_reserve(self):
        l,s=self.stopped(lambda e:e['usage']['input_tokens_details'].update(unknown_billable=1))
        self.assertEqual(s.run['requests'][0]['accounted_nano'],RESERVE)
    def test_api_exception_raw_retained(self):
        class HTTPFailure(Exception): pass
        from types import SimpleNamespace
        err=HTTPFailure(); err.response=SimpleNamespace(content=b'{"error":{"code":"rate_limit"}}')
        l,s=self.stopped(lambda e:None,error=err); self.assertTrue((s.folder/'BALANCED-response.raw').exists())
    def test_interruption_stops_keeps_reserve(self):
        l,s=self.stopped(lambda e:None,error=KeyboardInterrupt()); self.assertEqual(s.run['requests'][0]['accounted_nano'],RESERVE)
    def test_authority_response_mismatch_stops(self):
        def change(e):
            w=json.loads(e['output'][1]['content'][0]['text']); w['authority_fingerprint']='f'*64; e['output'][1]['content'][0]['text']=canonical(w)
        self.stopped(change)
    def test_catalogue_response_mismatch_stops(self):
        def change(e):
            w=json.loads(e['output'][1]['content'][0]['text']); w['catalogue_fingerprint']='f'*64; e['output'][1]['content'][0]['text']=canonical(w)
        self.stopped(change)
    def test_unexpected_assessment_stops(self):
        with patch('experiments.stage7c2.adapter.assess',side_effect=RuntimeError('Unexpected')): self.stopped(lambda e:None)
    def test_offline_factory_cannot_be_live_factory(self):
        m=self.m(); l=self.ledger()
        with l.claim(m,self.grant(m)) as s:
            with self.assertRaises(ValueError): dispatch(s,'BALANCED',factory=lambda:None)
            self.assertEqual(s.run['requests'],[]); self.assertEqual(s.run['status'],'stopped')
    def test_no_sdk_before_claim(self):
        with patch('openai.OpenAI.__init__',side_effect=AssertionError('No SDK')):
            m=self.m(); l=self.ledger()
            with self.assertRaises(ValueError): l.claim(m,approval_template(m))
    def test_sdk_retry_configuration_rejected(self):
        m=self.m(); l=self.ledger(); f=self.factory(); f.client.max_retries=1
        with l.claim(m,self.grant(m)) as s:
            with self.assertRaises(ValueError): dispatch(s,'BALANCED',factory=f)
            self.assertEqual(s.run['status'],'stopped'); self.assertEqual(f.client.calls,[])
    def test_existing_contextual_and_shared_rejection_is_not_clean_success(self):
        m=self.m(); l=self.ledger()
        from experiments.stage7c1.independent import assess as actual
        def concern(a,raw):
            r=actual(a,raw)
            r.update(status='valid_unresolved_qualitative_concerns',shared_strict_pass=False,shared_strict_rejection='Synthetic contextual review diagnostic',diagnostics=[{'category':'contextual_material_concern','reason':'Recorded transport propagation test, not an actual coaching finding.'}])
            return r
        with patch('experiments.stage7c2.adapter.assess',side_effect=concern):
            with l.claim(m,self.grant(m)) as s:
                r=dispatch(s,'BALANCED',factory=self.factory())
                self.assertEqual(r['status'],'valid_unresolved_qualitative_concerns'); self.assertFalse(r['shared_strict_pass']); self.assertFalse(r['accepted'])
                self.assertEqual(s.run['status'],'active')
                self.assertEqual(read(s.folder/'BALANCED-result.json')['shared_strict_rejection'],'Synthetic contextual review diagnostic')
    def test_recorded_historical_envelope_compatibility_only(self):
        from .evidence import ROOT, sha
        from experiments.stage6e2.adapter import decode_envelope,response_text
        b=(ROOT/'docs/fixtures/stage6e3-low-live-2026-12-11/raw-response.json').read_bytes()
        self.assertEqual(sha(b),'23f021089cc7e8f1748c1734a32db4ea891884918fb46606bffcdd03ebb55fc5')
        v=decode_envelope(b); self.assertEqual(v['reasoning']['effort'],'low'); self.assertEqual(v['max_output_tokens'],25000)
        self.assertEqual(cost(v['usage'])['standard_usage_derived_nano'],553050); self.assertTrue(response_text(v))
    def test_revision_attempt_scope_stops(self):
        m=self.m(); l=self.ledger(); f=self.factory()
        with l.claim(m,self.grant(m)) as s:
            with self.assertRaises(ValueError): dispatch(s,'BALANCED',factory=f,operation='revision')
            self.assertEqual(s.run['status'],'stopped'); f.assert_not_called()


class LedgerTests(Base):
    def test_ungranted_approval_denied(self):
        m=self.m()
        with self.assertRaises(ValueError): self.ledger().claim(m,approval_template(m,offline=True))
    def test_live_key_missing_does_not_consume(self):
        m=self.m(); l=Ledger(); a=self.grant(m,mode='live')
        with self.assertRaises(ValueError): l.claim(m,a,key_available=False)
        self.assertFalse(LIVE.exists())
    def test_no_alternative_live_directory(self):
        with self.assertRaises(ValueError): Ledger(OUT/'other-live')
    def test_historical_approval_denied(self):
        m=self.m()
        with self.assertRaises(ValueError): self.ledger().claim(m,self.grant(m,approval_id='stage6e2-old-approval'))
    def test_oversized_cap_denied(self):
        m=self.m()
        with self.assertRaises(ValueError): self.ledger().claim(m,self.grant(m,cap_nano=CAP+1))
    def test_wrong_operation_grant_denied(self):
        m=self.m()
        with self.assertRaises(ValueError): self.ledger().claim(m,self.grant(m,operation='revision'))
    def test_wrong_effort_grant_denied(self):
        m=self.m()
        with self.assertRaises(ValueError): self.ledger().claim(m,self.grant(m,effort='medium'))
    def test_same_scope_cannot_reuse_alias(self):
        m=self.m(); l=self.ledger()
        with l.claim(m,self.grant(m)): pass
        with self.assertRaises(ValueError): l.claim(m,self.grant(m))
    def test_duplicate_slot_stops_before_transport(self):
        m=self.m(); l=self.ledger(); f=self.factory()
        with l.claim(m,self.grant(m)) as s:
            dispatch(s,'BALANCED',factory=self.factory())
            with self.assertRaises(ValueError): dispatch(s,'BALANCED',factory=f)
            self.assertEqual(s.run['status'],'stopped'); f.assert_not_called()
    def test_order_violation_stops(self):
        m=self.m(); l=self.ledger(); f=self.factory(envelope('LOWER'))
        with l.claim(m,self.grant(m)) as s:
            with self.assertRaises(ValueError): dispatch(s,'LOWER',factory=f)
            self.assertEqual(s.run['status'],'stopped'); f.assert_not_called()
    def test_budget_first_request_not_dispatched(self):
        m=self.m(); l=self.ledger(); f=self.factory()
        with l.claim(m,self.grant(m,cap_nano=RESERVE-1)) as s:
            with self.assertRaises(ValueError): dispatch(s,'BALANCED',factory=f)
            self.assertEqual(s.run['status'],'budget_stop'); self.assertEqual(s.run['requests'],[]); f.assert_not_called()
    def test_cost_cap_precedes_four_slot_completion(self):
        m=self.m(); l=self.ledger(); e=envelope(); e['usage']=usage(i=1050000,o=25000,writes=1050000,ttl='ttl_12h_tokens')
        with l.claim(m,self.grant(m)) as s:
            dispatch(s,'BALANCED',factory=self.factory(e)); f=self.factory(envelope('LOWER'))
            with self.assertRaises(ValueError): dispatch(s,'LOWER',factory=f)
            self.assertEqual(s.run['status'],'budget_stop'); self.assertEqual(len(s.run['requests']),1); f.assert_not_called()
    def test_unreconciled_reserve_cannot_be_released(self):
        m=self.m(); l=self.ledger()
        with l.claim(m,self.grant(m)) as s:
            s.reserve('BALANCED')
            with self.assertRaises(ValueError): s.completed(s.run['requests'][0],{'status':'prescription_rejected'})
            self.assertEqual(s.run['requests'][0]['accounted_nano'],RESERVE)
    def test_reconciliation_twice_denied(self):
        m=self.m(); l=self.ledger()
        with l.claim(m,self.grant(m)) as s:
            r=s.reserve('BALANCED'); s.reconcile(r,usage())
            with self.assertRaises(ValueError): s.reconcile(r,usage())
    def test_crashed_scope_recovery_never_resumes(self):
        m=self.m(); l=self.ledger(); s=l.claim(m,self.grant(m)); s.reserve('BALANCED'); s.closed=True; s.lock.close()
        with self.assertRaises(ValueError): l.claim(m,self.grant(m))
        state=l.recover(); self.assertEqual(next(iter(state['runs'].values()))['status'],'interrupted')
        self.assertEqual(next(iter(state['runs'].values()))['requests'][0]['accounted_nano'],RESERVE)
        with self.assertRaises(ValueError): l.claim(m,self.grant(m))
    def test_torn_journal_denied(self):
        m=self.m(); l=self.ledger()
        with l.claim(m,self.grant(m)): pass
        with l.path.open('ab') as f:f.write(b'{"partial":')
        with self.assertRaises(ValueError): l.load()
    def test_changed_manifest_identity_denied(self):
        m=self.m(); m.data['requests'][0]['prepared_request']['max_output_tokens']=900
        with self.assertRaises(ValueError): m.verify()
    def test_changed_source_denied(self):
        m=self.m()
        with patch('experiments.stage7c2.manifest.sources',return_value={}):
            with self.assertRaises(ValueError): m.verify()
    def test_changed_frozen_authority_denied(self):
        d=deepcopy(self.low); d['requests'][0]['authority_sha256']='f'*64
        with self.assertRaises(ValueError): Manifest(d)
    def test_changed_catalogue_identity_denied(self):
        d=deepcopy(self.low); d['requests'][0]['catalogue_sha256']='f'*64
        with self.assertRaises(ValueError): Manifest(d)
    def test_changed_numeric_domain_denied(self):
        d=deepcopy(self.low); p=json.loads(d['requests'][0]['prepared_request']['input']); p['authoritative']['matched_domain']['exercises'][0]['options']=[[1,1,1,1]]
        d['requests'][0]['prepared_request']['input']=canonical(p)
        with self.assertRaises(ValueError): Manifest(d)
    def test_approval_state_mutation_denied(self):
        m=self.m(); l=self.ledger()
        with l.claim(m,self.grant(m)) as s:
            s.run['approval']['cap_nano']+=1
            with self.assertRaises(ValueError): s.active()
    def test_historical_evidence_unchanged(self): verify()


if __name__=='__main__': unittest.main()
