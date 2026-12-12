"""Final proposed manifest source/environment binding; no approval or live sender."""
from .evidence import ROOT,OUT,read,save,sha
from .pilot import MODEL,RESERVE
from experiments.stage6d.contracts import fingerprint
from importlib.metadata import version
import platform
def run():
    files=('authority.py','prescription.py','independent.py','protocol.py','pilot.py','budget.py','evidence.py')
    source={n:sha((ROOT/'experiments/stage7c1'/n).read_bytes()) for n in files}
    public={'reviewed_on':'2026-12-12','urls':['https://developers.openai.com/api/docs/models/gpt-6-luna',
        'https://developers.openai.com/api/docs/pricing','https://developers.openai.com/api/docs/guides/reasoning',
        'https://developers.openai.com/api/docs/guides/structured-outputs'],
        'verified':'gpt-6-luna supports low/medium reasoning, Responses and Structured Outputs. Context1050000/max output128000. Standard per-million input0.10/output0.50/cached0.01/30m writes0.125/12h writes0.25 USD; >272K input and regional premiums apply. Reasoning shares total output budget.',
        'account_availability_checked':False,'not_execution_authority':True}
    save(OUT/'pilot/public-preflight.json',public)
    for effort in ('low','medium'):
        original=read(OUT/'pilot'/('initial-'+effort+'-manifest.json'))
        frozen={**original,'version':'stage7c1.initial-manifest.1','scope':'stage7c1-initial-'+effort,
            'implementation_sha256':fingerprint(source),'runtime_source':source,
            'protected_historical_source_sha256':fingerprint(read(OUT/'baseline.json')['sources']),
            'environment':{'python':platform.python_version(),**{n:version(n) for n in ('openai','scipy','numpy')}},
            'cohort_sha256':sha((OUT/'cohort.json').read_bytes()),'public_preflight_sha256':fingerprint(public),
            'explicit_new_owner_approval_required':True,'candidate_failures':'Retain ordinary prescription rejection and continue only after verified provider/usage/integrity; all operational failures stop scope.',
            'maximum_revisions_in_initial_scope':0}
        save(OUT/'pilot'/('initial-'+effort+'-frozen.json'),frozen)
    save(OUT/'pilot/deferred-stage7c.json',{'previous_qualitative_pilot':'USD1.25 proposal remains ungranted and is deferred by Stage7C.1 owner instruction.','paid_calls':0})
if __name__=='__main__':run()
