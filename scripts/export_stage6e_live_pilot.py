"""Evidence-only export of the stopped pilot. No correction or generation."""
from collections import Counter
from contextlib import ExitStack
from copy import deepcopy
import hashlib,json,sys,tarfile
from pathlib import Path
from unittest.mock import patch
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'backend'));sys.path.insert(0,str(ROOT))
from experiments.stage6e.manifest import Manifest,implementation,environment,sha
from experiments.stage6e.ledger import Ledger,LIVE_ROOT
from experiments.stage6e.prescription import context_for
from experiments.stage6d.contracts import parse,fingerprint
from experiments.stage6d.provider import decode
from experiments.stage6c2.calibration import history
from experiments.stage6c2.strategy import availability
from scripts.export_stage6c1_evidence import programme

IDENTITY='stage6e-owner-20261211-01'
OUT=ROOT/'docs/fixtures/stage6e-live-2026-12-11'

def save(p,x):p.write_text(json.dumps(x,indent=2)+'\n',encoding='utf-8',newline='\n')
def main():
    OUT.mkdir(exist_ok=False);m=Manifest();expected=json.loads((ROOT/'docs/fixtures/stage6e/summary.json').read_text(encoding='utf-8'));assert implementation()==expected['implementation_sha256'] and m.hash==expected['manifest_sha256']
    state=Ledger().inspect();run=state['runs'][IDENTITY];assert run['status']=='stopped' and run['stop_reason']=='invalid_strategy' and len(run['requests'])==1
    request=run['requests'][0];assert request['slot']=='BALANCED-r1' and request['status']=='failed_reconciled'
    folder=LIVE_ROOT/IDENTITY;raw=(folder/'BALANCED-r1-response.raw').read_bytes();body=json.loads(raw);text=body['output'][0]['content'][0]['text'];assert sha(folder/'BALANCED-r1-response.raw')==request['raw_sha256']
    stored_request=json.loads((folder/'BALANCED-r1-request.json').read_text(encoding='utf-8'));assert stored_request==m.request('BALANCED-r1')['prepared_request']
    assert fingerprint(stored_request)==request['request_sha256']
    protected=json.loads((ROOT/'docs/fixtures/stage6e/source-proof.json').read_text(encoding='utf-8'));assert all(sha(ROOT/n)==h for n,h in protected.items())
    original=json.loads((ROOT/'docs/fixtures/stage6d/stage6e-frozen-requests.json').read_text(encoding='utf-8'));assert m.data['requests']==original['strategy_requests']
    with ExitStack() as guards:
        for name in ('openai.OpenAI.__init__','socket.socket.connect','socket.socket.connect_ex','sqlite3.connect','experiments.stage6c2.engine.optimise'):guards.enter_context(patch(name,side_effect=AssertionError('Evidence-only: no provider, database, construction or repair')))
        wire=parse(text,stored_request['text']['format']['schema']);inp,ctx,pool=context_for(m,'BALANCED-r1');error=None
        try:decode(wire,ctx,pool)
        except Exception as e:error={'code':getattr(e,'code',None),'type':type(e).__name__,'message':str(e)}
        assert error and error['code']=='invalid_strategy'
        payload=json.loads(stored_request['input']);by_key={e['key']:e for e in pool};overlap=sorted(set(wire['priority_muscles'])&set(wire['maintenance_muscles']));times=availability(ctx)
        singles=[]
        for row in wire['single_sessions']:
            h=history(ctx,row['exercise_key']);purposes=next(v['purposes'] for v in wire['session_purposes'] if v['day']==row['day'])
            singles.append({'raw_request':row,'history_status':h['status'],'supported_reference':h['reference'],'hard_minutes':times[row['day']]['hard_minutes'],'reference_in_supplied_evidence':row['evidence_ref'] in {x['reference'] for x in payload['evidence_references']},'purpose_matches_calibration_only':purposes==['calibration'],'note':'Descriptive offline audit of original response; original validator stopped earlier at overlapping labels. No repair or counterfactual construction.'})
        rankings=[{**row,'pattern':by_key[row['exercise_key']]['pattern'],'primary':by_key[row['exercise_key']]['primary']} for row in wire['exercise_rankings']]
        baselines=json.loads((ROOT/'docs/fixtures/stage6e/matched-baselines.json').read_text(encoding='utf-8'));base=baselines['BALANCED']
        comparison={'live_programme':None,'live_model_comparison':'not performed: semantically invalid strategy never entered the optimiser','live_proposed_purposes':wire['session_purposes'],'live_rankings':wire['exercise_rankings'],'live_preferred_families':wire['preferred_families'],'stage6c2_strategy':base['stage6c2']['strategy'],'stage6d_strategy':base['stage6d']['strategy'],'stage6c2_actual_purposes':base['stage6c2']['purposes'],'stage6d_actual_purposes':base['stage6d']['candidate']['purposes'],'same_frozen_input':fingerprint(inp)==fingerprint(base['context']),'quality_improvement':'not established: no live prescription, no qualified review','repeat_consistency':'not assessed; r2 unrun'}
        render=['# Retained offline baseline programmes','These are ORIGINAL OFFLINE C2/D programmes, not live pilot outputs. No programme was constructed from the rejected live strategy. Exact full returned blocks/weeks remain in matched-baselines.json.']
        for name,base in baselines.items():
            render+=['\n## '+name,'Synthetic input:\n```json\n'+json.dumps(base['context'],indent=2)+'\n```','### Stage 6C.2\n'+programme(base['stage6c2']),'### Stage 6D\n'+programme(base['stage6d']['attempts'][0]['construction'])]
    rates=m.data['rates_nano_per_token'];usage=request['usage'];cached=usage['input_tokens_details']['cached_tokens'];cost=(usage['input_tokens']-cached)*rates['input']+cached*rates['cached']+usage['output_tokens']*rates['output'];assert cost==request['usage_derived_cost_nano']==request['accounted_nano']
    events=[json.loads(x) for x in (LIVE_ROOT/'ledger.jsonl').read_text(encoding='utf-8').splitlines()]
    audit={'schema_first_pass':'valid','semantic_first_pass':'rejected','first_guard_error':error,'overlapping_priority_maintenance_muscles':overlap,'additional_single_session_observations_not_reached_by_original_validator':singles,'ranking_pattern_distribution':dict(Counter(e['pattern'] for e in rankings)),'rankings_with_catalogue_metadata':rankings,'supplied_evidence_references':payload['evidence_references'],'saved_focus':ctx['profile'].get('specific_focus'),'assessed_phase':ctx['workload_budget']['phase'],'phase_objective_matches':wire['phase_objective']=='build_with_evidence','no_prescription_override_fields':True,'coaching_quality':'useful individualised coaching not established; structural JSON success is insufficient','qualified_coach_assessment':None,'repair_attempts':0,'construction_attempts':0,'offline_replay_only':True}
    summary={'date':'2026-12-11','approval_id':IDENTITY,'source_commit':'22733f3','status':'stopped','stop_reason':'invalid_strategy','planned_slots':8,'dispatched_requests':1,'provider_completed':1,'schema_valid':1,'semantically_valid':0,'constructed_programmes':0,'independent_programme_validation':'not reached','contextual_programme_quality':'not reached','successful_programmes_awaiting_review':0,'repairs':0,'automatic_retries':0,'live_critique_calls':0,'unrun_slots':m.data['request_order'][1:],'input_tokens':usage['input_tokens'],'output_tokens':usage['output_tokens'],'cached_input_tokens':cached,'usage_derived_cost_nano':cost,'usage_derived_cost_usd':cost/1e9,'invoice_independently_checked':False,'unreconciled_reservations_nano':0,'unused_cap_usd':(run['cap_nano']-cost)/1e9,'unused_cap_is_permission_to_continue':False,'provider_latency_seconds':request['latency_seconds'],'model':body['model'],'http_status':request['http_status'],'provider_request_id':request['request_id'],'provider_response_id':request['response_id'],'approval_consumed_utc':events[0]['utc'],'stopped_utc':events[-1]['utc'],'manifest_sha256':m.hash,'implementation_sha256':implementation(),'environment':environment(),'gate':'CLOSED','qualified_reviews':0,'original_ledger_actual_paid_usd_field':request['actual_paid_usd'],'cost_field_note':'The original live actual_paid_usd field is null; validated usage_derived_cost_nano/accounted_nano carry the known standard-rate calculation. Raw ledger preserved unchanged.'}
    save(OUT/'summary.json',summary);save(OUT/'strategy-validation-and-audit.json',audit);save(OUT/'parsed-original-strategy.json',wire);save(OUT/'programme-comparison.json',comparison);save(OUT/'exact-synthetic-athlete.json',inp);save(OUT/'all-eight-slot-outcomes.json',[{'slot':s,'outcome':'semantic_rejection' if i==0 else 'not_sent_due_mandatory_stop','programme':None} for i,s in enumerate(m.data['request_order'])]);(OUT/'original-strategy.txt').write_text(text+'\n',encoding='utf-8',newline='\n');(OUT/'offline-baseline-programmes.md').write_text('\n\n'.join(render)+'\n',encoding='utf-8',newline='\n')
    capture=OUT/'live-evidence.tar.gz'
    with tarfile.open(capture,'w:gz') as t:
        t.add(LIVE_ROOT/'ledger.jsonl',arcname='ledger.jsonl');t.add(folder,arcname=IDENTITY)
        operator=ROOT/'.training-evaluation/stage6e-approved-pilot-20261211'
        t.add(operator,arcname='operator-preflight-approval-and-summary');t.add(ROOT/'.training-evaluation/run_stage6e_approved_pilot.py',arcname='operator-harness-as-executed.py');t.add(ROOT/'.training-evaluation/stage6e-approved-pilot-console.txt',arcname='execution-console.txt')
    save(OUT/'neutral-review-form.json',{'packet':'LIVE-A','athlete_input':'exact-synthetic-athlete.json','strategy':'parsed-original-strategy.json','programme':None,'reviewer_qualification':None,'answers':{k:None for k in ('goal_alignment','coherent_strategic_priorities','session_purpose_suitability','exercise_preferences','calibration_and_evidence','phase_guidance','material_concerns','clarifications_or_changes_needed')},'qualified_review_completed':False})
    save(OUT/'integrity-and-replay.json',{'frozen_source_files_verified':len(protected),'all_eight_prepared_requests_identical_to_stage6d':True,'raw_response_sha256':sha(folder/'BALANCED-r1-response.raw'),'journal_events':len(events),'journal_hash_chain_verified_by_original_ledger':True,'schema_and_semantic_replay_consistent':True,'new_optimisations':0,'new_api_calls':0})
    print(json.dumps(summary,indent=2))

if __name__=='__main__':main()
