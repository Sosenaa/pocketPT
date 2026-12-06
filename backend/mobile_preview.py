"""Serve the native app's web preview against an isolated fixture database.

Only local QA: no production account, database or paid AI calls are used.
Export mobile web with EXPO_PUBLIC_API_BASE_URL=http://127.0.0.1:5003
and --output-dir dist/qa before running this script.
"""
from contextlib import ExitStack
from datetime import datetime, timedelta
from contextlib import closing
from unittest.mock import patch
import argparse
import json
from pathlib import Path
from types import SimpleNamespace
from flask import send_from_directory
from month_simulation import MonthSimulation, PROFILE

ROOT = Path(__file__).resolve().parent.parent


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--port', type=int, default=5003)
    parser.add_argument('--programme-file', help='Optional saved synthetic coaching evaluation to preview')
    parser.add_argument('--dist', help='Optional exported native-web directory')
    args = parser.parse_args()
    output = ROOT / "backend" / ".month-simulation" / f"mobile-preview-{datetime.now():%Y%m%d-%H%M%S}"
    simulation = MonthSimulation(output)
    with ExitStack() as stack:
        simulation.setup(stack)
        simulation.today = datetime.now().date()
        dist = Path(args.dist).resolve() if args.dist else ROOT / "pocketpt-mobile" / "dist" / "qa"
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
        # Seed actual API records; all fixture writes stay in this temporary database.
        start = (simulation.today - timedelta(days=28)).isoformat()
        with closing(simulation.connect()) as con, con:
            con.execute('UPDATE training_plans SET effective_from=?', (start,))
        targets = {'energy_kcal': 2000, 'protein_g': 130, 'carbohydrates_g': 210, 'fat_g': 70}
        assert client.post('/api/weeklyDietPlan', json={'meals_per_day': 4, 'target_mode': 'manual', 'targets': targets}).status_code == 201
        for offset, weight in ((28, 86), (21, 85.6), (14, 85.2), (7, 85), (0, 84.8)):
            day = (simulation.today - timedelta(days=offset)).isoformat()
            assert client.put('/api/progress/weight', json={'date': day, 'weight_kg': weight}).status_code == 200
        for offset in (3, 2, 1):
            day = (simulation.today - timedelta(days=offset)).isoformat()
            assert client.post('/api/foodDiary/manual', json={'date': day, 'name': 'Fixture full day', 'quantity': 'Test data', 'totals': targets, 'occasion': 'dinner', 'request_id': f'fixture-{offset}'}).status_code == 200
            assert client.put('/api/foodDiary/status', json={'date': day, 'completed': True}).status_code == 200
        if args.programme_file:
            import training_coach as coach
            fixture = json.loads(Path(args.programme_file).read_text(encoding='utf-8'))
            programme = fixture['programme']
            coach.save_profile(1, fixture['context']['profile'])
            with closing(simulation.connect()) as con, con:
                coach.save_programme(con, 1, programme, (simulation.today-timedelta(days=simulation.today.weekday())).isoformat())
            stack.enter_context(patch('training_coach.generate_validated', return_value=programme))
        previous_create = simulation.module.OpenAI().responses.create
        def preview_response(**kwargs):
            if kwargs.get('text', {}).get('format', {}).get('name') == 'exercise_replacement':
                return SimpleNamespace(output_text=json.dumps({'name': 'Dumbbell goblet squat', 'instructions': 'Keep a controlled range; choose a load leaving three reps in reserve.'}))
            return previous_create(**kwargs)
        stack.enter_context(patch.object(simulation.module, 'OpenAI', return_value=SimpleNamespace(responses=SimpleNamespace(create=preview_response))))
        # Product lookup is deterministic in QA and cannot contact a real provider.
        from open_food_facts import normalise_product
        from test_food_search import PRODUCT
        stack.enter_context(patch.object(simulation.module, 'get_uk_food', return_value=normalise_product(PRODUCT)))
        print(f"Isolated native QA: http://127.0.0.1:{args.port} · fixture account mobile_test", flush=True)
        simulation.app.run(host="127.0.0.1", port=args.port, threaded=True, use_reloader=False)


if __name__ == "__main__":
    main()
