"""Descriptive matched comparisons; changed hashes do not imply better coaching."""
from copy import deepcopy
import hashlib,json
from .manifest import ROOT
from .prescription import context_for
from experiments.stage6c2.engine import build
from experiments.stage6c1.suitability import reduce_candidates
from experiments.stage6d.field_effects import representation
from experiments.stage6d.contracts import fingerprint
from resistance_policy import count_groups

def model_digest(ctx,pool,strategy):
    entries,_=reduce_candidates(pool,ctx,strategy['focus']);m,choices,obj,info=build(ctx,entries,strategy,preparation='sequenced',options='standard');return fingerprint(representation(m,obj))
def effective(s):
    return {'session_purposes':{d:sorted(v) for d,v in s['session_purposes'].items()},'exercise_rankings':s['exercise_rankings'],'preferred_families':sorted(s['preferred_families']),'single_sessions':s['single_sessions']}
def metrics(c):
    block=c.get('block');return {'status':c.get('status'),'minutes':c.get('actual_minutes'),'workload':count_groups(block['weeks'][0]['workouts']) if block else None,'raw_sha256':fingerprint(c['raw']) if c.get('raw') else None,'quality':c.get('quality'),'human_assessment':'not_performed'}
def compare(manifest,slot,result,previous=None):
    baselines=json.loads((ROOT/'docs/fixtures/stage6e/matched-baselines.json').read_text());name=slot.rsplit('-r',1)[0];base=baselines[name];inp,ctx,pool=context_for(manifest,slot)
    if fingerprint(inp)!=fingerprint(base['context']):raise ValueError('Matched baseline athlete changed.')
    c2=base['stage6c2'];d=base['stage6d']
    assert c2['input_sha256']==hashlib.sha256(json.dumps(inp,sort_keys=True).encode()).hexdigest()
    for original in (c2,d['attempts'][0]['construction']):
        attempt=original['attempts'][-1];cfg=manifest.data['solver']
        if attempt['seconds_limit']!=cfg['solver_seconds'] or attempt['node_limit']!=cfg['solver_nodes'] or attempt['model_info']['preparation']!=cfg['preparation'] or attempt['model_info']['option_domain']!=cfg['option_domain']:raise ValueError('Baseline engine configuration differs.')
    rows=[];live=result['strategy'];live_model=model_digest(ctx,pool,live)
    for label,s,c in [('Stage6C.2',c2['strategy'],c2),('Stage6D',d['strategy'],d['candidate'])]+([('previous_repeat',previous['strategy'],previous.get('candidate',{}))] if previous else []):
        rows.append({'baseline':label,'baseline_effective':effective(s),'effective_fields_identical':effective(s)==effective(live),'construction_model_identical':model_digest(ctx,pool,s)==live_model,'baseline_metrics':metrics(c),'same_frozen_athlete':True,'quality_improved':'not_determined; requires assessment of complete programmes, not hashes'})
    return {'slot':slot,'live_effective':effective(live),'live_metrics':metrics(result.get('candidate',result.get('independent_validation',{}))),'comparisons':rows,'human_review_questions':['Do rankings/families suit this athlete rather than arbitrary variety?','Do actual weekly structure, dose, regional coverage, warmups, recovery and duration make practical sense?','Are differences from baseline or repeat justified?','Are unused/metadata-only fields being mistaken for prescription intelligence?']}
