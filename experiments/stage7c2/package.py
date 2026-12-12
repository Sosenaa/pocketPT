"""Standalone readiness review; export only, no provider or construction."""
from .evidence import ROOT, OUT, PREVIOUS, read, save, sha, verify
from .manifest import Manifest
from experiments.stage6d.contracts import canonical
import io, json, re, tarfile, zipfile

FIX = ROOT / 'docs/fixtures/stage7c2'
TARGET = ROOT / '.training-evaluation/exports/PocketPT_Stage7C2_AI_Led_Live_Readiness_Technical_Review.zip'


def run():
    verify(); tests = read(OUT / 'tests/final-regression.json')
    assert tests['tests'] == 404 and tests['failures'] == tests['errors'] == tests['skips'] == 0
    for effort in ('low', 'medium'): Manifest(read(OUT / 'frozen' / (effort + '-manifest.json')))
    entries = {}
    def add(n, b):
        assert n not in entries and not n.startswith('/') and '..' not in n.split('/') and '\\' not in n, n
        entries[n] = b
    # Preserve prior source, evidence, packets and failures without regenerating A.
    prior = TARGET.parent / 'PocketPT_Stage7C1_AI_Led_Prescription_Benchmark_Technical_Review.zip'
    assert sha(prior.read_bytes()) == 'a9c07a3917073b7378c959411374ba02062841a4e403cb72838dad42cbcec28b'
    add('historical/PocketPT_Stage7C1_Technical_Review.zip', prior.read_bytes())
    hashes = {}
    for p in sorted(OUT.rglob('*')):
        if p.is_file():
            n = p.relative_to(OUT).as_posix(); b = p.read_bytes(); hashes[n] = sha(b); add('stage7c2/' + n, b)
    FIX.mkdir(parents=True, exist_ok=True)
    with tarfile.open(FIX / 'complete-readiness-evidence.tar.gz', 'x:gz') as t:
        for n in hashes: t.add(OUT / n, arcname=n, recursive=False)
    with tarfile.open(FIX / 'complete-readiness-evidence.tar.gz', 'r:gz') as t:
        assert all(m.isfile() and sha(t.extractfile(m).read()) == hashes[m.name] for m in t.getmembers())
    save(FIX / 'evidence-sha256.json', hashes)
    for n in read(OUT / 'frozen/low-manifest.json')['source_sha256']:
        add('current-source/' + n, (ROOT / n).read_bytes())
    for p in (ROOT / 'docs').glob('STAGE7C2_*.md'): add('reports/' + p.name, p.read_bytes())
    add('reports/POCKETPT_STAGE_7C_2_INSTRUCTIONS.txt', (ROOT / 'docs/POCKETPT_STAGE_7C_2_INSTRUCTIONS.txt').read_bytes())
    add('current-source/experiments/stage7c2/README.md', (ROOT / 'experiments/stage7c2/README.md').read_bytes())
    add('START_HERE.txt', b'''PocketPT Stage7C.2 -- AI-led live benchmark readiness
OFFLINE ONLY. No paid calls. Hypertrophy gate CLOSED.

Read reports/STAGE7C2_READINESS.md, REQUIREMENTS_AUDIT and OPERATOR_PROCEDURE.
stage7c2/frozen/ contains exact eight revised requests, two ungranted manifests,
approval templates and identities. Low/Medium differ only in reasoning effort.
Initial proposal: Low USD0.75 + Medium USD0.75 = maximum USD1.50, serially.
Full per-request USD0.598125 reservation unchanged. Caps precede slot completion.
No revisions, retries, repeats, fallback, continuation or live critique.

current-source/ contains the complete current Python source domain, including
the separate adapter, canonical journal, manifest, prompt disclosures and tests.
No optimiser, policy, catalogue, validator, app or production model was changed.
Historical dependencies, four fresh A controls, authored B/C fixtures and original
neutral reviewer packets are in historical/PocketPT_Stage7C1_Technical_Review.zip.
That nested archive is byte-identical to its original verified export; its own
START_HERE explains the historical content. Old grants/proposals are not authority.

stage7c2/tests/ retains actual full outputs, one test-setup error and corrections,
plus three explicit operator-interrupted performance investigations. Partial
logs/journals are retained without invented test counts. Final regression:404
passes (336 preceding +68 new). All transport recorded; no genuine AI-led workout.
simulated-ledgers/ is TEST ONLY and includes interrupted/failed executions. Never
transfer a synthetic grant to a live scope. recorded-envelope-compatibility/ is
exact prior STRATEGY envelope replay, not a new prescription or live reconciliation.

Raw full responses are written before interpretation. The real sender never calls
the optimiser, changes exercise order/dose, accepts or publishes. Ordinary
prescription rejection can proceed only after completed provider/usage integrity;
operational failure terminates the affected scope. No approval is consumed here.
Existing USD1.25 qualitative and USD5 revision proposals remain UNGRANTED.

Do not execute live commands before separate owner approval. Never reset/rename
journals, reuse approvals, change clocks, retry a stopped slot or rerun occupied
write-once operators. Current preflight is 12 December2026: later execution needs
fresh reviewed/frozen identities and new exact-scope approval, not backdating.
Account access/key availability and live B/C coaching quality remain untested.
Qualified review, real-world testing and architecture selection remain pending.

SHA256SUMS.json covers all other entries, including the historical archive.
CRC, all payload hashes, retention tar and recursive exclusions are verified.
No keys/credentials/.env/databases/real-user records are included.
''')
    secret = re.compile(rb'(?<![A-Za-z0-9])sk-[A-Za-z0-9_-]{24,}|-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----')
    def audit(n, b):
        assert not n.startswith('/') and '..' not in n.split('/') and '\\' not in n, n
        assert not any(s.lower().startswith('.env') for s in n.split('/')), n
        assert n.rsplit('.', 1)[-1].lower() not in ('db', 'sqlite', 'sqlite3', 'pem', 'key'), n
        if n.endswith('.zip'):
            with zipfile.ZipFile(io.BytesIO(b)) as z:
                assert z.testzip() is None
                for name in z.namelist(): audit(name, z.read(name))
        elif n.endswith('.tar.gz'):
            with tarfile.open(fileobj=io.BytesIO(b), mode='r:gz') as t:
                for m in t.getmembers():
                    assert m.isfile() or m.isdir()  # Links/special members remain forbidden.
                    audit(m.name, t.extractfile(m).read() if m.isfile() else b'')
        else: assert not secret.search(b), n
    for n, b in entries.items(): audit(n, b)
    sums = {n: sha(b) for n, b in sorted(entries.items())}
    add('SHA256SUMS.json', (json.dumps(sums, indent=2) + '\n').encode())
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(TARGET, 'x', compression=zipfile.ZIP_DEFLATED, compresslevel=6) as z:
        for n, b in entries.items(): z.writestr(n, b)
    with zipfile.ZipFile(TARGET) as z:
        assert z.testzip() is None and len(z.namelist()) == len(set(z.namelist()))
        assert all(sha(z.read(n)) == h for n, h in sums.items())
    digest = sha(TARGET.read_bytes()); TARGET.with_suffix('.zip.sha256').write_text(digest + '  ' + TARGET.name + '\n', encoding='utf-8')
    verify()
    receipt = {'archive': str(TARGET), 'sha256': digest, 'bytes': TARGET.stat().st_size, 'members': len(entries),
               'crc_and_all_payload_sha256_verified': True, 'recursive_exclusion_audit': True,
               'retained_files': len(hashes), 'retention_tar_sha256': sha((FIX / 'complete-readiness-evidence.tar.gz').read_bytes()),
               'paid_calls': 0, 'gate': 'CLOSED'}
    save(FIX / 'export-integrity.json', receipt); print(json.dumps(receipt, indent=2))


if __name__ == '__main__': run()
