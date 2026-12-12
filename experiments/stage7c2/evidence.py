"""Write-once readiness evidence and preceding source/journal preservation."""
from experiments.stage7c1.evidence import ROOT, OUT as PREVIOUS, read, save, sha
import subprocess

OUT = ROOT / '.training-evaluation/stage7c2-live-readiness'


def seal():
    OUT.mkdir(exist_ok=False)
    names = subprocess.check_output(['git', 'ls-files', '-z'], cwd=ROOT).decode().split('\0')
    previous = read(PREVIOUS / 'baseline.json')
    save(OUT / 'baseline.json', {
        'starting_commit': subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=ROOT, text=True).strip(),
        'sources': {n: sha((ROOT / n).read_bytes()) for n in names if n and
                    n not in ('AGENTS.md', 'docs/IMPLEMENTATION_ROADMAP.md') and (ROOT / n).is_file()},
        'previous_evidence': {p.relative_to(ROOT).as_posix(): sha(p.read_bytes())
                              for p in PREVIOUS.rglob('*') if p.is_file()},
        'journals': previous['journals'], 'paid_calls': 0, 'gate': 'CLOSED'})


def verify():
    b = read(OUT / 'baseline.json')
    for group in ('sources', 'previous_evidence', 'journals'):
        for n, h in b[group].items():
            if sha((ROOT / n).read_bytes()) != h:
                raise ValueError('Historical source/evidence changed: ' + n)
    return b


if __name__ == '__main__':
    import sys
    if sys.argv[-1] == 'seal': seal()
    else: verify(); print('Previous source, controls, evidence and operating journals unchanged.')
