"""Durable simulation only; never operational approval, spend or provider usage."""
from .evidence import OUT
from .budget import Simulation,ORDER,PROPOSED_CAP
from experiments.stage6e2.config import reservation
import unittest,uuid
USAGE={'input_tokens':100,'output_tokens':20,'total_tokens':120,'input_tokens_details':{'cached_tokens':0,'cache_write_tokens':0},'output_tokens_details':{'reasoning_tokens':5}}
class BudgetTests(unittest.TestCase):
    def new(self,cap=PROPOSED_CAP):
        sim=Simulation(OUT/'pilot-simulations'/uuid.uuid4().hex,'synthetic-scope')
        approval={'mode':'transport_free_test','approved':True,'scope':'synthetic-scope','model':'gpt-6-luna','effort':'low','cap_nano':cap}
        sim.claim(approval);return sim,approval
    def test_confined_roots(self):
        with self.assertRaises(ValueError):Simulation(OUT.parent/'stage6e2-luna-live-ledger','bad')
    def test_live_approval_not_simulation(self):
        sim=Simulation(OUT/'pilot-simulations'/uuid.uuid4().hex,'synthetic-scope')
        with self.assertRaises(ValueError):sim.claim({'mode':'live','approved':True,'scope':'synthetic-scope','model':'gpt-6-luna','effort':'low','cap_nano':PROPOSED_CAP})
    def test_single_use_claim(self):
        s,a=self.new()
        with self.assertRaises(ValueError):s.claim(a)
    def test_full_reservation_precedes_dispatch(self):
        s,a=self.new();state=s.reserve(ORDER[0],'a'*64);self.assertEqual(state['requests'][0]['accounted_nano'],reservation('low'))
        self.assertEqual(s.load()[0],state);self.assertEqual(state['paid_usd'],0)
    def test_insufficient_cap(self):
        s,a=self.new(cap=50000000)
        with self.assertRaises(ValueError):s.reserve(ORDER[0],'a'*64)
        self.assertEqual(s.load()[0]['requests'],[])
    def test_pending_blocks_next_request(self):
        s,a=self.new();s.reserve(ORDER[0],'a'*64)
        with self.assertRaises(ValueError):s.reserve(ORDER[1],'b'*64)
    def test_reorder_rejected(self):
        s,a=self.new()
        with self.assertRaises(ValueError):s.reserve(ORDER[1],'b'*64)
    def test_invalid_usage_stops_and_retains_reservation(self):
        s,a=self.new();s.reserve(ORDER[0],'a'*64)
        with self.assertRaises(ValueError):s.settle({'input_tokens':1})
        state=s.load()[0];self.assertEqual(state['status'],'stopped');self.assertEqual(state['requests'][0]['accounted_nano'],reservation('low'))
        with self.assertRaises(ValueError):s.settle(USAGE)
    def test_stop_disallows_resume(self):
        s,a=self.new();s.reserve(ORDER[0],'a'*64);s.stop('Mock response rejected.')
        with self.assertRaises(ValueError):s.reserve(ORDER[0],'a'*64)
    def test_exact_four_serial_simulated_slots(self):
        s,a=self.new()
        for slot in ORDER:s.reserve(slot,'a'*64);s.settle(USAGE)
        state=s.load()[0];self.assertEqual(state['status'],'completed');self.assertEqual(state['paid_usd'],0)
        with self.assertRaises(ValueError):s.reserve(ORDER[0],'a'*64)

if __name__=='__main__':unittest.main(verbosity=2)
