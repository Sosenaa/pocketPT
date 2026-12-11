"""Queue contract and error-path tests without launching native workers."""
import io
import json
from pathlib import Path
import sys
import unittest
import uuid
from unittest.mock import Mock,patch
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT/'backend'));sys.path.insert(0,str(ROOT))
from experiments.stage6d.runtime import ProcessQueue
from experiments.stage6d.contracts import SandboxError


class RuntimeTests(unittest.TestCase):
    def queue(self):return ProcessQueue(ROOT/'.training-evaluation'/('stage6d-unit-queue-'+uuid.uuid4().hex),workers=1,capacity=1)
    def test_disposable_path_and_bounds(self):
        with self.assertRaises(ValueError):ProcessQueue(ROOT/'docs/stage6d-forbidden')
        for kw in ({'workers':True},{'workers':3},{'workers':2,'capacity':1}):
            with self.assertRaises(ValueError):ProcessQueue(ROOT/'.training-evaluation/stage6d-unused',**kw)
    def test_duplicate_capacity_and_conflict(self):
        q=self.queue();payload={'synthetic':True,'mode':'sleep'};q.submit('a',payload);q.submit('a',payload)
        self.assertEqual(len(q.jobs),1)
        with self.assertRaises(SandboxError):q.submit('b',payload)
        with self.assertRaises(SandboxError):q.submit('a',{**payload,'mode':'crash'})
        q.close()
    def test_cancel_pending_never_starts_worker(self):
        q=self.queue();q.submit('a',{'synthetic':True});q.cancel('a');self.assertFalse(q.pending);self.assertEqual(q.jobs['a']['status'],'cancelled_before_start');q.close()
    def test_cleanup_failure_retains_owned_handle_for_retry(self):
        q=self.queue();q.submit('a',{'synthetic':True});q.pending.clear();proc=Mock();proc.returncode=1;log=io.StringIO();q.active['a']=(proc,log)
        with patch('experiments.stage6d.runtime.kill_tree',side_effect=TimeoutError('synthetic cleanup failure')):
            with self.assertRaises(TimeoutError):q._stop('a','cancelled')
        self.assertIn('a',q.active);self.assertFalse(log.closed);self.assertEqual(q.jobs['a']['status'],'cleanup_failed')
        with patch('experiments.stage6d.runtime.kill_tree',return_value={'mock':True}),patch('experiments.stage6d.runtime.release_job'):q.close()
        self.assertFalse(q.active);self.assertTrue(log.closed)
    def test_successful_worker_cannot_publish(self):
        q=self.queue();q.submit('a',{'synthetic':True});q.pending.clear();j=q.jobs['a'];j.update(pid=123,started=10**15);proc=Mock();proc.poll.return_value=0;proc.returncode=0;q.active['a']=(proc,io.StringIO());Path(j['folder'],'result.json').write_text(json.dumps({'accepted':True,'ready_for_acceptance':False,'publication':None}))
        with patch('experiments.stage6d.runtime.job_memory',return_value=None),patch('experiments.stage6d.runtime.release_job'):q.poll()
        self.assertEqual(j['status'],'result_rejected');self.assertNotIn('result',j);q.close()


if __name__=='__main__':unittest.main()
