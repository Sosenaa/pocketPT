# Train interface review — 29 December 2026

Scope: original PocketPT mobile app, reviewed hypertrophy Train route. The supplied three-panel image is the visual reference. This is a source and automated-test review; no physical-device screenshot was available.

## 1. Calendar navigation

| Requirement | Finding |
| --- | --- |
| Reuse Food calendar component and styling | Met: both routes render `DateSelector` from `src/ui.tsx`. |
| Previous and next arrows select one day | Met: shared selector calls `moveDay(value, -1/+1)`; Train clears only the selected workout pointer. |
| Date opens calendar | Met: shared selector opens native date picker, or date field on web. |
| Default to today on opening Train | Met: initial plan load, tab focus and Programme's Open workouts action select the service's current day. |
| Past, future and rest days | Met: dated plan resolution renders scheduled workouts, read-only future previews and rest states. Historical accepted programmes remain selectable from Training history. |
| Remove week controls and session selection cards | Met: previous/next week buttons, week label and large weekly selection list were removed. |
| Browsing cannot change workouts | Met: date selection changes local view state; only the set logging action writes actuals. |

## 2. Workout overview and reference image

| Requirement | Finding |
| --- | --- |
| Short workout name, not generated explanation | Met: recognised split names are shortened (for example Upper A); otherwise the weekday is used. Full focus text is not the title. |
| Estimated duration and exercise count | Met: the existing scheduled workout values appear under the title. Duration is informational. |
| Front/back muscle diagrams and targeted groups | Met: the existing `MuscleMap` SVG and its group labels are reused. |
| Completed working sets | Met: dated diary completions count only completed working targets of required exercises. |
| Total logged volume | Met: dated diary's `logged_volume_kg` is shown. The backend deliberately excludes warm-ups and units that cannot be interpreted as total external kilograms. |
| Progress bar and compact card | Met: existing `Bar` visual shows completed/planned required working sets inside the summary card. |

## 3. Screen order and content

| Requirement | Finding |
| --- | --- |
| Header, calendar, overview, exercise list | Met for scheduled workouts. Recovery/availability notices may appear before the overview when relevant. |
| Remove long descriptions and repeated explanations | Met on Train: full prescription, roadmap and assessment remain on Programme or behind exercise information. |
| Remove technical terms, redundant headings/buttons and generic rest paragraph | Met for the primary Train view. The rest timer and a single View programme action remain after the exercise list. |
| Keep important warnings visible | Met: readiness warnings and exercise recovery/concern holds appear without opening the information panel. |

## 4. Exercise cards

| Requirement | Finding |
| --- | --- |
| Keep expansion | Met. |
| Collapsed name, completed working sets, expand icon, information button | Met. |
| Reduce spacing, preserve usable controls | Met in source: card gap reduced; primary controls retain 48-pixel minimum height. Physical touch comfort remains unverified. |

## 5. Set logging table

| Requirement | Finding |
| --- | --- |
| Only Set, load, Reps, Done on resistance work | Met. Bodyweight and band rows use a static convention cell rather than an invented kilogram entry. |
| Flat rows, thin separators, square checkboxes | Met. |
| Tap load/reps to edit; retain measurement convention | Met. Per-hand, stack, assistance and added-load labels are shown; bodyweight and band stay unweighted. |
| Shared rep/rest once per group; individual differences visible | Met: uniform working or warm-up targets appear once; differing targets appear beside their sets. |
| Prescribed targets distinct from actuals | Met: target text and placeholders do not populate actual values. |
| Remove per-row load/RIR/rest instructions | Met. |

## 6. RIR

| Requirement | Finding |
| --- | --- |
| Keep prescribed RIR in engine; remove actual RIR column | Met: prescriptions and backend were unchanged; the primary table has no RIR column. |
| Show prescribed RIR guidance | Met: uniform working sets show a short suggestion; differing set targets show their individual RIR. |
| Optional explanation through information | Met: the information panel explains RIR and target versus actual effort. |
| Optional actual RIR details, including warm-ups | Met: details inputs are hidden until opened and are never required. |
| Blank actual RIR remains unknown | Met: serialization sends `null`; no prescribed RIR is copied to actuals. |
| Missing effort does not bypass progression safeguards | Met by unchanged backend policy; targeted backend tests cover this. |

## 7. Warm-ups

| Requirement | Finding |
| --- | --- |
| Retain prescribed rows and separate from working rows | Met: row IDs and prescriptions are retained; warm-ups occupy a separate section. |
| Collapsible, hidden when absent | Met. |
| N/A option | Met for logging: the action closes the section and labels it Logging N/A. It does not claim the athlete skipped warming up. This UI choice is local and is not a new server record. |
| Unlogged warm-ups do not block completion or progression | Met by existing backend rules; targeted regression passes. |
| Preserve existing warm-up results | Met: N/A does not save, erase or change recorded rows; reopening the section shows saved actuals. |

## 8. Automatic completion

| Requirement | Finding |
| --- | --- |
| Complete after confirmed valid actual load and reps, in either input order | Met for reviewed resistance sets: input confirmation triggers one save when both actuals are valid. Bodyweight uses actual reps; band setup also requires its recorded setup. |
| Persist through existing logging and update progress | Met: existing `onSave` path updates the dated diary; the summary derives progress and volume from that response. |
| Start existing rest timer when appropriate | Met: confirmed sets use the existing timer; only later required working sets or exercises justify a subsequent rest. |
| Suggestions/opening never complete | Met: actual inputs initialise blank and persistence waits for confirmation. |
| No intermediate-keystroke writes | Met: edits only update local state and a recoverable local draft. |
| Support bodyweight and assistance units | Met in mobile tests and backend unit tests. |
| Manual untick and correction | Met: checkbox reversal and Save changes remain available. |
| Avoid duplicate writes/timers | Met: the existing save lock and a confirmed-input signature suppress duplicate confirmation events. |
| Recovery and date permissions | Met: draft recovery and server revision checks remain; future dates remain read-only. |

## 9. Progression guidance

| Requirement | Finding |
| --- | --- |
| Short, actionable guidance only | Met: Train extracts an actionable sentence from the existing recommendation and hides default starting-load prose. |
| Preserve recovery/concern holds | Met: recovery holds remain visible even after a set is saved and while the exercise card is collapsed. |
| Do not redesign progression | Met: backend progression rules and prescriptions were not edited. |

## 10. Scope and data

No generation prompt, programme prescription, backend code, API route, Food behavior, database, production data or production endpoint was changed. The preview EAS profile still targets `https://pocketpt.onrender.com`. The app remains the single original PocketPT package.

## 11. Verification and limits

- Mobile: all 9 Jest suites and 73 tests passed at version 0.5.9; focused tests cover calendar browsing, optional warm-ups/RIR, both input orders, bodyweight/assistance, manual untick, saved results and holds. TypeScript passed.
- Backend: `backend/.venv/Scripts/python.exe` (Python 3.14.8) ran `test_private_alpha` and `test_shared_alpha`: 38 tests passed. An earlier 10-test logging/progression subset also passed.
- Pending release checks: local Android release build, signature, package version and embedded API endpoint.
- Limits: no physical device or emulator was available for a measured 390-pixel viewport, native keyboard interaction, installation-over-previous-version or a real account reopening check. Source and synthetic tests do not establish those observations. The user's image is the before/reference image; no after screenshot was captured.

## 12. Delivery

This review records each requested behavior and its evidence. Build identity, signer and APK digest will be reported with the release artifact. The APK is an internal update candidate; this review does not deploy a backend or publish an app.
