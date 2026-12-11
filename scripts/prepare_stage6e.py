"""One-time offline freeze, preserving original request bodies and baselines."""
import hashlib,json,sys,tarfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'backend'));sys.path.insert(0,str(ROOT))
from experiments.stage6d.cases import cases
from experiments.stage6d.pipeline import verify_baseline
from experiments.stage6d.contracts import fingerprint

def main():
    verify_baseline();out=ROOT/'docs/fixtures/stage6e';out.mkdir(exist_ok=True)
    assert not (out/'execution-manifest.json').exists(),'Do not rewrite a frozen manifest.'
    old=ROOT/'docs/fixtures/stage6d/stage6e-frozen-requests.json';protocol=json.loads(old.read_text());lookup={r['case']:r for r in cases()};sources={**verify_baseline()['source_byte_sha256'],**verify_baseline()['prior_evidence_sha256']}
    for folder in ('experiments/stage6d','docs/fixtures/stage6d'):
        sources.update({p.relative_to(ROOT).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in (ROOT/folder).iterdir() if p.is_file()})
    profiles={};oldnames={'BALANCED':'H02','LOWER':'H06','REGIONAL':'REGIONAL_SIDE','BEGINNER':'H01'}
    with tarfile.open(ROOT/'docs/fixtures/stage6c2/complete-offline-evidence.tar.gz') as c2,tarfile.open(ROOT/'docs/fixtures/stage6d/complete-offline-evidence.tar.gz') as d:
        for name,key in oldnames.items():
            row=lookup[name];c2result=json.load(c2.extractfile(f'stage6c2-final-frozen/{key}/result.json'));dr=json.load(d.extractfile(f'stage6d-matrix-final/{name}/result.json'))
            assert fingerprint(row['context'])==next(r['input_sha256'] for r in protocol['strategy_requests'] if r['slot']==name+'-r1')
            profiles[name]={'context':row['context'],'stage6c2':c2result,'stage6d':dr}
    def save(p,v):p.write_text(json.dumps(v,indent=2)+'\n',encoding='utf-8',newline='\n')
    save(out/'matched-baselines.json',profiles);sources[(out/'matched-baselines.json').relative_to(ROOT).as_posix()]=hashlib.sha256((out/'matched-baselines.json').read_bytes()).hexdigest()
    manifest={'version':'stage6e-execution-1','authorised':False,'source_base_commit':'55a9455','prior_protocol_byte_sha256':hashlib.sha256(old.read_bytes()).hexdigest(),'request_order':[r['slot'] for r in protocol['strategy_requests']],'requests':protocol['strategy_requests'],'profiles':{n:r['context'] for n,r in profiles.items()},'solver':{k:verify_baseline()[k] for k in ('solver_seconds','solver_nodes','preparation','option_domain')},'model':'gpt-4o-mini','response_models':['gpt-4o-mini','gpt-4o-mini-2024-07-18'],'maximum_calls':8,'cap_nano':50_000_000,'reservation_nano':19_740_000,'rates_nano_per_token':{'input':150,'cached':75,'output':600},'input_limit':128000,'output_limit':900,'sdk_retries':0,'critique_calls':0,'repair_calls':0,'shutdown_date':'2027-01-14'}
    save(out/'execution-manifest.json',manifest);sources[(out/'execution-manifest.json').relative_to(ROOT).as_posix()]=hashlib.sha256((out/'execution-manifest.json').read_bytes()).hexdigest()
    save(ROOT/'experiments/stage6e/frozen-baseline.json',{'base_commit':'55a9455','sha256':sources});print(len(sources),'frozen files')

if __name__=='__main__':main()
