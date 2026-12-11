"""Adversarial copies only; no modification of real journals or paid execution."""
from copy import deepcopy
from pathlib import Path
import json,tempfile,unittest
from experiments.stage6d.contracts import canonical,fingerprint,SandboxError
from experiments.stage6e1.domain import ROOT
from .ledger_test_support import assert_append_only,archived,assert_evidence,assert_retained_history

def rechain(rows):
    previous='0'*64;out=[]
    for n,row in enumerate(rows,1):
        r={k:deepcopy(v) for k,v in row.items() if k!='sha256'};r.update(sequence=n,previous=previous)
        r['sha256']=fingerprint(r);previous=r['sha256'];out.append(canonical(r).encode()+b'\n')
    return b''.join(out)

class HistoryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.prefix,cls.evidence=archived()
        cls.checkpoint=(ROOT/'docs/fixtures/stage6e5-low-live-2026-12-11/canonical-journal-after.jsonl').read_bytes()
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.root=Path(self.tmp.name);self.path=self.root/'ledger.jsonl'
    def tearDown(self):self.tmp.cleanup()
    def check(self,data,prefix=None):
        self.path.write_bytes(data);return assert_append_only(self.path,self.prefix if prefix is None else prefix)
    def bad(self,data,prefix=None):
        with self.assertRaises((AssertionError,SandboxError)):self.check(data,prefix)
    def extension(self):
        rows=[json.loads(b) for b in self.checkpoint.splitlines()]
        row=deepcopy(rows[-1]);row['event']='new_scope_approval_consumed'
        row['state']['runs']['stage6e2-explicitly-synthetic-test']={'status':'active','requests':[]}
        rows.append(row);return rows
    def test_exact_five_event_archive(self):self.assertEqual(self.check(self.prefix)[1],5)
    def test_valid_47_event_extension(self):self.assertEqual(self.check(self.checkpoint)[1],47)
    def test_actual_private_journal_and_original_evidence(self):self.assertTrue(assert_retained_history())
    def test_original_hash_approval_request_response_reserve(self):self.assertEqual(len(self.evidence),3)
    def test_valid_extension_after_low_checkpoint(self):self.assertEqual(self.check(rechain(self.extension()),self.checkpoint)[1],48)
    def test_historical_mutation_rejected(self):self.bad(self.checkpoint.replace(b'usage_invalid',b'usage_changed',1))
    def test_rehashed_historical_mutation_rejected(self):
        r=[json.loads(b) for b in self.checkpoint.splitlines()];r[0]['event']='changed';self.bad(rechain(r))
    def test_rehashed_historical_deletion_rejected(self):
        r=[json.loads(b) for b in self.checkpoint.splitlines()];del r[2];self.bad(rechain(r))
    def test_rehashed_historical_reordering_rejected(self):
        r=[json.loads(b) for b in self.checkpoint.splitlines()];r[1],r[2]=r[2],r[1];self.bad(rechain(r))
    def test_subsequent_deletion_breaks_chain(self):
        r=self.checkpoint.splitlines(keepends=True);del r[10];self.bad(b''.join(r))
    def test_subsequent_reordering_breaks_chain(self):
        r=self.checkpoint.splitlines(keepends=True);r[10],r[11]=r[11],r[10];self.bad(b''.join(r))
    def test_invalid_chain_extension_rejected(self):
        r=self.extension();b=rechain(r).splitlines(keepends=True);last=json.loads(b[-1]);last['previous']='f'*64
        b[-1]=(canonical(last)+'\n').encode();self.bad(b''.join(b),self.checkpoint)
    def test_torn_extension_rejected(self):self.bad(rechain(self.extension())[:-1],self.checkpoint)
    def test_rehashed_reservation_release_rejected(self):
        r=self.extension();r[-1]['state']['runs']['stage6e2-owner-low-20261211-01']['requests'][0]['accounted_nano']=0
        self.bad(rechain(r),self.checkpoint)
    def test_rehashed_old_approval_change_rejected(self):
        r=self.extension();r[-1]['state']['runs']['stage6e2-owner-low-20261211-01']['approval']['cap_nano']=1
        self.bad(rechain(r),self.checkpoint)
    def test_rehashed_completed_low_state_change_rejected(self):
        r=self.extension();r[-1]['state']['runs']['stage6e2-owner-low-20261211-02']['status']='active'
        self.bad(rechain(r),self.checkpoint)
    def test_invalid_event_extension_rejected(self):
        r=self.extension();r[-1]['event']='reset_ledger';self.bad(rechain(r),self.checkpoint)
    def test_removal_of_known_low_checkpoint_tail_rejected(self):
        self.bad(b''.join(self.checkpoint.splitlines(keepends=True)[:-1]),self.checkpoint)
    def test_missing_original_evidence_rejected(self):
        with self.assertRaises(AssertionError):assert_evidence(self.root,self.evidence)
    def test_mutated_original_evidence_rejected(self):
        for n,b in self.evidence.items():
            p=self.root/n;p.parent.mkdir(exist_ok=True,parents=True);p.write_bytes(b)
        assert_evidence(self.root,self.evidence)
        p=self.root/'stage6e2-owner-low-20261211-01/BALANCED-r1-response.raw';p.write_bytes(p.read_bytes()+b' ')
        with self.assertRaises(AssertionError):assert_evidence(self.root,self.evidence)

if __name__=='__main__':unittest.main()
