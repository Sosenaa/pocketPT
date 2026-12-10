"""Package fixed Stage 6A OFFLINE evidence; no provider, env or database access.

Uses only named evaluation artifacts and source files. Tar members retain exact
bytes; published text is LF. Never replaces earlier Stage 5/6/live evidence.
"""
import ast
from collections import Counter
import gzip
import hashlib
import io
import json
from pathlib import Path
import re
import subprocess
import tarfile

ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/'.training-evaluation'
DEST=ROOT/'docs/fixtures/stage6a'
BASE='da0da7e12acc394fdf00ca479bc5d7321487f7d9'


def digest(data):return hashlib.sha256(data).hexdigest()
def normal(path):return path.read_text(encoding='utf-8-sig').encode('utf-8')
def load(name):return json.loads((SOURCE/name).read_text(encoding='utf-8'))
def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT)


def main():
    matrix=load('stage6a-release-matrix.json');frozen=load('stage6a-frozen-comparison-final.json')
    estimate=load('stage6a-release-pilot-estimate.json');invariants=load('stage6a-source-invariants.json')
    comparisons=load('stage6a-release-comparisons.json')
    assert matrix['paid_calls']==frozen['paid_calls']==estimate['paid_calls']==0
    assert len(matrix['cases'])==34 and all(not c['offline_failure'] for c in matrix['cases'])
    assert all(not r['accepted'] for r in frozen['h06_rejections']) and frozen['independent_budget_unchanged']
    details=Path(matrix['artifact_root']).resolve()
    assert details.is_relative_to(SOURCE.resolve())
    reviews=[s for p in details.glob('*/coaching-reviews/summary.json') for s in json.loads(p.read_text())['scenarios']]
    assert len(reviews)==196 and all(r['provider_tasks']==0 for r in reviews)
    with gzip.open(ROOT/'docs/fixtures/stage6/stage6-final2-repeated.json.gz','rt',encoding='utf-8') as handle:old=json.load(handle)
    assert [(c['case'],c['replicate'],c['input_sha256']) for c in old['cases']]==[(c['case'],c['replicate'],c['input_sha256']) for c in matrix['cases']]
    assert re.search(r'Ran 368 tests in 95\.067s\s+OK',normal(SOURCE/'stage6a-release-backend.txt').decode())
    assert re.search(r'Ran 13 tests in 3\.305s\s+OK',normal(SOURCE/'stage6a-focused-verified.txt').decode())
    for name in invariants['protected_files_unchanged']:
        assert git('show',BASE+':'+name).replace(b'\r\n',b'\n')==normal(ROOT/name),(name,'protected file changed')
    name='backend/coaching/disciplines/hypertrophy_programming.py'
    sources=[git('show',BASE+':'+name).decode(),(ROOT/name).read_text()]
    functions=[]
    for source in sources:
        functions.append({node.name:ast.get_source_segment(source,node) for node in ast.parse(source).body if isinstance(node,ast.FunctionDef)})
    for name,sha in invariants['validator_functions_unchanged'].items():
        assert functions[0][name]==functions[1][name] and digest(functions[1][name].encode())==sha
    pack=SOURCE/'stage6a-coach-pack-final';status=json.loads((pack/'status.json').read_text())
    assert status['packets']==34 and status['independent_assessments_completed']==status['live_ai_runs']==0
    DEST.mkdir(parents=True,exist_ok=True)
    (DEST/'.gitattributes').write_text('*.txt text eol=lf\n*.md text eol=lf\n*.json text eol=lf\n*.gz binary\n',encoding='utf-8',newline='\n')
    artifacts={}
    def save(name,data):
        (DEST/name).write_bytes(data);artifacts[name]={'sha256':digest(data),'bytes':len(data)}
    def compress(name,data):save(name,gzip.compress(data,mtime=0))
    def archive(name,entries):
        buf=io.BytesIO()
        with tarfile.open(fileobj=buf,mode='w') as tar:
            for label,path in sorted(entries):
                raw=path.read_bytes();entry=tarfile.TarInfo(label);entry.size=len(raw);entry.mtime=0;entry.mode=0o644
                tar.addfile(entry,io.BytesIO(raw))
        compress(name,buf.getvalue())
    for path in sorted(SOURCE.glob('stage6a-*.txt')):save(path.name,normal(path).rstrip(b'\n')+b'\n')
    for source,name in [('stage6a-release-matrix.json','matrix.json.gz'),
        ('stage6a-frozen-comparison-final.json','frozen-comparison.json.gz'),
        ('stage6a-frozen-comparison-v2.json','earlier-expanded-request-comparison.json.gz'),
        ('stage6a-release-pilot-estimate.json','pilot-estimate.json.gz'),
        ('stage6a-release-comparisons.json','legacy-comparisons.json.gz')]:compress(name,normal(SOURCE/source))
    save('source-invariants.json',normal(SOURCE/'stage6a-source-invariants.json'))
    save('before-after-synthetic-programmes.md',normal(SOURCE/'stage6a-release-comparisons.md').rstrip(b'\n')+b'\n')
    archive('complete-programmes-and-derived-reviews.tar.gz',[(p.relative_to(details).as_posix(),p) for p in details.rglob('*.json')])
    archive('prepared-coach-review-packet.tar.gz',[(p.relative_to(pack/'reviewer').as_posix(),p) for p in (pack/'reviewer').iterdir() if p.is_file()])
    compress('coach-mapping-keep-separate.json.gz',normal(pack/'mapping-do-not-send-to-blinded-reviewer.json'))
    compress('descriptive-metrics.json.gz',normal(pack/'descriptive-metrics.json'))
    save('coach-packet-status.json',normal(pack/'status.json'))
    source_paths=sorted(set(ROOT.glob('backend/coaching/**/*.py'))|{
        ROOT/p for p in ('backend/coaching_fixture_data.py','backend/test_stage6a_allocation.py',
            'backend/test_hypertrophy_specialist.py','backend/resistance_policy.py','backend/resistance_structure.py',
            'scripts/evaluate_stage6a_prescription.py','scripts/evaluate_coaching_lifecycle.py','scripts/build_stage6_review_pack.py',
            'scripts/compare_coaching_programmes.py')})
    source_hashes={p.relative_to(ROOT).as_posix():digest(normal(p)) for p in source_paths}
    # Source artifact export references are exact Windows working-file bytes.
    # Neutral mapping uses portable archive paths; verify original outcomes now.
    mapping=json.loads((pack/'mapping-do-not-send-to-blinded-reviewer.json').read_text())
    for row in mapping:
        assert digest((details/row['source']).read_bytes())==row['original_source_sha256']
    summary={'method':'OFFLINE synthetic software evidence; no new live, professional or physiological validation.',
        'date':'2026-12-10','base_commit':BASE,'implementation_commit':git('rev-parse','HEAD').decode().strip(),
        'branch':git('branch','--show-current').decode().strip(),'backend_tests':368,'focused_tests':13,
        'offline_runs':34,'outcomes':dict(Counter(c['offline_outcome'] for c in matrix['cases'])),
        'derived_reviews':196,'review_actions':dict(Counter(r['action'] for r in reviews)),
        'unchanged_frozen_input_hashes':34,'paid_calls':0,'adaptive_provider_tasks':0,'qualified_assessments':0,
        'frozen_h06_rejections':frozen['h06_rejections'],'request_bytes':frozen['request_bytes'],
        'gate_open':False,'artifacts':artifacts,'canonical_lf_source_sha256':source_hashes}
    (DEST/'summary.json').write_text(json.dumps(summary,indent=2)+'\n',encoding='utf-8',newline='\n')
    print(json.dumps({'artifacts':len(artifacts),'source_hashes':len(source_hashes),'offline_runs':34,'derived_reviews':196,'paid_calls':0}))


if __name__=='__main__':main()
