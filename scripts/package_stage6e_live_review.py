"""Standalone evidence-only review ZIP. Never imports/dispatches a live client."""
import gzip,hashlib,io,json,re,tarfile,zipfile
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'backend'));sys.path.insert(0,str(ROOT))
from scripts.export_stage6d_evidence import source_closure
from experiments.stage6e.manifest import Manifest,implementation

def sha(data):return hashlib.sha256(data).hexdigest()
def main():
    out=ROOT/'docs/fixtures/stage6e-live-2026-12-11';m=Manifest();summary=json.loads((out/'summary.json').read_text(encoding='utf-8'));assert summary['implementation_sha256']==implementation() and summary['manifest_sha256']==m.hash
    manifest={p.name:sha(p.read_bytes()) for p in sorted(out.iterdir()) if p.is_file() and p.name not in ('checksum-manifest.json','export-integrity.json')};(out/'checksum-manifest.json').write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8',newline='\n')
    target=ROOT/'.training-evaluation/exports/PocketPT_Stage6E_Live_Pilot_Technical_Review.zip';assert not target.exists(),'Do not overwrite a retained package.';entries={}
    def add(name,data):
        if name.startswith('/') or '..' in Path(name).parts:raise ValueError('Unsafe archive name')
        if name in entries and entries[name]!=data:raise ValueError('Conflicting archive member '+name)
        entries[name]=data
    for p in sorted(out.iterdir()):
        if p.is_file():add('live-results/'+p.name,p.read_bytes())
    with tarfile.open(out/'live-evidence.tar.gz') as t:
        for member in t.getmembers():
            if member.isfile():add('live-evidence/'+member.name,t.extractfile(member).read())
    for p in sorted((ROOT/'docs').glob('STAGE6E*.md')):add('reports-and-protocols/'+p.name,p.read_bytes())
    for name in ('POCKETPT_STAGE_6E_INSTRUCTIONS.txt','POCKETPT_MASTER_SPECIFICATION.txt','STAGE6D_ARCHITECTURE.md','STAGE6D_FIELD_EFFECTIVENESS.md','STAGE6D_RUNTIME.md','STAGE6D_QUALIFIED_REVIEW_GUIDE.md','STAGE6C2_COACHING_POLICY.md','STAGE6C2_STRATEGY_AND_DISPOSITION.md','STAGE6C2_LOAD_CALIBRATION.md','STAGE6C2_REGIONAL_AND_TIME_PROPOSALS.md'):
        add('reports-and-protocols/'+name,(ROOT/'docs'/name).read_bytes())
    for name in ('execution-manifest.json','matched-baselines.json','public-preflight.json','local-preflight.json','summary.json','regression-results.json','approval-template.UNGRANTED.json','source-proof.json'):
        add('retained-offline-readiness/'+name,(ROOT/'docs/fixtures/stage6e'/name).read_bytes())
    for name in ('stage6e-backend-regressions-final.txt','stage6e-combined-regressions-release.txt'):
        add('retained-offline-readiness/test-logs/'+name,(ROOT/'.training-evaluation'/name).read_bytes())
    initial=[ROOT/n for n in json.loads((ROOT/'docs/fixtures/stage6e/source-proof.json').read_text(encoding='utf-8'))]
    initial+=[ROOT/'scripts/export_stage6e_live_pilot.py',ROOT/'scripts/package_stage6e_live_review.py',ROOT/'docs/fixtures/stage6e/public-preflight.json']
    sources=source_closure(initial)
    for p in sources:add('source/'+p.relative_to(ROOT).as_posix(),p.read_bytes())
    add('source-file-sha256.json',(json.dumps({p.relative_to(ROOT).as_posix():sha(p.read_bytes()) for p in sources},indent=2)+'\n').encode())
    neutral=ROOT/'docs/fixtures/stage6c2/neutral-reviewer-packets.tar.gz';add('prior-neutral-packets/original-twelve-packets.tar.gz',neutral.read_bytes())
    with tarfile.open(neutral) as t:
        for member in t.getmembers():
            if member.isfile():add('prior-neutral-packets/expanded/'+member.name,t.extractfile(member).read())
    add('prior-neutral-packets/mapping-keep-separate.json.gz',(ROOT/'docs/fixtures/stage6c2/mapping-keep-separate.json.gz').read_bytes())
    for name in ('exact-synthetic-athlete.json','parsed-original-strategy.json','original-strategy.txt','neutral-review-form.json'):add('neutral-live-strategy-packet/'+name,(out/name).read_bytes())
    add('START_HERE.txt',b'''PocketPT Stage 6E LIVE PILOT - STOPPED, 11 December 2026

This is evidence for review, not an execution package or reusable spending approval.
One BALANCED-r1 gpt-4o-mini request completed. JSON schema passed; semantic strategy
validation rejected overlapping priority/maintenance labels. Seven slots UNRUN.
NO live workout was constructed. NO retry, repair, live critique or corrective
implementation. Usage-derived standard-rate cost USD 0.0008211; no invoice query.
The approval is consumed/stopped. Do not rerun or reset its ledger.

Recommended reading order:
1. reports-and-protocols/STAGE6E_LIVE_PILOT_2026-12-11.md: actual findings/cost/stops.
2. reports-and-protocols/STAGE6E_LIVE_PROGRAMME_COMPARISON_2026-12-11.md.
3. live-results/summary.json, strategy-validation-and-audit.json and unchanged
   original strategy text. Later unsupported-singleton observations are labelled
   offline audit findings, not additional live guards reached.
4. live-evidence/: exact raw response, request, consumed approval, six-event durable
   journal, before-dispatch preflight and operator harness as executed.
5. retained-offline-readiness/: exact eight-slot manifest, complete original C2/D
   baselines, source identities and PRIOR offline test logs. None are live outputs.
6. source/: frozen implementation and static local import dependency closure,
   numerical policies/validators/catalogue plus research dependency pins.
7. reports-and-protocols/: contracts, spending model, schema/model preflight and
   known policy/runtime limitations. Earlier readiness statements predate approval.
8. neutral-live-strategy-packet/: blank independent assessment of the raw strategy;
   no live programme exists. prior-neutral-packets/ retains the original twelve
   unassessed C2 packets. Keep mapping separately if arranging blinded review.

Complete offline numerical blocks include warmups, working sets, reps, rest/RIR,
workload, calibration and roadmap. They cannot be substituted for a live plan.
The original ledger actual_paid_usd field is null; reconciled usage-derived cost
is retained separately and must not be confused with zero cost or an invoice.

No credentials, keys, environment files, application databases or real-user data.
No production integration, model/policy changes, push, deployment, release or new
sports. No qualified review or physiological effectiveness is claimed. Gate CLOSED.

Integrity: SHA256SUMS.json covers every other ZIP member. ZIP CRCs and per-member
hashes verified. Adjacent .zip.sha256 hashes the archive. Nested artifacts are
retained unchanged; the package includes public-preflight data needed by source.
Do not execute the operator harness or reuse its consumed approval evidence.
''')
    secret=re.compile(rb'(?<![A-Za-z0-9])sk-[A-Za-z0-9_-]{24,}|-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----')
    checked=0
    def audit(name,data):
        nonlocal checked
        checked+=1
        if any(p.lower().startswith('.env') for p in Path(name).parts) or Path(name).suffix.lower() in ('.db','.sqlite','.sqlite3','.pem','.key'):raise ValueError('Excluded artifact '+name)
        if name.endswith('.gz'):
            try:
                with tarfile.open(fileobj=io.BytesIO(data),mode='r:gz') as t:
                    for item in t.getmembers():
                        if item.issym() or item.islnk():raise ValueError('Link in archive '+name)
                        if item.isfile():audit(name+'!/'+item.name,t.extractfile(item).read())
            except tarfile.ReadError:audit(name[:-3],gzip.decompress(data))
        elif secret.search(data):raise ValueError('Potential key in '+name)
    for n,data in entries.items():audit(n,data)
    checksums={n:sha(data) for n,data in sorted(entries.items())};add('SHA256SUMS.json',(json.dumps(checksums,indent=2)+'\n').encode())
    target.parent.mkdir(parents=True,exist_ok=True)
    with zipfile.ZipFile(target,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
        for n,data in entries.items():z.writestr(n,data)
    with zipfile.ZipFile(target) as z:
        assert z.testzip() is None and len(z.namelist())==len(entries)
        assert all(sha(z.read(n))==h for n,h in checksums.items())
    target.with_suffix('.zip.sha256').write_text(sha(target.read_bytes())+'  '+target.name+'\n',encoding='utf-8',newline='\n')
    receipt={'archive':target.name,'sha256':sha(target.read_bytes()),'bytes':target.stat().st_size,'members':len(entries),'manifest_members':len(checksums),'nested_entries_audited':checked,'source_files':len(sources),'crc_and_sha256_verified':True,'credentials_databases_environment_files_excluded':True,'new_api_calls':0,'new_optimisations':0}
    (out/'export-integrity.json').write_text(json.dumps(receipt,indent=2)+'\n',encoding='utf-8',newline='\n');print(str(target));print(json.dumps(receipt,indent=2))

if __name__=='__main__':main()
