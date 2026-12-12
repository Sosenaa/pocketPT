"""Offline evidence export; explicit source allowlist, no credentials or databases."""
from pathlib import Path
import json,hashlib,gzip,io,tarfile,zipfile,subprocess,platform,sys,re
ROOT=Path(__file__).resolve().parents[1]
E=ROOT/'.training-evaluation/stage9-private-alpha'
OUT=ROOT/'.training-evaluation/exports'
def sha(b):return hashlib.sha256(b).hexdigest()
def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT)
def main():
    baseline=json.loads((E/'baseline.json').read_text())
    changed=[p for p,h in baseline['sources'].items() if sha((ROOT/p).read_bytes())!=h]
    allowed={'.gitignore','backend/database.py','backend/training_diary.py','src/App.tsx',
        'src/components/CoachedExerciseRow.tsx','src/components/TrainingExerciseRow.tsx','src/types/tracking.ts','vite.config.ts'}
    if set(changed)-allowed:raise ValueError('Unexpected historical changes: '+str(set(changed)-allowed))
    for p,h in baseline['journals'].items():
        if sha((ROOT/p).read_bytes())!=h:raise ValueError('Historical paid journal changed: '+p)
    original_zip=OUT/'PocketPT_Stage8_4_Focused_Live_Coaching_Benchmark_Technical_Review.zip'
    assert sha(original_zip.read_bytes())==baseline['stage84_archive']
    policy=ROOT/'backend/coaching/private_alpha';prov=json.loads((policy/'frozen_provenance.json').read_text())
    for name,h in prov['runtime_sha256'].items():
        current=(policy/name).read_bytes()
        assert sha(current)==h and b'\r\n' not in current
        assert sha(git('show','HEAD:backend/coaching/private_alpha/'+name))==h,'Committed policy bytes mismatch'
    receipt={'platform':platform.platform(),'python':sys.version,'base_commit':baseline['commit'],
        'implementation_commits':['d6d5c37','cc5d667'],'original_source_changes':changed,
        'unchanged_original_files':len(baseline['sources'])-len(changed),'unchanged_paid_journals':len(baseline['journals']),
        'stage84_archive_unchanged':True,'committed_policy_bytes_verified':True,'paid_calls':0,
        'browser_verification':'blocked: loopback timed out in IAB, Opera and shell; test servers stopped',
        'linux_execution':'not performed: Docker absent; WSL inventory inaccessible',
        'owner_programme_generated':False,'owner_programme_active':False,'gates':'CLOSED'}
    (E/'preservation-and-environment.json').write_text(json.dumps(receipt,indent=2)+'\n',encoding='utf-8')
    # Retain evidence/failures/before sources in version control, without any stores.
    evidence={p.relative_to(E).as_posix():p.read_bytes() for p in E.rglob('*') if p.is_file()}
    assert all(Path(n).suffix not in ('.db','.sqlite3') and not Path(n).name.startswith('.env') for n in evidence)
    gz=io.BytesIO()
    with gzip.GzipFile(fileobj=gz,mode='wb',mtime=0) as zipped:
        with tarfile.open(fileobj=zipped,mode='w') as tar:
            for n,b in sorted(evidence.items()):
                info=tarfile.TarInfo(n);info.size=len(b);info.mtime=0;tar.addfile(info,io.BytesIO(b))
    evidence_path=ROOT/'docs/fixtures/stage9/verification-evidence.tar.gz';evidence_path.write_bytes(gz.getvalue())
    files={}
    def add(path):
        p=ROOT/path
        assert p.is_file(),path
        files[path]=p.read_bytes()
    tracked=git('ls-files','-z','backend','src').decode().split('\0')
    # Runtime, relevant tests and catalogue data only; no environment/config secrets.
    tests={'test_private_alpha','test_daily_tracking','test_training_adjustments','test_weekly_review',
        'test_coaching_foundation','test_coaching_roadmap','test_plan_workflows','test_progress'}
    for n in filter(None,tracked):
        p=Path(n)
        if n.startswith('backend/') and p.suffix=='.py' and (not p.name.startswith('test_') or p.stem in tests):add(n)
        elif n.startswith('backend/coaching/private_alpha/') and p.suffix in ('.json','.txt'):add(n)
        elif n in ('backend/catalogue/foods.json','backend/catalogue/meals.json','backend/coaching/disciplines/hypertrophy_evidence.json','backend/coaching/disciplines/hypertrophy_review_rubric.json','backend/uk_foods/cofid-2021.json','backend/training_evidence.json'):add(n)
        elif n.startswith('src/') and p.suffix in ('.tsx','.ts','.css'):add(n)
    for n in ('requirements.txt','package.json','package-lock.json','index.html','vite.config.ts',
        'tsconfig.json','tsconfig.app.json','tsconfig.node.json','eslint.config.js','.gitattributes',
        'scripts/audit_coaching_baseline.py','scripts/stage9_freeze_policy.py','scripts/stage9_verify.py',
        'scripts/stage9_synthetic_preview.py','scripts/stage9_export.py','docs/POCKETPT_MASTER_SPECIFICATION.txt',
        'docs/STAGE7C5_PRIVATE_ALPHA_SPECIFICATION.md','docs/STAGE9_PRIVATE_ALPHA_FOUNDATION.md',
        'docs/STAGE9_PREVIEW_AND_IMPORT_GUIDE.md','docs/COACHING_AUDIT_2026-12-08.md',
        'docs/baselines/coaching-2026-12-08.json','docs/STAGE84_LIVE_VERIFICATION.md',
        'docs/STAGE84_COMPLETE_WORKOUTS.md','docs/STAGE84_PROGRAMME_COMPARISON.md','docs/STAGE84_COACHING_ASSESSMENT.md'):
        add(n)
    for p in (ROOT/'docs/stage9').rglob('*'):
        if p.is_file():add(p.relative_to(ROOT).as_posix())
    for p in (ROOT/'docs/fixtures/stage9').rglob('*'):
        if p.is_file() and p.name!='archive-verification.json':add(p.relative_to(ROOT).as_posix())
    for n,b in evidence.items():files['evidence/'+n]=b
    for r in prov['records']:add(r['source'])
    add('scripts/stage83_binding.py')
    files['START_HERE.txt']=b'''PocketPT Stage9: isolated local private-alpha foundation

1. Read docs/STAGE9_PRIVATE_ALPHA_FOUNDATION.md for actual results and limitations.
2. Read docs/STAGE9_PREVIEW_AND_IMPORT_GUIDE.md for assessment/import/rollback.
3. Inspect backend/coaching/private_alpha/{http,store,service,authority,frozen}.py.
4. Inspect backend/training_diary.py and src/components/PrivateAlpha.tsx.
5. Read evidence/tests: final LF alpha25/25, corrected legacy43/43, build/lint.
6. Failed source/receipts and before versions are retained in evidence/.
7. docs/fixtures/stage9/stage84-policy-parity.json.gz contains synthetic retained
   contexts/drafts/finals and full independent measurements; no new AI programmes.
8. docs/stage9 describes Linux/container checks, NOT an executed Linux result.

Both gates CLOSED. No owner programme generated/accepted. Generation disabled.
Browser journey and real-device/Linux execution remain unverified and block activation.
No production database, environment files, API keys or real-user records included.
Tests contain deliberately public synthetic fixture constants, not owner credentials.
Origin research files are provenance only; preview must not import them or a solver.
Full source manifest hashes all payload files except the manifest itself.
The archive SHA256 is supplied separately. Verify CRC and payload hashes before review.
'''
    for n,b in files.items():
        p=Path(n)
        if p.is_absolute() or '..' in p.parts or p.suffix.lower() in ('.db','.sqlite','.sqlite3') or p.name.startswith('.env') or '.private-alpha/' in n:
            raise ValueError('Disallowed export path '+n)
        if re.search(rb'sk-(?:proj|svcacct)-[A-Za-z0-9_-]{20,}',b):raise ValueError('Possible API credential in '+n)
    manifest={n:sha(b) for n,b in sorted(files.items())}
    files['SHA256_MANIFEST.json']=(json.dumps(manifest,indent=2)+'\n').encode()
    OUT.mkdir(exist_ok=True);destination=OUT/'PocketPT_Stage9_Private_Alpha_Technical_Review.zip'
    with zipfile.ZipFile(destination,'x',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as z:
        for n,b in sorted(files.items()):z.writestr(n,b)
    with zipfile.ZipFile(destination) as z:
        assert z.testzip() is None
        assert set(z.namelist())==set(files)
        for n,h in manifest.items():assert sha(z.read(n))==h,n
        for n,h in prov['runtime_sha256'].items():assert sha(z.read('backend/coaching/private_alpha/'+n))==h
        assert 'backend/coaching/private_alpha/frozen_provenance.json' in z.namelist()
    digest=sha(destination.read_bytes());destination.with_suffix('.zip.sha256').write_text(digest+'  '+destination.name+'\n')
    verification={'archive':str(destination),'sha256':digest,'files':len(files),'crc_verified':True,
        'all_payload_hashes_verified':True,'excluded_real_data_and_environment':True,'source_preservation':receipt}
    (OUT/'PocketPT_Stage9_Private_Alpha_Archive_Verification.json').write_text(json.dumps(verification,indent=2)+'\n')
    print(json.dumps(verification,indent=2))
if __name__=='__main__':main()
