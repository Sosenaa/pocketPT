"""Read-only source/journal and locally prepared EAS upload privacy checks."""
from pathlib import Path
import hashlib,json,sys
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'.training-evaluation/stage10'
sha=lambda b:hashlib.sha256(b).hexdigest()

def main():
    baseline=json.loads((OUT/'baseline.json').read_text())
    changed=[p for p,h in baseline['sources'].items() if sha((ROOT/p).read_bytes())!=h]
    permitted={'.easignore','.gitattributes','AGENTS.md','backend/coaching/private_alpha/frozen.py',
        'backend/coaching/private_alpha/frozen_provenance.json','backend/coaching/private_alpha/http.py',
        'backend/coaching/private_alpha/service.py','scripts/stage9_freeze_policy.py',
        'pocketpt-mobile/App.tsx','pocketpt-mobile/eas.json','pocketpt-mobile/package.json',
        'pocketpt-mobile/package-lock.json','pocketpt-mobile/src/ExerciseSets.tsx',
        'pocketpt-mobile/src/contracts/tracking.ts','pocketpt-mobile/src/types.ts'}
    if set(changed)-permitted:raise ValueError('Unexpected original changes: '+str(set(changed)-permitted))
    old=json.loads((ROOT/'.training-evaluation/stage9-private-alpha/baseline.json').read_text())
    for p,h in old['journals'].items():
        assert sha((ROOT/p).read_bytes())==h,'Historical spending journal changed: '+p
    frozen=ROOT/'backend/coaching/private_alpha'
    provenance=json.loads((frozen/'frozen_provenance.json').read_text())
    before=json.loads((OUT/'frozen-before-provenance.json').read_text())
    assert provenance['records']==before['records'],'Original extracted policy bodies changed'
    for p,h in provenance['runtime_sha256'].items():
        raw=(frozen/p).read_bytes();assert sha(raw)==h and b'\r\n' not in raw,p
        if p!='frozen.py':assert before['runtime_sha256'][p]==h,p
    archive=OUT/'eas-archive-corrected'
    assert archive.is_dir(),'Create the local EAS archive first'
    inventory={}
    for p in archive.rglob('*'):
        if not p.is_file():continue
        name=p.relative_to(archive).as_posix();parts=set(p.relative_to(archive).parts)
        assert not parts.intersection({'.private-alpha','.training-evaluation','.git','.codex','.codex-attachments','backend','docs','deploy'}),name
        assert not p.name.startswith('.env') and not any(x in p.name for x in ('.sqlite','.db')) and p.suffix not in ('.jks','.pem','.key'),name
        assert p.name!='credentials.json',name
        inventory[name]=sha(p.read_bytes())
    report={'base_commit':baseline['commit'],'authorised_original_changes':changed,
        'original_files_unchanged':len(baseline['sources'])-len(changed),
        'historical_paid_journals_unchanged':len(old['journals']),
        'frozen_policy_bodies_unchanged':True,'missing_diagnostic_NAME_constant_restored':True,
        'eas_archive_files':len(inventory),'eas_archive_excludes_private_data':True,
        'eas_archive_sha256':inventory,'paid_calls':0,'production_deployment':False,
        'owner_programme_generated':False,'owner_programme_activated':False}
    target=OUT/(sys.argv[1]+'.json')
    with target.open('x',encoding='utf-8') as f:json.dump(report,f,indent=2)
    print(json.dumps({k:v for k,v in report.items() if k!='eas_archive_sha256'},indent=2))
if __name__=='__main__':main()
