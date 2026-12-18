import json 
from database import get_db_connection

class StaleWeeklyPlanError(ValueError):
    pass


def save_weekly_plan_if_latest(user_id, expected_id, plan):
    """Save a refreshed snapshot only if its source is still the user's latest."""
    plan_json = json.dumps(plan, allow_nan=False)
    con = get_db_connection()
    try:
        with con:
            con.execute("BEGIN IMMEDIATE")
            latest = con.execute(
                "SELECT id FROM weekly_diet_plans WHERE user_id = ? ORDER BY id DESC LIMIT 1",
                (user_id,),
            ).fetchone()
            if latest is None or latest["id"] != expected_id:
                raise StaleWeeklyPlanError("Your plan changed. Reload the page before refreshing another meal.")
            cursor = con.execute(
                "INSERT INTO weekly_diet_plans (user_id, plan_json) VALUES (?, ?)",
                (user_id, plan_json),
            )
        return cursor.lastrowid
    finally:
        con.close()


def save_weekly_plan(user_id, plan, activate=False, *, setup_attempt=None):
    plan_json = json.dumps(plan, allow_nan=False)
    con = get_db_connection()
    try:
        with con:
            if setup_attempt is not None:
                from mobile_setup import require_claim
                con.execute('BEGIN IMMEDIATE')
                require_claim(con,user_id,setup_attempt)
            cursor = con.execute(
                "INSERT INTO weekly_diet_plans (user_id, plan_json) VALUES (?, ?)",
                (user_id, plan_json),
            )
            if activate:
                from nutrition_preferences import activate_meal_preferences
                activate_meal_preferences(con, user_id, plan)
        return cursor.lastrowid
    finally:
        con.close()


def weekly_plan_row(con, user_id, day=None):
    """Resolve immutable snapshots by effective date; legacy plans have no cutoff."""
    for row in con.execute(
        "SELECT id, plan_json, created_at FROM weekly_diet_plans WHERE user_id = ? ORDER BY id DESC",
        (user_id,),
    ):
        if day is None or (json.loads(row["plan_json"]).get("effective_from") or "") <= day:
            return row
    return None


def get_latest_weekly_plan(user_id, day=None):
    con = get_db_connection()
    try:
        row = weekly_plan_row(con, user_id, day)
    finally:
        con.close()
    if row is None:
        return None
    return {
        "id": row["id"], "created_at": row["created_at"],
        "plan": json.loads(row["plan_json"]),
    }

def save_daily_plan(user_id, plan):
    plan_json = json.dumps(plan, allow_nan=False) #dumps - converts calculated plan to python dictionary into text for sqlite
    con = get_db_connection()


    try:
        with con:
            cursor = con.execute(
                """
                INSERT INTO daily_diet_plans (user_id, plan_json)
                VALUES (?, ?)
                """,
                (user_id, plan_json),
            )
            plan_id = cursor.lastrowid

        return plan_id

    finally:
        con.close()


def get_latest_daily_plan(user_id):
    con = get_db_connection()

    try:
        row = con.execute(
            """
            SELECT id, plan_json, created_at
            FROM daily_diet_plans
            WHERE user_id = ?
            ORDER BY id DESC
            LIMIT 1
            """,
            (user_id,),
        ).fetchone()

    finally:
        con.close()

    if row is None:
        return None

    return {
        "id": row["id"],
        "created_at": row["created_at"],
        "plan": json.loads(row["plan_json"]),
    }
