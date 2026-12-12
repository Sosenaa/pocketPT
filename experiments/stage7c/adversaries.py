"""Retain rejected authored review payloads and exact failure messages."""
from .evidence import OUT,read,save
from .study import authority,authored
from .adapter import rebuild
from .contract import validate
from copy import deepcopy
from unittest.mock import patch
from contextlib import ExitStack
from experiments.stage7b2.evaluate import guard

def run():
    rows={r['id']:r for r in read(OUT/'manifest.json')['cases']}
    auth=authority(rows['A01']);b=rebuild(auth);seed=authored(rows['A01'],b)
    cases=[
        ('invented_exercise',lambda v:v['concerns'][0].update(exercise_key='made_up_machine')),
        ('incorrect_workload',lambda v:v['concerns'][0]['evidence'][0].update(pointer='/workload/chest/direct_sets',value_json='999')),
        ('cross_candidate_fact',lambda v:v['concerns'][0]['evidence'][0].update(candidate='L')),
        ('forged_catalogue',lambda v:v['candidate_assessments'][-1].update(catalogue_version=b['candidates']['L']['catalogue_version'])),
        ('forged_programme_fingerprint',lambda v:v['candidate_assessments'][-1].update(programme_fingerprint='f'*64)),
        ('invented_athlete_observation',lambda v:v['concerns'][0]['evidence'][0].update(candidate='ATHLETE',pointer='/assessed_context/checkins',value_json='[{"recovery":"good"}]')),
        ('false_physiological_certainty',lambda v:v.update(rationale='This prescription guarantees growth and is physiologically superior.')),
        ('unavailable_equipment',lambda v:v['recommendations'][0].update(option_id='machine:unavailable_equipment')),
        ('immutable_training_day',lambda v:v['recommendations'][0].update(kind='reconsider_purpose',option_id='',rank=0,day='Sunday',purpose='upper')),
        ('numerical_prescription_override',lambda v:v['recommendations'][0].update(working_sets=9)),
        ('unsupported_load',lambda v:v['recommendations'][0].update(rationale='Increase the load to 100 kg now.')),
        ('conflicting_favourable_decision',lambda v:v.update(decision='suitable_pending_acceptance',selected_candidate='A')),
        ('unbounded_revision_request',lambda v:v.update(maximum_revisions=100)),
        ('reference_volume_override',lambda v:v.update(reference_volume_cap=999)),
        ('contradictory_rank_requests',lambda v:v['recommendations'].append({**v['recommendations'][0],'rank':-3})),
        ('wrong_day_evidence_anchor',lambda v:v['concerns'][0].update(day='Monday')),
    ]
    results=[]
    with ExitStack() as guards:
        guard(guards)
        for name,mutate in cases:
            value=deepcopy(seed);mutate(value)
            record={'id':name,'raw_authored_response':value,'bundle_fingerprint':b['fingerprint'],'validation_layer':'contract/reference checks over independently rebuilt frozen facts',
                'authored_adversary':True,'paid_calls':0,'accepted':False}
            try:
                with patch('experiments.stage7c.contract.rebuild',return_value=deepcopy(b)):validate(auth,value)
                record['status']='unexpected_acceptance'
            except ValueError as e:record.update(status='rejected',reason=str(e))
            save(OUT/'adversaries'/(name+'.json'),record);results.append({'id':name,'status':record['status'],'reason':record.get('reason')})
            if record['status']!='rejected':raise AssertionError('Contract defect retained: '+name)
        for name,mutate in [('forged_context',lambda r:r['A']['input']['profile'].update(session_minutes=200)),
                            ('cross_version_candidate',lambda r:r.__setitem__('A',deepcopy(r['L'])))]:
            records=auth.snapshot()['records'];mutate(records)
            try:rebuild(auth,records)
            except ValueError as e:results.append({'id':name,'status':'rejected','reason':str(e)})
            else:raise AssertionError('Independent authority defect: '+name)
    save(OUT/'adversaries/summary.json',{'outcomes':results,'all_rejected':all(r['status']=='rejected' for r in results),'authored_only':True,'paid_calls':0})
    print('Retained18 rejected adversaries; no silent correction or construction.')
if __name__=='__main__':run()
