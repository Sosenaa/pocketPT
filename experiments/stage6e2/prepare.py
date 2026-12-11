"""Freeze two independent Luna scopes and analyse authored response bytes OFFLINE."""
from copy import deepcopy
from pathlib import Path
import argparse,hashlib,json,inspect,platform
from .schedule import plan,frozen_contract
from .manifest import Manifest,implementation,approval_template,environment
from .config import MODEL,OUTPUT_LIMITS,CAP_NANO,RATES_NANO,reservation,options
from experiments.stage6e1.fixtures import contexts,authored
from experiments.stage6e1.domain import ROOT,verify_baseline
from experiments.stage6e1.compiler import compile_strategy
from experiments.stage6d.contracts import fingerprint,canonical

PUBLIC_PREFLIGHT={'reviewed_on':'2026-12-11','model':'gpt-6-luna','public_listing':'Latest; focused high-volume model','account_access_verified':False,'responses_listed':True,'structured_outputs_listed':True,'reasoning_efforts':['none','low','medium','high','xhigh','max'],'context_limit':1050000,'max_output':128000,'standard_rates_nano':RATES_NANO,'long_input_threshold':272000,'long_input_multiplier':2,'long_output_multiplier':1.5,'regional_premium':0.1,'sdk_request_fields_checked':True,'remote_schema_acceptance':False,'sources':['https://developers.openai.com/api/docs/models/gpt-6-luna','https://developers.openai.com/api/docs/guides/reasoning','https://developers.openai.com/api/reference/resources/responses/methods/create','https://developers.openai.com/api/docs/guides/structured-outputs','https://developers.openai.com/api/docs/deprecations']}

def protected():
    result=deepcopy(verify_baseline()['sha256'])
    for folder in ('experiments/stage6e1','docs/fixtures/stage6e1'):
        for p in (ROOT/folder).iterdir():
            if p.is_file():result[p.relative_to(ROOT).as_posix()]=hashlib.sha256(p.read_bytes()).hexdigest()
    return result

def build(effort):
    rows=[]
    for name in ('BALANCED','LOWER','REGIONAL','BEGINNER'):
        ctx=contexts()[name];schedule=frozen_contract(ctx);p=plan(ctx,schedule)
        assert p['projected_input']==ctx,'Four frozen profiles must be byte-equivalent projections; no baseline input changes.'
        for repeat in (1,2):
            request=options(p,effort);rows.append({'slot':name+'-r'+str(repeat),'athlete':ctx,'athlete_sha256':fingerprint(ctx),'schedule':schedule,'prepared_request':request,'request_sha256':fingerprint(request)})
    return {'version':1,'scope':'stage6e2-luna-'+effort+'-v1','model':MODEL,'effort':effort,'output_limit':OUTPUT_LIMITS[effort],'reservation_nano':reservation(effort),'proposed_cap_nano':CAP_NANO,'rates_nano':RATES_NANO,'paid_approval_granted':False,'implementation_sha256':implementation(),'environment':environment(),'protected_source_sha256':protected(),'public_preflight':deepcopy(PUBLIC_PREFLIGHT),'constructor_config':{'seconds':12,'nodes':1000,'preparation':'sequenced','options':'standard'},'requests':rows}

def sizes():
    rows=[]
    for name in ('BALANCED','LOWER','REGIONAL','BEGINNER'):
        p=plan(contexts()[name],frozen_contract(contexts()[name]));d=p['domain'];basic=authored(d);rich=deepcopy(basic)
        rich['exercise_preferences']=[{'option_id':k,'rank':3} for k in d.exercise_options]
        rich['preferred_families']=list(d.families);rich['weekly_rationale']='w'*400;rich['preference_rationale']='p'*300
        for v in rich['sessions'].values():v['rationale']='s'*200
        if 'review_requests' in rich:rich['review_requests']=[{'category':c,'rationale':'r'*240} for c in d.review_categories]
        compile_strategy(d,basic);compile_strategy(d,rich)
        rows.append({'profile':name,'authored_compact_bytes':len(canonical(basic).encode()),'authored_all_options_max_rationale_bytes':len(canonical(rich).encode()),'rank_count':len(rich['exercise_preferences']),'model_tokens':None,'hidden_reasoning_tokens':None,'low_request_bytes':len(canonical(options(p,'low')).encode()),'medium_request_bytes':len(canonical(options(p,'medium')).encode()),'synthetic_responses':{'compact':basic,'rich':rich}})
    return {'method':'Exact UTF-8 byte measurement, not tokenizer counts. Authored rich examples test legal interface extent, not good coaching. Hidden reasoning is unobservable offline.','proposed_limits':OUTPUT_LIMITS,'reason':'Equal25k total reasoning+visible output caps isolate effort; follows documented initial experimental buffer rather than900-token inherited mini limit. Cap is not usage target.','rows':rows}

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--out',type=Path,required=True);a=parser.parse_args();a.out.mkdir(parents=True,exist_ok=False)
    def save(n,v):(a.out/n).write_text(json.dumps(v,indent=2)+'\n',encoding='utf-8',newline='\n')
    from openai.resources.responses import Responses
    required={'reasoning','max_output_tokens','text','service_tier','store','tools','tool_choice'};assert required<=set(inspect.signature(Responses.create).parameters)
    for effort in ('low','medium'):
        m=Manifest(build(effort));save(effort+'-manifest.json',m.data);save(effort+'-approval.UNGRANTED.json',approval_template(m))
    save('output-size-analysis.json',sizes());save('public-preflight.json',PUBLIC_PREFLIGHT)
    from importlib.metadata import version
    save('local-preflight.json',{'python':platform.python_version(),'sdk':version('openai'),'scipy':version('scipy'),'numpy':version('numpy'),'sdk_signature_fields':sorted(required),'sdk_constructed':False,'key_read':False,'paid_requests':0,'implementation_sha256':implementation()})
    print('Two independent ungranted scopes frozen;16 maximum initial requests; zero provider/client calls.')

if __name__=='__main__':main()
