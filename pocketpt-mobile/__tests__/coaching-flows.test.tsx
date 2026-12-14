import React from 'react';
import {Alert} from 'react-native';
import {act,fireEvent,render,screen,waitFor} from '@testing-library/react-native';
import HypertrophyCoachScreen from '../src/HypertrophyCoachScreen';
import {ExerciseSets,initialSets,serializeSets} from '../src/ExerciseSets';
import {coachingApi} from '../src/coachingApi';
import type {CoachingAssessment,CoachingCandidate,CoachingJob,CoachingPlan,CoachingStatus} from '../src/coachingTypes';
import type {Exercise,LoggedSet} from '../src/types';

jest.mock('../src/coachingApi',()=>({coachingApi:jest.fn()}));
jest.mock('../src/session',()=>({useSession:()=>({member:{id:1,username:'fixture-owner'}})}));
jest.mock('expo-font',()=>({useFonts:()=>[true,null]}));
jest.mock('expo-crypto',()=>({randomUUID:()=>`synthetic-${Math.random()}`}));
jest.mock('@expo/vector-icons/Ionicons',()=> 'Icon');
jest.mock('../src/ProfessorProgress',()=>({ProfessorProgress:()=>null}));
jest.mock('../src/MuscleMap',()=>({MuscleMap:()=>null}));
jest.mock('@react-native-community/datetimepicker',()=>function Picker(props:unknown){return require('react').createElement(require('react-native').View,{...props as object,testID:'coaching-date-picker'});});
jest.mock('react-native-safe-area-context',()=>jest.requireActual('react-native-safe-area-context/jest/mock').default);

const target={repeat:1,reps_min:8,reps_max:10,load_kg:null,seconds:null,distance_m:null,rest_seconds:90,effort:'',rir:2,set_type:'working' as const};
const exercise:Exercise={exercise_id:11,name:'Synthetic bench',sets:'1',reps:'8-10',prescription:{kind:'resistance',instructions:'Authored UI fixture only.',alpha_policy:'pocketpt.private-alpha.stage84.v1',measurement_unit:'kg_total',exercise_key:'barbell_bench',targets:[{...target,set_type:'warmup'},target]}};
const roadmap={assessment:'Authored synthetic UI roadmap, not a suitability or professional assessment.',phases:[{id:'entry',purpose:'Synthetic application entry',horizon_weeks:2,exit_criteria:['Individual review before progressing'],milestones:['Record comparable actual results']}]};
let status:CoachingStatus,job:CoachingJob|null,candidate:CoachingCandidate,plan:CoachingPlan|null,saved:LoggedSet[],requests:{path:string;method:string;body:any}[];
beforeEach(()=>{
  jest.clearAllMocks();saved=[];requests=[];job=null;plan=null;
  status={today:'2026-12-14',enabled:true,synthetic:true,generation_enabled:true,acceptance_allowed:true,state:{revision:0,assessment_id:null,screen_id:null,active_candidate:null},assessment:null,screening:null,candidates:[]};
  candidate={id:1,digest:'synthetic-digest',status:'validated_pending_human_review',bundle:{roadmap,units:{barbell_bench:'kg_total'}},validation:{status:'valid_awaiting_qualitative_review',mandatory_failures:[],block:{weeks:[{workouts:[{day_name:'Monday',focus:'Synthetic upper',duration_minutes:30,exercises:[{name:'Synthetic bench',exercise_key:'barbell_bench',typed_prescription:{sets:[{set_type:'working',repeat:1,reps_min:8,reps_max:10,rir:2,rest_seconds:90}]}}]}]}]}}};
  jest.spyOn(Alert,'alert').mockImplementation((_,__,buttons)=>{buttons?.find(b=>b.text==='Confirm')?.onPress?.();});
  jest.mocked(coachingApi).mockImplementation(async(path,method='GET',body?:unknown)=>{
    requests.push({path,method,body});const b=body as any;

    if(path==='status')return {...status,state:{...status.state}} as any;
    if(path==='onboarding-defaults')return {body_details:null,profile:null} as any;
    if(path==='plan')return {plan} as any;
    if(path==='generations')return {jobs:job?[job]:[]} as any;
    if(path==='manual-review')return {reason:'Incomplete observations hold progression.',action:'hold',incomplete_performance_evidence:true,logs:[],reports:[]} as any;
    if(path==='assessment'){status.assessment=b.assessment as CoachingAssessment;status.state.assessment_id=1;status.state.revision++;return status as any;}
    if(path==='screening'){status.screening={...b.screening,status:'completed_no_reported_concerns'};status.state.screen_id=1;status.state.revision++;return status as any;}
    if(path==='generate'){job={id:'synthetic-job',request_key:b.request_key,status:'awaiting_authorisation',phase:'prepared',candidate_id:null,error:null,max_total_nano:1794375000,approval:null};return job as any;}
    if(path==='generations/synthetic-job/authorize'){job={...job!,approval:{status:'granted',cap_nano:1794375000,expires_at:9999999999}};return job as any;}
    if(path==='generations'){return {jobs:job?[job]:[]} as any;}
    if(path==='generations/synthetic-job/start'){job={...job!,status:'awaiting_review',phase:'complete',candidate_id:1,result:{roadmap}};status.candidates=[{id:1,status:'validated_pending_human_review',plan_id:null}];return job as any;}
    if(path==='candidates/1')return candidate as any;
    if(path==='candidates/1/review'){candidate={...candidate,status:'reviewed_pending_acceptance'};return candidate as any;}
    if(path==='candidates/1/accept'){status.today='2026-12-21';plan={plan_id:1,candidate_id:1,active:true,name:'Synthetic reviewed programme',roadmap,workouts:[{id:1,day_name:'Monday',date:'2026-12-21',focus:'Synthetic upper',duration:'30 Min',exercises:[exercise]}]};status.state.active_candidate=1;status.candidates=[{id:1,status:'accepted',plan_id:1}];return status as any;}
    if(path==='exercises/11/sets')saved=b.sets;
    if(path.startsWith('diary?') || path==='exercises/11/sets')return {date:'2026-12-21',workout_id:1,previous_sets:{},completions:saved.length?[{exercise_id:11,sets:saved,revision:1,is_complete:true}]:[],completed_workout_ids:[],workout_totals:{completed_sets:saved.filter(s=>s.completed).length},day_totals:{},latest_logs:{}} as any;
    if(path==='observations')return {id:1} as any;
    if(path==='pause'){status.enabled=false;return {enabled:false} as any;}
    throw new Error(`Unexpected synthetic UI call ${method} ${path}`);
  });
});
async function click(name:string){const button=await screen.findByRole('button',{name});await act(async()=>{fireEvent.press(button);await Promise.resolve();});}

test('PocketPT account session completes blank assessment -> readiness -> reviewed programme -> actual set',async()=>{
  render(<HypertrophyCoachScreen />);
  await click('Complete assessment');expect(screen.getByLabelText('Age').props.value).toBe('');
  for(const [label,value] of [['Age','30'],['Weight (kg)','80'],['Height (cm)','175']])fireEvent.changeText(screen.getByLabelText(label),value);
  fireEvent.press(screen.getByRole('radio',{name:'male'}));fireEvent.press(screen.getByRole('radio',{name:'medium activity'}));await click('Continue');
  fireEvent.press(screen.getByRole('radio',{name:'intermediate'}));fireEvent.press(screen.getByRole('radio',{name:'Monday'}));fireEvent.changeText(screen.getByLabelText('Preferred minutes per training day'),'60');fireEvent.press(screen.getByRole('radio',{name:'full gym'}));await click('Continue');
  fireEvent.press(screen.getByRole('radio',{name:'Primary: Improve a specific lift'}));fireEvent.changeText(screen.getByLabelText('Primary priority'),'Barbell bench press');fireEvent.press(screen.getByRole('radio',{name:'Secondary: Develop a muscle group'}));fireEvent.changeText(screen.getByLabelText('Secondary priority'),'Shoulders');fireEvent.changeText(screen.getByLabelText('Equipment you can actually use'),'Synthetic gym equipment');await click('Save assessment and continue');
  expect(requests.find(r=>r.path==='assessment'&&r.method==='PUT')?.body.assessment.profile).toMatchObject({primary_priority_kind:'exercise_performance',primary_priority:'Barbell bench press',secondary_priority_kind:'muscle_development',secondary_priority:'Shoulders',specific_focus:'Primary exercise performance: Barbell bench press; Secondary muscle development: Shoulders'});
  for(const key of ['symptoms','clinician_limits','pain_injury_illness','other_uncertainty'])fireEvent.press(await screen.findByRole('radio',{name:`${key}: no`}));
  fireEvent.press(screen.getByRole('radio',{name:'These are my current answers; missing information is not clearance'}));await click('Save readiness and continue');
  await click('Choose programme start date');fireEvent(screen.getByTestId('coaching-date-picker'),'onChange',{},new Date('2026-12-21T12:00:00'));
  await click('Prepare programme request');await click('Approve up to $1.794375 for this job');await click('Generate my programme');
  await click('Review generated programme');
  fireEvent.press(await screen.findByRole('radio',{name:'I have reviewed the complete programme and units'}));fireEvent.press(screen.getByRole('radio',{name:'It matches my actual assessment and readiness'}));fireEvent.changeText(screen.getByLabelText('Individual review notes'),'Authored synthetic individual UI review only.');await click('Record my individual review');await click('Accept this reviewed programme');
  // The synthetic server clock advances to the first workout after acceptance.
  await click('Monday 2026-12-21 - Synthetic upper');
  await click('Synthetic bench, 0 of 1 sets logged');
  fireEvent.changeText(await screen.findByLabelText('Synthetic bench, set 2, weight in kilograms'),'40');fireEvent.changeText(screen.getByLabelText('Synthetic bench, set 2, reps'),'8');fireEvent.changeText(screen.getByLabelText('Synthetic bench, set 2, rir'),'0');fireEvent.press(screen.getByRole('checkbox',{name:'Synthetic bench, set 2 complete'}));
  await waitFor(()=>expect(requests.some(r=>r.path==='exercises/11/sets')).toBe(true));
  const actual=requests.find(r=>r.path==='exercises/11/sets')!.body.sets;
  expect(actual[1]).toMatchObject({weight:40,reps:8,rir:0,completed:true});expect(actual[0].completed).toBe(false);
  expect(requests.filter(r=>r.path==='generations/synthetic-job/start')).toHaveLength(1);
  expect(requests.filter(r=>r.path==='generations/synthetic-job/authorize')).toHaveLength(1);
});

test('bodyweight and bands keep null kilograms and alpha cannot add unreviewed sets',async()=>{
  const body={...exercise,prescription:{...exercise.prescription!,measurement_unit:'bodyweight'}};
  const rows=initialSets(body);rows[1].reps='9';rows[1].rir='';rows[1].completed=true;
  expect(serializeSets(rows)[1]).toMatchObject({weight:null,reps:9,rir:null});
  render(<ExerciseSets exercise={body} disabled={false} open onToggle={()=>{}} onReload={()=>{}} error="" onSave={jest.fn()} />);
  expect(screen.queryByLabelText('Synthetic bench, set 2, weight in kilograms')).toBeNull();expect(screen.queryByLabelText('Add set to Synthetic bench')).toBeNull();
  expect(screen.getAllByText(/planned RIR 2/).length).toBeGreaterThan(0);
});

test('programme generation remains unavailable without server spending authorisation',async()=>{
  status.assessment={} as CoachingAssessment;status.state.assessment_id=1;status.screening={status:'completed_no_reported_concerns',answers:{},restrictions:'',observed_on:'2026-12-14'};status.generation_enabled=false;
  // Use an actual shaped saved assessment, rather than bypassing UI state contracts.
  status.assessment={body_details:{age:30,weight:80,height:175,gender:'male',goal:'gain_muscle',trainingEnvironment:'full_gym',activity:'medium_activity'},profile:{primary_goal:'hypertrophy',sport:'resistance',experience:'intermediate',available_days:['Monday'],session_minutes:60,weekly_minutes:60,specific_focus:'',secondary_goal:'',baseline:'',equipment:'',limitations:'',event_type:'',event_date:null},allow_time_flexibility:false,session_time_limits:{}};
  job={id:'ungranted',request_key:'ungranted-fixture',status:'awaiting_authorisation',phase:'prepared',candidate_id:null,error:null,max_total_nano:1794375000,approval:null};
  render(<HypertrophyCoachScreen />);await click('Open programme');const button=await screen.findByRole('button',{name:'Approve up to $1.794375 for this job'});expect(button.props.accessibilityState.disabled).toBe(true);expect(requests.some(r=>r.path.endsWith('/start')||r.path.endsWith('/authorize'))).toBe(false);
});
