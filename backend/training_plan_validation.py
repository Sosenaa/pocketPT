"""Validate the whole generated week before creating any database rows."""
import re

WEEKDAYS = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")


def validate_training_plan(plan):
    def text(value, limit=120):
        if not isinstance(value, str) or not value.strip() or len(value.strip()) > limit:
            raise ValueError("The generated plan contains missing or invalid text.")
        return value.strip()

    if not isinstance(plan, dict):
        raise ValueError("The generated plan must be an object.")
    name = text(plan.get("plan_name"))
    workouts = plan.get("workouts")
    if not isinstance(workouts, list) or not 1 <= len(workouts) <= 7:
        raise ValueError("The generated plan must contain one to seven distinct weekdays.")
    result, seen, active_days = [], set(), 0
    for workout in workouts:
        if not isinstance(workout, dict):
            raise ValueError("The generated plan contains an invalid workout.")
        day = workout.get("day_name")
        if not isinstance(day, str) or day not in WEEKDAYS or day in seen:
            raise ValueError("The generated plan contains an invalid or repeated weekday.")
        seen.add(day)
        focus = text(workout.get("focus"))
        duration = text(workout.get("exercise_duration"), 30)
        match = re.fullmatch(r"(\d{1,3})\s*(?:min|mins|minutes)", duration, re.I)
        exercises = workout.get("exercises")
        if not match or not 0 <= int(match[1]) <= 180 or not isinstance(exercises, list) or len(exercises) > 12:
            raise ValueError("The generated workout has an invalid duration or exercise list.")
        if exercises and int(match[1]) == 0:
            raise ValueError("A training day must have a positive duration.")
        if not exercises and (int(match[1]) != 0 or not re.search(r"rest|recovery|off", focus, re.I)):
            raise ValueError("Empty workouts must be explicit rest or recovery days with zero minutes.")
        parsed, names = [], set()
        for exercise in exercises:
            if not isinstance(exercise, dict):
                raise ValueError("The generated plan contains an invalid exercise.")
            exercise_name = text(exercise.get("name"))
            sets, reps = exercise.get("sets"), exercise.get("reps")
            if (isinstance(sets, bool) or not isinstance(sets, (str, int))
                    or not re.fullmatch(r"[1-9]|10", str(sets))):
                raise ValueError("Generated exercise sets must be between 1 and 10.")
            reps = text(reps, 35)
            rep_match = re.fullmatch(r"(\d{1,3})(?:\s*[-–—]\s*(\d{1,3}))?", reps)
            timed = re.fullmatch(r"(\d{1,4})\s*(seconds?|secs?|minutes?|mins?)", reps, re.I)
            if rep_match:
                low, high = int(rep_match[1]), int(rep_match[2] or rep_match[1])
                valid = 1 <= low <= high <= 100
            elif timed:
                valid = 1 <= int(timed[1]) <= (3600 if timed[2].lower().startswith("s") else 60)
            else:
                valid = False
            if not valid or exercise_name.casefold() in names:
                raise ValueError("The generated workout has invalid repetitions or a repeated exercise.")
            names.add(exercise_name.casefold())
            parsed.append({"name": exercise_name, "sets": str(sets), "reps": reps})
        active_days += bool(parsed)
        result.append({"day_name": day, "focus": focus,
                       "exercise_duration": f"{int(match[1])} Min", "exercises": parsed})
    if not active_days:
        raise ValueError("The generated week must include a training day.")
    return {"plan_name": name, "workouts": result}
