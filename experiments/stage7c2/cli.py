"""Explicit operator boundary. Preparation never reads credentials or invokes SDK."""
import argparse, os
from .evidence import OUT, read, verify
from .manifest import Manifest
from .ledger import Ledger


def main():
    p = argparse.ArgumentParser(description='Stage7C2: isolated, separately authorised initial live scope only.')
    p.add_argument('action', choices=('check', 'inspect', 'recover', 'execute'))
    p.add_argument('--effort', choices=('low', 'medium'))
    p.add_argument('--approval')
    p.add_argument('--confirm-paid-execution', action='store_true')
    args = p.parse_args()
    if args.action in ('inspect', 'recover'):
        l = Ledger(); state = l.inspect() if args.action == 'inspect' else l.recover()
        # Show dispositions/costs, never approval prose or credentials.
        print({k: {'status': r['status'], 'requests': len(r['requests']), 'accounted_upper_usd': sum(q['accounted_nano'] for q in r['requests']) / 1e9} for k, r in state['runs'].items()}); return
    if not args.effort: p.error('--effort is required.')
    m = Manifest(read(OUT / 'frozen' / (args.effort + '-manifest.json')))
    if args.action == 'check':
        print({'manifest_sha256': m.hash, 'scope': m.data['scope'], 'approved': False, 'key_checked': False, 'requests': 4, 'gate': 'CLOSED'}); return
    if not args.confirm_paid_execution or not args.approval: p.error('Separate owner approval file and explicit paid-execution switch required.')
    a = read(__import__('pathlib').Path(args.approval))
    # Availability Boolean only; no .env loading or displaying any key/value.
    key = bool(os.environ.get('OPENAI_API_KEY', '').strip())
    with Ledger().claim(m, a, key_available=key) as s:
        from .adapter import dispatch
        for row in m.data['requests']:
            result = dispatch(s, row['slot'])
            print(row['slot'], result['status'])
        try: verify()
        except BaseException:
            s.stop('stopped', 'Historical preservation failed at scope end.'); raise
    # No automatic second effort, retries, revisions, continuation or repair.


if __name__ == '__main__': main()
