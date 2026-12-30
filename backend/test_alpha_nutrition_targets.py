"""Isolated target-mode and goal-change regression checks."""
from contextlib import closing
from pathlib import Path
import sqlite3
import tempfile
import unittest

import database
from nutrition_preferences import get_preferences, refresh_calculated_preferences, save_preferences


class NutritionModeTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        path=Path(self.tmp.name)/'synthetic.db'
        def connect():
            con=sqlite3.connect(path)
            con.row_factory=sqlite3.Row
            return con
        scope=database.connection_scope(connect)
        scope.__enter__()
        self.addCleanup(lambda:scope.__exit__(None,None,None))
        database.create_tables()
        self.profile={'age':32,'weight':80,'height':180,'gender':'male','goal':'gain_muscle','activity':'medium_activity'}
        with closing(connect()) as con,con:
            con.execute("INSERT INTO users VALUES(1,'fixture','Fixture','','fixture@example.invalid','hash')")
            con.execute("""INSERT INTO user_details(user_id,age,weight,height,gender,goal,trainingEnvironment,activity)
                VALUES(1,32,80,180,'male','gain_muscle','full_gym','medium_activity')""")

    def test_calculated_goal_switch_persists_and_manual_stays_manual(self):
        start=get_preferences(1)
        self.assertEqual(start['target_calculation']['mode'],'automatic')
        built=save_preferences(1,{'mode':'macros','target_mode':'automatic'})
        self.assertEqual(built['targets'],start['targets'])
        with closing(database.get_db_connection()) as con,con:
            refresh_calculated_preferences(con,1,{**self.profile,'goal':'lose_weight'})
        reduced=get_preferences(1)
        self.assertEqual(reduced['target_calculation']['mode'],'automatic')
        self.assertLess(reduced['targets']['energy_kcal'],built['targets']['energy_kcal'])
        manual=save_preferences(1,{'mode':'macros','target_mode':'manual','targets':built['targets']})
        with closing(database.get_db_connection()) as con,con:
            refresh_calculated_preferences(con,1,self.profile)
        self.assertEqual(get_preferences(1)['id'],manual['id'])
        self.assertEqual(get_preferences(1)['targets'],manual['targets'])
        restored=save_preferences(1,{'mode':'macros','target_mode':'automatic'})
        self.assertEqual(restored['target_calculation']['mode'],'automatic')

    def test_invalid_calculation_cannot_replace_saved_targets(self):
        saved=save_preferences(1,{'mode':'macros','target_mode':'automatic'})
        with closing(database.get_db_connection()) as con:
            with self.assertRaises(ValueError):
                refresh_calculated_preferences(con,1,{**self.profile,'height':0})
        self.assertEqual(get_preferences(1)['id'],saved['id'])


if __name__=='__main__':
    unittest.main()
