"""Authored mock transcripts, explicitly separate from future live results."""
from contextlib import ExitStack
from unittest.mock import patch
from .policy import ROOT,OUT,cases,read,save,preserve
from .protocol import demonstrate,RecordedTransport
from .tests import authored
from experiments.stage7c4.test_tools import call_response,final_response
from experiments.stage7b2.evaluate import guard

def readable(a,r):
    w=r['final_result']['wire'];m=r['final_result'].get('measurements',{})
    lines=['# '+a.id+' — AUTHORED OFFLINE FIXTURE','',
        'Not fresh AI output, coaching approval or physiological evidence. Retained A choices were explicitly authored into the new research contract solely to test the mechanics.',
        '',w['assessment'],'','Screening incomplete; all loads unknown; accepted=false. Retained current-roadmap context is provided separately; this is one research week, not a new fixed four-week plan.']
    for day,s in w['sessions'].items():
        lines+=['','## '+day+' — '+s['purpose'],'',s['reason'],'',f"Calculated {m['sessions'][day]['calculated_seconds']}seconds; preferred {a.times[day]['preferred_minutes']}minutes; maximum {a.times[day]['maximum_seconds']}seconds.",
            '','| Exercise, in submitted order | Working prescription | Derived ramp sets |','| --- | --- | --- |']
        for i,e in enumerate(s['exercises']):
            prep=next(p for p in r['final_result']['preparation'] if p['day']==day and p['order']==i)
            work='; '.join(f"{t['repeat']}x{t['reps_min']}–{t['reps_max']}, RIR{t['rir']}, rest{t['rest_seconds']}s" for t in e['working'])
            lines.append(f"| {e['exercise_key']} | {work} | {prep['actual_ramp_sets']}x5, RIR5/rest60s |")
        lines+=['']+['- '+e['exercise_key']+': '+e['reason'] for e in s['exercises']]
    lines+=['','All complete direct/supporting/group/region ledgers, warmups, diagnostics and two recorded request/response bodies are in the accompanying JSON. Actual reps/load/effort/technique/recovery must support later changes; missing evidence means hold.']
    return '\n'.join(lines)+'\n'

def run():
    preserve();summary=[]
    with ExitStack() as g:
        guard(g);g.enter_context(patch('scipy.optimize.milp',side_effect=AssertionError('No optimiser')))
        for a in cases():
            w=authored(a);r=demonstrate(a,RecordedTransport([call_response(w,'low'),final_response(w,'low')]))
            save(OUT/'authored-mocks'/(a.id+'.json'),r)
            p=OUT/'authored-mocks'/(a.id+'.md');p.write_text(readable(a,r),encoding='utf-8')
            summary.append({'profile':a.id,'status':r['final_result']['status'],'kind':'AUTHORED MOCK, not model quality','paid_calls':0,'accepted':False})
    save(OUT/'authored-mocks/summary.json',summary);preserve();print(summary)

if __name__=='__main__':run()
