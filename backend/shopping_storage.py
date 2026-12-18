"""Account shopping extras and basket checks, separate from nutrition snapshots."""
import json
from datetime import timedelta
from hashlib import sha256
from uuid import uuid4

import database
from diet_storage import weekly_plan_row
from tracking_dates import validate_date


class ShoppingItemNotFound(ValueError):
    pass


class ShoppingPlanChanged(ValueError):
    pass


def migrate(con):
    con.execute('''CREATE TABLE IF NOT EXISTS shopping_range_checks (
        user_id INTEGER NOT NULL, first_day TEXT NOT NULL, last_day TEXT NOT NULL,
        item_id TEXT NOT NULL, amount REAL NOT NULL, in_basket INTEGER NOT NULL,
        PRIMARY KEY(user_id,first_day,last_day,item_id))''')


def shopping_range(first=None,last=None):
    if first is None and last is None:
        return None
    start=validate_date(first)
    end=validate_date(last) if last is not None else start+timedelta(days=6)
    if not 0<=(end-start).days<=6:
        raise ValueError('Choose a shopping range of one to seven days.')
    return start,end


def _effective_plan(con,user_id):
    from progress_storage import current_day
    return weekly_plan_row(con,user_id,current_day().isoformat())


def _dated_demand(con,user_id,window):
    from ingredient_diary import _view
    first,last=window
    combined={}
    plans=[]
    for offset in range((last-first).days+1):
        day=(first+timedelta(days=offset)).isoformat()
        saved=weekly_plan_row(con,user_id,day)
        plans.append(saved['id'] if saved else None)
        for row in _view(con,user_id,day)['rows']:
            if not row.get('slot_id') or not (row.get('source_plan_id') or row.get('kind')=='planned_ingredient'):
                continue
            amount,unit=row.get('amount'),row.get('unit')
            if not isinstance(amount,(int,float)) or amount<=0 or not unit:
                continue
            if row.get('food_key'):
                identity=('catalogue',row['food_key'])
            elif row.get('source') and row.get('source_food_id'):
                identity=(row['source'],row['source_food_id'])
            else:
                identity=('diary',day,row['reference'])
            state=row.get('measurement_state','')
            key=sha256(json.dumps([identity,state,unit],sort_keys=True).encode()).hexdigest()
            item=combined.setdefault(key,{'id':'dated:'+key,'source':'plan','name':row['name'],
                'food_key':row.get('food_key'),'measurement_state':state,'unit':unit,'amount':0})
            item['amount']+=amount
    items=sorted(combined.values(),key=lambda item:(item['name'].casefold(),item['id']))
    revision=sha256(json.dumps([user_id,first.isoformat(),last.isoformat(),plans,items],sort_keys=True,allow_nan=False).encode()).hexdigest()
    chosen=next(iter(set(plans))) if len(set(plans))==1 else None
    return items,chosen,revision


def _dated_list(con,user_id,window):
    items,plan_id,revision=_dated_demand(con,user_id,window)
    first,last=(day.isoformat() for day in window)
    checks={r['item_id']:r for r in con.execute('''SELECT * FROM shopping_range_checks
        WHERE user_id=? AND first_day=? AND last_day=?''',(user_id,first,last))}
    old_checks={}
    old_amounts={}
    if plan_id is not None:
        saved=con.execute('SELECT plan_json FROM weekly_diet_plans WHERE id=? AND user_id=?',(plan_id,user_id)).fetchone()
        old_amounts={(item['food_key'],item['measurement_state']):item['grams']
                     for item in json.loads(saved['plan_json']).get('shopping_list',[])}
        old_checks={r['food_key'] for r in con.execute('''SELECT food_key FROM shopping_plan_checks
            WHERE user_id=? AND plan_id=? AND in_basket=1''',(user_id,plan_id))}
    for item in items:
        check=checks.get(item['id'])
        previous=old_amounts.get((item['food_key'],item['measurement_state'])) if item['unit']=='g' else None
        ticked=bool(check['in_basket']) if check else item['food_key'] in old_checks and previous is not None
        same=(check['amount'] if check else previous)==item['amount']
        item.update(in_basket=ticked and same,needs_recheck=ticked and not same,
                    quantity=f"{item['amount']:g} {item['unit']}")
        if item['unit']=='g':
            item['grams']=item['amount']
    revision=sha256(json.dumps([revision,[list(row) for _,row in sorted(checks.items())],
                                sorted(old_checks)],allow_nan=False).encode()).hexdigest()
    return {'plan_id':plan_id,'plan_name':None,'date':first,'through':last,'revision':revision,'items':items}


def _legacy_list(con,user_id):
    saved=_effective_plan(con,user_id)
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
    return {"plan_id": saved["id"] if saved else None,
            "plan_name": plan.get("plan_name", "Weekly meal plan") if plan else None, "items": items}


def _shopping_list(con, user_id, window=None):
    result=_dated_list(con,user_id,window) if window else _legacy_list(con,user_id)
    result['items'].extend({
        "id": f"custom:{row['id']}", "source": "custom", "name": row["name"],
        "quantity": row["quantity"], "measurement_state": "", "in_basket": bool(row["in_basket"]),
    } for row in con.execute(
        "SELECT id, name, quantity, in_basket FROM shopping_custom_items WHERE user_id = ? ORDER BY rowid",
        (user_id,),
    ))
    return result


def get_shopping_list(user_id, window=None):
    con = database.get_db_connection()
    try:
        with con:
            con.execute("BEGIN")
            return _shopping_list(con,user_id,window)
    finally:
        con.close()


def add_custom_item(user_id, name, quantity, window=None):
    if not isinstance(name, str) or not name.strip() or len(name.strip()) > 120:
        raise ValueError("Enter an ingredient name between 1 and 120 characters.")
    if not isinstance(quantity, str) or len(quantity.strip()) > 60:
        raise ValueError("Keep the amount to 60 characters or fewer.")
    con = database.get_db_connection()
    try:
        with con:
            con.execute("BEGIN IMMEDIATE")
            con.execute("INSERT INTO shopping_custom_items (id, user_id, name, quantity) VALUES (?, ?, ?, ?)",
                        (uuid4().hex, user_id, name.strip(), quantity.strip()))
            return _shopping_list(con,user_id,window)
    finally:
        con.close()


def set_in_basket(user_id, item_id, in_basket, plan_id=None, *, window=None, revision=None):
    if not isinstance(in_basket, bool):
        raise ValueError("Choose whether the ingredient is in your basket.")
    con = database.get_db_connection()
    try:
        with con:
            con.execute("BEGIN IMMEDIATE")
            if window and item_id.startswith('dated:'):
                listing=_dated_list(con,user_id,window)
                if revision!=listing['revision']:
                    raise ShoppingPlanChanged('Your shopping list changed. Refresh before updating your basket.')
                item=next((item for item in listing['items'] if item['id']==item_id),None)
                if item is None:
                    raise ShoppingItemNotFound('This ingredient is not on your shopping list.')
                first,last=(day.isoformat() for day in window)
                con.execute('''INSERT INTO shopping_range_checks VALUES (?,?,?,?,?,?)
                    ON CONFLICT(user_id,first_day,last_day,item_id) DO UPDATE SET
                    amount=excluded.amount,in_basket=excluded.in_basket''',
                    (user_id,first,last,item_id,item['amount'],int(in_basket)))
            elif not window and item_id.startswith("plan:"):
                if isinstance(plan_id, bool) or not isinstance(plan_id, int) or plan_id <= 0:
                    raise ValueError("Provide the saved meal plan for this ingredient.")
                saved = _effective_plan(con,user_id)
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
            return _shopping_list(con,user_id,window)
    finally:
        con.close()


def delete_custom_item(user_id, item_id, window=None):
    if not item_id.startswith("custom:"):
        raise ValueError("Only your own additions can be removed. Meal-plan ingredients follow your saved plan.")
    con = database.get_db_connection()
    try:
        with con:
            con.execute("BEGIN IMMEDIATE")
            cursor = con.execute("DELETE FROM shopping_custom_items WHERE user_id = ? AND id = ?",
                                 (user_id, item_id.removeprefix("custom:")))
            if cursor.rowcount != 1:
                raise ShoppingItemNotFound("This ingredient is not on your shopping list.")
            return _shopping_list(con,user_id,window)
    finally:
        con.close()
