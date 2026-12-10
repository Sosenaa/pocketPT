"""Package completed Stage 6C OFFLINE runs only; no env, DB or provider access."""
from collections import Counter
import gzip
import hashlib
import io
import json
from pathlib import Path
import re
import subprocess
import tarfile

ROOT=Path(__file__).resolve().parents[1];SOURCE=ROOT/'.training-evaluation';DEST=ROOT/'docs/fixtures/stage6c'
def normal(path):return path.read_text(encoding='utf-8-sig').encode()
def sha(data):return hashlib.sha256(data).hexdigest()
def load(path):return json.loads(path.read_text(encoding='utf-8'))


def main():
    final=SOURCE/'stage6c-matrix-final';review=SOURCE/'stage6c-review-final';report=load(final/'summary.json')
    assert len(report['cases'])==29 and Counter(r['status'] for r in report['cases'])=={
        'feasible_found':22,'infeasible_under_model':3,'essential_information_missing':1,'existing_lifecycle_review':2,'exception_required':1}
    assert report['paid_calls']==0 and report['determinism']['identical_programmes']
    for name,h in report['code_sha256'].items():assert sha(normal(ROOT/name))==h,('Evaluated prototype source changed',name)
    protected=load(ROOT/'docs/fixtures/stage6b-live-2026-12-10/summary.json')['canonical_lf_source_sha256']
    for name,h in protected.items():assert sha(normal(ROOT/name))==h,('Protected source changed',name)
    assert re.search(r'Ran 16 tests in 6\.658s\s+OK',normal(SOURCE/'stage6c-tests-release.txt').decode())
    assert re.search(r'Ran 368 tests in 99\.224s\s+OK',normal(SOURCE/'stage6c-backend-regression.txt').decode())
    proof=load(SOURCE/'stage6c-source-proof.json');assert proof['full_candidates_revalidated']==22 and proof['frozen_input_hashes']==17
    DEST.mkdir(exist_ok=True,parents=True)
    (DEST/'.gitattributes').write_text('*.md text eol=lf\n*.txt text eol=lf\n*.json text eol=lf\n*.gz binary\n',encoding='utf-8',newline='\n')
    artifacts={}
    def save(name,data):
        (DEST/name).write_bytes(data);artifacts[name]={'sha256':sha(data),'bytes':len(data)}
    def compress(name,data):save(name,gzip.compress(data,mtime=0))
    def archive(name,entries):
        buffer=io.BytesIO()
        with tarfile.open(fileobj=buffer,mode='w') as tar:
            for label,p in sorted(entries):
                data=p.read_bytes()
                assert not re.search(rb'sk-(?:proj-)?[A-Za-z0-9_-]{24,}|gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,}',data),label
                member=tarfile.TarInfo(label);member.size=len(data);member.mtime=0;member.mode=0o644;tar.addfile(member,io.BytesIO(data))
        compress(name,buffer.getvalue())
    for folder,name in [(final,'final-complete-runs.tar.gz'),(SOURCE/'stage6c-matrix-second','earlier-complete-run.tar.gz'),(SOURCE/'stage6c-matrix-first','retained-failed-workers.tar.gz')]:
        archive(name,[(p.relative_to(SOURCE).as_posix(),p) for p in folder.rglob('*') if p.is_file()])
    probes=[p for p in SOURCE.glob('stage6c-H0*-*.json')]
    archive('exploratory-probes.tar.gz',[(p.name,p) for p in probes])
    archive('neutral-reviewer-packets.tar.gz',[(p.name,p) for p in (review/'neutral-reviewer').iterdir() if p.is_file()])
    archive('offline-collection-code.tar.gz',[(p.name,p) for p in [SOURCE/'collect-stage6c-evidence.py']])
    for p in SOURCE.glob('stage6c-*.txt'):save(p.name,normal(p).rstrip(b'\n')+b'\n')
    save('complete-programmes.md',normal(review/'complete-programmes.md').rstrip(b'\n')+b'\n')
    for source,name in [('descriptive-comparison-metrics.json','descriptive-comparison-metrics.json.gz'),
        ('complete-existing-fixture-controls.json','complete-existing-fixture-controls.json.gz'),
        ('existing-fixture-control-metrics.json','fixture-control-metrics.json.gz'),
        ('mapping-keep-separate.json','mapping-keep-separate.json.gz')]:compress(name,normal(review/source))
    for name in ('tiny-oracle-benchmark.json','dependency-footprint.json','reviewer-status.json'):save(name,normal(review/name))
    save('source-proof.json',normal(SOURCE/'stage6c-source-proof.json'))
    frozen=load(ROOT/'docs/fixtures/stage5-live-profile-manifest.json')['profiles']
    inputs={c['case']:sha(json.dumps(c['input'],sort_keys=True).encode()) for c in frozen}
    assert all(c['input_sha256']==inputs[c['case']] for c in report['cases'] if c['case'] in inputs)
    source_hashes={**report['code_sha256'],**protected}
    viable=[r for r in report['cases'] if r['status']=='feasible_found']
    summary={'method':'Isolated OFFLINE synthetic prototype. Not live AI, professional assessment or physiological evidence.',
        'date':'2026-12-10','base_commit':'e5f4d0bd047c25b7bf420362cecb76ed779fb2b4',
        'implementation_commit':subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT).decode().strip(),
        'backend_passed':368,'prototype_passed':16,'final_workers':29,'outcomes':report['counts'],
        'independently_validated_programmes':22,'fixtures_revalidated':14,'tiny_oracle_cases':12,
        'full_quality_optima_proven':sum(r['metrics'].get('weighted_objective_optimality_proven',False) for r in viable),
        'determinism':report['determinism'],'worker_wall_seconds':{r['case']:r['worker_wall_seconds'] for r in report['cases']},
        'peak_rss_bytes':{r['case']:r['process_peak_rss_bytes'] for r in report['cases']},
        'source_proof':proof,'canonical_lf_source_sha256':source_hashes,'original_frozen_input_sha256':inputs,
        'professional_assessments':0,'paid_calls':0,'production_integration':False,'gate_open':False,'artifacts':artifacts}
    (DEST/'summary.json').write_text(json.dumps(summary,indent=2)+'\n',encoding='utf-8',newline='\n')
    print(json.dumps({'artifacts':len(artifacts),'source_hashes':len(source_hashes),'final_programmes':22,'paid_calls':0}))


if __name__=='__main__':main()
