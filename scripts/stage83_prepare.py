"""Freeze the two revised-brief requests without credentials or provider access."""
from pathlib import Path
import sys,json,difflib
ROOT=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(ROOT),str(ROOT/'backend'),str(ROOT/'scripts')]
import stage83_binding as b
from experiments.stage81 import binding as old
from experiments.stage8.protocol import BRIEF as ORIGINAL

def run():
    b.preserve();m=b.Manifest(b.build())
    b.save(b.OUT/'frozen/execution-manifest.json',m.data)
    b.save(b.OUT/'frozen/approval-UNGRANTED.json',b.approval_template(m))
    for row in m.data['attempts']:b.save(b.OUT/'frozen/requests'/(row['slot']+'.json'),row['prepared_request'])
    (b.OUT/'original-brief.txt').write_text(ORIGINAL,encoding='utf-8')
    (b.OUT/'revised-brief.txt').write_text(b.BRIEF,encoding='utf-8')
    (b.OUT/'brief.diff').write_text(''.join(difflib.unified_diff(ORIGINAL.splitlines(True),b.BRIEF.splitlines(True),fromfile='Stage8.2 original',tofile='Stage8.3 revised')),encoding='utf-8')
    rows=[]
    for a in old.cases()[:2]:
        before,_=old.first(a);after,_=b.first(a)
        assert {k:v for k,v in before.items() if k!='instructions'}=={k:v for k,v in after.items() if k!='instructions'}
        rows.append({'profile':a.id,'authority_sha256':a.token,'request_sha256':b.fingerprint(after),
            'only_request_field_changed':'instructions','unchanged_payload_sha256':b.fingerprint(a.payload()),
            'preferred_minutes':60,'maximum_seconds':{d:t['maximum_seconds'] for d,t in a.times.items()},
            'input_phase_retained':a.payload()['current_phase']})
    counts={'original_words':len(ORIGINAL.split()),'revised_words':len(b.BRIEF.split()),'original_utf8_bytes':len(ORIGINAL.encode()),'revised_utf8_bytes':len(b.BRIEF.encode())}
    b.save(b.OUT/'brief-comparison.json',{'counts':counts,'profiles':rows,'paid_calls':0,'quality_evaluated':False})
    b.save(b.OUT/'spending-proposal.json',{'manifest_sha256':m.hash,'scope':b.SCOPE,'model':'gpt-6-luna','reasoning':'low',
        'order':list(b.ORDER),'max_programmes':2,'max_requests':4,'output_tokens_including_reasoning':25000,
        'individual_reservation_usd':'0.598125','pair_reservation_usd':'1.196250','maximum_combined_usd':'2.392500',
        'approved':False,'single_use_new_owner_scope_hash_cap_approval_required':True,
        'same_day_public_preflight_source_environment_request_and_secret_safe_key_checks_before_execution':True,
        'historical_approval_reuse':False,'retries':0,'fallback':False,'medium':False,'gates':'CLOSED'})
    print(json.dumps({'manifest_sha256':m.hash,'scope':b.SCOPE,'counts':counts,'paid_calls':0,'approval':'UNGRANTED'}))

if __name__=='__main__':run()
