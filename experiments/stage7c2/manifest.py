"""Eight exact requests, two independent ungranted scopes, pinned local sources."""
from copy import deepcopy
from importlib.metadata import version
import platform, os
from .evidence import ROOT, OUT, PREVIOUS, read, save, sha, verify
from .requirements import request
from experiments.stage7c1.authority import Authority
from experiments.stage7c1.pilot import MODEL, RESERVE, RATES, OUTPUT
from experiments.stage6d.contracts import canonical, fingerprint

CAP = 750000000
ORDER = ('BALANCED', 'LOWER', 'REGIONAL', 'BEGINNER')
PUBLIC = {
    'reviewed_on': '2026-12-12', 'model': MODEL, 'reasoning': ['low', 'medium'],
    'context': 1050000, 'max_model_output': 128000, 'prepared_output_including_reasoning': OUTPUT,
    'responses_and_strict_structured_outputs': True,
    'rates_usd_per_million': {'input': .10, 'cached': .01, 'write_30m': .125, 'write_12h': .25, 'output': .50},
    'long_input_threshold': 272000, 'long_input_multiplier': 2, 'long_output_multiplier': 1.5,
    'regional_premium': .10, 'reservation_nano': RESERVE,
    'urls': ['https://developers.openai.com/api/docs/models/gpt-6-luna',
             'https://developers.openai.com/api/docs/pricing',
             'https://developers.openai.com/api/docs/guides/reasoning',
             'https://developers.openai.com/api/docs/guides/structured-outputs',
             'https://developers.openai.com/api/docs/guides/prompt-caching'],
    'account_availability': 'Not queried. Remote acceptance is observed only on a separately authorised initial request.',
    'execution_authority': False}


def environment():
    return {'python': platform.python_version(), **{n: version(n) for n in ('openai', 'scipy', 'numpy')}}


def sources():
    # Bind the full local Python dependency domain, not just the transport file.
    paths = []
    for base in ('backend', 'experiments'):
        for directory, dirs, files in os.walk(ROOT / base):
            dirs[:] = [s for s in dirs if s not in ('.venv', '__pycache__', 'node_modules')]
            paths.extend(__import__('pathlib').Path(directory) / n for n in files if n.endswith('.py'))
    return {p.relative_to(ROOT).as_posix(): sha(p.read_bytes()) for p in sorted(paths)}


def authority(row):
    return Authority(row['input'], row['schedule'], row['reference'])


def build(effort):
    if effort not in ('low', 'medium'): raise ValueError('Separate low/medium only.')
    cohort = read(PREVIOUS / 'cohort.json'); rows = []
    for name in ORDER:
        c = next(r for r in cohort['profiles'] if r['id'] == name)
        a = authority(c); options, measurement = request(a, effort)
        rows.append({'slot': name, 'input': c['input'], 'schedule': c['schedule'], 'reference': c['reference'],
                     'athlete_sha256': c['input_sha256'], 'authority_sha256': a.token,
                     'catalogue_sha256': fingerprint(a.data['catalogue_contract']),
                     'prepared_request': options, 'request_sha256': measurement['request_sha256'], 'measurement': measurement})
    return {'version': 'stage7c2-initial-1', 'scope': 'stage7c2-initial-' + effort + '-v1',
            'operation': 'initial', 'effort': effort, 'model': MODEL, 'output_limit': OUTPUT,
            'reservation_nano': RESERVE, 'proposed_cap_nano': CAP, 'rates_nano': RATES,
            'source_sha256': sources(), 'environment': environment(), 'public_preflight': deepcopy(PUBLIC),
            'historical_baseline_sha256': sha((OUT / 'baseline.json').read_bytes()),
            'cohort_sha256': sha((PREVIOUS / 'cohort.json').read_bytes()),
            'requests': rows, 'paid_approval_granted': False, 'maximum_revisions': 0,
            'candidate_rejection_continues_only_after_verified_completion_accounting': True,
            'gate': 'CLOSED'}


_RECONSTRUCTED = set()


class Manifest:
    def __init__(self, data):
        self.data = deepcopy(data); self.hash = fingerprint(data); self.verify()

    def verify(self):
        d = self.data
        if fingerprint(d) != self.hash: raise ValueError('Frozen manifest mutated.')
        if sha((OUT / 'baseline.json').read_bytes()) != d['historical_baseline_sha256'] or sha((PREVIOUS / 'cohort.json').read_bytes()) != d['cohort_sha256']:
            raise ValueError('Frozen baseline or athlete authority changed.')
        baseline = read(OUT / 'baseline.json')
        critical = {**baseline['journals'], **{n: h for n, h in baseline['previous_evidence'].items()
                    if n.startswith(PREVIOUS.relative_to(ROOT).as_posix() + '/A/')}}
        for n, h in critical.items():
            if sha((ROOT / n).read_bytes()) != h: raise ValueError('Preserved control or historical journal changed.')
        # Rehash actual files and environment at EVERY boundary. A complete exact
        # manifest is reconstructed once per process; its cryptographic identity
        # includes all requests, authority, policies, source hashes and config.
        if d['source_sha256'] != sources() or d['environment'] != environment():
            raise ValueError('Frozen source or environment changed.')
        if self.hash not in _RECONSTRUCTED:
            verify()  # Full historical archives at manifest entry, not every dispatch.
            if d != build(d.get('effort')): raise ValueError('Frozen request/configuration/authority changed.')
            _RECONSTRUCTED.add(self.hash)
        if [r['reference']['cap'] for r in d['requests']] != [53, 56, 56, 34]: raise ValueError('Matched reference caps changed.')

    def row(self, slot):
        self.verify()
        try: return deepcopy(next(r for r in self.data['requests'] if r['slot'] == slot))
        except StopIteration as e: raise ValueError('Unapproved profile/repeat/revision.') from e


def approval_template(m, *, offline=False):
    return {'version': 1, 'approved': False, 'approval_id': 'stage7c2-NEW-UNIQUE-ID', 'owner_attestation': '',
            'mode': 'transport_free_test' if offline else 'live', 'operation': 'initial',
            'scope': m.data['scope'], 'effort': m.data['effort'], 'model': MODEL,
            'manifest_sha256': m.hash, 'implementation_sha256': fingerprint(m.data['source_sha256']),
            'preflight_sha256': fingerprint(m.data['public_preflight']), 'cap_nano': CAP,
            'preflight_reviewed_on': m.data['public_preflight']['reviewed_on'], 'expires_utc': 'OWNER-MUST-SET-TIMEZONE-AWARE-EXPIRY'}


def freeze():
    verify()
    for effort in ('low', 'medium'):
        m = Manifest(build(effort)); save(OUT / 'frozen' / (effort + '-manifest.json'), m.data)
        save(OUT / 'frozen' / (effort + '-approval-UNGRANTED.json'), approval_template(m))
        for r in m.data['requests']:
            save(OUT / 'frozen' / (effort + '-' + r['slot'] + '-request.json'), r['prepared_request'])
    save(OUT / 'frozen/identities.json', {e: fingerprint(read(OUT / 'frozen' / (e + '-manifest.json'))) for e in ('low', 'medium')})


if __name__ == '__main__': freeze()
