# Stage8.1 final readiness

Read docs/STAGE81_READINESS.md. Isolated duration correction plus narrow binding of
the existing Stage7C.4 operational pattern to four fresh Stage8 Low requests.
No coaching-policy redesign or production change. No paid execution during prep.

`python -B -m experiments.stage81.cli check` is read-only and key/client-free.
`execute --approval <new-granted-file> --confirm-paid-execution` requires separate
explicit owner approval, exact manifest/hash/cap and same-day preflight. Supplied
template is UNGRANTED. No Medium/retry/fallback/extra tools or historical grant reuse.

Exact seconds/maxima authoritative; private whole-minute structural view receives
no additional tolerance. Existing shared validator code/globals and historical
records unchanged. Numerical pass never accepts/activates a programme.
Both gates CLOSED. Write-once test/evidence operators must not be reset or reused.
