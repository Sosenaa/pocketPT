"""Owner-scoped legacy history port; caller owns transaction/connection lifetime."""
import json
from ..contracts import CoachingError, Owner


class LegacyProgrammeReader:
    def __init__(self, connection):
        self.connection = connection

    def read(self, owner, plan_id):
        if not isinstance(owner, Owner) or type(plan_id) is not int or plan_id <= 0:
            raise CoachingError('not_found', 'Programme not found.')
        row = self.connection.execute('SELECT id,plan_name,effective_from,coaching_json FROM training_plans WHERE user_id=? AND id=?',
                                      (owner.user_id, plan_id)).fetchone()
        if row is None:
            raise CoachingError('not_found', 'Programme not found.')
        return {'id': row['id'], 'plan_name': row['plan_name'], 'effective_from': row['effective_from'],
                'programme': json.loads(row['coaching_json']) if row['coaching_json'] else None}
