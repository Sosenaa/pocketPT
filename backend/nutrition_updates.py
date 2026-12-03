"""Explicitly reviewed target changes, effective tomorrow, with stale-review checks."""
from datetime import timedelta
import hashlib
import json

from flask import current_app
from itsdangerous import URLSafeTimedSerializer, BadSignature
import database
import progress_storage
from catalog_loader import refit_catalogue_week, validate_targets
from diet_storage import weekly_plan_row
from nutrition_targets import calculate_nutrition_targets
from tracking_dates import TrackingNotFound


class NutritionUpdateConflict(ValueError):
    pass


def _signer():
    return URLSafeTimedSerializer(current_app.secret_key, salt="nutrition-target-review-v1")


def _context(con, user_id):
    source = weekly_plan_row(con, user_id)
    if source is None:
        raise TrackingNotFound("Create a meal plan before reviewing target changes.")
    profile = con.execute("SELECT * FROM user_details WHERE user_id=? ORDER BY id DESC LIMIT 1", (user_id,)).fetchone()
    effective = (progress_storage.current_day() + timedelta(days=1)).isoformat()
    context = {"user_id": user_id, "plan_id": source["id"], "plan": json.loads(source["plan_json"]),
               "profile": dict(profile) if profile else None, "effective_from": effective}
    from nutrition_preferences import preferences_row
    preference = preferences_row(con, user_id)
    context["nutrition_preference_id"] = preference["id"] if preference else None
    fingerprint = hashlib.sha256(json.dumps(context, sort_keys=True, allow_nan=False).encode()).hexdigest()
    return context, fingerprint


def preview_update(user_id, payload):
    con = database.get_db_connection()
    try:
        with con:
            con.execute("BEGIN")
            context, fingerprint = _context(con, user_id)
    finally:
        con.close()
    plan = context["plan"]
    if "plan_id" in payload and (isinstance(payload["plan_id"], bool)
            or not isinstance(payload["plan_id"], int) or payload["plan_id"] != context["plan_id"]):
        raise NutritionUpdateConflict("Your meal-plan settings changed. Reload them before reviewing targets.")
    mode = payload.get("target_mode", plan.get("target_calculation", {}).get("mode", "manual"))
    if mode == "manual":
        targets = payload.get("targets", plan["targets"])
        validate_targets(targets)
        calculation = {"mode": "manual", "targets": dict(targets)}
    elif mode == "automatic":
        calculation = calculate_nutrition_targets(context["profile"])
    else:
        raise ValueError("Choose automatic or manual nutrition targets.")
    if calculation["targets"] == plan["targets"] and mode == plan.get("target_calculation", {}).get("mode", "manual"):
        raise ValueError("Your saved targets already match. There are no target changes to apply.")
    fitted = refit_catalogue_week(plan, calculation["targets"])
    fitted.update(target_calculation=calculation, effective_from=context["effective_from"])
    # Sign the actual reviewed portions as well as the source context. Applying is
    # a short transaction and never recalculates a different proposal behind the UI.
    token = _signer().dumps({"user_id": user_id, "fingerprint": fingerprint, "plan": fitted})
    return {"review_token": token, "plan_id": context["plan_id"], "effective_from": context["effective_from"],
            "before": plan["targets"], "after": fitted["targets"], "plan": fitted}


def apply_update(user_id, payload):
    try:
        token = payload.get("review_token")
        if not isinstance(token, str) or len(token) > 150000:
            raise ValueError()
        reviewed = _signer().loads(token, max_age=3600)
        if reviewed["user_id"] != user_id:
            raise ValueError()
    except (BadSignature, ValueError, KeyError, TypeError):
        raise NutritionUpdateConflict("This review expired or is invalid. Preview your targets again.") from None
    con = database.get_db_connection()
    try:
        with con:
            con.execute("BEGIN IMMEDIATE")
            context, fingerprint = _context(con, user_id)
            if fingerprint != reviewed["fingerprint"]:
                raise NutritionUpdateConflict("Your profile, plan or start date changed. Review the updated targets again.")
            if con.execute("SELECT 1 FROM food_diary_entries WHERE user_id=? AND entry_date>=? LIMIT 1", (user_id, context["effective_from"])).fetchone():
                raise NutritionUpdateConflict("Food is already logged for upcoming dates. Keep those records and review targets after those dates.")
            plan = reviewed["plan"]
            cursor = con.execute("INSERT INTO weekly_diet_plans(user_id,plan_json) VALUES(?,?)",
                                 (user_id, json.dumps(plan, allow_nan=False)))
            from nutrition_preferences import activate_meal_preferences
            activate_meal_preferences(con, user_id, plan)
            return {"id": cursor.lastrowid, "plan": plan}
    finally:
        con.close()
