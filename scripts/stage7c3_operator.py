"""Owner-approved execution only, over unchanged Stage7C2 CLI; external timing."""
from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / 'backend'), str(ROOT / 'scripts')]
from experiments.stage7c2.evidence import read, save, sha, OUT as READY
from experiments.stage7c2.manifest import Manifest
from experiments.stage7c2.ledger import Ledger, LIVE
from experiments.stage6d.contracts import fingerprint
from datetime import datetime, timezone
import argparse, os, time

OUT = ROOT / '.training-evaluation/stage7c3-live-benchmark'
EXPECTED = {'low': 'ed231f9c711bdb99acbc691e0b39500a5a25db6cd650afab9d2d1b641e3cbae6',
            'medium': '836c75d7eac8237952d06f7f5f5774ca74c54e77033b3135023c94ca80f1fd8e'}


def key_available():
    # Operator provision only: one existing key into this child process. The
    # frozen CLI does not load env files. No other application setting is loaded.
    if not os.environ.get('OPENAI_API_KEY', '').strip():
        from dotenv import dotenv_values
        p = ROOT / '.env'
        if p.is_file():
            value = (dotenv_values(p, interpolate=False).get('OPENAI_API_KEY') or '').strip()
            if value: os.environ['OPENAI_API_KEY'] = value
    return bool(os.environ.get('OPENAI_API_KEY', '').strip())


def preflight(effort):
    m = Manifest(read(READY / 'frozen' / (effort + '-manifest.json')))
    assert m.hash == EXPECTED[effort], 'Unapproved manifest; stop before consumption.'
    assert key_available(), 'Key unavailable; no approval consumed.'
    now = datetime.now(timezone.utc)
    assert now.date().isoformat() == m.data['public_preflight']['reviewed_on'] == '2026-12-12'
    public = read(OUT / 'same-day-public-preflight.json')
    assert public['reviewed_on'] == now.date().isoformat() and public['frozen_assumptions_unchanged'] is True
    state = Ledger().inspect()
    assert not any(r['status'] in ('active', 'interrupted') for r in state['runs'].values()), 'Conflicting scope; no continuation.'
    assert not any(r['approval']['scope'] == m.data['scope'] for r in state['runs'].values()), 'Single-use scope consumed.'
    if effort == 'medium':
        disposition = read(OUT / 'low-disposition-reviewed.json')
        assert disposition['medium_permitted'] is True, 'Low operational disposition does not permit Medium.'
        assert disposition['journal_sha256'] == sha((LIVE / 'ledger.jsonl').read_bytes()), 'Reviewed Low journal changed.'
    return m


def execute(effort):
    m = preflight(effort)
    approval = OUT / ('owner-approved-' + effort + '.json')
    a = read(approval)
    assert a['manifest_sha256'] == m.hash and a['approved'] is True and a['cap_nano'] == 750000000
    save(OUT / (effort + '-execution-attempt.json'), {'utc': datetime.now(timezone.utc).isoformat(),
         'manifest_sha256': m.hash, 'operator_source_sha256': sha(Path(__file__).read_bytes()),
         'key_available': True, 'key_displayed': False, 'reviewed_sender_unchanged': True})
    # Observe call/return timings; never wrap, replace or modify the sender,
    # HTTP client, validator, request or prescription. No locals/payloads recorded.
    timings = []; frames = {}; current = {'slot': None}
    def profile(frame, event, arg):
        name = frame.f_code.co_name; file = frame.f_code.co_filename.replace('\\', '/')
        kind = None
        if file.endswith('/experiments/stage7c2/adapter.py') and name == 'dispatch':
            kind = 'whole_dispatch'
            if event == 'call': current['slot'] = frame.f_locals.get('slot')
        elif file.endswith('/experiments/stage7c1/independent.py') and name == 'assess': kind = 'independent_assessment_including_materialisation'
        elif file.endswith('/experiments/stage7c1/prescription.py') and name == 'raw_from_wire': kind = 'mechanical_preparation_and_calibration'
        elif file.endswith('/coaching/disciplines/hypertrophy_programming.py') and name in ('materialise', 'validate'):
            kind = 'shared_' + name
        elif file.endswith('/httpx/_client.py') and name == 'send': kind = 'httpx_response_path'
        if kind is None: return
        if event == 'call': frames[id(frame)] = (time.perf_counter(), current['slot'], kind)
        elif event == 'return' and id(frame) in frames:
            start, slot, label = frames.pop(id(frame))
            timings.append({'slot': slot, 'kind': label, 'seconds': time.perf_counter()-start})
    failure = None; start = time.perf_counter()
    try:
        from experiments.stage7c2.cli import main
        sys.argv = ['stage7c2', 'execute', '--effort', effort, '--approval', str(approval), '--confirm-paid-execution']
        sys.setprofile(profile)
        main()
    except BaseException as e:
        failure = {'type': type(e).__name__, 'code': getattr(e, 'code', 'operator_execution_failure')}
        raise
    finally:
        sys.setprofile(None)
        save(OUT / (effort + '-external-timings.json'), {'kind': 'External Python profiling, not a changed sender or a new provider request',
             'elapsed_seconds': time.perf_counter()-start, 'measurements': timings, 'failure': failure,
             'unfinished_profile_frames': len(frames), 'provider_response_path_excludes_local_validation': True})


if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('action', choices=('check', 'execute')); p.add_argument('--effort', required=True, choices=('low', 'medium'))
    args = p.parse_args()
    if args.action == 'check':
        m = preflight(args.effort); print({'manifest_sha256': m.hash, 'key_available': True, 'consumed': False})
    else: execute(args.effort)
