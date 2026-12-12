"""Exact live-evidence replay and Stage8.2 comparison. No provider or solver."""
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(ROOT),str(ROOT/'backend'),str(ROOT/'scripts')]
import json,shutil,time
from collections import Counter
from contextlib import ExitStack
from unittest.mock import patch
import stage83_binding as b
from experiments.stage7c4.requests import tool_call
from experiments.stage6e2.adapter import decode_envelope,response_text
from experiments.stage7b2.evaluate import guard
from stage82_review import render,table,write,save
from stage7c5_review import decimal_cost,delta,choices

OUT=ROOT/'.training-evaluation/stage84-live-benchmark'
IDENTITY='stage81-owner-stage84-low-20261212-01'
EXPECTED='5f378ffbab7a7039356b22d07628688adcb82f5360ad331fd6cae48a93207245'

def preserve():
    baseline=b.read(OUT/'baseline.json')
    for group in ('sources','frozen_runtime','readiness_evidence','old_journals','old_scope_files'):
        for n,h in baseline[group].items():assert b.sha((ROOT/n).read_bytes())==h,n
    ledger=b.Ledger();raw=ledger.path.read_bytes();before=(OUT/'canonical-before.jsonl').read_bytes();c=baseline['canonical_before']
    assert len(before)==c['bytes'] and b.sha(before)==c['sha256'] and raw[:len(before)]==before
    state,events,tip=ledger.load()
    assert all(b.fingerprint(state['runs'][k])==b.fingerprint(v) for k,v in c['state']['runs'].items())
    # Rebuild the SAME manifest after the explicitly authorised journal append.
    # Do not invoke the old cold whole-journal-hash preservation check, backdate,
    # seed its verification cache or alter any frozen validator/source.
    data=b.read(b.OUT/'frozen/execution-manifest.json')
    assert b.fingerprint(data)==EXPECTED==b.fingerprint(b.build())
    return {**{g:len(baseline[g]) for g in ('sources','frozen_runtime','readiness_evidence','old_journals','old_scope_files')},
        'canonical_before_events':c['events'],'canonical_after_events':events,'original_journal_prefix_byte_identical':True,
        'old_scope_states_unchanged':True,'manifest_reconstruction_exact':True}

def distribution(w):
    return dict(sorted(Counter(sum(t['repeat'] for t in e['working']) for s in w['sessions'].values() for e in s['exercises']).items()))

def run():
    history=preserve();ledger=b.Ledger();state,events,tip=ledger.load();scope=state['runs'][IDENTITY]
    assert events==70 and scope['status']=='complete_awaiting_review'
    assert scope['approval']['cap_nano']==2392500000 and scope['approval']['manifest_sha256']==EXPECTED
    assert [a['slot'] for a in scope['attempts']]==['BALANCED','LOWER']
    folder=ledger.root/IDENTITY
    snapshot=OUT/'canonical-live-journal-snapshot';snapshot.mkdir(exist_ok=True)
    for p in [ledger.path,*folder.rglob('*')]:
        if not p.is_file():continue
        q=snapshot/p.relative_to(ledger.root);q.parent.mkdir(parents=True,exist_ok=True)
        if q.exists():assert q.read_bytes()==p.read_bytes()
        else:shutil.copyfile(p,q)
    seal={'events':events,'tip':tip,'sha256':b.sha(ledger.path.read_bytes()),'scope_status':scope['status'],'approval_consumed':True}
    save(OUT/'journal-seal.json',seal)
    measurements=[];checks=[];workouts=[];comparison=['# Stage 8.2 versus Stage 8.4 — complete comparisons\n',
        'Exact frozen athlete inputs, policy, credits, timing, catalogue and validators; only initial instructions changed. One paired generation per profile per stage, not a repeated controlled efficacy study. All proposals remain unaccepted.\n']
    with ExitStack() as stack:
        guard(stack);stack.enter_context(patch('scipy.optimize.milp',side_effect=AssertionError('No optimiser during review')))
        for attempt in scope['attempts']:
            slot=attempt['slot'];a=next(a for a in b.binding.cases() if a.id==slot)
            assert len(attempt['requests'])==2 and attempt['tool_calls']==1 and attempt['remaining_pair_reservation']==0
            first,_=b.first(a);assert b.fingerprint(first)==b.fingerprint(b.read(folder/(slot+'-draft-request.json')))
            responses=[]
            for q in attempt['requests']:
                phase=q['phase'];raw=(folder/(slot+'-'+phase+'-response.raw')).read_bytes();v=decode_envelope(raw)
                assert b.sha(raw)==q['raw_sha256'] and b.fingerprint(v['usage'])==b.fingerprint(q['usage'])
                assert v['model']=='gpt-6-luna' and v['reasoning']['effort']=='low' and v['status']=='completed'
                assert b.fingerprint(b.read(folder/(slot+'-'+phase+'-request.json')))==q['request_sha256']
                standard,upper=decimal_cost(v['usage']);assert standard==q['cost']['standard_usage_derived_nano'] and upper==q['accounted_nano']
                measurements.append({'profile':slot,'phase':phase,'provider_latency_seconds':q['provider_latency_seconds'],'usage':v['usage'],
                    'standard_usage_derived_nano':standard,'accounted_upper_nano':upper,'invoice':None,'request_sha256':q['request_sha256'],'raw_response_sha256':q['raw_sha256']})
                responses.append(v)
            call=tool_call(responses[0]);args=(folder/(slot+'-tool-arguments.raw.json')).read_text(encoding='utf-8')
            assert args==call['arguments'];draft=json.loads(args)['draft']
            t=time.perf_counter();tool=b.diagnostic(a,args);diagnostic_seconds=time.perf_counter()-t
            assert b.fingerprint(tool)==b.fingerprint(b.read(folder/(slot+'-tool-result.json')))==attempt['tool_result_sha256']
            assert b.fingerprint(b.final(a,first,responses[0],tool))==b.fingerprint(b.read(folder/(slot+'-final-request.json')))
            text=response_text(responses[1]);assert text==(folder/(slot+'-final-prescription.raw.txt')).read_text(encoding='utf-8')
            final=json.loads(text);saved=b.read(folder/(slot+'-final-result.json'));assert b.fingerprint(saved)==attempt['result_sha256']
            t=time.perf_counter();assessed=b.final_assessment(a,text);assessment_seconds=time.perf_counter()-t
            assert saved['draft_sha256']==b.fingerprint(draft)==tool['draft_sha256']
            assert assessed['draft_sha256']==b.fingerprint(final)
            assert all(b.fingerprint(v)==b.fingerprint(saved[k]) for k,v in assessed.items() if k!='draft_sha256')
            baseline=b.read(ROOT/'.training-evaluation/stage82-live-benchmark/review/full'/(slot+'-complete-comparison.json'))
            assert baseline['exact_athlete']==a.original and baseline['authority']==a.state()
            assert not saved['accepted'] and not saved['private_alpha_eligible'] and saved['publication'] is None
            record={'profile':slot,'synthetic':True,'exact_athlete':a.original,'authority':a.state(),'roadmap':a.base.data['roadmap'],
                'stage82':{phase:baseline[phase] for phase in ('draft','final')},
                'stage84':{'draft':{'wire':draft,'assessment':tool['assessment']},'final':{'wire':final,'assessment':assessed}},
                'stage84_draft_to_final':delta(draft,final),'stage82_final_to_stage84_final':delta(baseline['final']['wire'],final),
                'all_unaccepted':True,'qualified_review':None}
            save(OUT/'review/full'/(slot+'-complete-comparison.json'),record)
            for phase,wire,result in [('draft',draft,tool['assessment']),('final',final,assessed)]:
                md=render(slot,'Stage8.4 '+phase,wire,result);write(OUT/'review/programmes'/(slot+'-'+phase+'.md'),md);workouts.append(md)
            comparison += [f'## {slot}\n',table(['Stage / phase','Mandatory status','Weekly performed working sets','Exercise instances','Sets/exercise distribution (sets: instances)'],
                [[stage+' '+phase,candidate['assessment']['status'],candidate['assessment']['measurements']['weekly_working_sets'],sum(len(s['exercises']) for s in candidate['wire']['sessions'].values()),json.dumps(distribution(candidate['wire']))] for stage,candidates in [('8.2',record['stage82']),('8.4',record['stage84'])] for phase,candidate in candidates.items()]),
                'Muscle counts overlap; do not sum them as performed sets. Supporting/indirect is the raw count; equivalent = direct +0.5supporting under the retained engineering convention, not measured biology.\n',
                table(['Muscle','8.2 final direct / indirect / equivalent','8.4 draft direct / indirect / equivalent','8.4 final direct / indirect / equivalent'],
                    [[muscle]+[' / '.join(str(m[muscle][k]) for k in ('direct_sets','supporting_sets','equivalent_sets')) for m in [baseline['final']['assessment']['measurements']['muscles'],tool['assessment']['measurements']['muscles'],assessed['measurements']['muscles']]] for muscle in assessed['measurements']['muscles']]),
                table(['Day','8.2 final minutes','8.4 draft minutes','8.4 final minutes','Preference / max minutes'],
                    [[d,baseline['final']['assessment']['measurements']['sessions'][d]['calculated_seconds']/60,tool['assessment']['measurements']['sessions'][d]['calculated_seconds']/60,s['calculated_seconds']/60,f"{s['preferred_minutes']} / {float(s['maximum_seconds'])/60:g}"] for d,s in assessed['measurements']['sessions'].items()]),
                '### Exact changes following the Stage8.4 diagnostic\n','```json\n'+json.dumps(record['stage84_draft_to_final'],indent=2)+'\n```\n']
            checks.append({'profile':slot,'draft_and_final_replays_match':True,'exact_initial_and_dynamic_requests_match':True,
                'clinical_choices_unchanged_after_diagnostic':choices(draft)==choices(final),'draft_status':tool['assessment']['status'],'final_status':assessed['status'],
                'offline_replay_seconds':{'diagnostic':diagnostic_seconds,'final':assessment_seconds}})
    save(OUT/'review/request-measurements.json',measurements)
    totals={'provider_requests':4,'diagnostic_calls':2,'drafts':2,'finals':2,
        'input_tokens':sum(m['usage']['input_tokens'] for m in measurements),'output_tokens':sum(m['usage']['output_tokens'] for m in measurements),
        'reasoning_included_in_output':sum(m['usage']['output_tokens_details']['reasoning_tokens'] for m in measurements),
        'standard_usage_derived_nano':sum(m['standard_usage_derived_nano'] for m in measurements),'accounted_upper_nano':sum(m['accounted_upper_nano'] for m in measurements),
        'invoice':None,'accepted':False,'approval_consumed':True,'gates':'CLOSED'}
    save(OUT/'review/accounting-summary.json',totals)
    save(OUT/'review/replay-verification.json',{'profiles':checks,'requests_and_decimal_reconciliations':4,'paid_calls_during_review':0,'solver_calls':0,'preservation':history})
    write(ROOT/'docs/STAGE84_COMPLETE_WORKOUTS.md','# Stage 8.4 — every complete draft and final workout\n\nActual retained prescriptions; no source repair or rewritten workout. All four are research-only and unaccepted.\n\n'+'\n---\n\n'.join(workouts))
    write(ROOT/'docs/STAGE84_PROGRAMME_COMPARISON.md','\n'.join(comparison))
    write(ROOT/'docs/STAGE84_REQUEST_ACCOUNTING.md','# Stage8.4 — actual request accounting\n\nUsage-derived costs, not invoices. Reasoning is already included in output. The conservative upper retains the frozen10%premium.\n'+
        table(['Profile','Phase','Input','Output incl. reasoning','Reasoning subset','Provider wall seconds','Usage-derived USD','Accounted upper USD'],
            [[m['profile'],m['phase'],m['usage']['input_tokens'],m['usage']['output_tokens'],m['usage']['output_tokens_details']['reasoning_tokens'],f"{m['provider_latency_seconds']:.6f}",f"{m['standard_usage_derived_nano']/1e9:.9f}",f"{m['accounted_upper_nano']/1e9:.9f}"] for m in measurements])+
        f"\nTotal: {totals['input_tokens']}input, {totals['output_tokens']}output including{totals['reasoning_included_in_output']}reasoning. Usage-derived USD{totals['standard_usage_derived_nano']/1e9:.9f}; accounted USD{totals['accounted_upper_nano']/1e9:.9f}; ceiling USD2.3925. Approval consumed, no residual authority.\n")
    preserve();assert b.sha(ledger.path.read_bytes())==seal['sha256'];print(json.dumps({'totals':totals,'replays':checks,'journal_events':events}))

if __name__=='__main__':run()
