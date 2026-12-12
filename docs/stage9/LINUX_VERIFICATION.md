# Linux verification — pending, not a completed test

Docker was not available locally and `wsl --list --quiet` failed. No system software
was installed. Current executed checks use Windows Python3.14. Linux compatibility
is designed around pathlib, SQLite, ContextVar and the existing declared dependencies;
this is not evidence of successful Linux execution.

In a separately available local Linux/container environment, use:

```sh
docker build -f docs/stage9/Dockerfile -t pocketpt-stage9-test .
docker run --rm --network none pocketpt-stage9-test
```

The build installs only existing root requirements; no SciPy/NumPy/research runtime
is required. The test run has no network, no host database mounts, no API-key env
and no ports. It must retain the actual output and failures before any acceptance
claim. Build/network dependency installation is not a paid model call. This recipe
has not been executed in this session. Python3.12 is a proposed hosting check, not
a change to production Python configuration.

After it passes, separately run the loopback preview and complete the actual browser
journey: login, blank assessment, screening, exact reviewed import, review receipt,
explicit synthetic acceptance, ordered workouts, actual kg/reps/RIR, partial logs,
reported concerns, pause, history, rollback and snapshot restore. Verify keyboard
focus, small viewport layout and real-device interaction. Owner acceptance remains
locked until explicit approval. No public alpha, remote deployment or Expo is implied.
