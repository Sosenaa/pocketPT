"""Fixed synthetic end-to-end cases, including controlled failed boundaries."""
from copy import deepcopy
from pathlib import Path
import json
import tarfile
from coaching.adapters.bootstrap import default_registry
from coaching.contracts import Request
from coaching.disciplines.hypertrophy_catalogue import candidates
from experiments.stage6c2.cases import rows as c2rows,measured
from experiments.stage6c2.strategy import default,validate
from .provider import wire
from .fixtures import APPROVE,REVISE


def cases():
    frozen={r['case']:r for r in c2rows('frozen')};reg={r['case']:r for r in c2rows('regression')};result=[]
    for name,row in [('BALANCED',frozen['H02']),('LOWER',frozen['H06']),('REGIONAL',frozen['REGIONAL_SIDE']),('POSTERIOR',reg['HO_POSTERIOR_3DAY']),('BEGINNER',frozen['H01']),('ADVANCED',frozen['H11']),('HOME',frozen['H05']),('HARD_TIME',frozen['H08']),('LATS_CONFLICT',reg['HO_LATS_HOME']),('SYMPTOMS',frozen['H12']),('MISSING_ACTUALS',frozen['HOLD_NO_ACTUALS']),('ADAPTATION',frozen['REVIEW_COMPARABLE'])]:
        result.append({'case':name,'context':deepcopy(row['input']),'current':deepcopy(row.get('current')),'critique':deepcopy(APPROVE),'synthetic':True})
    result.append({'case':'EXACT_LOAD','context':measured(frozen['H02']['input']),'critique':deepcopy(APPROVE),'synthetic':True})
    for name in ('NUMERIC_OVERRIDE','CONTRADICTORY_PRIORITY','UNSUPPORTED_REFERENCE','DUPLICATE_DAY','PROVIDER_FAILURE','MALFORMED_CRITIQUE','STALE_CRITIQUE','CRITIQUE_REVISION','BOUNDED_REVISION','SEARCH_EXHAUSTION'):
        result.append({'case':name,'context':deepcopy(frozen['H06' if name=='CONTRADICTORY_PRIORITY' else 'H02']['input']),'critique':deepcopy(APPROVE),'synthetic':True})
    root=Path(__file__).resolve().parents[2]
    with tarfile.open(root/'docs/fixtures/stage6c1/complete-evaluation-evidence.tar.gz') as t:
        prefix='stage6c1-restricted-exceptions/CF_TIME/'
        original=json.load(t.extractfile(prefix+'result.json'));ctx=json.load(t.extractfile(prefix+'input.json'))['input']
    result.append({'case':'INDEPENDENT_REJECTION','context':ctx,'critique':deepcopy(APPROVE),'cached_constructor':original,'synthetic':True})
    posterior=deepcopy(reg['HO_POSTERIOR_3DAY']['input'])
    with tarfile.open(root/'docs/fixtures/stage6c1/complete-evaluation-evidence.tar.gz') as t:old=json.load(t.extractfile('stage6c1-final-holdouts/HO_POSTERIOR_3DAY/result.json'))
    result.append({'case':'FAVOURABLE_CANNOT_OVERRIDE','context':posterior,'critique':deepcopy(APPROVE),'cached_constructor':old,'synthetic':True})
    module=default_registry().resolve('hypertrophy')
    for row in result:
        ctx=module.constraints(Request('hypertrophy',row['context']));pool=candidates(ctx);s=default(ctx,pool);record=wire(s);name=row['case']
        if name=='NUMERIC_OVERRIDE':record['working_sets']=12
        if name=='CONTRADICTORY_PRIORITY':record['priority_muscles']=['chest']
        if name=='UNSUPPORTED_REFERENCE':
            day=ctx['profile']['available_days'][0];record['single_sessions']=[{'day':day,'exercise_key':'barbell_bench','purpose':'exact_variant_calibration','evidence_ref':'invented'}]
        if name=='DUPLICATE_DAY':record['session_purposes'].append(deepcopy(record['session_purposes'][0]))
        if name=='PROVIDER_FAILURE':record={'$mock_error':'Recorded synthetic strategy-provider failure.'}
        if name=='MALFORMED_CRITIQUE':row['critique']['load_kg']=200
        if name=='STALE_CRITIQUE':row['critique']['prescription_fingerprint']='0'*64
        if name in ('CRITIQUE_REVISION','BOUNDED_REVISION'):row['critique']=deepcopy(REVISE)
        if name=='BOUNDED_REVISION':
            raw={'version':2,'objective':'hypertrophy','session_purposes':{d:[('upper','lower')[i%2]] for i,d in enumerate(ctx['profile']['available_days'])}}
            row['revision_strategy']=wire(validate(raw,ctx,pool));row['critique_after_revision']=deepcopy(APPROVE)
        row['strategy']=record
    return result


def execute(row):
    from .pipeline import Sandbox
    from .fixtures import strategy_provider,critique_provider
    from experiments.stage6c2.strategy import validate
    context=row['context'];module=default_registry().resolve('hypertrophy');ctx=module.constraints(Request('hypertrophy',context));pool=candidates(ctx)
    constructor=None
    if row['case']=='SEARCH_EXHAUSTION':
        constructor=lambda *a,**kw:{'status':'search_exhausted','solver_called':False,'accepted':False,'conflict':{'kind':'controlled_no_incumbent_fixture','meaning':'Propagation control; no actual solver result claimed.'}}
    elif row.get('cached_constructor'):
        def constructor(*a,**kw):
            old=deepcopy(row['cached_constructor']);old['strategy']=validate(kw['strategy_input'],ctx,pool);old['purposes']=old['selected_structure']['purposes'];old['status']='awaiting_qualitative_review'
            return old
    critic=critique_provider(row['critique'])
    if row.get('critique_after_revision'):
        first=critic.responder;following=critique_provider(row['critique_after_revision']);count=[0]
        def responder(task):
            count[0]+=1;return first(task) if count[0]==1 else following.complete(task)
        critic.responder=responder
    pipeline=Sandbox(strategy_provider(row['strategy']),critic,constructor)
    return pipeline.run(context,synthetic=True,current=row.get('current'),revision_provider=strategy_provider(row['revision_strategy']) if row.get('revision_strategy') else None)
