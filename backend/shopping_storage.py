"""Account shopping extras and basket checks, separate from nutrition snapshots."""
import json
from uuid import uuid4

from database import get_db_connection


class ShoppingItemNotFound(ValueError):
    pass


class ShoppingPlanChanged(ValueError):
    pass


def _latest_plan(con, user_id):
    return con.execute(
        "SELECT id, plan_json FROM weekly_diet_plans WHERE user_id = ? ORDER BY id DESC LIMIT 1",
        (user_id,),
    ).fetchone()


def _shopping_list(con, user_id):
    saved = _latest_plan(con, user_id)
    plan = json.loads(saved["plan_json"]) if saved else None
    checks = {}
    recheck = set()
    if saved:
        checks = {row["food_key"]: bool(row["in_basket"]) for row in con.execute(
            "SELECT food_key, in_basket FROM shopping_plan_checks WHERE user_id = ? AND plan_id = ?",
            (user_id, saved["id"]),
        )}
        previous=con.execute('SELECT id,plan_json FROM weekly_diet_plans WHERE user_id=? AND id<? ORDER BY id DESC LIMIT 1',
                             (user_id,saved['id'])).fetchone()
        if previous:
            amounts={item['food_key']:item for item in json.loads(previous['plan_json']).get('shopping_list',[])}
            ticked={row[0] for row in con.execute('SELECT food_key FROM shopping_plan_checks WHERE user_id=? AND plan_id=? AND in_basket=1',
                                                  (user_id,previous['id']))}
            recheck={item['food_key'] for item in plan.get('shopping_list',[]) if item['food_key'] in ticked
                     and item['food_key'] not in checks and amounts.get(item['food_key'])!=item}
    items = [{
        "id": f"plan:{item['food_key']}", "source": "plan", "name": item["name"],
        "grams": item["grams"], "quantity": "", "measurement_state": item["measurement_state"],
        "in_basket": checks.get(item["food_key"], False),
        "needs_recheck": item['food_key'] in recheck,
    } for item in (plan["shopping_list"] if plan else [])]
    items.extend({
        "id": f"custom:{row['id']}", "source": "custom", "name": row["name"],
        "quantity": row["quantity"], "measurement_state": "", "in_basket": bool(row["in_basket"]),
    } for row in con.execute(
        "SELECT id, name, quantity, in_basket FROM shopping_custom_items WHERE user_id = ? ORDER BY rowid",
        (user_id,),
    ))
    return {"plan_id": saved["id"] if saved else None,
            "plan_name": plan.get("plan_name", "Weekly meal plan") if plan else None, "items": items}


def get_shopping_list(user_id):
    con = get_db_connection()
    try:
        with con:
            con.execute("BEGIN")
            return _shopping_list(con, user_id)
    finally:
        con.close()


def add_custom_item(user_id, name, quantity):
    if not isinstance(name, str) or not name.strip() or len(name.strip()) > 120:
        raise ValueError("Enter an ingredient name between 1 and 120 characters.")
    if not isinstance(quantity, str) or len(quantity.strip()) > 60:
        raise ValueError("Keep the amount to 60 characters or fewer.")
    con = get_db_connection()
    try:
        with con:
            con.execute("BEGIN IMMEDIATE")
            con.execute("INSERT INTO shopping_custom_items (id, user_id, name, quantity) VALUES (?, ?, ?, ?)",
                        (uuid4().hex, user_id, name.strip(), quantity.strip()))
            return _shopping_list(con, user_id)
    finally:
        con.close()


def set_in_basket(user_id, item_id, in_basket, plan_id=None):
    if not isinstance(in_basket, bool):
        raise ValueError("Choose whether the ingredient is in your basket.")
    con = get_db_connection()
    try:
        with con:
            con.execute("BEGIN IMMEDIATE")
            if item_id.startswith("plan:"):
                if isinstance(plan_id, bool) or not isinstance(plan_id, int) or plan_id <= 0:
                    raise ValueError("Provide the saved meal plan for this ingredient.")
                saved = _latest_plan(con, user_id)
                if saved is None or saved["id"] != plan_id:
                    raise ShoppingPlanChanged("Your meal plan changed. Refresh the shopping list before updating your basket.")
                food_key = item_id.removeprefix("plan:")
                plan = json.loads(saved["plan_json"])
                if not any(item["food_key"] == food_key for item in plan["shopping_list"]):
                    raise ShoppingItemNotFound("This ingredient is not on your shopping list.")
                con.execute("""INSERT INTO shopping_plan_checks (user_id, plan_id, food_key, in_basket)
                    VALUES (?, ?, ?, ?) ON CONFLICT (user_id, plan_id, food_key)
                    DO UPDATE SET in_basket = excluded.in_basket""", (user_id, plan_id, food_key, int(in_basket)))
            elif item_id.startswith("custom:"):
                cursor = con.execute("UPDATE shopping_custom_items SET in_basket = ? WHERE user_id = ? AND id = ?",
                                     (int(in_basket), user_id, item_id.removeprefix("custom:")))
                if cursor.rowcount != 1:
                    raise ShoppingItemNotFound("This ingredient is not on your shopping list.")
            else:
                raise ShoppingItemNotFound("This ingredient is not on your shopping list.")
            return _shopping_list(con, user_id)
    finally:
        con.close()


def delete_custom_item(user_id, item_id):
    if not item_id.startswith("custom:"):
        raise ValueError("Only your own additions can be removed. Meal-plan ingredients follow your saved plan.")
    con = get_db_connection()
    try:
        with con:
            con.execute("BEGIN IMMEDIATE")
            cursor = con.execute("DELETE FROM shopping_custom_items WHERE user_id = ? AND id = ?",
                                 (user_id, item_id.removeprefix("custom:")))
            if cursor.rowcount != 1:
                raise ShoppingItemNotFound("This ingredient is not on your shopping list.")
            return _shopping_list(con, user_id)
    finally:
        con.close()
