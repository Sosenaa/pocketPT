"""Exact retained provider response + strict accounting boundary regressions."""
from copy import deepcopy
from datetime import datetime,timedelta,timezone
from decimal import Decimal
from pathlib import Path
import hashlib,json,tarfile,unittest,uuid
from experiments.stage6e2.config import usage_cost,reservation
from experiments.stage6e2.prepare import build
from experiments.stage6e2.manifest import Manifest,approval_template
from experiments.stage6e2.ledger import Ledger
from experiments.stage6e2.adapter import Adapter
from experiments.stage6e.fixtures import RecordedClient,RecordedFactory
from experiments.stage6d.contracts import SandboxError
from experiments.stage6e1.domain import ROOT

RAW=ROOT/'docs/fixtures/stage6e3-low-live-2026-12-11/raw-response.json'
RAW_SHA='23f021089cc7e8f1748c1734a32db4ea891884918fb46606bffcdd03ebb55fc5'
def exact():
    b=RAW.read_bytes();assert hashlib.sha256(b).hexdigest()==RAW_SHA;return b
def usage(i=100,c=0,w=0,o=20,r=5):return {'input_tokens':i,'input_tokens_details':{'cached_tokens':c,'cache_write_tokens':w,'cache_write_tokens_details':{'ttl_30m_tokens':w,'ttl_12h_tokens':0}},'output_tokens':o,'output_tokens_details':{'reasoning_tokens':r},'total_tokens':i+o}

class AccountingTests(unittest.TestCase):
    def reject(self,u):
        with self.assertRaises(SandboxError):usage_cost(u,'low')
    def test_exact_original_response_cost(self):
        u=json.loads(exact())['usage'];c=usage_cost(u,'low');self.assertEqual(c['standard_usage_derived_nano'],553050);self.assertEqual(c['accounted_upper_nano'],608355);self.assertEqual(c['reasoning_tokens_in_output_total'],0);self.assertEqual(c['nonreasoning_output_token_remainder'],194)
    def test_independent_decimal_arithmetic(self):
        amount=(Decimal(3)*Decimal('.10')+Decimal(3646)*Decimal('.125')+Decimal(194)*Decimal('.50'))/Decimal(1000000)
        self.assertEqual(amount,Decimal('.00055305'));self.assertEqual(amount*Decimal('1.1')*Decimal(1000000000),Decimal(608355))
    def test_ordinary_input(self):self.assertEqual(usage_cost(usage(),'low')['standard_usage_derived_nano'],100*100+20*500)
    def test_cached_input(self):self.assertEqual(usage_cost(usage(c=100),'low')['standard_usage_derived_nano'],100*10+20*500)
    def test_30m_write_input(self):self.assertEqual(usage_cost(usage(w=100),'low')['standard_usage_derived_nano'],100*125+20*500)
    def test_mixed_categories_nonadditive(self):self.assertEqual(usage_cost(usage(c=30,w=40),'low')['standard_usage_derived_nano'],30*100+30*10+40*125+20*500)
    def test_zero_writes_without_optional_breakdown(self):
        u=usage();del u['input_tokens_details']['cache_write_tokens_details'];self.assertEqual(usage_cost(u,'low')['standard_usage_derived_nano'],20000)
    def test_nonzero_writes_require_ttl_breakdown(self):
        u=usage(w=1);del u['input_tokens_details']['cache_write_tokens_details'];self.reject(u)
    def test_unknown_zero_ttl_identity_rejected(self):
        u=usage();u['input_tokens_details']['cache_write_tokens_details']['ttl_other_tokens']=0;self.reject(u)
    def test_unknown_nonzero_ttl_identity_rejected(self):
        u=usage();u['input_tokens_details']['cache_write_tokens_details']['ttl_24h_tokens']=1;self.reject(u)
    def test_incomplete_ttl_identity_rejected(self):
        u=usage();del u['input_tokens_details']['cache_write_tokens_details']['ttl_12h_tokens'];self.reject(u)
    def test_empty_or_null_ttl_rejected(self):
        for v in ({},None,[],0):
            u=usage();u['input_tokens_details']['cache_write_tokens_details']=v;self.reject(u)
    def test_ttl_total_mismatch(self):
        for count in (0,39,41):
            u=usage(w=40);u['input_tokens_details']['cache_write_tokens_details']['ttl_30m_tokens']=count;self.reject(u)
    def test_nonzero_12h_even_when_sum_consistent_rejected(self):
        u=usage(w=40);u['input_tokens_details']['cache_write_tokens_details'].update(ttl_30m_tokens=20,ttl_12h_tokens=20);self.reject(u)
    def test_bad_ttl_number_types(self):
        for n in (-1,True,1.0,'1',None):
            u=usage(w=1);u['input_tokens_details']['cache_write_tokens_details']['ttl_30m_tokens']=n;self.reject(u)
    def test_disjoint_shares(self):self.reject(usage(i=100,c=60,w=60))
    def test_reasoning_not_double_counted(self):
        a=usage(r=0);b=usage(r=20);self.assertEqual(usage_cost(a,'low')['standard_usage_derived_nano'],usage_cost(b,'low')['standard_usage_derived_nano'])
    def test_reasoning_cannot_exceed_total_output(self):self.reject(usage(r=21))
    def test_long_context_premium(self):
        u=usage(i=300000,w=300000,o=100,r=10);self.assertEqual(usage_cost(u,'low')['standard_usage_derived_nano'],300000*125*2+100*750)
    def test_exact_worst_case_equals_existing_reservation(self):
        u=usage(i=1050000,w=1050000,o=25000,r=25000);self.assertEqual(usage_cost(u,'low')['accounted_upper_nano'],reservation('low'));self.assertEqual(reservation('low'),309375000)
    def test_above_reservation_limits_rejected(self):
        for u in (usage(i=1050001),usage(o=25001)):self.reject(u)
    def test_unknown_usage_billing_dimension(self):
        u=usage();u['audio_tokens']=0;self.reject(u)
    def test_unknown_input_billing_dimension(self):
        u=usage();u['input_tokens_details']['other_cache_tokens']=0;self.reject(u)
    def test_malformed_totals(self):
        for v in (None,{},[],True):self.reject(v)
        u=usage();u['total_tokens']+=1;self.reject(u)
    def test_negative_or_bool_categories(self):
        for v in (-1,True,1.1,'0'):
            u=usage();u['input_tokens_details']['cache_write_tokens']=v;self.reject(u)
    def test_historical_journal_unchanged(self):
        # Versioned evidence always checked; a cloned review need not possess the
        # owner's private operational journals. Existing local journals must match.
        historical=ROOT/'docs/fixtures/stage6e3-low-live-2026-12-11'
        expected=json.loads((historical/'summary.json').read_text())['ledger_sha256']
        with tarfile.open(historical/'complete-live-evidence.tar.gz') as t:
            self.assertEqual(hashlib.sha256(t.extractfile('ledger.jsonl').read()).hexdigest(),expected)
        private=ROOT/'.training-evaluation/stage6e2-luna-live-ledger/ledger.jsonl'
        if private.exists():self.assertEqual(hashlib.sha256(private.read_bytes()).hexdigest(),expected)
    def test_entire_recorded_envelope_reaches_constructor_probe(self):
        # Deliberate no-solve probe only. Actual fresh construction is a separately
        # retained replay, never substituted with an authored baseline.
        m=Manifest(build('low'));l=Ledger(ROOT/'.training-evaluation/stage6e4-tests'/('stage6e2-probe-'+uuid.uuid4().hex),offline=True);a=approval_template(m,offline=True);a.update(approved=True,approval_id='stage6e2-probe-'+uuid.uuid4().hex,owner_attestation='Synthetic transport-free probe; no paid authority.',expires_utc=(datetime.now(timezone.utc)+timedelta(hours=1)).isoformat());called=[]
        def probe(*args,**kwargs):called.append(deepcopy(kwargs['strategy_input']));return {'status':'search_exhausted','paid_calls':0}
        client=RecordedClient(exact())
        with l.claim(m,a) as s:r=Adapter(RecordedFactory(client),constructor=probe).dispatch(s,'BALANCED-r1')
        self.assertEqual(len(called),1);self.assertEqual(called[0]['exercise_rankings'],{});self.assertEqual(called[0]['preferred_families'],[]);self.assertEqual(r['status'],'search_exhausted');self.assertEqual(len(client.calls),1)
        record=list(l.load()[0]['runs'].values())[0]['requests'][0];self.assertEqual(record['cost']['standard_usage_derived_nano'],553050)

if __name__=='__main__':unittest.main()
