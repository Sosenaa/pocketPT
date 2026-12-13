"""Allowlisted technical review export. No owner store, environment or secrets."""
from pathlib import Path
import hashlib,io,json,re,gzip,tarfile,zipfile,subprocess
ROOT=Path(__file__).resolve().parents[1]
E=ROOT/'.training-evaluation/stage10'
OUT=ROOT/'.training-evaluation/exports'
sha=lambda b:hashlib.sha256(b).hexdigest()

def main():
    files={}
    def add(path):
        p=ROOT/path;assert p.is_file(),path
        assert not set(p.relative_to(ROOT).parts).intersection({'.private-alpha','.git','node_modules'}),path
        assert not p.name.startswith('.env') and p.suffix not in ('.db','.sqlite','.sqlite3','.jks','.pem','.key'),path
        data=p.read_bytes()
        assert not re.search(rb'sk-(?:proj-|svcacct-)[A-Za-z0-9_-]{25,}',data),'Potential credential; export stopped'
        files[path]=data
    for path in ('docs/POCKETPT_STAGE_10_INSTRUCTIONS.txt','docs/STAGE10_MOBILE_ALPHA_IMPLEMENTATION.md',
        'docs/STAGE10_OPERATOR_AND_SPENDING_GUIDE.md','docs/POCKETPT_MASTER_SPECIFICATION.txt',
        'docs/STAGE7C5_PRIVATE_ALPHA_SPECIFICATION.md','requirements.txt','.easignore','.gitattributes',
        'scripts/stage10_preservation.py','scripts/stage10_export.py','scripts/stage9_verify.py',
        'scripts/stage9_freeze_policy.py','scripts/start-private-alpha.mjs','deploy/private-alpha/render.yaml',
        'deploy/private-alpha/start.sh','docs/fixtures/stage9/stage84-policy-parity.json.gz'):
        add(path)
    # Complete pure Python runtime closure for independent source inspection.
    tests={'test_private_alpha.py','test_mobile_alpha.py','test_daily_tracking.py',
        'test_training_adjustments.py','test_coaching_foundation.py','test_coaching_roadmap.py'}
    for p in (ROOT/'backend').rglob('*'):
        if any(part in ('.venv','__pycache__') for part in p.parts) or not p.is_file():continue
        rel=p.relative_to(ROOT).as_posix()
        if p.suffix=='.py' and (not p.name.startswith('test_') or p.name in tests):add(rel)
        elif rel.startswith('backend/coaching/') and p.suffix in ('.json','.txt'):add(rel)
    for p in (ROOT/'pocketpt-mobile').rglob('*'):
        if not p.is_file():continue
        relative=p.relative_to(ROOT/'pocketpt-mobile')
        if any(part in ('node_modules','.expo','assets','android','ios') or part.startswith('dist') for part in relative.parts):continue
        if relative.parts[0] not in ('src','__tests__') and len(relative.parts)>1:continue
        if p.suffix in ('.tsx','.ts','.js','.json') and p.name!='credentials.json':add(p.relative_to(ROOT).as_posix())
    for p in E.iterdir():
        if p.is_file() and p.suffix in ('.json','.log','.py','.tsx'):
            files['evidence/'+p.name]=p.read_bytes()
    for label,original in (('foundation','stage10-verified-foundation'),('legacy','stage10-final-legacy')):
        p=ROOT/'.training-evaluation/stage9-private-alpha/tests'/(original+'.json')
        files['evidence/'+label+'.json']=p.read_bytes()
    files['START_HERE.txt']=b'''PocketPT Stage 10: functional mobile alpha, local verification

Read docs/STAGE10_MOBILE_ALPHA_IMPLEMENTATION.md first for actual status and limits.
Read docs/STAGE10_OPERATOR_AND_SPENDING_GUIDE.md for deployment, rollback and the
UNGRANTED first-owner spending proposal. Remote hosting/APK are not yet complete.
Inspect backend/coaching/private_alpha/{generation,http,service,accounting}.py,
pocketpt-mobile/src/{AlphaApp,alphaApi,ExerciseSets}.tsx (alphaApi is .ts), and
deploy/private-alpha. The normal production application remains separate.
Evidence includes initial failures as well as corrected tests. Responses in tests
are authored synthetic controls, not genuine new model outputs. No owner facts,
database, environment file, credential or private provider response is included.
Android-bundle compilation is not a physical-device or Linux test.
SHA256SUMS.txt covers every package entry except itself. The external archive
verification receipt records ZIP CRC/integrity and full archive SHA-256.
'''
    files['SHA256SUMS.txt']=''.join(f'{sha(b)}  {n}\n' for n,b in sorted(files.items())).encode()
    OUT.mkdir(exist_ok=True,parents=True)
    target=OUT/'PocketPT_Stage10_Mobile_Alpha_Technical_Review.zip'
    with zipfile.ZipFile(target,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as archive:
        for name,data in sorted(files.items()):archive.writestr(name,data)
    with zipfile.ZipFile(target) as archive:
        assert archive.testzip() is None
        assert len(archive.namelist())==len(files)
        for name,data in files.items():assert sha(archive.read(name))==sha(data),name
    # A small versioned evidence archive retains failures without upload artefacts.
    buffer=io.BytesIO()
    with gzip.GzipFile(fileobj=buffer,mode='wb',mtime=0) as zipped:
        with tarfile.open(fileobj=zipped,mode='w') as tar:
            for name,data in sorted(files.items()):
                if not name.startswith('evidence/'):continue
                info=tarfile.TarInfo(name);info.size=len(data);info.mtime=0;tar.addfile(info,io.BytesIO(data))
    fixture=ROOT/'docs/fixtures/stage10';fixture.mkdir(exist_ok=True,parents=True)
    (fixture/'verification-evidence.tar.gz').write_bytes(buffer.getvalue())
    receipt={'archive':str(target),'sha256':sha(target.read_bytes()),'entries':len(files),
        'zip_crc_verified':True,'all_entry_hashes_verified':True,
        'source_commit':subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),
        'paid_calls':0,'owner_data_excluded':True,'remote_backend_and_apk_pending':True}
    (fixture/'archive-verification.json').write_text(json.dumps(receipt,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(receipt,indent=2))
if __name__=='__main__':main()
