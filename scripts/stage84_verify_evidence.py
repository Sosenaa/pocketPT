"""Focused read-only checks on the actual retained live evidence and rendered rows."""
from pathlib import Path
import sys,json
ROOT=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(ROOT),str(ROOT/'backend'),str(ROOT/'scripts')]
from contextlib import ExitStack
from unittest.mock import patch
import stage83_binding as b
from stage84_review import OUT,IDENTITY,preserve
from experiments.stage7b2.evaluate import guard

def run():
    rows=0;unknown_targets=0;checks=[]
    with ExitStack() as stack:
        guard(stack);stack.enter_context(patch('scipy.optimize.milp',side_effect=AssertionError('No solver')))
        history=preserve();l=b.Ledger();state,events,tip=l.load();scope=state['runs'][IDENTITY]
        assert scope['status']=='complete_awaiting_review' and events==70
        assert [a['slot'] for a in scope['attempts']]==['BALANCED','LOWER'];checks.append('exact terminal scope/order')
        requests=[q for a in scope['attempts'] for q in a['requests']]
        assert len(requests)==4 and len({q['response_id'] for q in requests})==4
        assert all(a['tool_calls']==1 and a['remaining_pair_reservation']==0 for a in scope['attempts'])
        assert all(q['status']=='reconciled' for q in requests);checks.append('four unique reconciled requests / two single diagnostics / no remaining pair reservations')
        totals=b.read(OUT/'review/accounting-summary.json')
        assert totals['standard_usage_derived_nano']==sum(q['cost']['standard_usage_derived_nano'] for q in requests)==12855350
        assert totals['accounted_upper_nano']==sum(q['accounted_nano'] for q in requests)==14140886<=2392500000
        checks.append('accounting within explicit cap')
        for slot in ('BALANCED','LOWER'):
            r=b.read(OUT/'review/full'/(slot+'-complete-comparison.json'))
            for phase in ('draft','final'):
                candidate=r['stage84'][phase];w=candidate['wire'];result=candidate['assessment']
                assert result['mandatory_failures']==[] and result['status']=='valid_awaiting_qualitative_review'
                assert not result['accepted'] and not result['private_alpha_eligible'] and result['publication'] is None
                assert not result['screening']['private_alpha_screening_passed']
                md=(OUT/'review/programmes'/(slot+'-'+phase+'.md')).read_text(encoding='utf-8')
                for day,session in w['sessions'].items():
                    section=md.split('## '+day+' — ')[1].split('\n## ')[0];position=-1
                    for e in session['exercises']:
                        found=section.index('(`'+e['exercise_key']+'`)');assert found>position;position=found
                        line=next(line for line in section.splitlines() if '(`'+e['exercise_key']+'`)' in line)
                        for t in e['working']:
                            assert f"{t['repeat']} x {t['reps_min']}–{t['reps_max']}" in line
                            assert ' | '+str(t['rest_seconds'])+' | '+str(t['rir'])+' | ' in line
                        rows+=1
                    measure=result['measurements']['sessions'][day]
                    block=next(s for s in result['block']['weeks'][0]['workouts'] if s['day_name']==day)
                    assert block['duration_seconds']==measure['calculated_seconds'] and block['duration_minutes']==measure['calculated_seconds']/60
                    assert block['duration_seconds']<=float(measure['maximum_seconds'])
                for day in result['block']['weeks'][0]['workouts']:
                    for e in day['exercises']:
                        assert e['load_reference'] is None
                        for t in e['typed_prescription']['sets']:assert t['load_kg'] is None;unknown_targets+=t['repeat']
        checks+=['all96 readable exercise rows preserve exact order/doses/rest/RIR','all calculated durations / exact maxima preserved',
                 'all four proposals unaccepted / screening incomplete / projected loads unknown','historical sources and paid-journal prefix/states intact']
        assert rows==96
        seal=b.read(OUT/'journal-seal.json');assert tip==seal['tip'] and b.sha(l.path.read_bytes())==seal['sha256']
        checks.append('complete post-run journal seal unchanged')
    receipt={'checks':checks,'check_groups':len(checks),'passed':True,'readable_exercise_rows_verified':rows,
        'unknown_projected_repeated_targets_verified':unknown_targets,'provider_calls_during_check':0,'solver_calls':0,
        'kind':'focused assertions on retained actual evidence, not broad application regression or physiological testing','preservation':history,'gates':'CLOSED'}
    b.save(OUT/'review/focused-evidence-verification.json',receipt);print(json.dumps(receipt,indent=2))

if __name__=='__main__':run()
