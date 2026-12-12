# Stage 8.2 retained live evidence

The owner-approved exact scope completed on12 December2026: four synthetic profiles,
eight paid Luna Low responses and four Python diagnostics. All eight proposals pass
mandatory checks and remain unaccepted; both gates CLOSED. No extra requests allowed.

`complete-live-benchmark-evidence.tar.gz` retains all63 Stage8.2 evidence files,
including the exact paid journal/grant/requests/raw responses, full draft and final
programmes, diagnostics/assessments, athlete authorities/roadmaps, historical
comparisons, usage and timings. `evidence-sha256.json` covers every retained file.
Failed analysis/harness scripts and outcomes remain present alongside corrections.
`export-integrity.json` records archive and retention hashes, CRC/hash checks and
recursive exclusion scanning. `post-export-verification.json` records a subsequent
independent check of the final package against local source/evidence and journal.

Readable reports are [verification](../../STAGE82_LIVE_VERIFICATION.md),
[all eight actual workouts](../../STAGE82_COMPLETE_WORKOUTS.md),
[historical comparisons](../../STAGE82_PROGRAMME_COMPARISONS.md),
[coaching observations](../../STAGE82_COACHING_ASSESSMENT.md) and
[request accounting](../../STAGE82_REQUEST_ACCOUNTING.md).

Standalone technical review archive (ignored local export):
`.training-evaluation/exports/PocketPT_Stage8_2_Live_Simplified_Hypertrophy_Benchmark_Technical_Review.zip`.
It includes the byte-identical Stage8.1 review ZIP with preceding source dependencies
and historical evidence nested within. Review layout is not a standalone app installer.
No credentials, environment files, application databases or real-user data included.

Offline evidence check in the checkout with retained evaluation data:
`backend/.venv/Scripts/python.exe -B scripts/test_stage82_evidence.py`.
The live execution CLI is unnecessary and must not be run to inspect evidence.
