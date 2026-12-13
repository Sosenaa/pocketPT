"""Build the opt-in alpha's static, provider/solver-free frozen policy sources.

Development provenance tool only. The application never reads the research tree.
Copied function bodies remain exact; imports are explicitly narrowed to runtime code.
"""
from pathlib import Path
import ast,hashlib,json
ROOT=Path(__file__).resolve().parents[1]
DEST=ROOT/'backend/coaching/private_alpha'

def run():
    DEST.mkdir(parents=True,exist_ok=True);records=[]
    def select(source,names):
        p=ROOT/source;s=p.read_text(encoding='utf-8');nodes={n.name:n for n in ast.parse(s).body if isinstance(n,(ast.FunctionDef,ast.ClassDef))}
        chunks=[]
        for name in names:
            value=ast.get_source_segment(s,nodes[name]);chunks.append(value)
            records.append({'source':source,'name':name,'source_file_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'body_sha256':hashlib.sha256(value.encode()).hexdigest()})
        return '\n\n'.join(chunks)+'\n'
    def emit(name,header,body):
        (DEST/name).write_text('"""Frozen Stage8.4 dependency; opt-in isolated alpha, no provider or solver."""\n'+header+'\n'+body,encoding='utf-8',newline='\n')
    emit('wire.py','from copy import deepcopy\nimport hashlib,json\n',
        select('experiments/stage6d/contracts.py',['SandboxError','canonical','fingerprint','obj','array','enum','text'])+
        select('experiments/stage6e1/wire.py',['check'])+select('experiments/stage7c1/independent.py',['unpack'])+
        select('experiments/stage7c4/contracts.py',['parse']))
    # These pure modules are retained whole, with research-only import paths replaced.
    for source,name,replacements in [
        ('experiments/stage6c1/focus.py','focus.py',{}),
        ('experiments/stage6c1/suitability.py','suitability.py',{}),
        ('experiments/stage6c2/calibration.py','calibration.py',{}),
        ('experiments/stage7b2/catalogue.py','catalogue.py',{'from experiments.stage6c1.suitability':'from .suitability'}),
        ('experiments/stage6c2/strategy.py','strategy.py',{'from experiments.stage6c1.focus':'from .focus','from .policy import PURPOSES':"PURPOSES=('full','upper','lower','push','pull','regional','restricted','calibration')"})]:
        p=ROOT/source;s=p.read_text(encoding='utf-8')
        for old,new in replacements.items():s=s.replace(old,new)
        emit(name,'',s);records.append({'source':source,'target':name,'source_file_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'import_replacements':replacements})
    emit('materialise.py',"from copy import deepcopy\nfrom types import SimpleNamespace\nfrom .calibration import history,reuse\nfrom . import catalogue\nDAYS=('Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday')\n",
        select('experiments/stage6c/optimizer.py',['warmup_reservation'])+
        '\nbase=SimpleNamespace(DAYS=DAYS,warmup_reservation=warmup_reservation)\n'+
        select('experiments/stage7c1/prescription.py',['raw_from_wire']))
    emit('frozen.py',"from copy import deepcopy\nfrom decimal import Decimal\nfrom math import ceil\nfrom types import FunctionType,SimpleNamespace\nfrom .wire import obj,array,enum,text,fingerprint,parse\nfrom .materialise import raw_from_wire\nfrom exercise_catalogue import BY_KEY\nfrom training_audit import MUSCLES\nfrom resistance_policy import count_groups\nfrom resistance_structure import session_seconds\ncalculations=SimpleNamespace(count_groups=count_groups,session_seconds=session_seconds)\nVERSION='hypertrophy-simplified-experimental-8.1'\nNAME='check_programme_draft'\n",
        select('experiments/stage8/diagnostics.py',['schema','tool','project','validate_structural','assess','check_programme_draft']))
    emit('timing.py','from decimal import Decimal,InvalidOperation\n',select('experiments/stage8/policy.py',['duration']))
    emit('purposes.py',"MAJOR_PUSH={'horizontal_push','vertical_push'}\nMAJOR_PULL={'horizontal_pull','vertical_pull'}\nKNEE={'squat','knee_extension'}\nPOSTERIOR={'hinge','knee_flexion','hip_extension'}\nMAJOR_LOWER={'squat','hinge','hip_extension'}\n",select('experiments/stage6c2/policy.py',['purpose_requirements']))
    emit('screening_contract.py','from copy import deepcopy\nfrom coaching.disciplines.hypertrophy_readiness import readiness_concern\n',select('experiments/stage7c4/contracts.py',['screening']))
    (DEST/'__init__.py').write_text('"""Off-by-default private alpha. Never registered as a public coaching engine."""\n',encoding='utf-8',newline='\n')
    script=ast.parse((ROOT/'scripts/stage83_binding.py').read_text(encoding='utf-8'))
    brief=next(ast.literal_eval(n.value) for n in script.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='BRIEF' for t in n.targets))
    (DEST/'coaching_brief.txt').write_text(brief,encoding='utf-8',newline='\n')
    inventory={'version':'stage9.frozen-stage84.1','policy':'hypertrophy-simplified-experimental-8.1','records':records,
        'runtime_sha256':{name:hashlib.sha256((DEST/name).read_bytes()).hexdigest() for name in
            ('wire.py','focus.py','suitability.py','calibration.py','catalogue.py','strategy.py','materialise.py','frozen.py',
             'timing.py','purposes.py','screening_contract.py','__init__.py','coaching_brief.txt')},
        'application_imports_research_tree':False,'solver_dependency':False,'provider_calls':False}
    (DEST/'frozen_provenance.json').write_text(json.dumps(inventory,indent=2)+'\n',encoding='utf-8',newline='\n')
    print('Static frozen policy generated; no application activation or provider calls.')

if __name__=='__main__':run()
