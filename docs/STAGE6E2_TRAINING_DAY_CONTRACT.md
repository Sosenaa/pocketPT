# Stage6E.2 training-day contract investigation and bounded resolution

11 December 2026. This is interface alignment, not an optimiser refinement.

The retained REGIONAL regional/full strategy committed Monday/Tuesday/Thursday/
Friday. C2 returned sessions only Tuesday/Thursday/Friday. Its build ties the sum of
purpose selectors to an optional active-day variable; it never fixes every
available day active. Stage6E.1's bridge required exact equality with all named
strategy days and rejected the result correctly. Independent dose/quality success
cannot turn a missing committed session into a valid strategic result.

The new caller-owned day contract separates these concepts:

| Concept | Meaning |
| --- | --- |
| Availability | Saved days on which the athlete can train; not a frequency instruction |
| Requested sessions | Explicit number of sessions in this experimental weekly scope |
| Mandatory days | Must be included in an independently chosen schedule |
| Optional days | Remaining available days; may be chosen or left as rest |
| Selected days | Explicit independently selected subset matching frequency and mandatory constraints |
| V3 commitment | The model supplies purposes for exactly the selected days; every one is committed |
| Actual sessions | Days containing constructed exercises, checked against commitments |

V3 keeps its closed schema unchanged. It cannot decide a new subset or encode rest
by omitting a required key. When five days are available and three sessions wanted,
an explicit three-day selection is needed before generation; missing selection
returns clarification, not an invented schedule. Available but unselected days are
explicit rest days. Automatic or AI subset selection needs a separately reviewed
wire/scheduling extension and is not implemented in this stage.

The smallest isolated adapter change is an ephemeral planning-request projection
over the explicitly selected days. Original input, requested frequency, complete
availability, mandatory/optional partition, rest days and hashes are retained. The
old constructor's `available_days` field receives the selected schedule, with its
derived weekly minutes recomputed and per-day limits restricted to selected days.
Nothing is saved or removed from history. Independent workload assessment runs
normally on this explicit schedule; no target value is overridden. Full immutable
history/anchors remain inputs. This does not add a new shared scheduling policy or
choose an unsupported lower workload to solve a conflict.

The four frozen live-evaluation profiles explicitly request one session per named
day in the synthetic protocol. Their projection is IDENTICAL to original inputs;
V3 choices, workload, catalogue, engine, timings and independent validators remain
unchanged. Real clients must provide/confirm scheduling intention; the protocol is
not evidence that every saved availability field means mandatory training.

Construction still must honour every selected day. A missing/extra purpose or
actual session returns `construction_conflict`, retaining the complete unsuccessful
construction. Original Stage6E.1 guard is untouched and not waived. The retained
regional case remains rejected. No force-active rows, objective tuning, extra time,
target relaxation or automatic re-solve is introduced. Enforcing required active
variables within the shared numerical builder is a possible future change requiring
separate owner review; it is not necessary to report a truthful current conflict.

Missing-log continuity still holds before requesting a new strategy. Recovery
policies and hard per-day time limits are unchanged. These are generation-only
experimental contracts, not production scheduling or rescheduling APIs.
