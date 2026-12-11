"""Post-stop evidence audit ONLY. No provider, construction or ledger mutation."""
from contextlib import ExitStack
from unittest.mock import patch
from copy import deepcopy
from pathlib import Path
import hashlib,json,sys,tarfile
ROOT=Path(__file__).resolve().parents[1];sys.path[:0]=[str(ROOT),str(ROOT/'backend')]
from experiments.stage6e2.manifest import Manifest,implementation
from experiments.stage6e2.config import usage_cost
from experiments.stage6e2.adapter import decode_envelope,response_text
from experiments.stage6e2.schedule import plan,compile_for_plan
from experiments.stage6e1.wire import parse,schema
from experiments.stage6d.contracts import fingerprint

IDENTITY='stage6e2-owner-low-20261211-01'
LIVE=ROOT/'.training-evaluation/stage6e2-luna-live-ledger'
OP=ROOT/'.training-evaluation/stage6e3-low-live-2026-12-11'
OUT=ROOT/'docs/fixtures/stage6e3-low-live-2026-12-11'
def save(n,v):(OUT/n).write_text(json.dumps(v,indent=2)+'\n',encoding='utf-8',newline='\n')
def sha(b):return hashlib.sha256(b).hexdigest()

def main():
    OUT.mkdir(parents=True,exist_ok=False);ledger_bytes=(LIVE/'ledger.jsonl').read_bytes();events=[json.loads(x) for x in ledger_bytes.splitlines()];previous='0'*64
    for i,e in enumerate(events,1):
        assert e['sequence']==i and e['previous']==previous and fingerprint({k:v for k,v in e.items() if k!='sha256'})==e['sha256'];previous=e['sha256']
    run=events[-1]['state']['runs'][IDENTITY];assert run['status']=='stopped' and run['stop_reason']=='usage_invalid' and not run['offline'] and len(run['requests'])==1
    record=run['requests'][0];assert record['slot']=='BALANCED-r1' and record['status']=='failed_reservation_retained' and record['accounted_nano']==309375000
    raw=(LIVE/IDENTITY/'BALANCED-r1-response.raw').read_bytes();assert sha(raw)==record['raw_sha256'];value=decode_envelope(raw)
    m=Manifest(json.loads((ROOT/'docs/fixtures/stage6e2/low-manifest.json').read_text()));assert implementation()=='fdc1eae1392465d1441e929b806a6d17a43a6dae858efb961111f11cb2410078'
    original_request=json.loads((LIVE/IDENTITY/'BALANCED-r1-request.json').read_text());assert original_request==m.request('BALANCED-r1')['prepared_request'];assert fingerprint(original_request)==record['request_sha256']
    assert not any((LIVE/IDENTITY/(r['slot']+'-request.json')).exists() for r in m.data['requests'][1:])
    def forbidden(*a,**k):raise AssertionError('Post-stop evidence only: no API, construction, repair or database')
    with ExitStack() as guards:
        for target in ('openai.OpenAI.__init__','socket.socket.connect','socket.socket.connect_ex','sqlite3.connect','experiments.stage6c2.engine.optimise'):guards.enter_context(patch(target,side_effect=forbidden))
        error=None
        try:usage_cost(value['usage'],'low')
        except Exception as e:error={'code':getattr(e,'code',None),'type':type(e).__name__,'message':str(e)}
        assert error and error['code']=='usage_invalid' and 'cache TTL' in error['message']
        # Pure original-response replay, explicitly AFTER the live stop. Not a
        # completed live compilation, construction or repair of model output.
        text=response_text(value);p=plan(m.data['requests'][0]['athlete'],m.data['requests'][0]['schedule']);wire=parse(text,schema(p['domain']));compiled=compile_for_plan(p,text)
        audit={'mode':'post_stop_offline_original_response_replay','live_structural_validation':'not_reached','live_semantic_compilation':'not_reached','offline_schema_replay':'valid','offline_compilation_replay':'valid','original_response_modified':False,'numerical_constructor_called':False,'first_live_failure':error,'wire':wire,'compiled':compiled,'ai_field_effects':{'sessions':'Executable day-purpose choices; upper/lower alternation differs from the authored lower-first baseline.','exercise_preferences':'Empty; no new exercise ranking influence.','preferred_families':'Empty; no family preference influence.','rationale':'Unverified generic explanation; never evidence or dose authority.'}}
        baselines={}
        with tarfile.open(ROOT/'docs/fixtures/stage6e1/complete-offline-evidence.tar.gz') as t:
            for name in ('BALANCED','LOWER','REGIONAL','BEGINNER','BALANCED__upper_first'):
                baselines[name]=json.load(t.extractfile('stage6e1-evaluation-final/'+name+'/result.json'))
        assert compiled['compiled']['normalized_strategy_v2']==baselines['BALANCED__upper_first']['compiled_strategy']['normalized_strategy_v2']
    usage=value['usage'];i=usage['input_tokens'];o=usage['output_tokens'];d=usage['input_tokens_details'];reason=usage['output_tokens_details']['reasoning_tokens'];cached=d['cached_tokens'];writes=d['cache_write_tokens'];ttl=d['cache_write_tokens_details']
    assert i==3649 and cached==0 and writes==3646 and ttl=={'ttl_12h_tokens':0,'ttl_30m_tokens':3646} and o==194 and reason==0
    # Independent documented-rate arithmetic ONLY, never applied to live journal.
    # Official prompt-caching docs confirm default30m=1.25x, non-additive.
    quote_nano=(i-cached-writes)*100+cached*10+writes*125+o*500;assert quote_nano==553050
    comparison={'same_frozen_athlete':True,'live_selected_purposes':{k:v['purpose'] for k,v in wire['sessions'].items()},'authored_baseline_purposes':baselines['BALANCED']['construction']['purposes'],'authoritative_budget_unchanged_in_offline_replay':compiled['compiled']['authoritative_facts']['workload_budget']==baselines['BALANCED']['compiled_strategy']['authoritative_facts']['workload_budget'],'exact_compiled_v2_matches_retained_authored_upper_first_control':True,'live_actual_training_days':None,'live_workload_dose_timing_calibration_roadmap':None,'live_constructed_programme':None,'retained_upper_first_control_is_not_a_live_programme':True,'repeat_consistency':'not assessed; r2 unrun','superior_coaching':'not established','qualified_assessment':None}
    slots=[{'slot':r['slot'],'status':'stopped_usage_accounting' if j==0 else 'UNRUN','provider_completed':j==0,'construction_attempted':False,'repair_attempts':0,'actual_training_days':None} for j,r in enumerate(m.data['requests'])]
    summary={'date':'2026-12-11','scope':m.data['scope'],'approval_id':IDENTITY,'model':value['model'],'requested_reasoning_effort':original_request['reasoning']['effort'],'reported_reasoning_configuration':value.get('reasoning'),'output_allowance':25000,'status':'stopped','stop_layer':'usage_accounting','stop_reason':error,'dispatches':1,'provider_completed':1,'unrun':7,'constructed_programmes':0,'live_schema_semantics_independent_quality':'not_reached','post_stop_offline_schema_and_compilation':'valid; not live pass and not repaired','input_tokens':i,'cached_input_tokens':cached,'cache_write_tokens':writes,'ordinary_input_tokens':i-cached-writes,'cache_write_ttl':ttl,'total_output_tokens':o,'reasoning_tokens_in_output':reason,'nonreasoning_output_remainder':o-reason,'provider_total_tokens':usage['total_tokens'],'dispatch_to_response_seconds_includes_local_guards':record['latency_seconds'],'construction_seconds':None,'operator_wall_seconds':json.loads((OP/'operator-end.json').read_text())['operator_wall_seconds'],'ledger_reconciled_cost_nano':None,'documented_standard_rate_arithmetic_nano_not_reconciled':quote_nano,'documented_standard_rate_arithmetic_usd_not_reconciled':quote_nano/1e9,'regional10_percent_arithmetic_usd_not_reconciled':quote_nano*1.1/1e9,'ledger_accounted_nano':record['accounted_nano'],'ledger_accounted_usd':.309375,'scope_cap_usd':.5,'nominal_remaining_against_standard_quote_usd_not_authority':(500000000-quote_nano)/1e9,'ledger_headroom_usd_not_spendable':.190625,'invoice_confirmed':False,'approval_consumed_stopped':True,'unused_allowance_authorises_nothing':True,'medium_authorised':False,'repairs_retries_fallbacks':0,'private_reasoning_requested_or_reconstructed':False,'manifest_sha256':m.hash,'implementation_sha256':implementation(),'raw_response_sha256':sha(raw),'ledger_sha256':sha(ledger_bytes),'ledger_events':len(events),'gate':'CLOSED'}
    save('summary.json',summary);save('slot-results.json',slots);save('post-stop-offline-audit.json',audit);save('strategy-and-programme-comparison.json',comparison);save('retained-offline-baselines.json',baselines)
    (OUT/'original-strategy.txt').write_text(text,encoding='utf-8',newline='\n');(OUT/'raw-response.json').write_bytes(raw);save('exact-frozen-athlete.json',m.data['requests'][0]['athlete'])
    form={'packet_id':'N-L01','synthetic_athlete':True,'scope':'strategy-only; no live prescription exists','athlete':m.data['requests'][0]['athlete'],'original_strategy':wire,'live_programme':None,'reviewer_fields':{k:None for k in ('structure_coherence','goal_specificity','rationale_grounding','preference_usefulness','unsupported_claims','limitations','questions','qualified_reviewer','decision')},'assessment_complete':False}
    save('neutral-strategy-review-packet.json',form);save('neutral-mapping-KEEP-SEPARATE.json',{'N-L01':{'slot':'BALANCED-r1','model':'gpt-6-luna','reasoning_effort':'low','raw_sha256':sha(raw)}})
    from scripts.export_stage6c1_evidence import programme
    render=['# Readable prescriptions: NO successful LIVE construction','The live run stopped during usage accounting. Every table below is an unchanged RETAINED OFFLINE baseline, not generated from the live strategy. Complete materialised weeks/targets are in retained-offline-baselines.json.']
    for name,r in baselines.items():render+=['\n## RETAINED OFFLINE '+name,programme(r['construction'])]
    (OUT/'readable-offline-baselines-NOT-LIVE.md').write_text('\n\n'.join(render)+'\n',encoding='utf-8',newline='\n')
    with tarfile.open(OUT/'complete-live-evidence.tar.gz','w:gz') as t:
        t.add(LIVE/'ledger.jsonl',arcname='ledger.jsonl')
        for f in sorted((LIVE/IDENTITY).iterdir()):
            if f.is_file():t.add(f,arcname=IDENTITY+'/'+f.name)
        for f in sorted(OP.iterdir()):
            if f.is_file():t.add(f,arcname='operator/'+f.name)
        for n in ('preflight_stage6e3_low.py','run_stage6e3_low.py','audit_stage6e3_low.py'):t.add(ROOT/'scripts'/n,arcname='operator-source/'+n)
    assert ledger_bytes==(LIVE/'ledger.jsonl').read_bytes();assert implementation()==summary['implementation_sha256']
    print(json.dumps({k:summary[k] for k in ('dispatches','stop_layer','input_tokens','total_output_tokens','documented_standard_rate_arithmetic_usd_not_reconciled','ledger_accounted_usd','constructed_programmes')}))

if __name__=='__main__':main()
