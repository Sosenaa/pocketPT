# Stage 6 isolated application testing

This is a disposable **web** environment using the real registration, owned assessment, planning, acceptance, dated workout/logging and review services with a fixture provider. It is not a release or a live AI quality test. Production and mobile remain unchanged. The preview explicitly blocks outbound connections and live client construction; there is no production database argument.

From the repository in PowerShell, using the existing installed dependencies:

```powershell
$env:VITE_API_BASE_URL='http://127.0.0.1:5188'
npm run build
Remove-Item Env:VITE_API_BASE_URL
.\backend\.venv\Scripts\python.exe -B scripts/run_coaching_preview.py --sandbox --port 5188
```

Open [the local coaching sandbox](http://127.0.0.1:5188/CoachingSandbox). Keep that terminal running. On restricted agent hosts the loopback server may need the approved unsandboxed command; no firewall/security changes are required. Stop with Ctrl+C. Its temporary SQLite data is discarded; subsequent starts are fresh. No production credentials or personal details are needed. A localhost build is for this preview only; restore the ordinary local build afterward with `npm run build` and no API override. Nothing in these commands invokes a deploy or Expo.

Use one tester at a time: this loopback preview intentionally shares a test clock across its disposable accounts. It is not a multi-user staging server or a performance/load test. Restart for a clean scenario.

1. Create the suggested disposable account (password `demo-only-local`). Complete the synthetic assessment, explicitly specifying limitations, days, minutes, equipment and recent tolerance. Unknown baseline/load stays unknown. Try a separate fresh account for a contrasting beginner/limited-time case or an active limitation that should defer.
2. Review the strategic phases and complete first week before accepting. The fixture uses a three-week measurement window for this walkthrough; that is not a universal block length or evidence of AI output quality.
3. Acceptance moves the **test** clock from fifteen days ago back to the real local day, allowing past test sessions to be logged. The roadmap link points to the accepted block's own start date, including after revisions. Select an actual past training day rather than a rest day.
4. In the existing workout table, enter actual kg/reps/optional RPE and Done; press **Save actual results**, then Reload saved sets. A partially completed exercise must not earn progression. Do not enter fictional measurements into a real account.
5. Optionally return to `/CoachingSandbox` and explicitly fill past sessions with labelled synthetic observations. Existing actuals, even partial ones, are skipped. Repeating the fill must add zero observations. These scripted numbers are software test inputs, not predicted adaptation or your performance.
6. Open `/CoachingPreview`. Report recovery, technique, difficulty, energy and limitations accurately for the synthetic scenario. Exercise feedback allows a practical increment, effort, plateau assessment or **Prefer an alternative exercise**. A requested alternative must change upcoming work while preserving old dated sets; no load transfers to a different variant.
7. Inspect the explanation and all proposed changes before accepting. Good results may support a bounded change; merely ticking completed, incomplete results or unknown evidence must not cause automatic progression. Existing reports/decisions remain visible. A new log or corrected report should stale an older proposal; refresh and review again rather than repeatedly accepting it.
8. Revisit a past logged date after acceptance. Record whether the saved prescription and actuals remain identical. Review current/future phase labels, upcoming start date and accepted decision history.

Owner acceptance record: record account's synthetic ID, source commit, browser/device, task, expected and observed behaviour, pass/fail/blocker, screenshot if helpful, and any confusing wording. Do not mark the owner gate passed from the developer's walkthrough. Native-device testing, live AI output and real-world effectiveness remain separate, unperformed gates. Assistance/band/bodyweight numeric progression is deliberately withheld where the unit/direction is ambiguous.

Developer observations on 9 December: first walkthrough registered/accepted, inserted 46 scripted exercise observations then 0 on repeat, reviewed and accepted measured progression and reloaded revision 2. Final-code walkthrough registered `test-dd1860f9`, reviewed/accepted, saved/reloaded one Hack Squat set at 20 kg × 8 (RPE 7), observed 160 kg recorded volume, filled 45 remaining observations without overwriting that partial exercise, requested an alternative to Barbell Overhead Press, accepted Dumbbell Shoulder Press at unknown load, and saw revision 2's workout link change to 10 December plus an Accepted decision. The developer did not complete every owner acceptance task or claim owner sign-off. Initial restricted-host connection timeouts were resolved by running the same loopback-only server outside that host restriction, without relaxing application/network guards.
