"""Serve the native app's web preview against an isolated fixture database.

Only local QA: no production account, database or paid AI calls are used.
Export mobile web with EXPO_PUBLIC_API_BASE_URL=http://127.0.0.1:5003
and --output-dir dist/qa before running this script.
"""
from contextlib import ExitStack
from datetime import datetime
from pathlib import Path
from flask import send_from_directory
from month_simulation import MonthSimulation, PROFILE

ROOT = Path(__file__).resolve().parent.parent


def main():
    output = ROOT / "backend" / ".month-simulation" / f"mobile-preview-{datetime.now():%Y%m%d-%H%M%S}"
    simulation = MonthSimulation(output)
    with ExitStack() as stack:
        simulation.setup(stack)
        simulation.today = datetime.now().date()
        dist = ROOT / "pocketpt-mobile" / "dist" / "qa"
        if not (dist / "index.html").is_file():
            raise RuntimeError("Export the isolated native web preview first.")

        @simulation.app.route("/", defaults={"asset": "index.html"})
        @simulation.app.route("/<path:asset>")
        def preview(asset):
            return send_from_directory(dist, asset)

        client = simulation.app.test_client()
        account = {"name": "Mobile", "lastName": "Tester", "username": "mobile_test", "email": "mobile@example.invalid", "password": "PocketPT-Mobile-Test1!", "confirmPassword": "PocketPT-Mobile-Test1!"}
        assert client.post("/api/register", json=account).status_code == 201
        assert client.post("/api/login", json={"username": account["username"], "password": account["password"]}).status_code == 200
        assert client.post("/api/userDetails", json=PROFILE).status_code == 200
        assert client.put("/api/nutritionPreferences", json={"mode": "macros", "target_mode": "automatic"}).status_code == 200
        assert client.post("/api/generateTrainingPlan", json={}).status_code == 201
        print("Isolated native QA: http://127.0.0.1:5003 · fixture account mobile_test", flush=True)
        simulation.app.run(host="127.0.0.1", port=5003, threaded=True, use_reloader=False)


if __name__ == "__main__":
    main()
