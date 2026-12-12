"""Exact recorded Low-pilot review; no provider, optimiser or candidate repair."""
from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT/'backend'), str(ROOT/'scripts')]
from contextlib import ExitStack
from unittest.mock import patch
from decimal import Decimal, ROUND_CEILING
from copy import deepcopy
import json, shutil, time
from experiments.stage7c4.evidence import read, save, sha, verify as old_verify, OUT as READY
from experiments.stage7c4.manifest import Manifest
from experiments.stage7c4.ledger import Ledger
from experiments.stage7c4.contracts import cases, parse, tool_schema
from experiments.stage7c4.requests import first, final, tool_call
from experiments.stage7c4.diagnostics import check_programme_draft, final_assessment
from experiments.stage7c1.independent import assess
from experiments.stage7c1.prescription import from_control
from experiments.stage6e2.adapter import decode_envelope, response_text
from experiments.stage6d.contracts import fingerprint, canonical
from experiments.stage7b2.evaluate import guard
from stage7c3_review import calculate, render, write

OUT = ROOT/'.training-evaluation/stage7c5-low-tool-review'
MANIFEST = '4d79118cd6ece56f68e834d45cebdf29d7ad1cedc9c8a5115256a042d408a276'
IDENTITY = 'stage7c4-owner-stage7c5-low-20261212-01'

def preserve():
    b=read(OUT/'baseline.json')
    for g in ('sources','stage7c4_evidence'):
        for n,h in b[g].items():assert sha((ROOT/n).read_bytes())==h,n
    old_verify()
    return {g:len(b[g]) for g in ('sources','stage7c4_evidence')}

def decimal_cost(u):
    d=u['input_tokens_details'];t=d['cache_write_tokens_details'];i=u['input_tokens'];o=u['output_tokens']
    value=(Decimal(i-d['cached_tokens']-d['cache_write_tokens'])*Decimal('.10')+Decimal(d['cached_tokens'])*Decimal('.01')+
           Decimal(t['ttl_30m_tokens'])*Decimal('.125')+Decimal(t['ttl_12h_tokens'])*Decimal('.25'))
    value*=2 if i>272000 else 1
    value+=Decimal(o)*Decimal('.50')*(Decimal('1.5') if i>272000 else 1)
    nano=int(value*1000)
    return nano,int((Decimal(nano)*Decimal('1.1')).to_integral_value(rounding=ROUND_CEILING))

def choices(w):
    return {d:[{k:e[k] for k in ('exercise_key','role','working')} for e in s['exercises']] for d,s in w['sessions'].items()}

def delta(before,after):
    result={}
    for day in before['sessions']:
        a=before['sessions'][day];b=after['sessions'][day]
        aa={e['exercise_key']:e for e in a['exercises']};bb={e['exercise_key']:e for e in b['exercises']}
        result[day]={'purpose_before':a['purpose'],'purpose_after':b['purpose'],
            'order_before':[e['exercise_key'] for e in a['exercises']],'order_after':[e['exercise_key'] for e in b['exercises']],
            'removed':sorted(aa.keys()-bb.keys()),'added':sorted(bb.keys()-aa.keys()),
            'changed_working':[{'exercise_key':k,'before':aa[k]['working'],'after':bb[k]['working']} for k in sorted(aa.keys()&bb.keys()) if aa[k]['working']!=bb[k]['working']],
            'changed_reasons':[k for k in sorted(aa.keys()&bb.keys()) if aa[k]['reason']!=bb[k]['reason']]}
    return result

def run():
    history=preserve();m=Manifest(read(READY/'frozen/low-manifest.json'));assert m.hash==MANIFEST
    ledger=Ledger();state,events,jhash=ledger.load();assert set(state['runs'])=={IDENTITY}
    run=state['runs'][IDENTITY];assert run['status']=='complete_awaiting_review' and run['approval']['effort']=='low'
    assert run['approval']['cap_nano']==2392500000
    assert [a['slot'] for a in run['attempts']]==['BALANCED','LOWER']
    folder=ledger.root/IDENTITY
    snapshot=OUT/'canonical-live-journal-snapshot';snapshot.mkdir(exist_ok=True)
    for p in ledger.root.rglob('*'):
        if p.is_file() and p.name!='execution.lock':
            q=snapshot/p.relative_to(ledger.root);q.parent.mkdir(parents=True,exist_ok=True)
            if q.exists():assert q.read_bytes()==p.read_bytes()
            else:shutil.copyfile(p,q)
    seal={'events':events,'chain_tip':jhash,'sha256':sha(ledger.path.read_bytes()),'scope_status':run['status'],'medium_calls':0}
    if (OUT/'journal-seal.json').exists():assert read(OUT/'journal-seal.json')==seal
    else:save(OUT/'journal-seal.json',seal)
    measurements=[];comparisons=[];fresh=[]
    with ExitStack() as g:
        guard(g);g.enter_context(patch('scipy.optimize.milp',side_effect=AssertionError('No solver permitted during review')))
        for case,attempt in zip((c for c in cases() if c['effort']=='low'),run['attempts']):
            slot=case['id'];a=case['authority'];assert slot==attempt['slot']
            requests=attempt['requests'];assert len(requests)==2 and attempt['tool_calls']==1 and attempt['remaining_pair_reservation']==0
            original=deepcopy(case['original']);initial,_=first(a,original,'low')
            assert read(folder/(slot+'-draft-request.json'))==initial
            responses=[]
            for q in requests:
                phase=q['phase'];raw=(folder/(slot+'-'+phase+'-response.raw')).read_bytes();v=decode_envelope(raw)
                assert sha(raw)==q['raw_sha256'] and v['usage']==q['usage']
                assert v['model']=='gpt-6-luna' and v['reasoning']['effort']=='low' and v['status']=='completed'
                assert fingerprint(read(folder/(slot+'-'+phase+'-request.json')))==q['request_sha256']
                standard,upper=decimal_cost(v['usage']);assert standard==q['cost']['standard_usage_derived_nano'] and upper==q['accounted_nano']
                measurements.append({'profile':slot,'phase':phase,'provider_latency_seconds':q['provider_latency_seconds'],
                    'input_tokens':v['usage']['input_tokens'],'output_tokens':v['usage']['output_tokens'],
                    'reasoning_tokens_included':v['usage']['output_tokens_details']['reasoning_tokens'],
                    'complete_usage':v['usage'],'standard_usage_derived_nano':standard,'accounted_upper_nano':upper,
                    'request_sha256':q['request_sha256'],'response_sha256':q['raw_sha256'],'invoice':None})
                responses.append(v)
            v1,v2=responses;call=tool_call(v1);args=(folder/(slot+'-tool-arguments.raw.json')).read_text(encoding='utf-8')
            assert args==call['arguments'];draft=parse(args,tool_schema(a)['parameters'])['draft']
            t=time.perf_counter();tool=check_programme_draft(a,args);tool_seconds=time.perf_counter()-t
            assert tool==read(folder/(slot+'-tool-result.json')) and fingerprint(tool)==attempt['tool_result_sha256']
            assert final(initial,v1,call,tool,a)==read(folder/(slot+'-final-request.json'))
            text=response_text(v2);assert text==(folder/(slot+'-final-prescription.raw.txt')).read_text(encoding='utf-8')
            saved=read(folder/(slot+'-final-result.json'));assert fingerprint(saved)==attempt['result_sha256']
            t=time.perf_counter();checked=final_assessment(a,text);final_seconds=time.perf_counter()-t
            assert all(fingerprint(checked[k])==fingerprint(saved[k]) for k in checked)
            assert not saved['accepted'] and saved['publication'] is None and not a.screen['private_alpha_screening_passed']
            final_wire=json.loads(text);draft_check=assess(a.base,draft)
            assert draft_check['status']==tool['independent_status']
            A=read(ROOT/'.training-evaluation/stage7c1-ai-led-benchmark/A'/(slot+'.json'))
            awire=from_control(a.base,A['construction']['raw'],A['construction']['purposes'])
            awire['assessment']=A['construction']['raw']['assessment']
            candidates={
                'ORIGINAL':original,
                'DRAFT':{'wire':draft,'frozen_result':draft_check,'measured':calculate(a.base,draft,draft_check)},
                'FINAL':{'wire':final_wire,'frozen_result':checked,'measured':calculate(a.base,final_wire,checked)},
                'PYTHON_CONTROL':{'wire':awire,'frozen_result':A['benchmark_assessment'],'measured':calculate(a.base,awire,A['benchmark_assessment']),'original':A}}
            for label,record in candidates.items():
                write(OUT/'review-v2/programmes'/(slot+'-'+label+'.md'),render(a.base,record['wire'],record['measured'],slot+' '+label))
            record={'synthetic':True,'profile':slot,'exact_original_input':a.original,'authority':a.base.data,'screening':a.screen,
                'candidates':candidates,'raw_tool_arguments':args,'tool_result':tool,'live_saved_result':saved,
                'original_to_draft':delta(original['wire'],draft),'draft_to_final':delta(draft,final_wire),
                'clinical_choices_unchanged_after_tool':choices(draft)==choices(final_wire),
                'offline_replay_seconds':{'tool':tool_seconds,'final_independent':final_seconds},'all_unaccepted':True,'qualified_review':None}
            save(OUT/'review-v2/full'/(slot+'-complete-comparison.json'),record);comparisons.append(record)
            fresh.append({'profile':slot,'fresh_result_matches':True,'tool_result_matches':True,'dynamic_request_matches':True,
                          'original_request_sha256':original['measurement']['request_sha256'],'original_provider_sha256':original['measurement']['raw_response_sha256'],
                          'offline_replay_seconds':record['offline_replay_seconds'],'live_pair_elapsed_seconds':saved['elapsed_seconds']})
            # Source labels/dispositions masked, clinical choices and concerns retained.
            nf=OUT/'review-v2/neutral'/slot;mapping={'W':'DRAFT','X':'PYTHON_CONTROL','Y':'FINAL','Z':'ORIGINAL'} if slot=='BALANCED' else {'W':'FINAL','X':'ORIGINAL','Y':'DRAFT','Z':'PYTHON_CONTROL'}
            save(nf/'athlete-and-requirements.json',{'synthetic':True,'assessment':a.original,'requirements':a.base.payload()['requirements'],'screening':a.screen})
            for label,key in mapping.items():
                rec=candidates[key];w=rec['wire'];view={k:w[k] for k in ('assessment','decision','questions','sessions')}
                save(nf/(label+'.json'),{'clinical_proposal':view,'preparation':rec['measured'].get('preparation'),'workload':rec['measured'].get('groups'),
                    'regional':rec['measured'].get('regional_and_muscle_audit'),'session_measures':rec['measured'].get('sessions'),'no_prescription':w['decision']!='programme','accepted':False})
                assert view['sessions']==w['sessions']
            save(OUT/'review-v2'/(slot+'-neutral-mapping-SEPARATE.json'),mapping)
            save(nf/'blank-review-form.json',{'qualified_reviewer':None,'assessment_complete':False,'clinical_issues':[],
                'questions':['Assess the full week and actual objectives, not a numerical score.','Identify meaningful stimulus, exercise redundancy, sequencing, fatigue, duration and calibration concerns.','Do not rank a clarification as if it contained an unseen workout.','Identify acceptable tradeoffs versus mandatory failures; all proposals remain unaccepted.']})
    save(OUT/'review-v2/request-measurements.json',measurements)
    save(OUT/'review-v2/replay-verification.json',{'attempts':fresh,'requests':4,'raw_hashes_and_decimal_costs':4,'provider_calls_during_review':0,'solver_calls':0,'historical_preservation':history})
    save(OUT/'review-v2/summary.json',[{'profile':r['profile'],'clinical_choices_unchanged_after_tool':r['clinical_choices_unchanged_after_tool'],
        'candidates':{k:{'status':v['frozen_result']['status'],'decision':v['wire']['decision'],'working_sets':v['measured'].get('working_sets'),
          'workload_violations':v['measured'].get('workload_violations'),'sessions':v['measured'].get('sessions'),'contextual':v['measured'].get('contextual_findings')} for k,v in r['candidates'].items()}} for r in comparisons])
    preserve();print('Four live responses, two complete comparisons and neutral packets verified offline; no new calls.')

if __name__=='__main__':run()
