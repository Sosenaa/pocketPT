"""Package explicit synthetic Stage 6 evidence; no DB, provider or network.

Run only after the final replay succeeds. Archives contain complete fixture
programmes and failed attempts: LF reports, exact-byte tar members and SHA-256 manifests.
Never reads environment files, user databases or attachments.
"""
import gzip
from collections import Counter
import hashlib
import io
import json
from pathlib import Path
import subprocess
import tarfile

ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/'.training-evaluation'
DEST=ROOT/'docs/fixtures/stage6'


def normal(path):return path.read_text(encoding='utf-8-sig').encode('utf-8')


def main():
    replay=json.loads((SOURCE/'stage6-final2-longitudinal.json').read_text())
    assert replay['method'].startswith('SYNTHETIC') and all(a['synthetic'] is True for a in replay['athletes'])
    assert replay['passed'] and replay['review_points']==364 and len(replay['athletes'])==14
    for name,digest in replay['source_sha256'].items():
        assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==digest,('Replay source changed',name)
    repeated=json.loads((SOURCE/'stage6-final2-repeated.json').read_text())
    assert len(repeated['cases'])==34 and not any(c['offline_failure'] for c in repeated['cases'])
    details=Path(repeated['artifact_root']);review_count=sum(len(json.loads(p.read_text())['scenarios'])
        for p in details.glob('*/coaching-reviews/summary.json'))
    assert review_count==196
    DEST.mkdir(parents=True,exist_ok=True)
    (DEST/'.gitattributes').write_text('*.txt text eol=lf\n*.md text eol=lf\n*.json text eol=lf\n*.gz binary\n',encoding='utf-8',newline='\n')
    manifest={}
    def save(name,data):
        (DEST/name).write_bytes(data);manifest[name]={'sha256':hashlib.sha256(data).hexdigest(),'bytes':len(data)}
    def compress(name,data):save(name,gzip.compress(data,mtime=0))
    def archive(name,entries):
        buf=io.BytesIO()
        with tarfile.open(fileobj=buf,mode='w') as tar:
            for label,path in sorted(entries):
                raw=path.read_bytes();entry=tarfile.TarInfo(label);entry.size=len(raw);entry.mtime=0;entry.mode=0o644
                tar.addfile(entry,io.BytesIO(raw))
        compress(name,buf.getvalue())
    for path in sorted(SOURCE.glob('stage6-*.txt')):
        # Running server output is disposable diagnostic data, not test evidence.
        if 'server' not in path.name:save(path.name,normal(path).rstrip(b'\n')+b'\n')
    for path in sorted(SOURCE.glob('stage6-*.json')):
        compress(path.name+'.gz',normal(path))
    save('before-after-programmes.md',normal(SOURCE/'stage6-comparisons.md').rstrip(b'\n')+b'\n')
    compress('longitudinal-complete.json.gz',normal(SOURCE/'stage6-final2-longitudinal.json'))
    compress('pilot-estimate.json.gz',normal(SOURCE/'stage6-final2-pilot.json'))
    archive('repeated-generated-programmes-and-reviews.tar.gz',[
        (str(p.relative_to(details)).replace('\\','/'),p) for p in details.rglob('*.json')])
    failed=[]
    for folder in sorted(SOURCE.glob('stage6-final-*-details-*')):
        for p in folder.rglob('*.json'):failed.append((str(p.relative_to(SOURCE)).replace('\\','/'),p))
    archive('retained-failed-derived-review-attempts.tar.gz',failed)
    pack=SOURCE/'stage6-coach-pack-handover-final'
    archive('qualified-coach-reviewer-packet.tar.gz',[
        (str(p.relative_to(pack/'reviewer')).replace('\\','/'),p) for p in (pack/'reviewer').iterdir() if p.is_file()])
    compress('coach-mapping-keep-separate.json.gz',normal(pack/'mapping-do-not-send-to-blinded-reviewer.json'))
    compress('descriptive-metrics.json.gz',normal(pack/'descriptive-metrics.json'))
    save('coach-packet-status.json',normal(pack/'status.json'))
    lines=['# Stage 6 synthetic longitudinal examples','','Scripted software checks only; no physiological, live AI or qualified-coach validation.','',
        '| Scenario | Reviews | Actual decisions | Dated history |','|---|---:|---|---|']
    for a in replay['athletes']:
        lines.append(f"| {a['case']} | {len(a['reviews'])} | {dict(Counter(r['action'] for r in a['reviews']))} | {a['history_preserved']} |")
    for a in replay['athletes']:
        lines += ['',f"## {a['case']}",'',f"Synthetic assessment: {json.dumps(a['initial_profile'],ensure_ascii=False)}",'']
        seen=set()
        for week,decision in enumerate(a['reviews'],1):
            action=decision.get('coaching_need') or decision['action']
            if action not in seen:lines.append(f"- Week {week}, {action}: {decision['assessment']}");seen.add(action)
        for example in a['programme_examples']:
            block=example['programme'];roadmap=example['roadmap']
            lines += ['',f"### {example['when']} — {example.get('action','initial')}",'',
                f"Active horizon {len(block['weeks'])} weeks; phase {roadmap.get('current_phase_id','initial')}. Full expanded weeks/ledgers and decisions remain in longitudinal-complete.json.gz.",'',
                '| Day | Exercise / role | Sets × reps | Load | Rest / effort |','|---|---|---|---|---|']
            for session in block['weeks'][0]['workouts']:
                if not session['exercises']:lines.append(f"| {session['day_name']} | Rest | — | — | — |")
                for exercise in session['exercises']:
                    for t in exercise['targets']:
                        lines.append(f"| {session['day_name']} ({session['duration_minutes']} min) | {exercise['name']} / {exercise['role']} | {t['repeat']} × {t['reps_min']}–{t['reps_max']} ({t['set_type']}) | {t['load_kg'] if t['load_kg'] is not None else 'unknown'} | {t['rest_seconds']}s; {t['effort']} |")
            lines += ['','Roadmap (future phases provisional):','']
            for p in roadmap['phases']:lines.append(f"- {p['id']}: {p['purpose']}; {p['horizon_weeks']} weeks — {p['horizon_reason']}; milestones: {'; '.join(p['milestones'])}")
    save('longitudinal-examples.md',('\n'.join(lines).rstrip()+'\n').encode('utf-8'))
    source_paths=[*sorted((ROOT/'backend/coaching').rglob('*.py')),
        ROOT/'backend/training_audit.py',ROOT/'backend/training_review_policy.py',ROOT/'backend/evaluation_budget.py',
        ROOT/'backend/training_coach.py',ROOT/'backend/coaching_fixture_data.py',
        *sorted((ROOT/'scripts').glob('*stage6*.py')),ROOT/'scripts/evaluate_coaching_lifecycle.py',
        ROOT/'scripts/coaching_review_scenarios.py',ROOT/'scripts/run_coaching_preview.py',ROOT/'scripts/coaching_sandbox_preview.py',
        ROOT/'scripts/simulate_hypertrophy_lifecycle.py',ROOT/'src/components/CoachingSandbox.tsx',ROOT/'src/components/CoachingRoadmap.tsx']
    summary={'synthetic':True,'live_ai_runs':0,'paid_calls':0,'qualified_assessments':0,'owner_acceptance':False,'gate_passed':False,
        'athletes':14,'weeks_each':26,'reviews':364,'history_preserved':all(a['history_preserved'] is True for a in replay['athletes']),
        'offline_runs':34,'derived_reviews':196,'recorded_commit':subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),
        'scenarios':[{'case':a['case'],'reviews':len(a['reviews']),'actions':dict(Counter(r['action'] for r in a['reviews'])),
            'anchor_revisions':sum('anchor_revision' in r for r in a['reviews']),
            'history_preserved':a['history_preserved']} for a in replay['athletes']],
        'uncommitted_documentation_or_packaging_possible':True,
        'source_sha256_lf':{str(p.relative_to(ROOT)).replace('\\','/'):hashlib.sha256(normal(p)).hexdigest() for p in source_paths},
        'files':manifest,'scope':'Complete synthetic software artifacts. No physiological or qualified-coach effectiveness claim.'}
    (DEST/'summary.json').write_text(json.dumps(summary,indent=2)+'\n',encoding='utf-8',newline='\n')
    print(json.dumps({'files':len(manifest),'total_bytes':sum(f['bytes'] for f in manifest.values()),'reviews':364,'paid_calls':0}))


if __name__=='__main__':main()
