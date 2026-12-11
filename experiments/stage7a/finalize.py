"""Export new review material and precise source links; no solve or policy edit."""
from collections import Counter
from contextlib import ExitStack
from unittest.mock import patch
from copy import deepcopy
import ast,json,sys,tarfile
from .baseline import ROOT,OUT,save,read,verify,sha
sys.path[:0]=[str(ROOT),str(ROOT/'backend'),str(ROOT/'scripts')]
from .audit import observations
from export_stage6e5 import render

def run():
    verify();dest=OUT/'holdout-reviews';dest.mkdir(exist_ok=False);rows=[]
    def forbidden(*a,**k):raise AssertionError('Final review export forbids SDK/network/DB/solve')
    with ExitStack() as guards:
        for n in ('openai.OpenAI.__init__','socket.socket.connect','socket.socket.connect_ex','sqlite3.connect','experiments.stage6c2.engine.optimise'):guards.enter_context(patch(n,side_effect=forbidden))
        for f in sorted((OUT/'holdout-runs').glob('*.json')):
            r=read(f);c=(r.get('result') or {}).get('construction');record={'id':r['id'],'status':r['status'],'synthetic':True,'review_only':True,'qualified_assessment':None}
            if c and c.get('block'):
                o=observations(c);record.update(observations=o)
                comp=r['compiled']['compiled'];(dest/(r['id']+'.md')).write_text(render(c,r['id']+' complete OFFLINE authored-strategy holdout',comp['authoritative_facts']['availability'],'New synthetic frozen-engine baseline; not AI generation or efficacy evidence'),encoding='utf-8',newline='\n')
            else:record.update(failure=r.get('failure'),construction_outcome=c)
            save(dest/(r['id']+'.json'),record);rows.append(record)
    save(OUT/'holdout-review-summary.json',{'rows':rows,'counts':dict(Counter(r['status'] for r in rows)),'proposed_coaching_policy_implemented':False,'gate':'CLOSED'})
    index=read(OUT/'source-responsibility-index.json')
    index.pop('backend/coaching/resistance/progression.py');index.pop('experiments/stage6e1/schema.py')
    for name in ('backend/coaching/disciplines/hypertrophy_lifecycle.py','backend/coaching/resistance/observations.py',
                 'backend/coaching/resistance/assessment.py','backend/training_review_policy.py','backend/resistance_structure.py',
                 'experiments/stage6e1/wire.py','experiments/stage6d/pipeline.py'):
        p=ROOT/name;tree=ast.parse(p.read_text(encoding='utf-8'));index[name]={'sha256':sha(p.read_bytes()),'functions':{n.name:n.lineno for n in ast.walk(tree) if isinstance(n,(ast.FunctionDef,ast.ClassDef))}}
    save(OUT/'source-responsibility-index-v2.json',index)
    save(OUT/'source-index-clarification.json',{'first_index_unresolved_lookup_names':['backend/coaching/resistance/progression.py','experiments/stage6e1/schema.py'],
         'actual_existing_sources':['backend/coaching/disciplines/hypertrophy_lifecycle.py','experiments/stage6e1/wire.py'],
         'note':'Initial lookup placeholders were not existing files, not evidence that lifecycle/schema are unimplemented. The first index is retained; v2 is the final responsible-code index.'})
    neutral=OUT/'qualified-review';neutral.mkdir()
    classes=['mandatory_constraint_violation','material_coaching_concern','context_dependent_opportunity','legitimate_alternative','insufficient_athlete_evidence','acceptable_characteristic']
    form={'version':'stage7a-qualified-review-draft1','programme_fingerprint':None,'profile_fingerprint':None,'reviewer_name':None,'qualifications':None,
          'experience_scope':None,'conflicts':None,'reviewed_on':None,'independent_constraint_status':None,
          'findings':[],'finding_classes':classes,'preferred_variant':None,'alternative_recommendations':[],
          'uncertainty':None,'unresolved_policy_decisions':[],'professional_assessment_complete':False,'acceptance':None}
    save(neutral/'blank-qualified-review.json',form)
    save(neutral/'blank-disagreement-record.json',{'review_ids':[],'topic':None,'positions':[],'supporting_evidence':[],'decision':None,'adjudicator':None,'resolved':False})
    # Copy existing neutral packets byte-for-byte; keep model/repeat mappings apart.
    original=ROOT/'docs/fixtures/stage6e6-medium-live-2026-12-11/neutral';hashes={}
    for f in original.rglob('*'):
        if f.is_file():
            rel=f.relative_to(original);p=neutral/'preserved-low-medium'/rel;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(f.read_bytes());hashes['low-medium/'+rel.as_posix()]=sha(f.read_bytes())
    save(neutral/'separate-low-medium-mapping.json',read(ROOT/'docs/fixtures/stage6e6-medium-live-2026-12-11/neutral-mapping.json'))
    old=ROOT/'docs/fixtures/stage6c2/neutral-reviewer-packets.tar.gz'
    (neutral/'original-c2-neutral-reviewer-packets.tar.gz').write_bytes(old.read_bytes());hashes['original-c2-neutral-reviewer-packets.tar.gz']=sha(old.read_bytes())
    with tarfile.open(old) as archive:
        names=[m.name for m in archive.getmembers() if m.isfile()]
    save(neutral/'preservation.json',{'sha256':hashes,'original_c2_archive_members':names,'professional_assessments_performed':0})
    verify();print('Exported16holdout outcomes/11full programmes, corrected source index and byte-preserved neutral packets with blank professional forms. No solve/call.')
if __name__=='__main__':run()
