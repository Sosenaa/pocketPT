"""Read-only complete A/B/C export and neutral fixture-pair review packets."""
from .evidence import ROOT,OUT,C,read,save,sha,verify
from .authority import Authority
from .independent import assess
from .pilot import request
from copy import deepcopy
from contextlib import ExitStack
from experiments.stage7b2.evaluate import guard
from unittest.mock import patch
from experiments.stage6d.contracts import fingerprint,canonical
import shutil

def text(p,v):
    p.parent.mkdir(parents=True,exist_ok=True)
    with p.open('x',encoding='utf-8',newline='\n') as f:f.write(v)
def render(r,title):
    from export_stage6e5 import render as legacy_render
    c={**r,'quality':r['contextual_findings'],'warmup_plan':r['preparation']}
    return legacy_render(c,title,{},'Synthetic matched-domain prescription; no qualified or real-world approval')
def run():
    verify();summary=[];mapping={};measure=[]
    with ExitStack() as g:
        guard(g);g.enter_context(patch('scipy.optimize.milp',side_effect=AssertionError('Export cannot solve')))
        for n,row in enumerate(read(OUT/'cohort.json')['profiles'],1):
            a=Authority(row['input'],row['schedule'],row['reference']);A=read(OUT/'A'/(row['id']+'.json'));B=read(OUT/'B-final'/(row['id']+'.json'));b=B['initial']['assessment']
            # Fresh A is also a valid before reference for B. Assert v2 remains the same.
            cap=min(row['reference']['cap'],A['benchmark_assessment']['working_sets']);assert cap==row['reference']['cap']
            reread=assess(a,B['initial']['raw_response']);assert fingerprint(reread)==fingerprint(b)
            c_valid=read(OUT/'C-final'/(row['id']+'-valid.json'));c_correct=read(OUT/'C-final'/(row['id']+'-corrected.json'));c_failed=read(OUT/'C-final'/(row['id']+'-failed.json'))
            initial=read(OUT/'B-final'/(row['id']+'-rejected.json'))['initial'];failedinitial=read(OUT/'B-final'/(row['id']+'-failed-initial.json'))['initial']
            assert c_correct['exact_initial_B_response']==initial['raw_response'] and c_failed['exact_initial_B_response']==failedinitial['raw_response']
            full={'profile':row['id'],'A':A,'B':B,'C_valid':c_valid,'C_correction':c_correct,'C_failed':c_failed,
                'fairness':'B/C proposals are authored transport controls derived from A. No live model/architecture quality comparison is established.',
                'C_valid_is_B_alias':True,'fresh_A_in_v2_reference_minimum':cap}
            save(OUT/'review'/(row['id']+'-complete-comparison.json'),full)
            for label,value in [('A',A['benchmark_assessment']),('B',b),('C-corrected',c_correct['revision']['assessment'])]:
                text(OUT/'review/programmes'/(row['id']+'-'+label+'.md'),render(value,row['id']+' '+label))
            # Four new benchmark-fixture pairs, distinct from seven retained earlier packets.
            tag='F'+str(n).zfill(2);order=['A','B'] if n%2 else ['B','A'];mapping[tag]=dict(zip(('X','Y'),order));folder=OUT/'review/neutral'/tag
            save(folder/'athlete.json',{'synthetic':True,'input':row['input'],'schedule':row['schedule'],'authoritative_requirements':a.payload()['requirements']})
            for label,source in zip(('X','Y'),order):
                value=A['benchmark_assessment'] if source=='A' else b
                save(folder/(label+'.json'),{'complete_programme':value['block'],'roadmap':value['roadmap'],'calibration':value['calibration'],
                    'workload':value['workload'],'diagnostics':value['diagnostics'],'professional_review':None,'accepted':False})
                text(folder/(label+'.md'),render(value,'Neutral fixture candidate '+label))
            save(folder/'qualified-review-blank.json',{'reviewer':None,'qualifications':None,'conflicts':None,'findings':[],'preferred':None,
                'no_clear_preference':None,'all_unsuitable':None,'uncertainty':None,'professional_assessment_complete':False})
            wire=B['initial']['raw_response']
            for effort in ('low','medium'):
                o,m=request(a,effort);saved=read(OUT/'pilot'/(row['id']+'-'+effort+'-initial.json'))
                assert m['request_sha256']==saved['measurement']['request_sha256']
                m.update(profile=row['id'],effort=effort,authored_response_bytes=len(canonical(wire).encode()),
                    authored_characters_divided_by_four_estimate=len(canonical(wire))/4,actual_billable_tokens=None,actual_reasoning_tokens=None)
                measure.append(m)
            summary.append({'profile':row['id'],'cap':cap,'fresh_A_status':A['benchmark_assessment']['status'],'authored_B_status':b['status'],
                'C_no_revision':c_valid['status'],'C_corrected':c_correct['status'],'C_failed':c_failed['status'],
                'actual_A_solver_status':A['construction']['attempt']['status'],'A_constructor_seconds':A['construction']['runtime_seconds'],
                'A_order':{d:[e['exercise_key'] for e in s['exercises']] for d,s in A['benchmark_assessment']['raw']['workouts'].items()},
                'B_order':{d:[e['exercise_key'] for e in s['exercises']] for d,s in b['raw']['workouts'].items()},
                'workload_equal':A['benchmark_assessment']['workload']==b['workload'],'A_minutes':A['benchmark_assessment']['actual_minutes'],
                'B_minutes':b['actual_minutes'],'architecture_winner':None,'professional_review':None,'paid_calls':0})
        old=C/'review/neutral';dst=OUT/'review/retained-seven';shutil.copytree(old,dst)
        hashes={p.relative_to(old).as_posix():sha(p.read_bytes()) for p in old.rglob('*') if p.is_file()}
        assert all(sha((dst/n).read_bytes())==h for n,h in hashes.items())
        save(OUT/'review/retained-seven-sha256.json',hashes)
    save(OUT/'review/summary.json',summary);save(OUT/'review/neutral-mapping-SEPARATE.json',mapping);save(OUT/'pilot/complete-measurements.json',measure)
    verify();print('Full A/B/C examples, four neutral fixture pairs and original seven packets retained; no winner or professional review.')
if __name__=='__main__':run()
