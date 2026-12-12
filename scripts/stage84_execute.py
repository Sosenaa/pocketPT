"""One-use operator for the owner's exact Stage8.4 approval; not a new adapter."""
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(ROOT),str(ROOT/'backend'),str(ROOT/'scripts')]
import os,time,json,subprocess,shutil
from datetime import datetime,timedelta,timezone
from dotenv import dotenv_values
import stage83_binding as b

OUT=ROOT/'.training-evaluation/stage84-live-benchmark'
IDENTITY='stage81-owner-stage84-low-20261212-01'
EXPECTED='5f378ffbab7a7039356b22d07628688adcb82f5360ad331fd6cae48a93207245'

def run():
    assert not OUT.exists(),'Existing Stage8.4 evidence; never repeat/resume/reset this operator.'
    m=b.Manifest(b.read(b.OUT/'frozen/execution-manifest.json'));assert m.hash==EXPECTED
    assert [r['slot'] for r in m.data['attempts']]==['BALANCED','LOWER']
    assert m.data['max_requests']==4 and m.data['proposed_cap_nano']==2392500000
    assert m.data['request_reserve_nano']==598125000 and m.data['pair_reserve_nano']==1196250000
    for row in m.data['attempts']:
        actual,_=b.first(m.case(row['slot']))
        assert b.fingerprint(actual)==row['measurement']['request_sha256']==b.fingerprint(b.read(b.OUT/'frozen/requests'/(row['slot']+'.json')))
    key=dotenv_values(ROOT/'.env',interpolate=False).get('OPENAI_API_KEY') or os.environ.get('OPENAI_API_KEY','')
    assert isinstance(key,str) and key.strip(),'Credential unavailable; approval not created or consumed.'
    now=datetime.now(timezone.utc);assert now.date().isoformat()==m.data['public_preflight_date']=='2026-12-12'
    ledger=b.Ledger();state,events,tip=ledger.load();assert events==46 and IDENTITY not in state['runs']
    assert all(r['status']!='active' and r['approval']['scope']!=b.SCOPE and r['approval']['manifest_sha256']!=EXPECTED for r in state['runs'].values())
    protected=b.preserve();OUT.mkdir()
    tracked=subprocess.check_output(['git','ls-files','-z'],cwd=ROOT).decode().split('\0')
    old=b.read(b.OUT/'baseline.json')
    b.save(OUT/'baseline.json',{'commit':subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),
        'sources':{n:b.sha((ROOT/n).read_bytes()) for n in tracked if n and n not in ('AGENTS.md','docs/IMPLEMENTATION_ROADMAP.md') and (ROOT/n).is_file()},
        'frozen_runtime':m.data['source_sha256'],
        'readiness_evidence':{p.relative_to(ROOT).as_posix():b.sha(p.read_bytes()) for p in b.OUT.rglob('*') if p.is_file()},
        'old_journals':{n:h for n,h in old['journals'].items() if ROOT/n!=ledger.path},
        'canonical_before':{'path':ledger.path.relative_to(ROOT).as_posix(),'bytes':ledger.path.stat().st_size,'events':events,'tip':tip,'sha256':b.sha(ledger.path.read_bytes()),'state':state},
        'old_scope_files':{p.relative_to(ROOT).as_posix():b.sha(p.read_bytes()) for p in (ledger.root/'stage81-owner-stage82-low-20261212-01').rglob('*') if p.is_file()},
        'paid_calls_before':0,'gates':'CLOSED'})
    shutil.copyfile(ledger.path,OUT/'canonical-before.jsonl')
    b.save(OUT/'pre-execution.json',{'utc':now.isoformat(),'manifest_sha256':EXPECTED,'scope':b.SCOPE,'model':'gpt-6-luna','effort':'low',
        'source_environment_requests_and_authority_verified':True,'environment':m.data['environment'],'protected_preflight':protected,
        'public_sources':['https://developers.openai.com/api/docs/models/gpt-6-luna','https://developers.openai.com/api/docs/pricing',
            'https://developers.openai.com/api/docs/guides/function-calling','https://developers.openai.com/api/docs/guides/reasoning'],
        'same_day_official_preflight':True,'rates_usd_per_million':{'input':'.10','cached':'.01','write_30m':'.125','write_12h':'.25','output':'.50'},
        'long_input_threshold':272000,'long_input_and_cache_multiplier':2,'long_output_multiplier':1.5,'regional_upper_premium':'.10',
        'reasoning_in_output_counted_once':True,'stateless_encrypted_reasoning_legacy_include_supported':True,
        'credentials_available_without_disclosure':True,'canonical_before_events':events,'canonical_before_tip':tip,
        'scope_conflicts':False,'max_requests':4,'max_output_including_reasoning':25000,'request_reserve_nano':598125000,
        'pair_reserve_nano':1196250000,'cap_nano':2392500000,'remote_acceptance':'To be observed only on first approved request.'})
    approval=b.approval_template(m)
    approval.update(approved=True,approval_id=IDENTITY,
        owner_attestation='Owner explicitly approved Stage8.4 in this conversation: stage83-focused-fresh-low-v1, exact manifest '+EXPECTED+', gpt-6-luna low only, BALANCED then LOWER, maximum two programmes/four requests, USD2.3925, 25000 output including reasoning, no retry/extra tools/fallback/Medium or release.',
        expires_utc=(now+timedelta(hours=1)).isoformat())
    b.save(OUT/'owner-approval.json',approval)
    # Read-only function-code wall timers; no callback replacement or data mutation.
    measured=[];started={};current={'slot':None}
    codes={b.diagnostic.__code__:'diagnostic_calculation',b.final_assessment.__code__:'fresh_final_validation'}
    def profile(frame,event,arg):
        if frame.f_code not in codes:return
        if event=='call':started[id(frame)]=time.perf_counter()
        elif event=='return' and id(frame) in started:
            measured.append({'slot':current['slot'],'kind':codes[frame.f_code],'seconds':time.perf_counter()-started.pop(id(frame))})
    original_key=os.environ.get('OPENAI_API_KEY');began=time.perf_counter();rows=[]
    try:
        os.environ['OPENAI_API_KEY']=key;sys.setprofile(profile)
        with ledger.claim(m,approval,key_available=True) as session:
            for slot in ('BALANCED','LOWER'):
                current['slot']=slot;result=b.run_attempt(session,slot)
                row={'slot':slot,'status':result['status'],'provider_requests':result['provider_requests'],
                     'tool_calls':result['tool_calls'],'elapsed_seconds':result['elapsed_seconds'],'accepted':False}
                rows.append(row);print(slot+': '+result['status'],flush=True)
        b.save(OUT/'operator-result.json',{'status':'complete_awaiting_review','attempts':rows,'elapsed_seconds':time.perf_counter()-began,
            'utc':datetime.now(timezone.utc).isoformat(),'medium_executed':False,'accepted':False})
    except BaseException as e:
        b.save(OUT/'operator-failure.json',{'type':type(e).__name__,'code':getattr(e,'code','operational_failure'),
            'completed_attempts':rows,'automatic_retry':False,'extra_paid_call_authorised':False})
        raise
    finally:
        sys.setprofile(None)
        if original_key is None:os.environ.pop('OPENAI_API_KEY',None)
        else:os.environ['OPENAI_API_KEY']=original_key
        b.save(OUT/'external-validation-timings.json',{'kind':'Read-only sys.setprofile of existing code objects; no function/argument/result mutation. Profiling overhead may affect latency.','measurements':measured})

if __name__=='__main__':run()
