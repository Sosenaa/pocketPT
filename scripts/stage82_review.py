"""Read-only review of the consumed Stage 8.2 scope; never sends provider requests."""
from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT/'backend'), str(ROOT/'scripts')]
import json, shutil, time
from contextlib import ExitStack
from unittest.mock import patch
from experiments.stage81.binding import OUT as READY, cases, first, final, diagnostic, final_assessment
from experiments.stage81.manifest import Manifest
from experiments.stage81.ledger import Ledger
from experiments.stage7c4.requests import tool_call
from experiments.stage6e2.adapter import decode_envelope, response_text
from experiments.stage6d.contracts import fingerprint
from experiments.stage7b2.evaluate import guard
from stage7c5_review import decimal_cost, choices, delta

OUT = ROOT/'.training-evaluation/stage82-live-benchmark'
IDENTITY = 'stage81-owner-stage82-low-20261212-01'
MANIFEST = 'd82ac166f79414475fe2a0cf20e4a754fc3f56c698c9efe1520a5d0012cf8a88'

def read(p): return json.loads(p.read_text(encoding='utf-8'))
def sha(b):
    from hashlib import sha256
    return sha256(b).hexdigest()
def save(p, v):
    p.parent.mkdir(parents=True, exist_ok=True)
    if p.exists(): assert fingerprint(read(p)) == fingerprint(v), str(p)
    else: p.write_text(json.dumps(v, indent=2, ensure_ascii=False)+'\n', encoding='utf-8')
def write(p, s):
    p.parent.mkdir(parents=True, exist_ok=True)
    if p.exists(): assert p.read_text(encoding='utf-8') == s, str(p)
    else: p.write_text(s, encoding='utf-8')
def preserve():
    b = read(OUT/'baseline.json')
    for group in ('sources','readiness_evidence','old_journals'):
        for n, h in b[group].items(): assert sha((ROOT/n).read_bytes()) == h, n
    return {g:len(b[g]) for g in ('sources','readiness_evidence','old_journals')}
def text(x): return str(x).replace('|','/').replace('\n',' ')
def table(headers, rows):
    return '\n'+'| '+' | '.join(headers)+' |\n|'+'|'.join(['---']*len(headers))+'|\n'+''.join('| '+' | '.join(text(c) for c in r)+' |\n' for r in rows)+'\n'
def doses(e):
    return '; '.join(f"{s['repeat']} x {s['reps_min']}–{s['reps_max']}" for s in e['working'])
def render(slot, phase, wire, result):
    m = result['measurements']; block = result['block']
    lines = [f'# {slot} — {phase}\n', 'Synthetic research proposal. Unaccepted; screening incomplete; no actual loads or recovery observations.\n',
             f"Disposition: `{result['status']}`. Mandatory failures: {len(result['mandatory_failures'])}.\n",
             '## Model assessment\n', wire['assessment']+'\n']
    for day, session in wire['sessions'].items():
        s = m['sessions'][day]; actual = next(w for w in block['weeks'][0]['workouts'] if w['day_name']==day)
        lines += [f'## {day} — {session["purpose"]}\n',session['reason']+'\n',
                  f"Calculated {s['calculated_seconds']} seconds ({s['calculated_seconds']/60:g} minutes); preferred {s['preferred_minutes']} minutes; maximum {s['maximum_seconds']} seconds.\n"]
        rows = []
        for order, e in enumerate(session['exercises'], 1):
            projected = next(x for x in actual['exercises'] if x['exercise_key']==e['exercise_key'])
            warm = [t for t in projected['typed_prescription']['sets'] if t['set_type']=='warmup']
            rows.append([order, projected['name']+' (`'+e['exercise_key']+'`)', doses(e),
                '; '.join(str(s['rest_seconds']) for s in e['working']),
                '; '.join(str(s['rir']) for s in e['working']),
                '; '.join(f"{s['repeat']} x {s['reps_min']}–{s['reps_max']}, {s['rest_seconds']}s, RIR{s['rir']}" for s in warm) or 'Rehearsal reused; no extra ramp set', e['role']])
        lines += [table(['Order','Exercise','Working sets x reps','Rest (s)','RIR','Python warmup projection (not working sets)','Role'],rows)]
        lines += ['Selection explanations:\n']+[f"- **{e['exercise_key']}**: {e['reason']}\n" for e in session['exercises']]
    lines += ['## Weekly workload\n',f"{m['weekly_working_sets']} actual working sets. No total-week cap. Muscle credits overlap; never sum them as performed sets. Supporting sets are raw indirect counts; equivalent = direct + 0.5 x supporting under the frozen engineering credit policy, not measured biological stimulus.\n",
              table(['Muscle','Direct','Supporting / indirect','Equivalent proxy'],[[k,v['direct_sets'],v['supporting_sets'],v['equivalent_sets']] for k,v in m['muscles'].items()]),
              '## Diagnostic observations (not an acceptance decision)\n', '```json\n'+json.dumps(result['coaching_observations'],indent=2)+'\n```\n',
              '## Calibration and progression\n',
              'All loads remain unknown. The following are mechanical safety/calibration projections, distinct from the AI working prescription and not completed athlete observations. Warmup reps/rest are engineering defaults; adequacy still needs individual review.\n']
    seen=set()
    for c in result['calibration']:
        k=(c['status'],c['guidance'])
        if k not in seen: lines += [f"- {c['status']}: {c['guidance']}\n"];seen.add(k)
    lines += ['\nThe research roadmap retains its evidence-review hold; no fixed load increase or automatic progression is activated. Full exact roadmap, preparation and per-exercise calibration are in the accompanying JSON.\n']
    return '\n'.join(lines)

def run():
    history = preserve(); manifest=Manifest(read(READY/'frozen/execution-manifest.json')); assert manifest.hash==MANIFEST
    ledger=Ledger(); state, events, tip=ledger.load(); assert set(state['runs'])=={IDENTITY}
    scope=state['runs'][IDENTITY]; assert scope['status']=='complete_awaiting_review'
    assert scope['approval']['model']=='gpt-6-luna' and scope['approval']['effort']=='low' and scope['approval']['cap_nano']==4785000000
    assert [x['slot'] for x in scope['attempts']]==['BALANCED','LOWER','REGIONAL','BEGINNER']
    folder=ledger.root/IDENTITY
    for p in ledger.root.rglob('*'):
        if p.is_file() and p.name!='execution.lock':
            q=OUT/'canonical-live-journal-snapshot'/p.relative_to(ledger.root);q.parent.mkdir(parents=True,exist_ok=True)
            if q.exists():assert q.read_bytes()==p.read_bytes()
            else:shutil.copyfile(p,q)
    seal={'events':events,'chain_tip':tip,'sha256':sha(ledger.path.read_bytes()),'status':scope['status'],'approval_consumed':True}
    save(OUT/'journal-seal.json',seal)
    requests=[];records=[];checks=[];all_workouts=[];compare=['# Stage 8.2 — historical comparisons\n',
        'All synthetic and unaccepted. Historical outcomes retain their original policies/dispositions. Different duration engines and changed policies confound direct comparisons; pass rates do not establish better model capability. Historical Medium is retained evidence only; no new Medium requests.\n']
    with ExitStack() as stack:
        guard(stack)
        stack.enter_context(patch('scipy.optimize.milp',side_effect=AssertionError('No optimiser allowed during review')))
        for a, attempt in zip(cases(),scope['attempts']):
            slot=a.id; assert slot==attempt['slot'] and len(attempt['requests'])==2 and attempt['tool_calls']==1 and attempt['remaining_pair_reservation']==0
            initial,_=first(a);assert fingerprint(initial)==fingerprint(read(folder/(slot+'-draft-request.json')))
            responses=[]
            for request in attempt['requests']:
                phase=request['phase'];raw=(folder/(slot+'-'+phase+'-response.raw')).read_bytes();value=decode_envelope(raw)
                assert sha(raw)==request['raw_sha256'] and fingerprint(value['usage'])==fingerprint(request['usage'])
                assert value['model']=='gpt-6-luna' and value['reasoning']['effort']=='low' and value['status']=='completed'
                options=read(folder/(slot+'-'+phase+'-request.json'))
                assert fingerprint(options)==request['request_sha256'] and options['max_output_tokens']==25000
                standard,upper=decimal_cost(value['usage']);assert standard==request['cost']['standard_usage_derived_nano'] and upper==request['accounted_nano']
                requests.append({'profile':slot,'phase':phase,'provider_latency_seconds':request['provider_latency_seconds'],
                    'usage':value['usage'],'standard_usage_derived_nano':standard,'accounted_upper_nano':upper,
                    'request_sha256':request['request_sha256'],'raw_response_sha256':sha(raw),'invoice':None})
                responses.append(value)
            call=tool_call(responses[0]);args=(folder/(slot+'-tool-arguments.raw.json')).read_text(encoding='utf-8')
            assert call['arguments']==args;draft=json.loads(args)['draft']
            t=time.perf_counter();tool=diagnostic(a,args);dt=time.perf_counter()-t
            assert fingerprint(tool)==fingerprint(read(folder/(slot+'-tool-result.json')))==attempt['tool_result_sha256']
            assert fingerprint(final(a,initial,responses[0],tool))==fingerprint(read(folder/(slot+'-final-request.json')))
            prescription=response_text(responses[1]);assert prescription==(folder/(slot+'-final-prescription.raw.txt')).read_text(encoding='utf-8')
            saved=read(folder/(slot+'-final-result.json'));assert fingerprint(saved)==attempt['result_sha256']
            t=time.perf_counter();checked=final_assessment(a,prescription);ft=time.perf_counter()-t
            # The operational adapter deliberately stores the originating DRAFT
            # identity here; fresh assess() names its FINAL wire hash the same way.
            # Verify both exact identities rather than conflating those meanings.
            assert saved['draft_sha256']==fingerprint(draft)==tool['draft_sha256']
            assert checked['draft_sha256']==fingerprint(json.loads(prescription))
            assert all(fingerprint(v)==fingerprint(saved[k]) for k,v in checked.items() if k!='draft_sha256')
            assert not saved['accepted'] and saved['publication'] is None and not saved['private_alpha_eligible']
            wire=json.loads(prescription);clinical_same=choices(draft)==choices(wire)
            old=read(ROOT/'.training-evaluation/stage7c3-live-benchmark/review/full'/(slot+'-complete-comparison.json'))
            record={'synthetic':True,'profile':slot,'exact_athlete':a.original,'authority':a.state(),'roadmap':a.base.data['roadmap'],
                'draft':{'wire':draft,'assessment':tool['assessment']},'final':{'wire':wire,'assessment':checked},
                'draft_to_final':delta(draft,wire),'clinical_choices_unchanged':clinical_same,
                'assessment_changed':draft['assessment']!=wire['assessment'],'historical':old,
                'all_programmes_unaccepted':True,'qualified_review':None}
            save(OUT/'review/full'/(slot+'-complete-comparison.json'),record);records.append(record)
            for phase,w,result in [('draft',draft,tool['assessment']),('final',wire,checked)]:
                rendered=render(slot,phase,w,result);write(OUT/'review/programmes'/(slot+'-'+phase+'.md'),rendered);all_workouts.append(rendered)
                assert sum(s['repeat'] for session in w['sessions'].values() for e in session['exercises'] for s in e['working'])==result['measurements']['weekly_working_sets']
            compare += [f'## {slot}\n',table(['Candidate','Original disposition','Working sets','Estimated minutes in day order'],
                [[k,v['frozen_result']['status'],v['measured'].get('working_sets'),', '.join(f"{d} {s['actual_minutes']:g}" for d,s in (v['measured'].get('sessions') or {}).items()) or 'No programme'] for k,v in old['candidates'].items()]+
                [[f'Stage8.2 {phase}',r['status'],r['measurements']['weekly_working_sets'],', '.join(f"{d} {s['calculated_seconds']/60:g}" for d,s in r['measurements']['sessions'].items())] for phase,r in [('draft',tool['assessment']),('final',checked)]]),
                'Supporting / indirect means raw counts, not half-weighted credits. Historical and new muscle credit conventions are engineering approximations.\n']
            muscles=checked['measurements']['muscles']
            old_ledgers={k:((v['measured'].get('regional_and_muscle_audit') or {}).get('weeks') or [{}])[0].get('muscles',{}) for k,v in old['candidates'].items()}
            compare += [table(['Muscle','Python direct/indirect/equiv','Old AI Low direct/indirect/equiv','Old AI Medium direct/indirect/equiv','New draft direct/indirect/equiv','New final direct/indirect/equiv'],
                [[muscle]+[' / '.join(str(ledger[muscle][key]) for key in ('direct_sets','supporting_sets','equivalent_sets')) if muscle in ledger else 'No programme / unavailable' for ledger in [old_ledgers['PYTHON_CONTROL'],old_ledgers['LOW'],old_ledgers['MEDIUM'],tool['assessment']['measurements']['muscles'],muscles]] for muscle in muscles]),
                f'Clinical exercise/order/dose changes after diagnostics: {not clinical_same}. Exact per-day differences are retained in JSON.\n']
            checks.append({'profile':slot,'draft_replay_matches':True,'final_replay_matches':True,'initial_request_matches':True,'exact_diagnostic_continuation_matches':True,
                'clinical_choices_unchanged':clinical_same,'draft_to_final':record['draft_to_final'],'assessment_changed':record['assessment_changed'],
                'offline_replay_seconds':{'diagnostic':dt,'final':ft},'draft_status':tool['assessment']['status'],'final_status':checked['status']})
    save(OUT/'review/request-measurements.json',requests)
    replay_path=OUT/'review/replay-verification.json'
    if replay_path.exists():
        i=2
        while (OUT/f'review/replay-verification-{i}.json').exists():i+=1
        replay_path=OUT/f'review/replay-verification-{i}.json'
    save(replay_path,{'profiles':checks,'requests_verified':len(requests),'provider_calls_during_review':0,'solver_calls':0,'preservation':history})
    total={'provider_requests':len(requests),'programmes':len(records),'drafts':len(records),'finals':len(records),'tool_calls':4,
        'standard_usage_derived_nano':sum(r['standard_usage_derived_nano'] for r in requests),
        'accounted_upper_nano':sum(r['accounted_upper_nano'] for r in requests),
        'input_tokens':sum(r['usage']['input_tokens'] for r in requests),'output_tokens':sum(r['usage']['output_tokens'] for r in requests),
        'reasoning_tokens_included_in_output':sum(r['usage']['output_tokens_details']['reasoning_tokens'] for r in requests),
        'accepted':False,'invoice':None,'approval_consumed':True,'gates':'CLOSED'}
    save(OUT/'review/accounting-summary.json',total)
    write(ROOT/'docs/STAGE82_REQUEST_ACCOUNTING.md','# Stage 8.2 — actual request accounting\n\nUsage-derived amounts, not provider invoices. Reasoning is included in output, never charged twice. Conservative accounting retains the frozen 10% regional upper allowance.\n'+
        table(['Profile','Phase','Input tokens','Output incl. reasoning','Reasoning subset','Provider wall seconds','Usage-derived USD','Accounted upper USD'],
        [[r['profile'],r['phase'],r['usage']['input_tokens'],r['usage']['output_tokens'],r['usage']['output_tokens_details']['reasoning_tokens'],f"{r['provider_latency_seconds']:.6f}",f"{r['standard_usage_derived_nano']/1e9:.9f}",f"{r['accounted_upper_nano']/1e9:.9f}"] for r in requests])+
        f"\nTotal input {total['input_tokens']}; output {total['output_tokens']}, including {total['reasoning_tokens_included_in_output']} reasoning tokens. Usage-derived USD{total['standard_usage_derived_nano']/1e9:.9f}; accounted upper USD{total['accounted_upper_nano']/1e9:.9f}. Approved ceiling USD4.785; consumed scope cannot be reused.\n")
    recent=[]
    for slot in ('BALANCED','LOWER'):
        previous=read(ROOT/'.training-evaluation/stage7c5-low-tool-review/review-v2/full'/(slot+'-complete-comparison.json'))
        recent.append(previous)
    save(OUT/'review/recent-historical-tool-comparisons.json',recent)
    write(ROOT/'docs/STAGE82_RECENT_TOOL_COMPARISON.md','# Stage 8.2 versus the retained Stage 7C.5 Low tool review\n\nHistorical evidence only; neither rerun nor reclassified. Complete original programmes and diagnostics are retained in review/recent-historical-tool-comparisons.json and the nested historical review archive.\n'+
        ''.join(f"\n## {r['profile']}\n"+table(['Old candidate','Old disposition','Working sets','Calculated minutes in day order'],
            [[k,v['frozen_result']['status'],v['measured'].get('working_sets'),', '.join(f"{d} {s['actual_minutes']:g}" for d,s in (v['measured'].get('sessions') or {}).items()) or 'No programme'] for k,v in r['candidates'].items()])+f"\nStage8.2 final: {next(x for x in records if x['profile']==r['profile'])['final']['assessment']['measurements']['weekly_working_sets']} sets, valid awaiting review. Changed inputs include simplified policy and fresh-generation instruction; this is not a controlled attribution of improvement to the model.\n" for r in recent))
    write(ROOT/'docs/STAGE82_COMPLETE_WORKOUTS.md','# Stage 8.2 — all complete draft and final workouts\n\nNo programmes accepted. All eight proposals below are the actual retained model prescriptions, without corrections.\n\n'+'\n---\n\n'.join(all_workouts))
    write(ROOT/'docs/STAGE82_PROGRAMME_COMPARISONS.md','\n'.join(compare))
    preserve();assert sha(ledger.path.read_bytes())==seal['sha256'];manifest.verify()
    print(json.dumps({'totals':total,'clinical_changes':[(r['profile'],not r['clinical_choices_unchanged']) for r in records],'journal_events':events}))

if __name__=='__main__':run()
