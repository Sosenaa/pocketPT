"""Retain complete transport-free evidence and source; no provider/database."""
from contextlib import ExitStack
from copy import deepcopy
import hashlib,inspect,json,re,sys,tarfile
from pathlib import Path
from unittest.mock import patch
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'backend'));sys.path.insert(0,str(ROOT))
from experiments.stage6e.manifest import Manifest,implementation,environment,schema_metrics,approval_template,sha
from experiments.stage6e.ledger import Ledger
from experiments.stage6e.prescription import context_for
from experiments.stage6c2 import engine
from scripts.export_stage6c1_evidence import programme

def save(p,data):p.write_text(json.dumps(data,indent=2)+'\n',encoding='utf-8',newline='\n')
def main():
    out=ROOT/'docs/fixtures/stage6e';m=Manifest();final=ROOT/'.training-evaluation/stage6e-eight-slot-release';d=json.loads((final/'summary.json').read_text());assert d['implementation_sha256']==implementation() and d['actual_paid_calls']==0 and len(d['runs'])==8
    assert d['run_state']['status']=='completed' and all(r['status']=='completed' and r['actual_paid_usd']==0 for r in d['run_state']['requests'])
    tests={}
    for label,name in [('backend','stage6e-backend-regressions-final.txt'),('combined_prototypes','stage6e-combined-regressions-release.txt'),('earlier_focused_before_transport_expiry_hardening','stage6e-tests-second.txt')]:
        s=(ROOT/'.training-evaluation'/name).read_text(encoding='utf-8-sig');v=re.search(r'Ran (\d+) tests in ([\d.]+)s',s);assert v and re.search(r'^OK\s*$',s,re.M) and not re.search(r'^FAILED',s,re.M),name;tests[label]={'tests':int(v[1]),'seconds':float(v[2]),'result':'OK','log':name}
    combined=(ROOT/'.training-evaluation/stage6e-combined-regressions-release.txt').read_text(encoding='utf-8-sig');tests['new_stage6e_subset_in_combined']={'tests':sum('ReadinessTests.' in line and line.startswith('test_') for line in combined.splitlines()),'included_in_combined':True};assert tests['new_stage6e_subset_in_combined']['tests']==37
    proof=[];render=['# Stage 6E transport-free numerical programmes','All provider responses/usage are manually authored mocks. Not live AI evaluation, qualified review or physiological evidence. Every candidate is unpublished.'];runroot=final/d['run_state']['approval']['approval_id']
    with ExitStack() as guards:
        for t in ('openai.OpenAI.__init__','socket.socket.connect','socket.socket.connect_ex','sqlite3.connect'):guards.enter_context(patch(t,side_effect=AssertionError('Offline evidence only')))
        for row in d['runs']:
            slot=row['slot'];r=json.loads((runroot/(slot+'-result.json')).read_text());request=json.loads((runroot/(slot+'-request.json')).read_text());expected=m.request(slot)
            from experiments.stage6d.contracts import fingerprint
            assert fingerprint(request)==expected['request_sha256'] and r['accepted'] is False and r['ready_for_acceptance'] is False and r['publication'] is None and r['qualitative_review']['status']=='not_performed'
            inp,ctx,pool=context_for(m,slot);c=r['construction'];checked=engine.assess(deepcopy(c['raw']),ctx,r['strategy'],pool,c['purposes'],c['roadmap']);assert checked['status']==r['status']=='awaiting_qualitative_review'
            proof.append({'slot':slot,'request_sha256':expected['request_sha256'],'status':checked['status'],'raw_response_sha256':sha(runroot/(slot+'-response.raw')),'independent_replay_consistent':True,'critique_performed':False,'accepted':False})
            render+=['\n## '+slot,'Exact frozen synthetic athlete:\n```json\n'+json.dumps(inp,indent=2)+'\n```',programme(c),'Effective strategy / baseline and repeat comparisons:\n```json\n'+json.dumps(r['baseline_comparison'],indent=2)+'\n```']
    sdk=__import__('openai.resources.responses.responses',fromlist=['Responses']);keywords=set(inspect.signature(sdk.Responses.create).parameters)
    local=[]
    for slot in m.data['request_order']:
        row=m.request(slot);assert set(row['prepared_request'])<=keywords
        local.append({'slot':slot,'exact_json_bytes':row['sizes']['json_bytes'],'request_sha256':row['request_sha256'],'local_schema_metrics':schema_metrics(row['prepared_request']['text']['format']['schema']),'sdk_keywords_valid':True,'remote_acceptance_verified':False})
    save(out/'local-preflight.json',{'requests':local,'sdk':environment()['openai'],'client_constructed':False,'remote_only_unknowns':['account/model availability','remote schema acceptance','complete response in 900 tokens','billable token counts','live strategic usefulness']})
    save(out/'approval-template.UNGRANTED.json',approval_template(m));save(out/'regression-results.json',tests);save(out/'independent-replay.json',proof)
    (out/'complete-programmes.md').write_text('\n\n'.join(render)+'\n',encoding='utf-8',newline='\n')
    summary={'mode':'offline_transport_free','paid_requests':0,'actual_paid_usd':0,'tests':tests,'final_rehearsal_slots':8,'final_rehearsal_statuses':{r['slot']:r['status'] for r in d['runs']},'independent_prescription_replays':len(proof),'baseline_comparisons':sum(len(r['comparison']['comparisons']) for r in d['runs']),'simulated_accounted_usd':d['simulated_accounted_usd'],'manifest_sha256':m.hash,'implementation_sha256':implementation(),'environment':environment(),'qualified_reviews':0,'linux_verified':False,'gate':'CLOSED','live_approval_granted':False,'live_ledger_exists':(ROOT/'.training-evaluation/stage6e-live-ledger').exists()};save(out/'summary.json',summary)
    archive=out/'complete-offline-evidence.tar.gz';assert not archive.exists()
    with tarfile.open(archive,'w:gz') as t:
        for p in sorted((ROOT/'.training-evaluation').glob('stage6e-*')):
            if p.name.startswith(('stage6e-eight-slot-','stage6e-test-')) or p.is_file() and p.suffix in ('.txt','.gz','.json'):t.add(p,arcname=p.name)
    sources={ROOT/p for p in json.loads((ROOT/'experiments/stage6e/frozen-baseline.json').read_text())['sha256']}
    sources.update(p for p in (ROOT/'experiments/stage6e').iterdir() if p.is_file());sources.update((ROOT/'scripts').glob('*stage6e*.py'))
    sourcearchive=out/'source-and-dependencies.tar.gz';assert not sourcearchive.exists()
    with tarfile.open(sourcearchive,'w:gz') as t:
        for p in sorted(sources):t.add(p,arcname=p.relative_to(ROOT).as_posix())
    save(out/'source-proof.json',{p.relative_to(ROOT).as_posix():sha(p) for p in sorted(sources)})
    print(json.dumps(summary,indent=2))

if __name__=='__main__':main()
