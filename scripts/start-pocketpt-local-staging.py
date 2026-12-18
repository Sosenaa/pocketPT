"""Run the existing backend on loopback with a disposable, separate SQLite store.

This is an API compatibility preview, not an Android-accessible deployment.
"""
from pathlib import Path
import os
import secrets
import sqlite3
import sys

ROOT=Path(__file__).resolve().parents[1]
DB=ROOT/'.staging'/'local'/'users.db'
sys.path.insert(0,str(ROOT/'backend'))
if any(os.environ.get(key) for key in ('RENDER','RENDER_SERVICE_ID')):
    raise SystemExit('Refusing to run local staging in a production host environment.')
for key in ('OPENAI_API_KEY','USDA_API_KEY','DATABASE_URL','POCKETPT_DB_PATH'):
    os.environ.pop(key,None)
os.environ.update(PYTHON_DOTENV_DISABLED='1',FLASK_SECRET_KEY=secrets.token_hex(32),
    POCKETPT_HYPERTROPHY_SHARED_APPROVAL='0',POCKETPT_HYPERTROPHY_TEST_BUDGET_NANO='0',
    POCKETPT_EXPERIMENTAL_HYPERTROPHY_GENERATION_ENABLED='0')
DB.parent.mkdir(parents=True,exist_ok=True)
if not DB.exists():
    import database
    def create():
        con=sqlite3.connect(DB)
        con.row_factory=sqlite3.Row
        return con
    with database.connection_scope(create):database.create_tables()
os.environ['POCKETPT_DB_PATH']=str(DB)
os.chdir(ROOT)
from app import app
if '--smoke' in sys.argv:
    with app.test_client() as client:
        health=client.get('/api/health')
        assert health.status_code==200 and health.json['status']=='ok'
        assert {'dated_home_training_v1','exercise_history_v1','meal_plan_preview_v1'} <= set(health.json['capabilities'])
        assert client.get('/api/coaching/hypertrophy/access').status_code==401
        username='staging'+secrets.token_hex(5)
        password=secrets.token_urlsafe(18)
        registered=client.post('/api/register',json={'username':username,'name':'Synthetic','lastName':'Test',
            'email':username+'@example.invalid','password':password,'confirmPassword':password})
        assert registered.status_code==201,registered.status_code
        login=client.post('/api/mobile/login',json={'username':username,'password':password})
        assert login.status_code==200,login.status_code
        headers={'Authorization':'Bearer '+login.json['token']}
        assert client.get('/api/mobile/me',headers=headers).status_code==200
        access=client.get('/api/coaching/hypertrophy/access',headers=headers)
        assert access.status_code==200 and access.json['generation_enabled'] is False
    print('Local staging route smoke passed; no paid provider or production database used.')
    raise SystemExit(0)
print('PocketPT local staging: http://127.0.0.1:5011/api/health (separate synthetic store; generation disabled)')
app.run(host='127.0.0.1',port=5011,debug=False,use_reloader=False)
