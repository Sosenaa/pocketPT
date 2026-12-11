"""Evidence-only post-run verification, no transport, DB, new solve or acceptance."""
from pathlib import Path
from contextlib import ExitStack
from unittest.mock import patch
from decimal import Decimal,ROUND_CEILING
import ast,json,sys,unittest
ROOT=Path(__file__).resolve().parents[1];sys.path[:0]=[str(ROOT),str(ROOT/'backend'),str(ROOT/'scripts')]
from stage6e6_operator import OUT as OP,PREP,IDENTITY,read,history_check,verify_medium,sha
from experiments.stage6e2.manifest import Manifest
from experiments.stage6e2.adapter import decode_envelope,response_text
from experiments.stage6e2.schedule import plan,compile_for_plan
from experiments.stage6e6.ledger_test_support import assert_retained_history
from export_stage6e5 import render
OUT=ROOT/'docs/fixtures/stage6e6-medium-live-2026-12-11'
LOW=ROOT/'docs/fixtures/stage6e5-low-live-2026-12-11'

class EvidenceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.m=Manifest(read(OUT/'manifest.json'));verify_medium(cls.m)
        cls.state,_,_=history_check(read(OP/'preflight.json'));cls.execution=cls.state['runs'][IDENTITY]
        cls.rows=read(OUT/'slot-outcomes.json');cls.summary=read(OUT/'summary.json')
    def test_manifest_source_and_environment(self):self.m.verify()
    def test_approval_unique_closed_and_cap(self):
        self.assertNotEqual(self.execution['status'],'active');self.assertEqual(self.execution['approval'],read(OUT/'operator-owner-approval.GRANTED.json'))
        self.assertEqual(self.execution['approval']['cap_nano'],500000000)
        self.assertLessEqual(sum(r['accounted_nano'] for r in self.execution['requests']),500000000)
        self.assertNotIn(IDENTITY,read(OP/'preflight.json')['historic_state']['runs'])
    def test_unchanged_historical_ledgers_and_low_files(self):self.assertTrue(assert_retained_history());history_check(read(OP/'preflight.json'))
    def test_only_reasoning_request_difference(self):
        low=read(LOW/'manifest.json')
        for a,b in zip(self.m.data['requests'],low['requests']):
            self.assertEqual(a['athlete'],b['athlete']);self.assertEqual(a['schedule'],b['schedule'])
            x=dict(a['prepared_request']);y=dict(b['prepared_request'])
            self.assertEqual(x.pop('reasoning'),{'effort':'medium'});self.assertEqual(y.pop('reasoning'),{'effort':'low'});self.assertEqual(x,y)
    def test_initial_slots_are_exact_order_prefix(self):
        self.assertEqual([r['slot'] for r in self.execution['requests']],[r['slot'] for r in self.m.data['requests']][:len(self.execution['requests'])])
        self.assertLessEqual(len(self.execution['requests']),8)
    def test_exact_requests_and_provider_raw_hashes(self):
        for paid,row in zip(self.execution['requests'],self.m.data['requests']):
            s=paid['slot'];self.assertEqual(read(OUT/(s+'-request.json')),row['prepared_request'])
            if 'raw_sha256' in paid:self.assertEqual(sha((OUT/(s+'-response.raw')).read_bytes()),paid['raw_sha256'])
    def test_decimal_accounting_and_reasoning_not_double_counted(self):
        for paid in self.execution['requests']:
            if 'cost' not in paid:self.assertEqual(paid['accounted_nano'],309375000);continue
            u=paid['reported_usage'];i=u['input_tokens'];c=u['input_tokens_details']['cached_tokens'];w=u['input_tokens_details']['cache_write_tokens'];o=u['output_tokens']
            self.assertLessEqual(i,272000);v=(Decimal(i-c-w)*Decimal('.10')+Decimal(c)*Decimal('.01')+Decimal(w)*Decimal('.125')+Decimal(o)*Decimal('.50'))*1000
            self.assertEqual(int(v),paid['cost']['standard_usage_derived_nano'])
            self.assertEqual(int((v*Decimal('1.1')).to_integral_value(rounding=ROUND_CEILING)),paid['accounted_nano'])
            self.assertLessEqual(u['output_tokens_details']['reasoning_tokens'],o)
    def test_compiled_responses_reproduce_without_solve(self):
        for row in self.m.data['requests']:
            s=row['slot'];p=OUT/(s+'-compiled.json')
            if p.exists():self.assertEqual(compile_for_plan(plan(row['athlete'],row['schedule']),response_text(decode_envelope((OUT/(s+'-response.raw')).read_bytes()))),read(p))
    def test_successful_results_have_exact_independent_checks(self):
        for f in OUT.glob('*-result.json'):
            r=read(f)
            if r['status']=='awaiting_qualitative_review':
                self.assertTrue(r['independent_revalidation']['independent_valid']);self.assertEqual(r['independent_revalidation']['quality']['issues'],[])
                c=r['construction'];expected=r['scheduled_compilation']['schedule']['selected_days']
                self.assertEqual({d for d,s in c['raw']['workouts'].items() if s['exercises']},set(expected))
                for d in expected:self.assertLessEqual(c['actual_minutes'][d],r['scheduled_compilation']['compiled']['authoritative_facts']['availability'][d]['hard_minutes'])
    def test_complete_programme_rendering(self):
        for f in (OUT/'programmes').glob('*.md'):
            s=f.stem;r=read(OUT/(s+'-result.json'));c=r['construction']
            self.assertEqual(f.read_text(encoding='utf-8'),render(c,s+' complete Medium programme',r['scheduled_compilation']['compiled']['authoritative_facts']['availability'],'Live initial strategy through frozen deterministic constructor; qualitative review pending'))
    def test_matched_neutral_variants_unassessed(self):
        mapping=read(OUT/'neutral-mapping.json')
        for identifier,pair in mapping.items():
            for label,item in pair.items():
                n=read(OUT/'neutral'/identifier/(label+'.json'));src=OUT if item['source']=='medium' else LOW
                self.assertEqual(n['programme'],read(src/(item['slot']+'-result.json'))['construction']['block'])
                self.assertFalse(n['assessment_complete']);self.assertIsNone(n['qualified_reviewer'])
                self.assertTrue(all(v is None for v in n['review_fields'].values()))
                self.assertTrue(not {'model','effort','slot','source'}&set(n))
    def test_test_only_method_change_and_no_gate_opening(self):
        original=ast.parse((PREP/'original-test_accounting.py.txt').read_text());current=ast.parse((ROOT/'experiments/stage6e4/test_accounting.py').read_text())
        for tree in (original,current):
            for c in tree.body:
                if isinstance(c,ast.ClassDef) and c.name=='AccountingTests':c.body=[x for x in c.body if not isinstance(x,ast.FunctionDef) or x.name!='test_historical_journal_unchanged']
        self.assertEqual(ast.dump(original),ast.dump(current));self.assertEqual(self.summary['gate'],'CLOSED')
        for f in OUT.glob('*-result.json'):
            r=read(f);self.assertFalse(r['accepted']);self.assertFalse(r['ready_for_acceptance']);self.assertIsNone(r['publication'])

def forbidden(*a,**k):raise AssertionError('No SDK/network/DB/solve in evidence verification')
if __name__=='__main__':
    with ExitStack() as g:
        for n in ('openai.OpenAI.__init__','socket.socket.connect','socket.socket.connect_ex','sqlite3.connect','experiments.stage6c2.engine.optimise'):g.enter_context(patch(n,side_effect=forbidden))
        result=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(EvidenceTests))
    raise SystemExit(0 if result.wasSuccessful() else 1)
