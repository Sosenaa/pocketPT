"""Structured report concerns and explicit, account-owned resolution receipts."""
import json


RESOLUTION_EVENT = 'reported_concern_resolved'
HOLD_MESSAGE = ('continuation_unresolved_concern. A reported limitation, poor recovery or '
                'technique concern needs individual review before continuing.')


def load_reports(con, owner):
    return [(row['id'], json.loads(row['body_json'])) for row in con.execute(
        'SELECT id,body_json FROM coaching_review_reports WHERE user_id=? ORDER BY id', (owner,))]


def flagged_fields(report):
    fields = []
    if report['recovery'] == 'poor':
        fields.append('recovery')
    if report['technique'] == 'unsure':
        fields.append('technique')
    if report['limitations']['status'] == 'active' or report['limitations']['avoid_exercises']:
        fields.append('limitations')
    return fields


def addresses(fields, evidence):
    supported = {
        'recovery': evidence['recovery'] == 'good',
        'technique': evidence['technique'] == 'confident',
        'limitations': evidence['limitations']['status'] == 'none' and not evidence['limitations']['avoid_exercises'],
    }
    return all(supported[field] for field in fields)


def superseded_reports(con, owner):
    return {row['supersedes_id'] for row in con.execute(
        'SELECT supersedes_id FROM coaching_review_reports WHERE user_id=? AND supersedes_id IS NOT NULL',
        (owner,))}


def resolutions(con, owner, today, superseded=None):
    receipts = [json.loads(row['body_json']) for row in con.execute(
        'SELECT body_json FROM alpha_events WHERE owner_id=? AND kind=? ORDER BY id', (owner, RESOLUTION_EVENT))]
    if not receipts:
        return {}
    superseded = superseded_reports(con, owner) if superseded is None else superseded
    return {receipt['report_id']: receipt for receipt in receipts
            if receipt['resolved_on'] <= today.isoformat() and receipt['evidence_report_id'] not in superseded}


def unresolved(con, owner, today, reports=None):
    reports = load_reports(con, owner) if reports is None else reports
    cleared = resolutions(con, owner, today)
    return [{'report_id': identity, 'observed_on': report['observed_on'], 'fields': fields}
            for identity, report in reports if report['observed_on'] <= today.isoformat()
            and identity not in cleared and (fields := flagged_fields(report))]
