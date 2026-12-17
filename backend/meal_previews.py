"""Owner-bound meal proposals with atomic commit and durable replay."""
from contextlib import closing
from datetime import timedelta
from hashlib import sha256
import json
import secrets
import time

import database
from catalog_loader import (_finalise_day, _recalculate_week, calculate_catalogue_meal,
                            compare_day_to_targets, generate_catalogue_week, load_catalogue,
                            refresh_catalogue_meal)
from diet_storage import weekly_plan_row, StaleWeeklyPlanError
from nutrition_preferences import preferences_row, activate_meal_preferences
from progress_storage import current_day
from tracking_dates import validate_date, TrackingNotFound


def migrate(con):
    con.execute('''CREATE TABLE IF NOT EXISTS meal_plan_previews (
        token TEXT PRIMARY KEY, user_id INTEGER NOT NULL, expires INTEGER NOT NULL,
        base_id INTEGER, context TEXT NOT NULL, proposal TEXT NOT NULL)''')
    con.execute('''CREATE INDEX IF NOT EXISTS meal_preview_owner_expiry
        ON meal_plan_previews(user_id,expires)''')
    con.execute('''CREATE TABLE IF NOT EXISTS meal_plan_commits (
        user_id INTEGER NOT NULL, request_key TEXT NOT NULL, request_digest TEXT NOT NULL,
        result_json TEXT NOT NULL, PRIMARY KEY(user_id,request_key))''')


def _digest(value):
    return sha256(json.dumps(value,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()


def _catalogue_version():
    return _digest(load_catalogue())


def _state(con, user_id, start):
    latest=weekly_plan_row(con,user_id)
    pref=preferences_row(con,user_id)
    end=(validate_date(start)+timedelta(days=6)).isoformat()
    records=[list(row) for row in con.execute('''SELECT id,entry_date,snapshot_json FROM food_diary_entries
        WHERE user_id=? AND entry_date BETWEEN ? AND ? ORDER BY id''',(user_id,start,end))]
    statuses=[list(row) for row in con.execute('''SELECT entry_date,completed FROM food_day_status
        WHERE user_id=? AND entry_date BETWEEN ? AND ? ORDER BY entry_date''',(user_id,start,end))]
    return latest,pref,records,_digest([list(latest) if latest else None,list(pref) if pref else None,records,statuses])


def _dated_days(week):
    start=validate_date(week['effective_from'])
    dates={day.strftime('%A'):day.isoformat() for day in (start+timedelta(days=i) for i in range(7))}
    return sorted(({**day,'date':dates[day['day_name']],'differences':compare_day_to_targets(day,week['targets'])}
                   for day in week['days']),key=lambda day:day['date'])


def _edit_portion(user_id, payload):
    token=payload.get('preview')
    day=validate_date(payload.get('date'))
    slot=payload.get('slot_id')
    food_key=payload.get('food_key')
    if not isinstance(token,str) or len(token)!=32 or not isinstance(slot,str) or not isinstance(food_key,str):
        raise ValueError('Choose a current preview ingredient.')
    with closing(database.get_db_connection()) as con, con:
        con.execute('BEGIN IMMEDIATE')
        row=con.execute('SELECT * FROM meal_plan_previews WHERE token=? AND user_id=?',(token,user_id)).fetchone()
        if not row:
            raise TrackingNotFound('This preview is no longer available.')
        proposal=json.loads(row['proposal'])
        week=proposal['plan']
        start=validate_date(week['effective_from'])
        if not start<=day<start+timedelta(days=7):
            raise ValueError('Choose a date from this preview.')
        if row['expires']<time.time() or start<current_day() or proposal['catalogue_version']!=_catalogue_version():
            raise StaleWeeklyPlanError('This preview expired. Create a new preview.')
        _,_,records,context=_state(con,user_id,start.isoformat())
        if context!=row['context']:
            raise StaleWeeklyPlanError('Your plan, nutrition targets or food diary changed. Create a new preview.')
        if week['locks'].get(f'{day.isoformat()}:{slot}') or any(
                date==day.isoformat() and json.loads(raw).get('slot_id')==slot for _,date,raw in records):
            raise StaleWeeklyPlanError('This meal is locked or has diary edits. Change individual ingredients in Food.')
        planned_day=next(value for value in week['days'] if value['day_name']==day.strftime('%A'))
        meal=next((value for value in planned_day['meals'] if value.get('slot_id',value['meal_type'])==slot),None)
        if not meal or not any(value['food_key']==food_key for value in meal['ingredients']):
            raise ValueError('Choose an ingredient from this meal.')
        checked=calculate_catalogue_meal(meal['catalogue_id'],{food_key:payload.get('grams')})
        ingredient=next(value for value in checked['ingredients'] if value['food_key']==food_key)
        meal['ingredients']=[ingredient if value['food_key']==food_key else value for value in meal['ingredients']]
        meal['totals']={key:sum(value['portion'][key] for value in meal['ingredients']) for key in meal['totals']}
        _finalise_day(planned_day,week['targets'])
        _recalculate_week(week)
        proposal['dates']=_dated_days(week)
        updated=secrets.token_urlsafe(24)
        con.execute('UPDATE meal_plan_previews SET token=?,proposal=? WHERE token=? AND user_id=?',
                    (updated,json.dumps(proposal,allow_nan=False),token,user_id))
    return {'preview':updated,'expires':row['expires'],'base_revision':row['base_id'],**proposal}


def preview(user_id, payload):
    action=payload.get('operation','week')
    if action=='portion':
        return _edit_portion(user_id,payload)
    start=validate_date(payload.get('start_date'))
    today=current_day()
    if start<today or start>today+timedelta(days=90):
        raise ValueError('Choose today or a date in the next 90 days.')
    if action not in ('week','swap'):
        raise ValueError('Choose a week or a meal swap.')
    locks=payload.get('locks',[])
    if (not isinstance(locks,list) or len(locks)>35 or
        any(not isinstance(x,str) or ':' not in x or len(x)>32 for x in locks)):
        raise ValueError('Choose valid meal locks.')
    if payload.get('exclusions'):
        raise ValueError('Automatic suggestions cannot verify your exclusions. You can log ingredients yourself.')
    with closing(database.get_db_connection()) as con, con:
        con.execute('BEGIN')
        latest,pref,records,context=_state(con,user_id,start.isoformat())
    base=latest['id'] if latest else None
    base_plan=json.loads(latest['plan_json']) if latest else None
    saved=json.loads(pref['preferences_json']) if pref else None
    if payload.get('preference_id') != (pref['id'] if pref else None):
        raise StaleWeeklyPlanError('Your nutrition settings changed. Reload before previewing.')
    if not saved or not saved.get('targets'):
        raise ValueError('Save your nutrition targets first.')
    if saved.get('exclusions') or saved.get('allergies') or saved.get('dietary_restrictions'):
        raise ValueError('Automatic suggestions cannot verify your saved restrictions. You can log ingredients yourself.')
    if action=='week':
        week=generate_catalogue_week(saved['targets'],meals_per_day=saved['meals_per_day'])
    else:
        if not base_plan or type(payload.get('plan_id')) is not int or payload['plan_id']!=base:
            raise StaleWeeklyPlanError('Your meal plan changed. Reload before swapping.')
        weekday=start.strftime('%A')
        slot=payload.get('slot_id')
        if not isinstance(slot,str):
            raise ValueError('Choose a meal to swap.')
        if base_plan.get('locks',{}).get(f'{start.isoformat()}:{slot}') or any(
            day==start.isoformat() and json.loads(raw).get('slot_id')==slot for _,day,raw in records):
            raise StaleWeeklyPlanError('This meal has diary edits. Change individual ingredients in Food.')
        week=refresh_catalogue_meal(base_plan,weekday,slot)
    week['effective_from']=start.isoformat()
    week['target_calculation']=saved['target_calculation'] if action=='week' else base_plan.get('target_calculation',saved['target_calculation'])
    week['locks']=dict(base_plan.get('locks',{})) if base_plan else {}
    if action=='week':
        wanted=set(locks)|set(week['locks'])
        wanted.update(f"{day}:{json.loads(raw)['slot_id']}" for _,day,raw in records if json.loads(raw).get('slot_id'))
        for offset in range(7):
            date=start+timedelta(days=offset)
            weekday=date.strftime('%A')
            day=next(item for item in week['days'] if item['day_name']==weekday)
            pinned={x.split(':',1)[1] for x in wanted if x.startswith(date.isoformat()+':')}
            if not pinned:
                continue
            original=next((x for x in base_plan['days'] if x['day_name']==weekday),None) if base_plan else None
            source={m.get('slot_id',m['meal_type']):m for m in original['meals']} if original else {}
            required={m.get('slot_id',m['meal_type']) for m in day['meals']}
            if not pinned <= source.keys() or not pinned <= required:
                raise StaleWeeklyPlanError('A locked or edited meal cannot fit these meal settings.')
            day['meals']=[source.get(m.get('slot_id',m['meal_type']),m) if m.get('slot_id',m['meal_type']) in pinned else m for m in day['meals']]
            day.update(_finalise_day(day,week['targets']))
        week['locks'].update(dict.fromkeys(locks,True))
        week=_recalculate_week(week)
    token=secrets.token_urlsafe(24)
    expires=int(time.time())+900
    source=_catalogue_version()
    proposal={'plan':week,'dates':_dated_days(week),'catalogue_version':source,'operation':action,
              'before_shopping':base_plan.get('shopping_list',[]) if base_plan else []}
    with closing(database.get_db_connection()) as con, con:
        con.execute('DELETE FROM meal_plan_previews WHERE user_id=? AND expires<?',(user_id,int(time.time())))
        if con.execute('SELECT COUNT(*) FROM meal_plan_previews WHERE user_id=?',(user_id,)).fetchone()[0]>=20:
            raise ValueError('There are too many open previews. Wait briefly before making another.')
        con.execute('INSERT INTO meal_plan_previews VALUES(?,?,?,?,?,?)',(token,user_id,expires,base,context,json.dumps(proposal,allow_nan=False)))
    return {'preview':token,'expires':expires,'base_revision':base,**proposal}


def commit(user_id,payload):
    token=payload.get('preview')
    key=payload.get('request_key')
    expected=payload.get('expected_revision')
    if (not isinstance(token,str) or len(token)!=32 or not isinstance(key,str) or not 16<=len(key)<=100
        or (expected is not None and (type(expected) is not int or expected<1))):
        raise ValueError('Provide a current preview and confirmation.')
    request_digest=_digest([token,expected])
    with closing(database.get_db_connection()) as con, con:
        con.execute('BEGIN IMMEDIATE')
        previous=con.execute('SELECT request_digest,result_json FROM meal_plan_commits WHERE user_id=? AND request_key=?',(user_id,key)).fetchone()
        if previous:
            if previous['request_digest']!=request_digest:
                raise StaleWeeklyPlanError('This confirmation belongs to a different preview.')
            return json.loads(previous['result_json'])
        row=con.execute('SELECT * FROM meal_plan_previews WHERE token=? AND user_id=?',(token,user_id)).fetchone()
        if not row:
            raise TrackingNotFound('This preview is no longer available.')
        proposal=json.loads(row['proposal'])
        plan=proposal['plan']
        start=plan['effective_from']
        if row['expires']<time.time() or start<current_day().isoformat() or proposal['catalogue_version']!=_catalogue_version():
            raise StaleWeeklyPlanError('This preview expired. Create a new preview.')
        if expected!=row['base_id'] or _state(con,user_id,start)[3]!=row['context']:
            raise StaleWeeklyPlanError('Your plan, nutrition targets or food diary changed. Create a new preview.')
        plan_id=con.execute('INSERT INTO weekly_diet_plans(user_id,plan_json) VALUES(?,?)',
                            (user_id,json.dumps(plan,allow_nan=False))).lastrowid
        if expected is not None:
            old={item['food_key']:item for item in proposal['before_shopping']}
            unchanged=[item['food_key'] for item in plan['shopping_list'] if old.get(item['food_key'])==item]
            con.executemany('''INSERT INTO shopping_plan_checks(user_id,plan_id,food_key,in_basket)
                SELECT user_id,?,food_key,in_basket FROM shopping_plan_checks
                WHERE user_id=? AND plan_id=? AND food_key=?''',
                [(plan_id,user_id,expected,key) for key in unchanged])
        if proposal['operation']=='week':
            activate_meal_preferences(con,user_id,plan)
        result={'id':plan_id,'revision':plan_id,'plan':plan,
                'effective_from':start,'effective_until':(validate_date(start)+timedelta(days=6)).isoformat()}
        con.execute('INSERT INTO meal_plan_commits VALUES(?,?,?,?)',(user_id,key,request_digest,json.dumps(result)))
        con.execute('DELETE FROM meal_plan_previews WHERE token=? AND user_id=?',(token,user_id))
        return result
