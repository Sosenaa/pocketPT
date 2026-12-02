"""Exercise 30 dated days through Flask against an isolated SQLite database.

Run from the project root with backend/.venv/Scripts/python.exe -B
backend/month_simulation.py. Add --serve to inspect the resulting account at
http://localhost:5001 after running `npm run build` with a relative API base.
Only AI workout output is stubbed; all application persistence/calculations run.
"""
import argparse
from contextlib import ExitStack, closing, redirect_stdout
from copy import deepcopy
from datetime import date, datetime, timedelta
import hashlib
import io
import json
from pathlib import Path
import sqlite3
from types import SimpleNamespace
from unittest.mock import patch

ROOT = Path(__file__).resolve().parent.parent
START = date(2026, 11, 1)
USERNAME = "month_test_alex"
PASSWORD = "PocketPT-Month-Test-Only1!"
PROFILE = {"age": "30", "weight": "85", "height": "178", "gender": "male",
           "goal": "lose_weight", "trainingEnvironment": "full_gym", "activity": "medium_activity"}
NUTRIENTS = ("energy_kcal", "protein_g", "carbohydrates_g", "fat_g")


def workout_fixture():
    sessions = {"Monday": ("Full body A", ["Squat", "Bench press", "Cable row"]),
                "Wednesday": ("Full body B", ["Deadlift", "Overhead press", "Plank"]),
                "Friday": ("Full body C", ["Leg press", "Incline press", "Lat pulldown"])}
    return {"plan_name": "Month simulation — deterministic workout fixture",
            "workouts": [{"day_name": day, "focus": sessions[day][0] if day in sessions else "Rest",
                          "exercise_duration": "45 Min" if day in sessions else "0 Min",
                          "exercises": [{"name": name, "sets": "3", "reps": "30 seconds" if name == "Plank" else "8–12"}
                                        for name in sessions[day][1]] if day in sessions else []}
                         for day in ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")]}


def fingerprint(path):
    return hashlib.sha256(path.read_bytes()).hexdigest() if path.exists() else None


class MonthSimulation:
    def __init__(self, output, inspect=False):
        self.output = output.resolve()
        allowed = (ROOT / "backend" / ".month-simulation").resolve()
        if not self.output.is_relative_to(allowed) or self.output == allowed:
            raise ValueError("Simulation output must be a child of backend/.month-simulation.")
        if inspect:
            if not (self.output / "results.json").is_file() or not (self.output / "simulation.db").is_file():
                raise ValueError("Inspect requires a previously generated simulation database and results.")
        else:
            self.output.mkdir(parents=True, exist_ok=False)
        self.db = self.output / "simulation.db"
        self.today = START
        self.checks, self.requests, self.days, self.prompts = [], [], [], []
        self.connections = []
        self.real_databases = {path: fingerprint(path) for path in (ROOT / "users.db", ROOT / "backend" / "users.db")}
        self.expected_food, self.expected_workouts, self.expected_volume = {}, 0, 0
        self.expected_weekly_reps = {}
        self.saved_week = None

    def connect(self):
        # Retain handles for cleanup at request boundaries, including legacy
        # routes that leave a SELECT cursor alive after Connection.close().
        class TrackedConnection(sqlite3.Connection):
            def cursor(connection, *args, **kwargs):
                cursor = super().cursor(*args, **kwargs)
                connection.simulation_cursors.append(cursor)
                return cursor
        con = sqlite3.connect(self.db, factory=TrackedConnection)
        con.simulation_cursors = []
        con.row_factory = sqlite3.Row
        # Freeze SQLite's 'now' for date-dependent dashboard queries. Explicit
        # logged dates remain normal application inputs; timestamps stay real.
        def sql_date_function(name, *args):
            values = tuple(self.today.isoformat() if value == "now" else value for value in args)
            with closing(sqlite3.connect(":memory:")) as clock:
                return clock.execute(f"SELECT {name}({','.join('?' for _ in values)})", values).fetchone()[0]
        con.create_function("strftime", -1, lambda *args: sql_date_function("strftime", *args))
        con.create_function("date", -1, lambda *args: sql_date_function("date", *args))
        self.connections.append(con)
        return con

    def setup(self, stack):
        import database
        stack.enter_context(patch.object(database, "get_db_connection", side_effect=self.connect))
        import app as module
        import diet_storage
        import shopping_storage
        for target in (module, diet_storage, shopping_storage):
            stack.enter_context(patch.object(target, "get_db_connection", side_effect=self.connect))
        database.create_tables()
        self.module, self.app = module, module.app
        self.app.config.update(TESTING=True, SECRET_KEY="isolated-month-simulation-only",
                               SESSION_COOKIE_SECURE=False, SESSION_COOKIE_SAMESITE="Lax")
        stack.enter_context(patch("progress_storage.current_day", side_effect=lambda: self.today))
        stack.enter_context(patch.object(module, "current_day", side_effect=lambda: self.today))
        def model_response(**kwargs):
            self.prompts.append(kwargs.get("input", ""))
            if "proposing a cautious, temporary training adjustment" in kwargs.get("instructions", ""):
                context = json.loads(kwargs["input"])
                result = {"decision": "keep", "title": "Continue your current training week",
                          "reason": "Your test feedback does not currently call for a recovery adjustment.",
                          "follow_up": "Review energy, recovery and recorded performance at your next weekly check-in.", "questions": [], "changes": []}
                if not context["clarification"]:
                    result.update(decision="needs_information", title="A little more recovery context",
                                  reason="Your weekly feedback needs a little more context before changing the plan.",
                                  questions=["How long have you felt low energy or poor recovery?", "Is there pain or illness, or is this usual training fatigue?"])
                elif context["weekly_feedback"]["energy"] == "low" or context["weekly_feedback"]["recovery"] == "poor":
                    changes = []
                    for workout in context["workouts"]:
                        for exercise in workout["exercises"]:
                            if exercise["adjustable"] and int(exercise["sets"]) >= 2:
                                changes.append({"exercise_id": exercise["exercise_id"], "sets": max(1, int(exercise["sets"])-1),
                                                "reps": exercise["reps"], "weight_kg": None, "reason": "Reduce one set in this upcoming session to make the recovery week more manageable."})
                                break
                    if changes:
                        result.update(decision="adjust", title="A lighter week for recovery", reason="Your test check-in reports low energy or poor recovery. Reduce sets in the listed upcoming sessions and review your response.", changes=changes)
                return SimpleNamespace(output_text=json.dumps(result))
            return SimpleNamespace(output_text=json.dumps(workout_fixture()))
        stack.enter_context(patch.object(module, "OpenAI", return_value=SimpleNamespace(responses=SimpleNamespace(create=model_response))))
        # Accidental provider traffic makes the isolated run fail visibly.
        stack.enter_context(patch("httpx.get", side_effect=AssertionError("External requests disabled in simulation")))
        stack.enter_context(patch("httpx.post", side_effect=AssertionError("External requests disabled in simulation")))
        self.client = self.app.test_client()

    def check(self, label, passed, evidence="", priority="P2"):
        self.checks.append({"label": label, "passed": bool(passed), "evidence": str(evidence), "priority": priority})

    def call(self, method, path, body=None, status=200, client=None, label=None):
        try:
            with redirect_stdout(io.StringIO()):
                response = (client or self.client).open(path, method=method, json=body)
            data, actual = response.get_json(), response.status_code
        except Exception as error:
            data, actual = {"exception": type(error).__name__, "error": str(error)}, "exception"
        finally:
            # A caught exception can retain its traceback and SQLite cursors.
            # Release them after observing the real endpoint outcome so one
            # failed request cannot poison the rest of this accelerated run.
            self.close()
        self.requests.append({"date": self.today.isoformat(), "method": method, "path": path, "status": actual})
        accepted = status if isinstance(status, tuple) else (status,)
        self.check(label or f"{method} {path} on {self.today}", actual in accepted, f"Expected {accepted}; got {actual}" + (f": {data}" if actual not in accepted else ""))
        if actual not in accepted:
            print(f"Scenario issue: {label or path}: expected {accepted}, got {actual}: {data}", flush=True)
        return data

    def register(self, username=USERNAME, client=None):
        return self.call("POST", "/api/register", {"username": username, "name": "Alex" if username == USERNAME else "Isolation",
                         "lastName": "Simulation", "email": f"{username}@example.invalid", "password": PASSWORD, "confirmPassword": PASSWORD},
                         status=201, client=client)

    def login(self, username=USERNAME, client=None):
        return self.call("POST", "/api/login", {"username": username, "password": PASSWORD}, client=client)

    def food_totals(self, expected):
        return {key: sum(entry[key] for entry in expected.values()) for key in NUTRIENTS}

    def compare_food(self, day, diary, expected):
        totals = self.food_totals(expected)
        self.check(f"{day}: calories/macros equal independently accumulated portions",
                   all(abs(diary["totals"][key] - totals[key]) < .00001 for key in NUTRIENTS), totals)
        self.check(f"{day}: no duplicate eating occasions", len(diary["entries"]) == len(expected), f"{len(diary['entries'])} entries")
        if diary["targets"]:
            self.check(f"{day}: remaining/excess arithmetic", all(abs(diary["remaining"][key] - (diary["targets"][key] - totals[key])) < .00001 for key in NUTRIENTS))

    def shopping(self, week):
        data = self.call("GET", "/api/shoppingList")
        item = next(row for row in data["items"] if row["source"] == "plan")
        payload = {"in_basket": True, "plan_id": data["plan_id"]}
        self.call("PATCH", f"/api/shoppingList/items/{item['id']}", payload)
        custom = self.call("POST", "/api/shoppingList/items", {"name": f"Week {week + 1} extras", "quantity": "1 pack"}, status=201)
        added = custom["items"][-1]
        self.call("PATCH", f"/api/shoppingList/items/{added['id']}", {"in_basket": True})
        reloaded = self.call("GET", "/api/shoppingList")
        self.check(f"Week {week + 1}: basket survives reload", all(next(row for row in reloaded["items"] if row["id"] == key)["in_basket"] for key in (item["id"], added["id"])))
        self.call("DELETE", f"/api/shoppingList/items/{added['id']}")
        return item, data["plan_id"]

    def run(self):
        self.register()
        self.login()
        self.call("GET", "/api/checkAuth")
        self.call("POST", "/api/userDetails", PROFILE)
        self.call("GET", "/api/nutritionTargets")
        self.saved_week = self.call("POST", "/api/generateFullPlan", {"meals_per_day": 4, "target_mode": "automatic"}, status=201)
        training = self.call("GET", "/api/getTrainingPlan")
        historical_ids = []
        basket = self.shopping(0)
        original_prompt = self.prompts[-1]
        self.check("Initial training prompt uses entered profile", "Weight:85" in original_prompt and "full_gym" in original_prompt)
        old_food = None
        for offset in range(30):
            self.today = START + timedelta(days=offset)
            day, name = self.today.isoformat(), self.today.strftime("%A")
            week = offset // 7
            if offset in (7, 14, 21, 28):
                if offset == 14:
                    self.call("POST", "/api/userDetails", {**PROFILE, "weight": "83", "trainingEnvironment": "home_gym"})
                    profile = self.call("GET", "/api/dashboardProfile")
                    self.check("Updated body details appear on dashboard", profile["weight"] == 83)
                    self.call("POST", "/api/regenerateWorkout", {}, status=201)
                    self.check("Regenerated workouts use the latest saved profile", "Weight:83" in self.prompts[-1] and "home_gym" in self.prompts[-1],
                               "Expected 83kg/home gym after profile update; generated prompt uses " + ("the original 85kg/full gym profile" if "Weight:85" in self.prompts[-1] else "another profile"), "P1")
                    training = self.call("GET", "/api/getTrainingPlan")
                old_plan_id = self.saved_week["id"]
                options = {"meals_per_day": 5 if offset >= 14 else 4, "target_mode": "automatic"}
                if offset >= 21:
                    options.update(target_mode="manual", targets={"energy_kcal": 2200, "protein_g": 140, "carbohydrates_g": 250, "fat_g": 70})
                self.saved_week = self.call("POST", "/api/weeklyDietPlan", options, status=201)
                self.call("PATCH", f"/api/shoppingList/items/{basket[0]['id']}", {"in_basket": False, "plan_id": basket[1]}, status=409,
                          label=f"Week {week + 1}: stale shopping basket rejected")
                basket = self.shopping(week)
                if old_food:
                    historical = self.call("GET", f"/api/foodDiary?date={old_food['date']}")
                    self.check(f"Week {week + 1}: consumed history and frozen targets survive regeneration", historical == old_food)
                self.check(f"Week {week + 1}: new plan snapshot", self.saved_week["id"] > old_plan_id)
            if offset and offset % 6 == 0:
                self.call("POST", "/api/logout", {})
                self.client = self.app.test_client()
                self.call("GET", "/api/checkAuth", status=401)
                self.login()

            planned_day = next(row for row in self.saved_week["plan"]["days"] if row["day_name"] == name)
            expected = {}
            # One intentionally missed meal: intake must not silently become plan totals.
            meals = planned_day["meals"][:-1] if offset == 10 else planned_day["meals"]
            for meal in meals:
                payload = {"date": day, "plan_id": self.saved_week["id"], "day_name": name, "slot_id": meal["slot_id"]}
                diary = self.call("POST", "/api/foodDiary/meal", payload)
                expected[meal["slot_id"]] = meal["totals"]
                if meal is meals[0]:
                    self.call("POST", "/api/foodDiary/meal", payload)  # Double tap/network retry.
            if offset % 2 == 0:
                search = self.call("GET", "/api/foodSearch?query=banana&source=cofid&suggest=1")
                food = self.call("GET", f"/api/foodSearch/{search['foods'][0]['id']}?source=cofid")
                grams = 100 + (offset % 3) * 25
                body = {"date": day, "selection_token": food["selection_token"], "amount": grams, "unit": "g", "request_id": f"banana-{day}"}
                diary = self.call("POST", "/api/foodDiary/food", body)
                self.call("POST", "/api/foodDiary/food", body)
                expected["banana"] = {key: food["nutrition"][key] * grams / 100 for key in NUTRIENTS}
            if self.today.weekday() in (5, 6):
                extra = {"energy_kcal": 450, "protein_g": 10, "carbohydrates_g": 50, "fat_g": 23}
                body = {"date": day, "name": "Weekend meal extra (test)", "quantity": "1 serving", "totals": extra, "request_id": f"extra-{day}"}
                diary = self.call("POST", "/api/foodDiary/manual", body)
                expected["extra"] = extra
                if offset == 6:
                    entry = diary["entries"][-1]
                    self.call("DELETE", f"/api/foodDiary/entries/{entry['id']}")
                    self.call("POST", "/api/foodDiary/manual", body)

            if offset in (3, 12, 24):
                first = planned_day["meals"][0]
                refresh_body = {"plan_id": self.saved_week["id"], "day_name": name, "slot_id": first["slot_id"]}
                before = self.call("GET", f"/api/foodDiary?date={day}")
                refreshed = self.call("POST", "/api/weeklyDietPlan/refreshMeal", refresh_body, status=(200, 409))
                if "plan" in refreshed:
                    self.saved_week = refreshed
                    self.call("POST", "/api/foodDiary/meal", {"date": day, "plan_id": refreshed["id"], "day_name": name, "slot_id": first["slot_id"]})
                    self.check(f"{day}: refreshing eaten meal preserves consumed snapshot", self.call("GET", f"/api/foodDiary?date={day}") == before)
                self.call("POST", "/api/weeklyDietPlan/refreshMeal", refresh_body, status=409)

            diary = self.call("GET", f"/api/foodDiary?date={day}")
            self.compare_food(day, diary, expected)
            self.expected_food[day] = deepcopy(diary)
            old_food = old_food or deepcopy(diary)
            workout = next(row for row in training["workouts"] if row["day_name"] == name)
            volume, completed = 0, 0
            if workout["exercises"] and offset != 19:  # Miss a scheduled workout.
                exercises = workout["exercises"][:-1] if offset == 10 else workout["exercises"]
                historical_ids.extend(row["exercise_id"] for row in exercises)
                for index, exercise in enumerate(exercises):
                    body = {"date": day}
                    if exercise["name"] != "Plank":
                        body.update(weight=40 + index * 10 + week * 2.5, reps=8 + offset % 3, sets_completed=3)
                        volume += body["weight"] * body["reps"] * body["sets_completed"]
                    self.call("PUT", f"/api/trainingDiary/exercises/{exercise['exercise_id']}", body)
                    self.call("PUT", f"/api/trainingDiary/exercises/{exercise['exercise_id']}", body)
                    completed += 1
                    if offset == 8 and index == 0:
                        self.call("DELETE", f"/api/trainingDiary/exercises/{exercise['exercise_id']}?date={day}")
                        self.call("PUT", f"/api/trainingDiary/exercises/{exercise['exercise_id']}", body)
                if len(exercises) == len(workout["exercises"]):
                    self.expected_workouts += 1
                    self.call("PUT", f"/api/trainingDiary/workouts/{workout['id']}", {"date": day})
                else:
                    self.check(f"{day}: partial workout is not marked complete", workout["id"] not in self.call("GET", f"/api/trainingDiary?date={day}")["completed_workout_ids"])
            activity = self.call("GET", f"/api/trainingDiary?date={day}")
            self.check(f"{day}: daily recorded volume and exercise count", abs(activity["day_totals"]["logged_volume_kg"] - volume) < .00001 and activity["day_totals"]["completed_exercises"] == completed,
                       f"{completed} exercises, {volume:g}kg recorded volume")
            self.expected_volume += volume
            monthly = self.call("POST", "/api/getCompletedThisMonth", {})
            self.check(f"{day}: dashboard month count", monthly["result"] == self.expected_workouts,
                       f"Expected {self.expected_workouts}; got {monthly['result']}")
            self.days.append({"date": day, "food_entries": len(diary["entries"]), "calories": round(diary["totals"]["energy_kcal"], 1),
                              "remaining_kcal": round(diary["remaining"]["energy_kcal"], 1), "exercises": completed, "volume_kg": volume})
            if offset % 7 == 0 or offset == 29:
                print(f"Simulated day {offset + 1}/30: {len(self.requests)} API requests, {self.expected_workouts} complete workouts", flush=True)

        # Re-open all previous dates after five weekly menus and a workout refresh.
        for day, expected in self.expected_food.items():
            self.check(f"Month end: {day} food history is unchanged", self.call("GET", f"/api/foodDiary?date={day}") == expected)
        other = self.app.test_client()
        self.register("month_test_other", other)
        self.login("month_test_other", other)
        self.check("Second account cannot see the month diary", self.call("GET", f"/api/foodDiary?date={self.today}", client=other)["entries"] == [])
        self.check("Second account cannot see month training", self.call("GET", f"/api/trainingDiary?date={self.today}", client=other)["completions"] == [])
        self.call("PUT", f"/api/trainingDiary/exercises/{historical_ids[0]}", {"date": self.today.isoformat()}, status=404, client=other)
        self.call("POST", "/api/foodDiary/meal", {"date": self.today.isoformat(), "plan_id": self.saved_week["id"], "day_name": "Monday", "slot_id": "breakfast"}, status=404, client=other)
        # Test the older routes too; browser code uses newer ownership-checked APIs.
        self.call("POST", "/api/createLog", {"exerciseId": historical_ids[0], "weight": 50, "reps": 8}, status=(403, 404), client=other,
                  label="Legacy exercise logging rejects another account's exercise")
        self.checks[-1]["priority"] = "P1"
        self.call("POST", "/api/workoutComplete", {"workout_id": workout["id"]}, status=(403, 404), client=other,
                  label="Legacy workout completion rejects another account's workout")
        self.checks[-1]["priority"] = "P1"
        self.call("GET", "/api/foodDiary?date=2026-02-30", status=422)
        # Month rollover: previous month's completions must not become December's.
        self.today = date(2026, 12, 1)
        self.check("December starts with zero monthly completions", self.call("POST", "/api/getCompletedThisMonth", {})["result"] == 0)
        self.today = START + timedelta(days=29)
        self.check("No real database was modified by the simulation", all(fingerprint(path) == before for path, before in self.real_databases.items()),
                   "Only the database inside the simulation output directory is used.", "P1")

    def report(self):
        failures = [check for check in self.checks if not check["passed"]]
        summary = {"start": START.isoformat(), "end": (START + timedelta(days=29)).isoformat(), "days": len(self.days),
                   "api_requests": len(self.requests), "checks": len(self.checks), "failed_checks": len(failures),
                   "food_entries": sum(day["food_entries"] for day in self.days), "complete_workouts": self.expected_workouts,
                   "exercise_completions": sum(day["exercises"] for day in self.days), "volume_kg": self.expected_volume,
                   "ai_calls": 0, "workout_fixture_responses": len(self.prompts)}
        report = {"summary": summary, "checks": self.checks, "days": self.days, "requests": self.requests}
        (self.output / "results.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
        lines = ["# PocketPT — one-month user simulation", "", "Simulated dates: **1–30 November 2026**. This is accelerated scenario testing, not real month-long usage or evidence of physical fitness outcomes.", "",
                 "## Results", "", *(f"- {key.replace('_', ' ').capitalize()}: **{value}**" for key, value in summary.items()), "",
                 "## Findings", ""]
        lines.extend([f"- **[{check['priority']}] {check['label']}** — {check['evidence']}" for check in failures] or ["No failing scenario checks."])
        lines.extend(["", "## What ran", "", "Real registration/password verification, login/logout, saving/updating a profile, automatic/manual nutrition targets, five weekly meal plans, meal swaps, signed UK reference portions, manual food, missed meals, shopping basket checks, workout completion, measured/timed exercises, undo/retries, history reloads and account isolation.", "",
                      "SQLite date/strftime 'now' was frozen to each scenario day for dashboard checks. Entry dates were sent explicitly as in the real app. Creation timestamps use the actual execution time. Only OpenAI workout output was replaced with a fixed fixture; prompt construction and training-plan storage ran normally. No paid AI or external food-service calls were made.", "",
                      ("Workout regeneration failed; the month continued using the existing workout plan. The failure remains visible in the checks; successful plan replacement was not verified." if any(not check["passed"] and "/api/regenerateWorkout" in check["label"] for check in self.checks) else "Workout regeneration succeeded; the second half of the month used the replacement training plan.") + " Request connections/cursors were released at request boundaries so retained exception tracebacks could not lock subsequent test requests.", "",
                      "The database is separate from real user databases. The second account's attempts against legacy endpoints exist only inside this disposable test database. Branded-provider quality, real AI workout quality, email delivery, production hosting and browser session expiry over real elapsed time are not certified by this test.", "",
                      "## Daily activity", "", "| Date | Food entries | kcal eaten | kcal remaining | Exercises | Logged volume (kg) |", "|---|---:|---:|---:|---:|---:|"])
        lines.extend(f"| {day['date']} | {day['food_entries']} | {day['calories']} | {day['remaining_kcal']} | {day['exercises']} | {day['volume_kg']} |" for day in self.days)
        lines.extend(["", "## Inspect the sample account", "", f"Username: `{USERNAME}`. Password: `{PASSWORD}`. **Test database only.**", "",
                      f"From the project root, run `backend\\.venv\\Scripts\\python.exe -B backend/month_simulation.py --inspect {self.output.relative_to(ROOT).as_posix()}` to reopen this exact sample database at http://127.0.0.1:5001. Run `npm run build` with an empty VITE_API_BASE_URL first if dist is missing. `--serve` creates a fresh simulation before serving it. The test browser and SQL clock are set to 30 November 2026; real OS/browser clocks and the normal app are unchanged."])
        (self.output / "report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
        print(json.dumps(summary, indent=2), flush=True)
        print(f"Report: {self.output / 'report.md'}", flush=True)
        return report

    def serve(self):
        from flask import make_response, send_from_directory
        dist = ROOT / "dist"
        if not (dist / "index.html").exists():
            raise RuntimeError("Run npm run build before --serve.")
        @self.app.route("/", defaults={"asset": ""})
        @self.app.route("/<path:asset>")
        def simulation_browser(asset):
            if asset and (dist / asset).resolve().is_relative_to(dist.resolve()) and (dist / asset).is_file():
                return send_from_directory(dist, asset)
            html = (dist / "index.html").read_text(encoding="utf-8")
            clock = "<script>const RealDate=Date;const simulationNow=new RealDate('2026-11-30T12:00:00Z').valueOf();window.Date=class extends RealDate{constructor(...args){super(...(args.length?args:[simulationNow]));}static now(){return simulationNow;}};</script>"
            banner = "<div style='position:fixed;bottom:0;left:0;right:0;z-index:9999;background:#553900;color:white;padding:5px;text-align:center;font:12px sans-serif'>MONTH SIMULATION · 30 Nov 2026 · separate test database · AI responses simulated</div>"
            response = make_response(html.replace("</head>", clock + "</head>").replace("</body>", banner + "</body>"))
            response.headers["Cache-Control"] = "no-store"
            return response
        print(f"Isolated preview: http://localhost:5001 — {USERNAME} / {PASSWORD}", flush=True)
        self.app.run(host="127.0.0.1", port=5001, debug=False, use_reloader=False, threaded=False)

    def close(self):
        for connection in self.connections:
            for cursor in connection.simulation_cursors:
                try:
                    cursor.close()
                except sqlite3.ProgrammingError:
                    pass
            connection.close()
        self.connections.clear()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--serve", action="store_true")
    parser.add_argument("--inspect", type=Path, help="Serve an existing simulation output without rerunning its month.")
    parser.add_argument("--output", type=Path, default=ROOT / "backend" / ".month-simulation" / datetime.now().strftime("run-%Y%m%d-%H%M%S"))
    args = parser.parse_args()
    simulation = MonthSimulation(args.inspect or args.output, inspect=bool(args.inspect))
    try:
        with ExitStack() as stack:
            simulation.setup(stack)
            if args.inspect:
                simulation.today = START + timedelta(days=29)
            else:
                try:
                    simulation.run()
                except Exception as error:
                    simulation.check("Simulation interrupted", False, f"{type(error).__name__}: {error}", "P1")
                    simulation.report()
                    raise
                simulation.report()
            if args.serve or args.inspect:
                simulation.serve()
    finally:
        simulation.close()


if __name__ == "__main__":
    main()
