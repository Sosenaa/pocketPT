"""Frozen live evidence vs Stage 6A OFFLINE controls. No paid/network/DB option."""
import argparse
from contextlib import ExitStack
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import sys
import tarfile
from unittest.mock import patch

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'backend'));sys.path.insert(0,str(ROOT))
from coaching.adapters.bootstrap import default_registry
from coaching.adapters.provider import MockProvider
from coaching.contracts import Owner,Request,CoachingError
from coaching.planning import PlanningService
from coaching.disciplines.hypertrophy_allocation import from_raw,information_contract
from coaching.disciplines.hypertrophy_programming import materialise,quality_issues
from coaching_fixture_data import prescription_fixture
from resistance_structure import session_seconds
from scripts.evaluate_coaching_lifecycle import cases,ArtifactRepository


def run():
    archive=ROOT/'docs/fixtures/stage6-live-2026-12-10/exact-live-attempts-and-approval.tar.gz'
    prefix='live-20261210T044017001634/'
    with tarfile.open(archive) as tar:
        original={c:json.load(tar.extractfile(prefix+c+'-r01/attempts.json'))['attempts'] for c in ('H02','H06')}
        old_events=json.load(tar.extractfile(prefix+'H06-r01/events.json'))
    module=default_registry().resolve('hypertrophy');ctx=deepcopy(cases(1,['H06'])[0]['input']);ctx['_lifecycle_enabled']=True
    request=Request('hypertrophy',ctx);constraints=module.constraints(request)
    old_budget=next(e['constraints']['workload_budget'] for e in old_events if e['stage']=='independent_constraints')
    assert old_budget==constraints['workload_budget'],'Targets changed from retained live evidence.'
    roadmap=json.loads(original['H06'][0]['raw_output']);module.validate_roadmap(request,{},constraints,roadmap)
    draft=json.loads(original['H06'][1]['raw_output']);replays=[]
    for kind in ('legacy_raw','same_dose_with_explicit_allocation'):
        supplied=deepcopy(draft)
        if kind!='legacy_raw':supplied['allocation']=from_raw(supplied['workouts'])
        block=materialise(supplied,request,roadmap,constraints)
        try:module.validate_block(request,roadmap,constraints,block)
        except CoachingError as error:
            replays.append({'kind':kind,'accepted':False,'issues':getattr(error,'issues',[str(error)])})
        else:raise AssertionError('Original invalid dose must remain rejected.')
    before=materialise(draft,request,roadmap,constraints)
    captured=[]
    def respond(task):
        captured.append(task)
        if task.name=='coaching_roadmap_v1':return json.loads(original['H06'][0]['raw_output'])
        if task.name=='hypertrophy_prescription_v1':return prescription_fixture(task.payload)
        return {'decision':'approve','assessment':'Offline feasibility control only; not live quality or professional assessment.','issues':[]}
    # Use a temporary artifact repository; copy the resulting complete control
    # into this report. It is never an app account or accepted live programme.
    from tempfile import TemporaryDirectory
    with TemporaryDirectory() as folder:
        control=PlanningService(default_registry(),ArtifactRepository(Path(folder))).propose(Owner(1),'stage6a-control','hypertrophy',
            {'objective':'build_muscle'},ctx,MockProvider(respond))
    assert control['status']=='proposal' and len(captured)==3
    before_opts=original['H06'][1]['synthetic_input'];task=next(t for t in captured if t.name=='hypertrophy_prescription_v1')
    after_opts={'model':'gpt-4o-mini','max_output_tokens':task.max_output_tokens,
        'text':{'format':{'type':'json_schema','name':task.name,'strict':True,'schema':task.schema}},
        'instructions':task.instructions,'input':json.dumps(task.payload,ensure_ascii=False)}
    h02=deepcopy(cases(1,['H02'])[0]['input']);h02_tasks=[]
    frozen_h02=module.propose_roadmap(Request('hypertrophy',h02),{'objective':'build_muscle'},module.constraints(Request('hypertrophy',h02)),
        MockProvider(lambda task:(h02_tasks.append(task),json.loads(original['H02'][0]['raw_output']))[1]))
    return {'method':'OFFLINE replay/control using frozen live outputs, not new live generation or physical outcomes.',
        'paid_calls':0,'frozen_archive_sha256':hashlib.sha256(archive.read_bytes()).hexdigest(),
        'independent_budget_unchanged':True,'h06_rejections':replays,
        'h06_original_calculated_minutes':{s['day_name']:session_seconds(s)/60 for s in before['weeks'][0]['workouts']},
        'h06_original_declared_minutes':{s['day_name']:s['duration_minutes'] for s in before['weeks'][0]['workouts']},
        'h06_original_uniform_working_counts':[sum(t['repeat'] for t in e['targets'] if t['set_type']=='working') for s in before['weeks'][0]['workouts'] for e in s['exercises']],
        'h06_original_output_tokens':original['H06'][1]['usage']['output_tokens'],'h06_output_limit':before_opts['max_output_tokens'],
        'h06_provider_status':original['H06'][1]['provider_status'],
        'h06_fixture_control_not_live':control,'fixture_tasks':len(captured),
        'request_bytes':{'before':len(json.dumps(before_opts,ensure_ascii=False).encode()),'after':len(json.dumps(after_opts,ensure_ascii=False).encode()),
            'measurement':'Exact serialised UTF-8 request bytes, NOT measured new token usage.'},
        'payload_byte_breakdown':{key:len(json.dumps(value,ensure_ascii=False).encode()) for key,value in task.payload.items()},
        'h02':{'original_roadmap':json.loads(original['H02'][0]['raw_output']),
            'information_contract':information_contract(h02),'new_assessment':module.assess(Request('hypertrophy',h02),
                {'parameters':{},'target_date':None}),
            'frozen_response_replay_feasibility':frozen_h02['feasibility'],
            'explanation':'New instructions classify optional calibration explicitly. Replaying old model text does not rewrite it into supported feasibility. Live clarification improvement remains unmeasured.'},
        'new_task_schema':task.schema,'new_task_instructions':task.instructions,'new_task_payload':task.payload,
        'qualified_assessment':'pending','gate_open':False}


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--output',type=Path,required=True);args=parser.parse_args()
    with ExitStack() as guards:
        for target in ('openai.OpenAI.__init__','socket.socket.connect','socket.socket.connect_ex','sqlite3.connect'):
            guards.enter_context(patch(target,side_effect=AssertionError('Offline only; no paid/model/network/database access.')))
        result=run()
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({k:result[k] for k in ('paid_calls','independent_budget_unchanged','fixture_tasks','request_bytes','h06_original_calculated_minutes')}))
