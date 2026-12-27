import React from 'react';
import {Alert} from 'react-native';
import {act,fireEvent,render,screen,waitFor} from '@testing-library/react-native';
import HypertrophyCoachScreen from '../src/HypertrophyCoachScreen';
import {ExerciseSets,initialSets,serializeSets} from '../src/ExerciseSets';
import {coachingApi} from '../src/coachingApi';
import {secondsRemaining} from '../src/WorkoutRestTimer';
import type {CoachingAssessment,CoachingCandidate,CoachingJob,CoachingPlan,CoachingStatus} from '../src/coachingTypes';
import type {Exercise,LoggedSet} from '../src/types';
import type {WorkoutRecommendation} from '../src/contracts/tracking';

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
let recommendations: Record<number, WorkoutRecommendation>;
beforeEach(()=>{
  jest.clearAllMocks();saved=[];requests=[];job=null;plan=null;recommendations={};
  status={today:'2026-12-14',enabled:true,synthetic:true,generation_enabled:true,acceptance_allowed:true,state:{revision:0,assessment_id:null,screen_id:null,active_candidate:null},assessment:null,screening:null,candidates:[]};
  candidate={id:1,digest:'synthetic-digest',status:'validated_pending_human_review',bundle:{start_date:'2026-12-21',roadmap,units:{barbell_bench:'kg_total'}},validation:{status:'valid_awaiting_qualitative_review',mandatory_failures:[],block:{weeks:[{workouts:[{day_name:'Monday',focus:'Synthetic upper',duration_minutes:30,exercises:[{name:'Synthetic bench',exercise_key:'barbell_bench',typed_prescription:{sets:[{set_type:'working',repeat:1,reps_min:8,reps_max:10,rir:2,rest_seconds:90}]}}]}]}]}}};
  jest.spyOn(Alert,'alert').mockImplementation((_,__,buttons)=>{buttons?.find(b=>b.text==='Confirm')?.onPress?.();});
  jest.mocked(coachingApi).mockImplementation(async(path,method='GET',body?:unknown)=>{
    requests.push({path,method,body});const b=body as any;

    if(path==='status')return {...status,state:{...status.state}} as any;
    if(path==='onboarding-defaults')return {body_details:null,profile:null} as any;
    if(path==='plan')return {plan} as any;
    if(path==='generations')return {jobs:job?[job]:[]} as any;
    if(path==='manual-review')return {reason:'Incomplete observations hold progression.',action:'hold',incomplete_performance_evidence:true,logs:[],reports:[]} as any;
    if(path==='assessment'){status.assessment=b.assessment as CoachingAssessment;status.state.assessment_id=1;status.state.revision++;return status as any;}
    if(path==='screening'){
      const concern=Object.values(b.screening.answers).some(answer=>answer!=='no');
      status.screening={...b.screening,status:concern?'requires_review':'completed_no_reported_concerns'};
      status.state.screen_id=1;status.state.revision++;return status as any;
    }
    if(path==='generate'){job={id:'synthetic-job',request_key:b.request_key,status:'awaiting_authorisation',phase:'prepared',candidate_id:null,error:null,max_total_nano:1794375000,approval:null};return job as any;}
    if(path==='generations/synthetic-job/authorize'){job={...job!,approval:{status:'granted',cap_nano:1794375000,expires_at:9999999999}};return job as any;}
    if(path==='generations'){return {jobs:job?[job]:[]} as any;}
    if(path==='generations/synthetic-job/start'){job={...job!,status:'awaiting_review',phase:'complete',candidate_id:1,result:{roadmap}};status.candidates=[{id:1,status:'validated_pending_human_review',plan_id:null}];return job as any;}
    if(path==='start-training'){job={id:'new-explicit-job',request_key:'new-explicit-job',status:'queued',phase:'prepared',candidate_id:null,error:null,max_total_nano:1794375000,approval:null};return job as any;}
    if(path==='candidates/1')return candidate as any;
    if(path==='candidates/1/review'){candidate={...candidate,status:'reviewed_pending_acceptance'};return candidate as any;}
    if(path==='accept-programme'){status.today='2026-12-21';plan={plan_id:1,candidate_id:1,active:true,name:'Synthetic reviewed programme',roadmap,effective_from:'2026-12-21',effective_until:'2027-01-03',workouts:[{id:1,day_name:'Monday',date:'2026-12-21',focus:'Synthetic upper',duration:'30 Min',exercises:[exercise]}]};status.state.active_candidate=1;status.candidates=[{id:1,status:'accepted',plan_id:1}];return status as any;}
    if(path==='exercises/11/sets')saved=b.sets;
    if(path.startsWith('diary?') || path==='exercises/11/sets')return {date:'2026-12-21',workout_id:1,previous_sets:{},recommendations,completions:saved.length?[{exercise_id:11,sets:saved,revision:1,is_complete:true}]:[],completed_workout_ids:[],workout_totals:{completed_sets:saved.filter(s=>s.completed).length},day_totals:{},latest_logs:{}} as any;
    if(path==='observations')return {id:1} as any;
    if(path==='pause'){status.enabled=false;return {enabled:false} as any;}
    throw new Error(`Unexpected synthetic UI call ${method} ${path}`);
  });
});
async function click(name:string){const button=await screen.findByRole('button',{name});await act(async()=>{fireEvent.press(button);await Promise.resolve();});}

test('a 90-second rest reconstructs 55 seconds after 35 seconds away',()=>{
  expect(secondsRemaining(190000,135000)).toBe(55);
  expect(secondsRemaining(190000,200000)).toBe(0);
});

test('historical roadmap renders, accepts once and opens the mounted Train view',async()=>{
  recommendations[11] = {
    status:'improved', message:'Confirm that result within the planned targets.', suggested_load_kg:42,
    previous:{date:'2026-12-14',unit:'kg_total',sets:[{weight:42,reps:9,rir:2,seconds:null,completed:true}]},
  };
  status.state.revision=2;
  status.state.assessment_id=1;
  status.screening={status:'completed_no_reported_concerns',answers:{},restrictions:'',observed_on:status.today};
  status.candidates=[{id:1,status:'validated_pending_human_review',plan_id:null,state_revision:2}];
  const result=render(<HypertrophyCoachScreen />);
  expect(await screen.findByText('Your roadmap')).toBeTruthy();
  expect(screen.getByText('Individual review before progressing')).toBeTruthy();
  await click('Accept programme');
  await click('Synthetic bench, 0 of 1 sets logged');
  const actualLoad = await screen.findByLabelText('Synthetic bench, set 2, weight in kilograms');
  expect(actualLoad.props.value).toBe('');
  expect(screen.getByText('Suggested working load · 42 kg total')).toBeTruthy();
  expect(screen.getByText('Last · 2026-12-14 · 9 reps · 42 kg total · RIR 2')).toBeTruthy();
  expect(screen.getByText('Working - 8-10 reps - planned RIR 2 - 90s rest')).toBeTruthy();
  result.rerender(<HypertrophyCoachScreen focused={false} />);
  recommendations[11] = {
    status:'recovery_hold', message:'Hold progression and review your training feedback before increasing demand.',
    suggested_load_kg:null, previous:null,
  };
  result.rerender(<HypertrophyCoachScreen focused />);
  expect(await screen.findByText(recommendations[11].message)).toBeTruthy();
  expect(screen.queryByText('Suggested working load · 42 kg total')).toBeNull();
  fireEvent.changeText(screen.getByLabelText('Synthetic bench, set 2, weight in kilograms'),'40');
  fireEvent.changeText(screen.getByLabelText('Synthetic bench, set 2, reps'),'8');
  fireEvent.changeText(screen.getByLabelText('Synthetic bench, set 2, rir'),'0');
  fireEvent.press(screen.getByRole('checkbox',{name:'Synthetic bench, set 2 complete'}));
  await waitFor(()=>expect(requests.some(r=>r.path==='exercises/11/sets')).toBe(true));
  const actual=requests.find(r=>r.path==='exercises/11/sets')!.body.sets;
  expect(actual[1]).toMatchObject({weight:40,reps:8,rir:0,completed:true});
  expect(actual[0].completed).toBe(false);
  await waitFor(()=>expect(screen.queryByText(recommendations[11].message)).toBeNull());
  expect(requests.filter(r=>r.path==='accept-programme')).toHaveLength(1);
  result.rerender(<HypertrophyCoachScreen intent={{date:'2026-12-22',intentId:'one'}} />);
  expect(await screen.findByText('Rest day')).toBeTruthy();
  result.rerender(<HypertrophyCoachScreen intent={{date:'2026-12-21',workoutId:1,intentId:'two'}} />);
  expect(await screen.findByRole('button',{name:/^Synthetic bench, .* sets logged$/})).toBeTruthy();
});

test('pending review shows start date, four-week assessment, materialised starting loads and distinct volumes',async()=>{
  status.screening={status:'completed_no_reported_concerns',answers:{},restrictions:'',observed_on:status.today};
  status.state.revision=2;
  status.candidates=[{id:1,status:'validated_pending_human_review',plan_id:null,state_revision:2}];
  const targetFor=(set_type:'working'|'warmup',repeat:number,load_kg:number|null,rest_seconds=90)=>({repeat,reps_min:8,reps_max:10,load_kg,seconds:null,distance_m:null,rest_seconds,effort:'',set_type});
  candidate={
    ...candidate,
    bundle:{...candidate.bundle,start_date:'2027-01-21',
      units:{goblet_squat:'kg_per_hand',push_up:'bodyweight',assisted_pull_up:'kg_assistance',band_row:'band_setup'},
      prescription:{assessment:'Four-week review: squat and row reached the top of range at 22.5 kg per hand; retain the current prescription and record actual results.'}},
    validation:{...candidate.validation,
      measurements:{weekly_working_sets:10,muscles:{}},
      preparation:[
        {day:'Monday',exercise_key:'goblet_squat',reserved:2,actual_ramp_sets:2},
        {day:'Monday',exercise_key:'push_up',reserved:0,actual_ramp_sets:0},
      ],
      block:{weeks:[{workouts:[{day_name:'Monday',focus:'Synthetic upper',duration_minutes:30,exercises:[
        {name:'Dumbbell Goblet Squat',exercise_key:'goblet_squat',
          targets:[targetFor('warmup',2,null,60),targetFor('working',3,22.5,120)],
          typed_prescription:{sets:[{...targetFor('warmup',2,null,60),rir:5},{...targetFor('working',3,22.5,120),rir:3}]}},
        {name:'Push Up',exercise_key:'push_up',
          targets:[{repeat:3,reps_min:6,reps_max:12,rest_seconds:90,effort:'Record actual reps',set_type:'working',load_kg:null,seconds:null,distance_m:null}],
          typed_prescription:{sets:[{set_type:'working',repeat:3,reps_min:6,reps_max:12,rir:3,rest_seconds:90,load_kg:null}]}},
        {name:'Assisted Pull Up',exercise_key:'assisted_pull_up',
          targets:[{repeat:2,reps_min:6,reps_max:10,rest_seconds:90,effort:'Record actual assistance',set_type:'working',load_kg:null,seconds:null,distance_m:null}],
          typed_prescription:{sets:[{set_type:'working',repeat:2,reps_min:6,reps_max:10,rir:3,rest_seconds:90,load_kg:null}]}},
        {name:'Band Row',exercise_key:'band_row',
          targets:[{repeat:2,reps_min:10,reps_max:15,rest_seconds:60,effort:'Record actual band and anchor',set_type:'working',load_kg:null,seconds:null,distance_m:null}],
          typed_prescription:{sets:[{set_type:'working',repeat:2,reps_min:10,reps_max:15,rir:3,rest_seconds:60,load_kg:null}]}},
      ]}]}]},
    },
  };
  render(<HypertrophyCoachScreen />);
  expect(await screen.findByText('Programme start date: 2027-01-21')).toBeTruthy();
  expect(screen.getByText('Coaching assessment')).toBeTruthy();
  expect(screen.getByText(/Four-week review: squat and row reached/)).toBeTruthy();
  expect(screen.getAllByText('Current working prescription').length).toBeGreaterThan(0);
  expect(screen.getAllByText('Coaching guidance (not the current load prescription)').length).toBeGreaterThan(0);
  expect(screen.getByText('Weekly working sets: 10')).toBeTruthy();
  expect(screen.getByText('Preparation sets (warm-ups): 2 - not counted in working-set volume')).toBeTruthy();
  expect(screen.getByText('Starting load recommendation: 22.5 kg per hand')).toBeTruthy();
  expect(screen.getByText('Preparation (warm-up): 2 × 8–10 reps · RIR 5 · 60s rest')).toBeTruthy();
  expect(screen.getByText('Working: 3 × 8–10 reps · RIR 3 · 120s rest')).toBeTruthy();
  expect(screen.queryByText(/RIR unknown/)).toBeNull();
  expect(screen.getByText('Starting load recommendation: bodyweight — no external load')).toBeTruthy();
  expect(screen.getByText('Starting load recommendation: assistance-based — no starting assistance load set; record the assistance used')).toBeTruthy();
  expect(screen.getByText('Starting load recommendation: band / anchor setup — record the actual band and anchor setup')).toBeTruthy();
  expect(screen.queryByText(/starting load unknown/)).toBeNull();
  expect(screen.queryByText(/Starting load is not invented/)).toBeNull();
  expect(requests.filter(r=>r.path==='accept-programme')).toHaveLength(0);
});

test('accepted programme overview shows start date, assessment and distinct volumes',async()=>{
  status.today='2026-12-21';
  status.state.assessment_id=1;status.state.active_candidate=1;
  status.candidates=[{id:1,status:'accepted',plan_id:1}];
  plan={plan_id:1,candidate_id:1,active:true,name:'Synthetic reviewed programme',roadmap,
    effective_from:'2027-01-21',effective_until:'2027-02-17',assessment:'Four-week review retained the current exercises.',
    working_sets:49,preparation_sets:26,workouts:[]};
  render(<HypertrophyCoachScreen />);
  await click('Programme');
  expect(await screen.findByText('Programme start date: 2027-01-21')).toBeTruthy();
  expect(screen.getByText('Coaching assessment')).toBeTruthy();
  expect(screen.getByText('Four-week review retained the current exercises.')).toBeTruthy();
  expect(screen.getByText('Weekly working sets: 49')).toBeTruthy();
  expect(screen.getByText('Preparation sets (warm-ups): 26 - not counted in working-set volume')).toBeTruthy();
});

test('current prescription and progression guidance stay separate with convention-aware starting loads',async()=>{
  const calibrated:Exercise={
    ...exercise,
    prescription:{...exercise.prescription!,measurement_unit:'kg_per_hand',targets:[{...target,set_type:'warmup'},{...target,set_type:'working',load_kg:22.5}]},
  };
  const recommendation:WorkoutRecommendation={
    status:'higher_load_in_range',message:'Repeat your last result at the same load.',suggested_load_kg:25,
    previous:{date:'2027-01-18',unit:'kg_per_hand',sets:[{weight:22.5,reps:12,rir:3,seconds:null,completed:true}]},
  };
  render(<ExerciseSets exercise={calibrated} recommendation={recommendation} disabled={false} open onToggle={()=>{}} onReload={()=>{}} error="" onSave={jest.fn()} />);
  expect(await screen.findByText('Progression guidance')).toBeTruthy();
  expect(screen.getByText('Suggested working load · 25 kg per hand')).toBeTruthy();
  expect(screen.getAllByText('Starting load recommendation: 22.5 kg per hand').length).toBeGreaterThan(0);
  fireEvent.press(screen.getByLabelText('Information for Synthetic bench'));
  expect(await screen.findByText('Current prescription')).toBeTruthy();
  expect(screen.getByText(/Target 2:.*22.5 kg per hand/)).toBeTruthy();
});

test('unknown, bodyweight and assistance loads are labelled truthfully without undefined units',async()=>{
  const unknown:Exercise={...exercise,prescription:{...exercise.prescription!,measurement_unit:'kg_total',targets:[{...target,set_type:'warmup'},{...target,set_type:'working',load_kg:null}]}};
  const {rerender}=render(<ExerciseSets exercise={unknown} disabled={false} open onToggle={()=>{}} onReload={()=>{}} error="" onSave={jest.fn()} />);
  expect(await screen.findByText('Starting load recommendation: unknown — choose a manageable load at the prescribed RIR')).toBeTruthy();
  const body:Exercise={...exercise,prescription:{...exercise.prescription!,measurement_unit:'bodyweight',targets:[{...target,set_type:'warmup'},{...target,set_type:'working',load_kg:null}]}};
  rerender(<ExerciseSets exercise={body} disabled={false} open onToggle={()=>{}} onReload={()=>{}} error="" onSave={jest.fn()} />);
  expect(await screen.findByText('Starting load recommendation: bodyweight — no external load')).toBeTruthy();
  const assisted:Exercise={...exercise,prescription:{...exercise.prescription!,measurement_unit:'kg_assistance',targets:[{...target,set_type:'warmup'},{...target,set_type:'working',load_kg:null}]}};
  const recommendation:WorkoutRecommendation={
    status:'higher_load_in_range',message:'Repeat your last result at the same assistance.',suggested_load_kg:12,
    previous:{date:'2027-01-18',unit:'kg_assistance',sets:[{weight:12,reps:8,rir:2,seconds:null,completed:true}]},
  };
  rerender(<ExerciseSets exercise={assisted} recommendation={recommendation} disabled={false} open onToggle={()=>{}} onReload={()=>{}} error="" onSave={jest.fn()} />);
  expect(await screen.findByText('Starting load recommendation: assistance-based — no starting assistance load set; record the assistance used')).toBeTruthy();
  expect(screen.getByText('Suggested working load · 12 kg assistance (more = easier)')).toBeTruthy();
  expect(screen.getByText(/Assistance kg \(more = easier\)/)).toBeTruthy();
  expect(screen.queryByText(/undefined/)).toBeNull();
});

test('weekly Train keeps a calibrated prescription, recommendation and confirmed actual distinct',async()=>{
  const calibrated:Exercise={
    ...exercise,
    prescription:{...exercise.prescription!,targets:[{...target,set_type:'warmup'},{...target,load_kg:40}]},
  };
  status.today='2026-12-21';
  plan={plan_id:1,candidate_id:1,active:true,name:'Synthetic reviewed programme',roadmap,
    effective_from:'2026-12-21',effective_until:'2027-01-03',workouts:[
      {id:1,day_name:'Monday',date:'2026-12-21',focus:'Synthetic upper',duration:'30 Min',exercises:[calibrated]},
      {id:2,day_name:'Wednesday',date:'2026-12-30',focus:'Synthetic next session',duration:'30 Min',exercises:[calibrated]},
    ]};
  recommendations[11]={status:'higher_load_in_range',message:'Aim to match your last reps at the same resistance.',
    suggested_load_kg:42,previous:{date:'2026-12-14',unit:'kg_total',
      sets:[{weight:42,reps:9,rir:2,seconds:null,completed:true}]}};

  render(<HypertrophyCoachScreen />);
  await click('Next week');
  expect(await screen.findByText('Week of 2026-12-28')).toBeTruthy();
  expect(screen.getByRole('button',{name:'Wednesday - Synthetic next session'})).toBeTruthy();
  await click('Previous week');
  expect(await screen.findByText('Week of 2026-12-21')).toBeTruthy();

  await click('Information for Synthetic bench');
  expect(await screen.findByText(/Target 2:.*40 kg/)).toBeTruthy();
  expect(screen.getByText('Suggested working load · 42 kg total')).toBeTruthy();
  const actualLoad=screen.getByLabelText('Synthetic bench, set 2, weight in kilograms');
  expect(actualLoad.props.value).toBe('');
  fireEvent.changeText(actualLoad,'41');
  fireEvent.changeText(screen.getByLabelText('Synthetic bench, set 2, reps'),'8');
  fireEvent.changeText(screen.getByLabelText('Synthetic bench, set 2, rir'),'2');
  fireEvent.press(screen.getByRole('checkbox',{name:'Synthetic bench, set 2 complete'}));
  await waitFor(()=>expect(requests.find(r=>r.path==='exercises/11/sets')?.body.sets[1])
    .toMatchObject({weight:41,reps:8,rir:2,completed:true}));
  await waitFor(()=>expect(screen.queryByText('Suggested working load · 42 kg total')).toBeNull());
  expect(screen.getByText(/Target 2:.*40 kg/)).toBeTruthy();

  await click('Finish for now');
  expect(await screen.findByText('Your saved sets are kept. Unfinished sets stay open.')).toBeTruthy();
  await click('Resume workout');
  expect(await screen.findByRole('button',{name:'Synthetic bench, 1 of 1 sets logged'})).toBeTruthy();
});

test('simplified candidate opens directly to the workout and waits for explicit confirmation',async()=>{
  status.screening={status:'completed_no_reported_concerns',answers:{},restrictions:'',observed_on:status.today};
  status.candidates=[{id:1,status:'validated_pending_human_review',plan_id:null,state_revision:0}];
  candidate.bundle.roadmap={assessment:'Review actual results before changing training.',
    phases:[{id:'initial_workout',purpose:'Initial weekly hypertrophy workout',horizon_weeks:4}]};
  jest.mocked(Alert.alert).mockImplementationOnce(()=>{});
  render(<HypertrophyCoachScreen />);
  expect(await screen.findByText('Monday · Est. 30.0 min')).toBeTruthy();
  expect(screen.getByText('1. Synthetic bench')).toBeTruthy();
  expect(screen.queryByText('Your roadmap')).toBeNull();
  expect(screen.queryByText('Initial weekly hypertrophy workout')).toBeNull();
  expect(requests.filter(r=>r.path==='accept-programme')).toHaveLength(0);
  await click('Accept programme');
  expect(requests.filter(r=>r.path==='accept-programme')).toHaveLength(0);
  const buttons=jest.mocked(Alert.alert).mock.calls[0][2];
  await act(async()=>{buttons?.find(b=>b.text==='Confirm')?.onPress?.();});
  expect(await screen.findByRole('button',{name:'Synthetic bench, 0 of 1 sets logged'})).toBeTruthy();
  expect(requests.filter(r=>r.path==='accept-programme')).toEqual([{path:'accept-programme',method:'POST',
    body:{candidate_id:1,digest:candidate.digest,expected_revision:0,confirm_acceptance:true}}]);
});

test('readiness questions appear on the programme screen without a candidate to accept',async()=>{
  status.screening={status:'completed_no_reported_concerns',answers:{},restrictions:'',observed_on:status.today};
  const questions=['Which movement is limited?','What equipment is available for the alternative?'];
  job={id:'readiness-hold',request_key:'readiness-hold',status:'needs_information',phase:'complete',candidate_id:null,
    error:null,max_total_nano:1196250000,approval:null,result:{independent_validation:{questions}}};
  render(<HypertrophyCoachScreen />);
  expect(await screen.findByText('More information needed')).toBeTruthy();
  questions.forEach(question=>expect(screen.getByText(question)).toBeTruthy());
  expect(screen.getByRole('button',{name:'Update readiness'})).toBeTruthy();
  expect(screen.queryByRole('button',{name:'Accept programme'})).toBeNull();
  expect(requests.some(r=>r.path==='start-training'||r.path==='accept-programme')).toBe(false);
});

test('failed duration correction shows the final limit and excess on the programme screen',async()=>{
  const message='Monday is estimated at 35 min 54 sec, 54 sec over the 35-minute maximum.';
  job={id:'duration-rejection',request_key:'duration-rejection',status:'rejected',phase:'complete',candidate_id:null,
    error:null,max_total_nano:1196250000,approval:null,
    result:{independent_validation:{mandatory_failures:[{id:'explicit_duration',message}]}}};
  render(<HypertrophyCoachScreen />);
  expect(await screen.findByText(message)).toBeTruthy();
  expect(screen.queryByText(/The last programme could not be completed/)).toBeNull();
  expect(screen.queryByRole('button',{name:'Accept programme'})).toBeNull();
});

test('bodyweight and bands keep null kilograms and alpha cannot add unreviewed sets',async()=>{
  const body={...exercise,prescription:{...exercise.prescription!,measurement_unit:'bodyweight'}};
  const rows=initialSets(body);rows[1].reps='9';rows[1].rir='';rows[1].completed=true;
  expect(serializeSets(rows)[1]).toMatchObject({weight:null,reps:9,rir:null});
  render(<ExerciseSets exercise={body} disabled={false} open onToggle={()=>{}} onReload={()=>{}} error="" onSave={jest.fn()} />);
  expect(screen.queryByLabelText('Synthetic bench, set 2, weight in kilograms')).toBeNull();expect(screen.queryByLabelText('Add set to Synthetic bench')).toBeNull();
  expect(screen.getAllByText(/planned RIR 2/).length).toBeGreaterThan(0);
});

test('endurance set form offers elapsed seconds and metres',()=>{
  const running={...exercise,name:'Synthetic run',prescription:{...exercise.prescription!,kind:'endurance' as const,alpha_policy:undefined}};
  render(<ExerciseSets exercise={running} disabled={false} open onToggle={()=>{}} onReload={()=>{}} error="" onSave={jest.fn()} />);
  expect(screen.getByText('Metres')).toBeTruthy();
  expect(screen.getByLabelText('Synthetic run, set 1, seconds')).toBeTruthy();
  expect(screen.getByLabelText('Synthetic run, set 1, distance in metres')).toBeTruthy();
});

test('a changed readiness answer removes the previous pending acceptance from Train',async()=>{
  status.assessment={} as CoachingAssessment;
  status.state.assessment_id=1;
  status.state.revision=2;
  status.screening={status:'completed_no_reported_concerns',answers:{},restrictions:'',observed_on:status.today};
  status.candidates=[{id:1,status:'validated_pending_human_review',plan_id:null,state_revision:2}];
  render(<HypertrophyCoachScreen />);
  await screen.findByRole('button',{name:'Accept programme'});
  await click('Update readiness');
  expect(screen.queryByRole('button',{name:'Accept programme'})).toBeNull();
  for(const button of screen.getAllByRole('button',{name:'No'}))fireEvent.press(button);
  fireEvent.press(screen.getAllByRole('button',{name:'Yes'})[2]);
  fireEvent.press(screen.getByText('These are my current answers'));
  await click('Save readiness');
  expect(await screen.findByText(/latest readiness answers need review/)).toBeTruthy();
  expect(requests.find(r=>r.path==='screening')).toMatchObject({method:'PUT',body:{
    expected_revision:2,screening:{attested:true,answers:{pain_injury_illness:'yes'}}}});
  expect(screen.queryByRole('button',{name:'Accept programme'})).toBeNull();
  expect(requests.some(r=>r.path==='start-training'||r.path==='accept-programme')).toBe(false);
});

test('expired unaccepted programme offers explicit recovery after reopening',async()=>{
  status.today='2026-12-22';status.assessment={} as CoachingAssessment;status.state.assessment_id=1;
  status.screening={status:'completed_no_reported_concerns',answers:{},restrictions:'',observed_on:status.today};
  status.candidates=[{id:1,status:'validated_pending_human_review',plan_id:null,state_revision:0}];
  render(<HypertrophyCoachScreen />);
  expect(await screen.findByText(/start date has passed/)).toBeTruthy();
  expect(screen.getByRole('button',{name:'Accept programme'}).props.accessibilityState.disabled).toBe(true);
  await click('Generate training');
  expect(requests.filter(r=>r.path==='start-training')).toHaveLength(1);
  expect(requests.filter(r=>r.path==='accept-programme')).toHaveLength(0);
});

test('completed programme keeps saved history and offers explicit next review',async()=>{
  status.today='2026-12-22';status.assessment={} as CoachingAssessment;status.state.assessment_id=1;
  status.screening={status:'completed_no_reported_concerns',answers:{},restrictions:'',observed_on:status.today};
  plan={plan_id:1,candidate_id:1,active:true,name:'Synthetic completed programme',roadmap,
    effective_from:'2026-12-01',effective_until:'2026-12-21',workouts:[]};
  render(<HypertrophyCoachScreen />);
  await click('Programme');
  expect(await screen.findByRole('button',{name:'Request next reviewed programme'})).toBeTruthy();
  expect(screen.getByText(/completed programme and actual results remain in history/)).toBeTruthy();
  await click('Request next reviewed programme');
  expect(requests.filter(r=>r.path==='start-training')).toHaveLength(1);
});

test('programme generation remains unavailable without server spending authorisation',async()=>{
  status.assessment={} as CoachingAssessment;status.state.assessment_id=1;status.screening={status:'completed_no_reported_concerns',answers:{},restrictions:'',observed_on:'2026-12-14'};status.generation_enabled=false;
  // Use an actual shaped saved assessment, rather than bypassing UI state contracts.
  status.assessment={body_details:{age:30,weight:80,height:175,gender:'male',goal:'gain_muscle',trainingEnvironment:'full_gym',activity:'medium_activity'},profile:{primary_goal:'hypertrophy',sport:'resistance',experience:'intermediate',available_days:['Monday'],session_minutes:60,weekly_minutes:60,specific_focus:'',secondary_goal:'',baseline:'',equipment:'',limitations:'',event_type:'',event_date:null},allow_time_flexibility:false,session_time_limits:{}};
  job={id:'ungranted',request_key:'ungranted-fixture',status:'awaiting_authorisation',phase:'prepared',candidate_id:null,error:null,max_total_nano:1794375000,approval:null};
  render(<HypertrophyCoachScreen />);const button=await screen.findByRole('button',{name:'Generate training again'});expect(button.props.accessibilityState.disabled).toBe(true);expect(requests.some(r=>r.path.endsWith('/start')||r.path.endsWith('/authorize'))).toBe(false);
});
