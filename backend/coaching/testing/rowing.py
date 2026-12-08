"""TEST ONLY: exercise the shared lifecycle, not validated rowing methodology.

No imports from resistance/hypertrophy specialists, SQL, HTTP or provider SDKs.
Ordinary production bootstrap never registers this module.
"""
from copy import deepcopy
import math
from ..contracts import Manifest,CoachingError,ProviderTask
from ..planning import object_schema,text_schema
from ..roadmaps import ROADMAP,validate_roadmap

WEEKDAYS=('Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday')


def rowing_roadmap_fixture(horizon=3):
    """Explicit deterministic example; neither an AI response nor coach approval."""
    return {'feasibility':'supported','assessment':'Use a short repeatable indoor practice baseline before considering any increased demand.',
        'questions':[],'assumptions':['The comfortable duration is self-reported; actual distance and pace are unknown.'],
        'phases':[{'id':'establish','purpose':'Establish comfortable indoor rowing and record comparable actual duration and distance.',
            'entry_criteria':['Confirm suitable ergometer access and a comfortable reported duration.'],
            'exit_criteria':['Review recorded bouts and reported recovery before any progression.'],
            'milestones':['Record actual duration, optional measured distance and recovery for repeated bouts.'],
            'horizon_weeks':horizon,'horizon_reason':'A short repeatable practice period checks the self-reported baseline without inventing event readiness.'},
            {'id':'develop','purpose':'Continue comfortable indoor practice after reviewing measured bouts and recovery.',
             'entry_criteria':['Review comparable actual bouts before defining further demand.'],
             'exit_criteria':['Review adherence, comparable duration and recovery before another phase.'],
             'milestones':['Compare actual duration and measured distance without inferring capacity.'],
             'horizon_weeks':3,'horizon_reason':'This future practice window remains provisional until the evidence review.'}]}


class TestRowing:
    manifest=Manifest('test-rowing','fixture-2',('comfortable_indoor_rowing',),('timed.distance.v1','legacy.targets'),
        {'type':'object','required':['erg_available','comfortable_seconds'],
         'properties':{'erg_available':{'type':'boolean'},
            'comfortable_seconds':{'type':'integer','minimum':60,'maximum':3600,'unit':'s'},
            'comfortable_distance_m':{'type':'number','minimum':1,'maximum':30000,'unit':'m'}}},
        'test-fixture-not-coaching-evidence-1')

    def read_history(self,payload):return deepcopy(payload)

    def assess(self,request,goal):
        if goal['target_date'] or goal['parameters']:
            return {'status':'needs_information','assessment':'This test module supports only an ongoing indoor practice objective.',
                'questions':['Choose ongoing comfortable indoor rowing without an event target for this acceptance test.']}
        if not request.context['discipline_assessment']['erg_available']:
            return {'status':'needs_information','assessment':'The stated activity needs confirmed suitable ergometer access.',
                'questions':['Can you confirm access to a suitable indoor rowing ergometer?']}
        return {'status':'ready','baseline_status':'self_report','assessment':'Use the reported comfortable duration without inferring pace, FTP or physical capacity.'}

    def constraints(self,request):
        assessment=request.context['discipline_assessment']; p=request.context['profile']
        return {'max_session_seconds':min(assessment['comfortable_seconds'],p['session_minutes']*60),
                'max_distance_m':assessment.get('comfortable_distance_m'),
                'available_days':list(p['available_days']),
                'provenance':'test-only engineering ceiling from reported baseline and available time; no efficacy claim'}

    def propose_roadmap(self,request,goal,constraints,provider):
        return provider.complete(ProviderTask('test_rowing_roadmap_v1',
            'Offline acceptance fixture only. Create a short justified ongoing practice roadmap with provisional future phases; no automatic progression.',
            {'goal':goal,'assessment':request.context['discipline_assessment'],'constraints':constraints},ROADMAP,900))

    def validate_roadmap(self,request,goal,constraints,roadmap):return validate_roadmap(roadmap)

    def propose_block(self,request,roadmap,constraints,provider,draft=None,issues=None):
        schema=object_schema({'seconds':{'type':'integer','minimum':60,'maximum':constraints['max_session_seconds']},
            'distance_m':{'type':['number','null'],'minimum':1},'effort':text_schema(10,200)})
        raw=provider.complete(ProviderTask('test_rowing_block_v1','Offline contract fixture. Unknown distance remains null; do not infer pace.',
            {'constraints':constraints,'roadmap':roadmap,'corrections_required':issues or []},schema,300))
        if not isinstance(raw,dict) or set(raw)!=set(schema['properties']):
            raise CoachingError('invalid_block','Invalid test timed/distance prescription.')
        rows=[]
        for day in WEEKDAYS:
            active=day in constraints['available_days']
            target={'repeat':1,'reps_min':None,'reps_max':None,'load_kg':None,'seconds':raw['seconds'],
                'distance_m':raw['distance_m'],'rest_seconds':0,'effort':raw['effort'],'set_type':'working'}
            rows.append({'day_name':day,'focus':'Comfortable indoor rowing' if active else 'Rest',
                'duration_minutes':math.ceil(raw['seconds']/60) if active else 0,'session_type':'training' if active else 'rest',
                'optional':False,'exercises':[{'exercise_key':'test_indoor_row','name':'Indoor rowing ergometer','kind':'other',
                    'instructions':'Test fixture: record actual time and distance; this is not validated rowing advice.',
                    'optional':False,'targets':[target],
                    'typed_prescription':{'schema':'timed.distance','version':1,'duration_s':raw['seconds'],
                                          'distance_m':raw['distance_m'],'effort':raw['effort']}}] if active else []})
        return {'decision':'programme','plan_name':'TEST ONLY indoor rowing','assessment':'A disposable programme for proving extension contracts, not a professional rowing prescription.',
            'questions':[],'weeks':[{'week':i+1,'intent':'Repeat the baseline fixture until evidence-based review; no automatic increase.',
                'workouts':deepcopy(rows)} for i in range(roadmap['phases'][0]['horizon_weeks'])]}

    def validate_block(self,request,roadmap,constraints,block):
        # Shared legacy projection validates finite units, days and time; specialist
        # policy adds its baseline ceiling without changing any core sport switch.
        import training_coach
        training_coach.validate_programme(block,{**request.context,'_block_horizon_weeks':roadmap['phases'][0]['horizon_weeks']})
        for week in block['weeks']:
            for session in week['workouts']:
                for e in session['exercises']:
                    for t in e['targets']:
                        if e['kind']!='other' or e['exercise_key']!='test_indoor_row' or t['repeat']!=1 or t['seconds']>constraints['max_session_seconds']:
                            raise CoachingError('validation_failed','The test prescription exceeds its own baseline ceiling or identity.')
                        distance=t['distance_m']
                        if distance is not None and (constraints['max_distance_m'] is None or distance>constraints['max_distance_m']):
                            raise CoachingError('validation_failed','Unknown distance cannot become an invented target.')

    def review_block(self,request,roadmap,constraints,block,provider):
        # Independent deterministic acceptance review. No simulated AI judgement.
        self.validate_block(request,roadmap,constraints,block)
        return {'decision':'approve','assessment':'Offline contract review only, with no assertion of professional rowing quality.','issues':[]}

    def calculate_metrics(self,request):
        rows=[s for r in request.context.get('recent_results',[]) if
            r.get('prescription',{}).get('exercise_key')=='test_indoor_row' for s in r.get('sets',[]) if s.get('completed')]
        seconds=[s['seconds'] for s in rows if s.get('seconds') is not None]
        distances=[s['distance_m'] for s in rows if s.get('distance_m') is not None]
        return {'duration_s':sum(seconds) if seconds else None,'distance_m':sum(distances) if distances else None,
            'completed_bouts':len(rows),'provenance':'recorded completed actuals; no estimated pace, calories or capacity'}

    def review_performance(self,request,current,feedback,provider):
        metrics=self.calculate_metrics(request)
        if 'pain' in feedback.lower():
            return {'status':'needs_information','assessment':'Assess the reported symptom before changing this test programme.',
                'questions':['Has the new reported symptom been assessed by an appropriate professional?'],'changes':[], 'observations':metrics}
        if metrics['completed_bouts'] and ('harder' in feedback.lower() or any(c.get('recovery')=='poor' for c in request.context.get('checkins',[]))):
            if len(current['roadmap']['phases'])<2:
                return {'status':'needs_information','assessment':'Review the reported concern before defining another phase.',
                    'questions':['What changed in recovery or activity access?'],'changes':[],'observations':metrics}
            revised=deepcopy(current['roadmap']); future=revised['phases'][1]
            future.update(purpose='Reassess the reported recovery concern before further development.',horizon_weeks=1,
                horizon_reason=f"Review sooner after {metrics['completed_bouts']} recorded bout(s) and the reported recovery concern; do not increase current dose.")
            return {'status':'revision_proposal','assessment':'Review the provisional future phase sooner; retain the current prescription.',
                'questions':[],'changes':[{'phase_id':future['id'],'reason':future['horizon_reason']}],
                'proposed_roadmap':revised,'observations':metrics}
        return {'status':'hold','assessment':'Keep the existing prescription; no earned progression is demonstrated.',
                'questions':[],'changes':[],'observations':metrics}
