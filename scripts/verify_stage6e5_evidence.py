"""Post-run evidence consistency checks. No live calls, repairs or new solves.

Separate from the unchanged historical accounting suite: its whole-private-file
assertion is retained as a failure, not weakened to make a later run look green.
"""
from pathlib import Path
from contextlib import ExitStack
from unittest.mock import patch
from decimal import Decimal, ROUND_CEILING
import json, sys, unittest
ROOT=Path(__file__).resolve().parents[1];sys.path[:0]=[str(ROOT),str(ROOT/'backend'),str(ROOT/'scripts')]
from stage6e5_operator import read, sha, verify, history_check, OUT as OP, OLD, IDENTITY
from experiments.stage6e2.adapter import decode_envelope, response_text
from experiments.stage6e2.schedule import plan, compile_for_plan
from experiments.stage6d.contracts import fingerprint
from experiments.stage6e2.ledger import LIVE_ROOT
from export_stage6e5 import render
OUT=ROOT/'docs/fixtures/stage6e5-low-live-2026-12-11'

class EvidenceChecks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.m=verify();cls.proof=read(OP/'preflight.json');cls.state,_,_=history_check(cls.proof)
        cls.execution=cls.state['runs'][IDENTITY];cls.rows=read(OUT/'slot-outcomes.json')
    def test_frozen_source_environment_manifest(self):self.m.verify()
    def test_new_consumed_single_use_authority(self):
        self.assertNotEqual(IDENTITY,OLD);self.assertEqual(self.execution['status'],'complete_awaiting_review')
        self.assertEqual(self.execution['approval'],read(OUT/'operator-owner-approval.GRANTED.json'))
        self.assertEqual(self.execution['approval']['cap_nano'],500000000)
    def test_original_events_and_every_later_state_preserve_old_run(self):
        prefix=(OUT/'operator-original-journal-prefix.jsonl').read_bytes()
        self.assertEqual(sha(prefix),self.proof['original_journal_sha256'])
        self.assertTrue((LIVE_ROOT/'ledger.jsonl').read_bytes().startswith(prefix))
        for b in (LIVE_ROOT/'ledger.jsonl').read_bytes()[len(prefix):].splitlines():
            self.assertEqual(json.loads(b)['state']['runs'][OLD],self.proof['old_run_state'])
        self.assertEqual(self.state['runs'][OLD]['requests'][0]['accounted_nano'],309375000)
    def test_exact_eight_serial_initial_requests(self):
        self.assertEqual([r['slot'] for r in self.execution['requests']],[r['slot'] for r in self.m.data['requests']])
        self.assertEqual(len(self.execution['requests']),8)
        self.assertTrue(all(r['status']=='completed' for r in self.execution['requests']))
    def test_requests_and_raw_envelopes(self):
        for row,paid in zip(self.m.data['requests'],self.execution['requests']):
            slot=row['slot'];self.assertEqual(read(OUT/(slot+'-request.json')),row['prepared_request'])
            raw=(OUT/(slot+'-response.raw')).read_bytes();self.assertEqual(sha(raw),paid['raw_sha256'])
            r=decode_envelope(raw);self.assertEqual(r['model'],'gpt-6-luna');self.assertEqual(r['status'],'completed')
            self.assertEqual(row['prepared_request']['reasoning'],{'effort':'low'})
            self.assertEqual(row['prepared_request']['max_output_tokens'],25000)
    def test_raw_strategy_recompiles_exactly_without_solve(self):
        for row in self.m.data['requests']:
            slot=row['slot'];r=decode_envelope((OUT/(slot+'-response.raw')).read_bytes())
            self.assertEqual(compile_for_plan(plan(row['athlete'],row['schedule']),response_text(r)),read(OUT/(slot+'-compiled.json')))
    def test_independent_decimal_cost_and_cap(self):
        for r in self.execution['requests']:
            u=r['reported_usage'];i=u['input_tokens'];c=u['input_tokens_details']['cached_tokens'];w=u['input_tokens_details']['cache_write_tokens'];o=u['output_tokens']
            v=(Decimal(i-c-w)*Decimal('.10')+Decimal(c)*Decimal('.01')+Decimal(w)*Decimal('.125')+Decimal(o)*Decimal('.50'))*1000
            self.assertEqual(int(v),r['cost']['standard_usage_derived_nano'])
            self.assertEqual(int((v*Decimal('1.1')).to_integral_value(rounding=ROUND_CEILING)),r['accounted_nano'])
            self.assertLessEqual(u['output_tokens_details']['reasoning_tokens'],o)
        self.assertEqual(sum(r['cost']['standard_usage_derived_nano'] for r in self.execution['requests']),3713470)
        self.assertEqual(sum(r['accounted_nano'] for r in self.execution['requests']),4084818)
        self.assertLessEqual(sum(r['accounted_nano'] for r in self.execution['requests']),500000000)
    def test_all_programmes_independent_quality_and_commitments(self):
        for row in self.m.data['requests']:
            r=read(OUT/(row['slot']+'-result.json'));self.assertEqual(r['status'],'awaiting_qualitative_review')
            self.assertTrue(r['independent_revalidation']['independent_valid']);self.assertEqual(r['independent_revalidation']['quality']['issues'],[])
            c=r['construction'];days={d for d,s in c['raw']['workouts'].items() if s['exercises']}
            self.assertEqual(days,set(row['schedule']['selected_days']))
            for d in days:self.assertLessEqual(c['actual_minutes'][d],r['scheduled_compilation']['compiled']['authoritative_facts']['availability'][d]['hard_minutes'])
    def test_matched_baseline_input_and_domain_identities(self):
        b=read(OUT/'matched-authored-baselines.json')
        for row in self.m.data['requests']:
            c=read(OUT/(row['slot']+'-compiled.json'))['compiled'];base=b[row['slot'].split('-r')[0]]['compiled_strategy']
            self.assertEqual(c['input_sha256'],base['input_sha256']);self.assertEqual(c['domain_sha256'],base['domain_sha256'])
            self.assertEqual(c['authoritative_facts']['workload_budget'],base['authoritative_facts']['workload_budget'])
    def test_full_rendered_prescriptions_match_typed_sets(self):
        for row in self.m.data['requests']:
            s=row['slot'];r=read(OUT/(s+'-result.json'));c=r['construction']
            self.assertEqual((OUT/'programmes'/(s+'.md')).read_text(encoding='utf-8'),render(c,s+' complete live programme',r['scheduled_compilation']['compiled']['authoritative_facts']['availability'],'Live initial AI strategy through frozen deterministic constructor'))
    def test_neutral_packets_unassessed_and_complete(self):
        mapping=read(OUT/'neutral-mapping.json');self.assertEqual(len(mapping),8)
        for k,s in mapping.items():
            n=read(OUT/'neutral'/(k+'.json'));r=read(OUT/(s+'-result.json'))
            self.assertEqual(n['programme'],r['construction']['block']);self.assertFalse(n['assessment_complete'])
            self.assertIsNone(n['qualified_reviewer']);self.assertTrue(all(x is None for x in n['review_fields'].values()))
    def test_gate_and_publication_unchanged(self):
        for row in self.m.data['requests']:
            r=read(OUT/(row['slot']+'-result.json'))
            self.assertFalse(r['accepted']);self.assertFalse(r['ready_for_acceptance']);self.assertIsNone(r['publication'])
        self.assertEqual(read(OUT/'summary.json')['gate'],'CLOSED')

def forbidden(*a,**k):raise AssertionError('Evidence verification forbids SDK/network/DB/solve')
if __name__=='__main__':
    with ExitStack() as g:
        for target in ('openai.OpenAI.__init__','socket.socket.connect','socket.socket.connect_ex','sqlite3.connect','experiments.stage6c2.engine.optimise'):g.enter_context(patch(target,side_effect=forbidden))
        result=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(EvidenceChecks))
    raise SystemExit(0 if result.wasSuccessful() else 1)
