import sqlite3
import os
from pathlib import Path
from contextvars import ContextVar
from contextlib import closing, contextmanager

# Explicit request/test-scoped injection. Default production behaviour is unchanged.
# The isolated preview never changes a module-global connection or DATABASE_URL.
_connection_factory = ContextVar('pocketpt_connection_factory', default=None)

@contextmanager
def connection_scope(factory):
     token = _connection_factory.set(factory)
     try:
          yield
     finally:
          _connection_factory.reset(token)

def get_db_connection():
     factory = _connection_factory.get()
     if factory is not None:
          return factory()
     # Test suites opt into a process-wide guard so worker threads cannot
     # silently fall back to a local users.db when their ContextVar is absent.
     if os.environ.get('POCKETPT_REQUIRE_SCOPED_DB') == '1':
          raise RuntimeError('An explicitly scoped temporary test database is required.')
     configured = os.environ.get('POCKETPT_DB_PATH')
     if configured:
          path = Path(configured)
          if not path.is_absolute() or not path.is_file() or path.stat().st_size == 0:
               raise RuntimeError('The configured PocketPT database is unavailable.')
          con = sqlite3.connect(path.resolve().as_uri() + '?mode=rw', uri=True, timeout=5)
     else:
          con = sqlite3.connect("users.db", timeout=5)
     con.row_factory = sqlite3.Row
     return con

def create_tables():
     with closing(get_db_connection()) as con, con:
          _create_tables(con)

def _create_tables(con):
     cursor = con.cursor()
     if os.environ.get('POCKETPT_DB_PATH') and _connection_factory.get() is None:
          tables = {row[0] for row in cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")}
          if not {'users','training_plans','weekly_diet_plans','mobile_sessions'} <= tables:
               raise RuntimeError('The configured database is missing the existing PocketPT schema.')
     cursor.execute('BEGIN IMMEDIATE')
     cursor.execute('''
     CREATE TABLE IF NOT EXISTS users(
                         id INTEGER PRIMARY KEY AUTOINCREMENT,
                         username TEXT UNIQUE NOT NULL,
                         name TEXT NOT NULL,
                         lastname TEXT NOT NULL,
                         email TEXT NOT NULL,
                         password TEXT NOT NULL
                         )
     ''')
     cursor.execute('''
     CREATE TABLE IF NOT EXISTS user_details(
                         id INTEGER PRIMARY KEY AUTOINCREMENT,
                         user_id INTEGER NOT NULL,
                         age INTEGER NOT NULL,
                         weight INTEGER NOT NULL,
                         height INTEGER NOT NULL,
                         gender TEXT NOT NULL,
                         goal TEXT NOT NULL,
                         trainingEnvironment TEXT NOT NULL,
                         activity TEXT NOT NULL,
                         FOREIGN KEY (user_id) REFERENCES users (id) ON DELETE CASCADE
                         )
     ''')
     
     #Training plans (Allow users to have multiple plans)
     cursor.execute('''
     CREATE TABLE IF NOT EXISTS training_plans(
                         id INTEGER PRIMARY KEY AUTOINCREMENT,
                         user_id INTEGER NOT NULL,
                         plan_name TEXT NOT NULL,
                         created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                         FOREIGN KEY (user_id) REFERENCES users (id) ON DELETE CASCADE
                         )     
     ''')
     
     #Workouts (Each plan should contain workout day)
     cursor.execute('''
     CREATE TABLE IF NOT EXISTS workouts(
                         id INTEGER PRIMARY KEY AUTOINCREMENT,
                         plan_id INTEGER NOT NULL,
                         day_name TEXT NOT NULL, 
                         focus TEXT NOT NULL,
                         exercise_duration TEXT NOT NULL,
                         FOREIGN KEY (plan_id) REFERENCES training_plans (id) ON DELETE CASCADE
                         ) 
     ''')
     #Exercises (Exercises should belong to a workout)
     cursor.execute('''
     CREATE TABLE IF NOT EXISTS exercises(
                         id INTEGER PRIMARY KEY AUTOINCREMENT, 
                         workout_id INTEGER NOT NULL,
                         exercise_name TEXT NOT NULL,
                         sets TEXT NOT NULL,
                         reps TEXT NOT NULL,
                         FOREIGN KEY (workout_id) REFERENCES workouts (id) ON DELETE CASCADE
                         )
     ''')
     
     cursor.execute('''
     CREATE TABLE IF NOT EXISTS exercise_logs(
                         id INTEGER PRIMARY KEY AUTOINCREMENT, 
                         exercise_id INTEGER NOT NULL,
                         user_id INTEGER NOT NULL,
                         weight INTEGER NOT NULL,
                         reps INTEGER NOT NULL,
                         created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                         FOREIGN KEY (exercise_id) REFERENCES exercises (id) ON DELETE CASCADE,
                         FOREIGN KEY (user_id) REFERENCES users (id) ON DELETE CASCADE
                         )
     ''')
     cursor.execute('''
     CREATE TABLE IF NOT EXISTS completed_workouts(
                         id INTEGER PRIMARY KEY AUTOINCREMENT,
                         workout_id  INTEGER NOT NULL,
                         user_id INTEGER NOT NULL,
                         create_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                         FOREIGN KEY (workout_id) REFERENCES workouts (id) ON DELETE CASCADE,
                         FOREIGN KEY (user_id) REFERENCES users (id) ON DELETE CASCADE
                         )               
     ''')
     
     #Diet part
     cursor.execute('''
     CREATE TABLE IF NOT EXISTS diets(
                         id INTEGER PRIMARY KEY AUTOINCREMENT,
                         user_id INTEGER NOT NULL,
                         diet_name TEXT NOT NULL,
                         created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                         FOREIGN KEY (user_id) REFERENCES users (id) ON DELETE CASCADE
                         )
                    
     ''')
     cursor.execute('''
     CREATE TABLE IF NOT EXISTS diet_days(
                         id INTEGER PRIMARY KEY AUTOINCREMENT,
                         diet_id INTEGER NOT NULL,
                         day_name TEXT NOT NULL,
                         total_meals TEXT NOT NULL,  
                         FOREIGN KEY (diet_id) REFERENCES diets (id) ON DELETE CASCADE
                         )               
     ''')
     cursor.execute('''
     CREATE TABLE IF NOT EXISTS meal(
                         id INTEGER PRIMARY KEY AUTOINCREMENT,
                         diet_day_id INTEGER NOT NULL,
                         meal_name TEXT NOT NULL,
                         FOREIGN KEY (diet_day_id) REFERENCES diet_days (id) ON DELETE CASCADE
                         )               
     ''') 
     cursor.execute('''
     CREATE TABLE IF NOT EXISTS ingredients(
                         id INTEGER PRIMARY KEY AUTOINCREMENT,
                         meal_id INTEGER NOT NULL,
                         name TEXT NOT NULL,
                         amount TEXT NOT NULL,
                         FOREIGN KEY (meal_id) REFERENCES meal(id) ON DELETE CASCADE
                         )
     ''')
     cursor.execute('''
     CREATE TABLE IF NOT EXISTS daily_diet_plans(
                         id INTEGER PRIMARY KEY AUTOINCREMENT,
                         user_id INTEGER NOT NULL,
                         plan_json TEXT NOT NULL,
                         created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                         FOREIGN KEY (user_id) REFERENCES users(id)
                         )                 
     ''')
     
     cursor.execute('''
     CREATE TABLE IF NOT EXISTS weekly_diet_plans(
                         id INTEGER PRIMARY KEY AUTOINCREMENT,
                         user_id INTEGER NOT NULL,
                         plan_json TEXT NOT NULL,
                         created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                         FOREIGN KEY (user_id) REFERENCES users(id)
                         )
     ''')
     cursor.execute('''
     CREATE TABLE IF NOT EXISTS shopping_custom_items(
                         id TEXT PRIMARY KEY,
                         user_id INTEGER NOT NULL,
                         name TEXT NOT NULL,
                         quantity TEXT NOT NULL DEFAULT '',
                         in_basket INTEGER NOT NULL DEFAULT 0,
                         FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
                         )
     ''')
     cursor.execute('''
     CREATE TABLE IF NOT EXISTS shopping_plan_checks(
                         user_id INTEGER NOT NULL,
                         plan_id INTEGER NOT NULL,
                         food_key TEXT NOT NULL,
                         in_basket INTEGER NOT NULL DEFAULT 0,
                         PRIMARY KEY (user_id, plan_id, food_key),
                         FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
                         FOREIGN KEY (plan_id) REFERENCES weekly_diet_plans(id) ON DELETE CASCADE
                         )
     ''')
     cursor.execute('''
     CREATE TABLE IF NOT EXISTS food_diary_entries(
          id INTEGER PRIMARY KEY AUTOINCREMENT,
          user_id INTEGER NOT NULL,
          entry_date TEXT NOT NULL,
          entry_key TEXT NOT NULL,
          snapshot_json TEXT NOT NULL,
          created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
          UNIQUE(user_id, entry_date, entry_key),
          FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
     )''')
     cursor.execute('''
     CREATE TABLE IF NOT EXISTS daily_nutrition_targets(
          user_id INTEGER NOT NULL,
          entry_date TEXT NOT NULL,
          targets_json TEXT NOT NULL,
          PRIMARY KEY(user_id, entry_date),
          FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
     )''')
     cursor.execute('''
     CREATE TABLE IF NOT EXISTS exercise_completions(
          user_id INTEGER NOT NULL,
          entry_date TEXT NOT NULL,
          exercise_id INTEGER NOT NULL,
          workout_id INTEGER NOT NULL,
          snapshot_json TEXT NOT NULL,
          PRIMARY KEY(user_id, entry_date, exercise_id),
          FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
          FOREIGN KEY (exercise_id) REFERENCES exercises(id)
     )''')
     cursor.execute('''
     CREATE TABLE IF NOT EXISTS weight_checkins(
          user_id INTEGER NOT NULL,
          entry_date TEXT NOT NULL,
          weight_kg REAL NOT NULL CHECK(weight_kg >= 20 AND weight_kg <= 400),
          created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
          updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
          PRIMARY KEY(user_id, entry_date),
          FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
     )''')
     cursor.execute('''
     CREATE TABLE IF NOT EXISTS weekly_checkins(
          user_id INTEGER NOT NULL,
          week_end TEXT NOT NULL,
          feedback_json TEXT NOT NULL,
          created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
          updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
          PRIMARY KEY(user_id, week_end),
          FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
     )''')
     cursor.execute('''
     CREATE TABLE IF NOT EXISTS training_adjustments(
          id INTEGER PRIMARY KEY AUTOINCREMENT,
          user_id INTEGER NOT NULL,
          plan_id INTEGER NOT NULL,
          review_end TEXT NOT NULL,
          start_date TEXT NOT NULL,
          end_date TEXT NOT NULL,
          context_hash TEXT NOT NULL,
          context_json TEXT NOT NULL,
          proposal_json TEXT NOT NULL,
          status TEXT NOT NULL DEFAULT 'proposed',
          created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
          applied_at TIMESTAMP,
          stopped_on TEXT,
          FOREIGN KEY(user_id) REFERENCES users(id) ON DELETE CASCADE,
          FOREIGN KEY(plan_id) REFERENCES training_plans(id)
     )''')
     cursor.execute('''
     CREATE TABLE IF NOT EXISTS personal_barcode_foods(
          user_id INTEGER NOT NULL,
          barcode TEXT NOT NULL,
          food_json TEXT NOT NULL,
          updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
          PRIMARY KEY(user_id, barcode),
          FOREIGN KEY(user_id) REFERENCES users(id) ON DELETE CASCADE
     )''')
     cursor.execute('''
     CREATE TABLE IF NOT EXISTS mobile_sessions(
          token_hash TEXT PRIMARY KEY,
          user_id INTEGER NOT NULL,
          expires_at INTEGER NOT NULL,
          FOREIGN KEY(user_id) REFERENCES users(id) ON DELETE CASCADE
     )''')
     cursor.execute('''
     CREATE TABLE IF NOT EXISTS nutrition_preferences(
          id INTEGER PRIMARY KEY AUTOINCREMENT,
          user_id INTEGER NOT NULL,
          effective_from TEXT NOT NULL,
          preferences_json TEXT NOT NULL,
          created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
          FOREIGN KEY(user_id) REFERENCES users(id) ON DELETE CASCADE
     )''')
     cursor.execute('''CREATE TABLE IF NOT EXISTS food_day_status(
          user_id INTEGER NOT NULL, entry_date TEXT NOT NULL,
          completed INTEGER NOT NULL DEFAULT 0,
          PRIMARY KEY(user_id, entry_date), FOREIGN KEY(user_id) REFERENCES users(id)
     )''')
     cursor.execute('''CREATE TABLE IF NOT EXISTS mobile_setup(
          user_id INTEGER PRIMARY KEY, status TEXT NOT NULL,
          needs_meals INTEGER NOT NULL DEFAULT 0, lease_until REAL NOT NULL DEFAULT 0,
          FOREIGN KEY(user_id) REFERENCES users(id) ON DELETE CASCADE
     )''')
     cursor.execute('''CREATE TABLE IF NOT EXISTS tracking_preferences(
          user_id INTEGER PRIMARY KEY, preferences_json TEXT NOT NULL,
          FOREIGN KEY(user_id) REFERENCES users(id)
     )''')
     cursor.execute('''CREATE TABLE IF NOT EXISTS exercise_replacements(
          user_id INTEGER NOT NULL, entry_date TEXT NOT NULL, exercise_id INTEGER NOT NULL,
          replacement_json TEXT NOT NULL, revision INTEGER NOT NULL, request_id TEXT NOT NULL,
          history_json TEXT NOT NULL,
          PRIMARY KEY(user_id,entry_date,exercise_id),
          FOREIGN KEY(user_id) REFERENCES users(id) ON DELETE CASCADE,
          FOREIGN KEY(exercise_id) REFERENCES exercises(id))''')
     cursor.execute('CREATE TABLE IF NOT EXISTS coaching_profiles(user_id INTEGER PRIMARY KEY, profile_json TEXT NOT NULL)')
     cursor.execute('''CREATE TABLE IF NOT EXISTS generation_progress(
          user_id INTEGER PRIMARY KEY, request_id TEXT NOT NULL, stage TEXT NOT NULL,
          updated_at REAL NOT NULL,
          FOREIGN KEY(user_id) REFERENCES users(id) ON DELETE CASCADE)''')
     cursor.execute('''CREATE TABLE IF NOT EXISTS coaching_reviews(
          id INTEGER PRIMARY KEY, user_id INTEGER NOT NULL, programme_json TEXT NOT NULL,
          effective_from TEXT NOT NULL, state_token TEXT NOT NULL, applied_plan_id INTEGER,
          created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP)''')
     for table, columns in {
          'training_plans': {'effective_from': 'TEXT', 'coaching_json': 'TEXT'},
          'workouts': {'week_index': 'INTEGER NOT NULL DEFAULT 1', 'optional': 'INTEGER NOT NULL DEFAULT 0', 'session_type': "TEXT NOT NULL DEFAULT 'training'"},
          'exercises': {'prescription_json': 'TEXT'},
          'exercise_logs': {'logged_on': 'TEXT', 'sets_completed': 'INTEGER'},
          'completed_workouts': {'completed_on': 'TEXT'},
     }.items():
          existing = {row['name'] for row in cursor.execute(f'PRAGMA table_info({table})')}
          for column, column_type in columns.items():
               if column not in existing:
                    cursor.execute(f'ALTER TABLE {table} ADD COLUMN {column} {column_type}')
     from meal_previews import migrate as migrate_meal_previews
     from account_lifecycle import migrate as migrate_account_lifecycle
     from mobile_setup import migrate as migrate_mobile_setup
     from shopping_storage import migrate as migrate_shopping_ranges
     from issue_reports import migrate as migrate_issue_reports
     con.execute('''CREATE TABLE IF NOT EXISTS pocketpt_schema_migrations(
          version INTEGER PRIMARY KEY, applied_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP)''')
     for version, migrate in ((1,migrate_meal_previews),(2,migrate_account_lifecycle),
                              (3,migrate_mobile_setup),(4,migrate_shopping_ranges),(5,migrate_issue_reports)):
          if not con.execute('SELECT 1 FROM pocketpt_schema_migrations WHERE version=?',(version,)).fetchone():
               migrate(con)
               con.execute('INSERT INTO pocketpt_schema_migrations(version) VALUES(?)',(version,))

if __name__ == "__main__":
     create_tables()

