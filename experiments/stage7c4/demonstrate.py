"""Four authored interactions, not evidence of live tool-assisted intelligence."""
from .evidence import OUT,save,read,verify
from .manifest import Manifest,build,approval_template
from .ledger import Ledger
from .adapter import RecordedTransport,run_attempt
from .contracts import cases
from .test_tools import good,interface_only_authored_draft,call_response,final_response
from experiments.stage6d.contracts import fingerprint
from experiments.stage7b2.evaluate import guard
from contextlib import ExitStack
from unittest.mock import patch
from datetime import datetime,timedelta,timezone

def run():
    verify();summary=[]
    with ExitStack() as g:
        guard(g);g.enter_context(patch('scipy.optimize.milp',side_effect=AssertionError('No construction')))
        for effort in ('low','medium'):
            m=Manifest(build(effort));l=Ledger(OUT/'simulated-ledgers'/('authored-demo-'+effort),offline=True)
            a=approval_template(m,True);a.update(approved=True,approval_id='stage7c4-authored-demo-'+effort,
                owner_attestation='Authored transport-free demonstration only, NOT paid approval.',expires_utc=(datetime.now(timezone.utc)+timedelta(hours=1)).isoformat())
            with l.claim(m,a) as s:
                for c in (c for c in cases() if c['effort']==effort):
                    valid=good(c);original_draft=interface_only_authored_draft(c)
                    successful=(effort=='low' and c['id']=='BALANCED') or (effort=='medium' and c['id']=='LOWER')
                    draft=valid if effort=='medium' and c['id']=='BALANCED' else original_draft
                    end=valid if successful else original_draft
                    t=RecordedTransport([call_response(draft,effort),final_response(end,effort)])
                    result=run_attempt(s,c['id'],t)
                    record={'kind':'AUTHORED MOCK; not live model/quality evidence','source_original':c['original'],
                            'draft':draft,'final':end,'result':result,'prepared_requests':t.requests,
                            'tool_result':read(s.folder/(c['id']+'-tool-result.json')),
                            'draft_is_authored_text_only_normalisation_or_retained_control':True,
                            'successful_fixture_uses_retained_matched_A_prescription':successful,
                            'paid_calls':0,'accepted':False}
                    save(OUT/'demonstrations'/(c['id']+'-'+effort+'.json'),record)
                    summary.append({'profile':c['id'],'effort':effort,'status':result['status'],'mock_requests':2,
                                    'tool_calls':1,'original_text_sha256':c['original']['measurement']['raw_prescription_text_sha256'],
                                    'draft_sha256':fingerprint(draft),'final_sha256':fingerprint(end),'paid_calls':0})
    save(OUT/'demonstrations/summary.json',summary);verify();print('Four authored mock interactions retained; zero live calls.')

if __name__=='__main__':run()
