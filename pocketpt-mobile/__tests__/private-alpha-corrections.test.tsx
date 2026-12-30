import React from 'react';
import {act, fireEvent, render, screen, waitFor} from '@testing-library/react-native';
import {ExerciseSets, initialSets, midpointReps, serializeSets} from '../src/ExerciseSets';
import {MuscleMap} from '../src/MuscleMap';
import {CapabilityReadiness,emptyCapabilities} from '../src/CapabilityReadiness';
import {writeWorkoutDraft, readWorkoutDraft} from '../src/workoutDrafts';
import type {Exercise, ExerciseCompletion, LoggedSet} from '../src/types';

jest.mock('expo-font', () => ({useFonts: () => [true, null]}));
jest.mock('@expo/vector-icons/Ionicons', () => 'Icon');
jest.mock('@react-native-community/datetimepicker', () => () => null);
jest.mock('react-native-safe-area-context', () => jest.requireActual('react-native-safe-area-context/jest/mock').default);

const mockDrafts: Record<string, {rows: unknown[]; revision: number}> = {};
jest.mock('../src/workoutDrafts', () => ({
  readWorkoutDraft: jest.fn(async (scope: string) => mockDrafts[scope] ?? null),
  writeWorkoutDraft: jest.fn(async (scope: string, value: unknown) => {
    if (value === null) delete mockDrafts[scope];
    else mockDrafts[scope] = value as {rows: unknown[]; revision: number};
  }),
}));

const target = (reps_min: number, reps_max: number, rir: number, set_type: 'working' | 'warmup' = 'working') => ({
  repeat: 1, reps_min, reps_max, load_kg: null, seconds: null, distance_m: null,
  rest_seconds: 90, effort: '', rir, set_type,
});
const exercise: Exercise = {
  exercise_id: 11,
  name: 'Synthetic bench',
  sets: '2',
  reps: '8-12',
  prescription: {
    kind: 'resistance',
    instructions: 'Authored UI fixture only.',
    alpha_policy: 'pocketpt.private-alpha.stage84.v1',
    measurement_unit: 'kg_total',
    exercise_key: 'barbell_bench',
    targets: [target(8, 12, 4, 'warmup'), target(8, 12, 2), target(10, 15, 1)],
  },
};
const numberOrNull = (value: unknown) => {
  if (typeof value === 'string') return value.trim() ? Number(value) : null;
  return value ?? null;
};
const savedResult = (rows: unknown[]): ExerciseCompletion => ({
  exercise_id: 11, workout_id: 1, name: exercise.name, weight: null, reps: null,
  sets_completed: null, revision: 1,
  sets: rows.map((raw, index) => {
    const row = raw as Record<string, unknown>;
    return {
      ...row,
      id: `set-${index + 1}`,
      set_type: index === 0 ? 'warmup' : 'working',
      weight: numberOrNull(row.weight),
      reps: numberOrNull(row.reps),
      seconds: numberOrNull(row.seconds),
      distance_m: numberOrNull(row.distance_m),
      rpe: numberOrNull(row.rpe),
      rir: numberOrNull(row.rir),
      completed: Boolean(row.completed),
    };
  }) as (LoggedSet & {id: string})[],
});
const props = (overrides: Record<string, unknown> = {}) => ({
  exercise,
  disabled: false,
  open: true,
  onToggle: () => {},
  onReload: () => {},
  error: '',
  onSave: jest.fn(async (rows: (LoggedSet & {id: string})[]) => savedResult(rows)),
  ...overrides,
});

beforeEach(() => {
  jest.clearAllMocks();
  for (const key of Object.keys(mockDrafts)) delete mockDrafts[key];
});

test('PT-008: individual movement review captures bilateral and unilateral capability questions', () => {
  const onChange=jest.fn();
  render(<CapabilityReadiness value={emptyCapabilities()} onChange={onChange}
    exercises={[{key:'machine_row',name:'Machine Seated Row',equipment:['row_machine']}]} />);
  expect(screen.getByText('Individual movement capabilities')).toBeTruthy();
  expect(screen.getByText('left leg weight bearing')).toBeTruthy();
  expect(screen.getByText('right leg weight bearing')).toBeTruthy();
  expect(screen.getByText('left arm range of motion')).toBeTruthy();
  expect(screen.getByText('right arm range of motion')).toBeTruthy();
  expect(screen.getByText('Transfer to equipment')).toBeTruthy();
  expect(screen.getByText('Machine Seated Row')).toBeTruthy();
  expect(screen.getByText('Only confirmed exercises can be offered. Mark an exercise Avoid when it must not be prescribed.')).toBeTruthy();
});

test('PT-001: numeric inputs preserve sequential digits and decimals without select-on-focus', () => {
  render(<ExerciseSets {...props()} />);
  const weight = screen.getByLabelText('Synthetic bench, set 2, weight in kilograms');
  const reps = screen.getByLabelText('Synthetic bench, set 2, reps');
  expect(weight.props.selectTextOnFocus).toBeFalsy();
  expect(reps.props.selectTextOnFocus).toBeFalsy();
  expect(weight.props.keyboardType).toBe('decimal-pad');
  fireEvent.changeText(weight, '8');
  fireEvent.changeText(weight, '80');
  expect(weight.props.value).toBe('80');
  fireEvent.changeText(weight, '80.5');
  expect(weight.props.value).toBe('80.5');
  fireEvent.changeText(reps, '1');
  fireEvent.changeText(reps, '10');
  expect(reps.props.value).toBe('10');
  expect(props().onSave).not.toHaveBeenCalled();
});

test('PT-002: draft status is a single fixed-height line and local draft recovery restores edits', async () => {
  const onSave = jest.fn(async (rows: (LoggedSet & {id: string})[]) => savedResult(rows));
  const view = render(<ExerciseSets {...props({onSave, draftScope: 'alpha:1:2026-12-29:1:11'})} />);
  const scope = 'alpha:1:2026-12-29:1:11';
  expect(screen.queryByText('Draft saved on this phone.')).toBeNull();
  const weight = screen.getByLabelText('Synthetic bench, set 2, weight in kilograms');
  fireEvent.changeText(weight, '8');
  const notice = await screen.findByText('Draft saved on this phone.');
  expect(notice.props.numberOfLines).toBe(1);
  expect(notice.props.style[1]).toMatchObject({minHeight: 16});
  expect(screen.queryByText('Unsaved changes')).toBeNull();
  fireEvent.changeText(weight, '80');
  await waitFor(() => expect(screen.getByText('Draft saved on this phone.')).toBeTruthy());
  await waitFor(() => expect(writeWorkoutDraft).toHaveBeenCalledWith(scope, expect.objectContaining({rows: expect.any(Array)})));
  expect(mockDrafts[scope].rows[1]).toMatchObject({weight: '80', reps: '10'});
  view.unmount();
  render(<ExerciseSets {...props({onSave, draftScope: scope})} />);
  await waitFor(() => expect(screen.getByLabelText('Synthetic bench, set 2, weight in kilograms').props.value).toBe('80'));
  expect(readWorkoutDraft).toHaveBeenCalledWith(scope);
  expect(screen.getByText('Draft saved on this phone.')).toBeTruthy();
  expect(onSave).not.toHaveBeenCalled();
});

test('PT-002: failed phone draft write never reports successful persistence', async () => {
  jest.mocked(writeWorkoutDraft).mockRejectedValueOnce(new Error('SecureStore unavailable'));
  render(<ExerciseSets {...props({draftScope:'alpha:write-failure'})} />);
  fireEvent.changeText(screen.getByLabelText('Synthetic bench, set 2, weight in kilograms'),'80');
  await waitFor(()=>expect(screen.getByText('Could not save phone draft.')).toBeTruthy());
  expect(screen.queryByText('Draft saved on this phone.')).toBeNull();
});

test('PT-005: compatible confirmed sets seed load and reps while unrelated loads remain blank', () => {
  const prior = initialSets(exercise).map((row,index)=>({
    ...serializeSets([{...row,weight:index?'42':'',reps:index?'11':'8'}])[0],
    set_type:index?'working':'warmup',completed:true,
  })) as LoggedSet[];
  const seeded=initialSets(exercise,undefined,prior);
  expect(seeded[1]).toMatchObject({weight:'42',reps:'11',completed:false,rir:''});
  expect(initialSets(exercise)[1]).toMatchObject({weight:'',reps:'10'});
  const recommended=initialSets(exercise,undefined,prior,{status:'steady',message:'',previous:null,suggested_load_kg:44});
  expect(recommended[1].weight).toBe('44');
});

test('PT-012: explicit bulk action validates all remaining working sets and leaves warm-up open', async () => {
  const onSave=jest.fn(async(rows:(LoggedSet&{id:string})[])=>savedResult(rows));
  render(<ExerciseSets {...props({onSave})} />);
  fireEvent.press(screen.getByRole('button',{name:'Complete all sets'}));
  expect(onSave).not.toHaveBeenCalled();
  fireEvent.changeText(screen.getByLabelText('Synthetic bench, set 2, weight in kilograms'),'40');
  fireEvent.changeText(screen.getByLabelText('Synthetic bench, set 3, weight in kilograms'),'35');
  fireEvent.press(screen.getByRole('button',{name:'Complete all sets'}));
  await waitFor(()=>expect(onSave).toHaveBeenCalledTimes(1));
  expect(onSave.mock.calls[0][0].map(row=>row.completed)).toEqual([false,true,true]);
  expect(onSave.mock.calls[0][0].map(row=>row.rir)).toEqual([null,null,null]);
});

test('PT-012: bulk action validates edited completed sets too', async () => {
  const onSave=jest.fn(async(rows:(LoggedSet&{id:string})[])=>savedResult(rows));
  const saved=savedResult([
    {...initialSets(exercise)[0],completed:false},
    {...initialSets(exercise)[1],weight:'40',completed:true},
    {...initialSets(exercise)[2],weight:'35',completed:false},
  ]);
  render(<ExerciseSets {...props({saved,onSave})} />);
  fireEvent.changeText(screen.getByLabelText('Synthetic bench, set 2, reps'),'1001');
  fireEvent.press(screen.getByRole('button',{name:'Complete all sets'}));
  expect(onSave).not.toHaveBeenCalled();
  expect(screen.getByText(/Set 2: enter valid actual weight and reps/)).toBeTruthy();
});

test('PT-012: failed bulk save keeps all completion ticks open for a safe retry', async () => {
  const onSave=jest.fn().mockRejectedValueOnce(new Error('Temporary save failure'))
    .mockImplementation(async(rows:(LoggedSet&{id:string})[])=>savedResult(rows));
  render(<ExerciseSets {...props({onSave,draftScope:'alpha:bulk-retry'})} />);
  fireEvent.changeText(screen.getByLabelText('Synthetic bench, set 2, weight in kilograms'),'40');
  fireEvent.changeText(screen.getByLabelText('Synthetic bench, set 3, weight in kilograms'),'35');
  fireEvent.press(screen.getByRole('button',{name:'Complete all sets'}));
  await waitFor(()=>expect(screen.getByText('Temporary save failure')).toBeTruthy());
  expect(screen.getByRole('checkbox',{name:'Synthetic bench, set 2 complete'}).props.accessibilityState.checked).toBe(false);
  expect(screen.getByRole('checkbox',{name:'Synthetic bench, set 3 complete'}).props.accessibilityState.checked).toBe(false);
  fireEvent.press(screen.getByRole('button',{name:'Complete all sets'}));
  await waitFor(()=>expect(onSave).toHaveBeenCalledTimes(2));
});

test('PT-012: recovered bulk draft cannot confirm sets that the server never saved', async () => {
  const scope='alpha:bulk-recovery';
  mockDrafts[scope]={revision:0,rows:initialSets(exercise).map((row,index)=>({
    ...row,weight:index?'40':'',completed:index>0,
  }))};
  const onSave=jest.fn(async(rows:(LoggedSet&{id:string})[])=>savedResult(rows));
  render(<ExerciseSets {...props({draftScope:scope,onSave})} />);
  await waitFor(()=>expect(screen.getByText('Draft saved on this phone.')).toBeTruthy());
  expect(screen.getByRole('checkbox',{name:'Synthetic bench, set 2 complete'}).props.accessibilityState.checked).toBe(false);
  expect(screen.getByRole('checkbox',{name:'Synthetic bench, set 3 complete'}).props.accessibilityState.checked).toBe(false);
  expect(onSave).not.toHaveBeenCalled();
});

test('PT-003: Save changes keeps unconfirmed edits local without creating a server log', () => {
  const onSave=jest.fn(async(rows:(LoggedSet&{id:string})[])=>savedResult(rows));
  render(<ExerciseSets {...props({onSave,draftScope:'alpha:local-only'})} />);
  fireEvent.changeText(screen.getByLabelText('Synthetic bench, set 2, weight in kilograms'),'40');
  fireEvent.press(screen.getByRole('button',{name:'Save changes'}));
  expect(onSave).not.toHaveBeenCalled();
  expect(screen.getByText('Your edits remain a phone draft. Tick Done to record actual performance.')).toBeTruthy();
});

test('PT-003: midpoints prefill editable reps without completing sets, preserving targets, saved actuals and drafts', async () => {
  expect([midpointReps(6, 10), midpointReps(8, 12), midpointReps(10, 15)]).toEqual(['8', '10', '13']);
  expect(midpointReps(5, 5)).toBe('5');
  expect(midpointReps(null, 10)).toBe('');
  const rows = initialSets(exercise);
  expect(rows.map(r => r.reps)).toEqual(['10', '10', '13']);
  expect(rows.map(r => r.completed)).toEqual([false, false, false]);
  expect(rows[1].weight).toBe('');
  expect(rows[1].rir).toBe('');

  const onSave = jest.fn(async (next: (LoggedSet & {id: string})[]) => savedResult(next));
  render(<ExerciseSets {...props({onSave})} />);
  expect(screen.getByText('8–12 reps · 90s rest · aim for 2 RIR')).toBeTruthy();
  const weight = screen.getByLabelText('Synthetic bench, set 2, weight in kilograms');
  const reps = screen.getByLabelText('Synthetic bench, set 2, reps');
  expect(reps.props.value).toBe('10');
  fireEvent(weight, 'endEditing');
  fireEvent(reps, 'endEditing');
  expect(onSave).not.toHaveBeenCalled();
  fireEvent.changeText(weight, '40');
  fireEvent(weight, 'endEditing');
  expect(onSave).not.toHaveBeenCalled();
  fireEvent.changeText(reps, '11');
  fireEvent(reps, 'endEditing');
  expect(onSave).not.toHaveBeenCalled();
  fireEvent.press(screen.getByRole('checkbox', {name: 'Synthetic bench, set 2 complete'}));
  await waitFor(() => expect(onSave).toHaveBeenCalledTimes(1));
  expect(onSave.mock.calls[0][0][1]).toMatchObject({weight: 40, reps: 11, completed: true});

  const completed = savedResult([
    {...rows[0], reps: '7', rir: '3', completed: true},
    {...rows[1], weight: '40', reps: '12', rir: '1', completed: true},
    {...rows[2], completed: false},
  ]);
  expect(initialSets(exercise, completed)[1].reps).toBe('12');
  expect(initialSets(exercise, completed)[1].rir).toBe('1');

  const scope = 'alpha:recovered:1';
  mockDrafts[scope] = {rows: rows.map((row, i) => i === 2 ? {...row, weight: '30', reps: '14'} : row), revision: 0};
  const recovered = render(<ExerciseSets {...props({onSave, draftScope: scope})} />);
  await waitFor(() => expect(screen.getByLabelText('Synthetic bench, set 3, weight in kilograms').props.value).toBe('30'));
  expect(screen.getByLabelText('Synthetic bench, set 3, reps').props.value).toBe('14');
  expect(onSave).toHaveBeenCalledTimes(1);
  recovered.unmount();
});

test('PT-003: prefilled bodyweight reps cannot auto-complete a set on focus loss', async () => {
  const body = {...exercise, prescription: {...exercise.prescription!, measurement_unit: 'bodyweight'}};
  const onSave = jest.fn(async (rows: (LoggedSet & {id: string})[]) => savedResult(rows));
  render(<ExerciseSets {...props({exercise: body, onSave})} />);
  const reps = screen.getByLabelText('Synthetic bench, set 2, reps');
  expect(reps.props.value).toBe('10');
  fireEvent(reps, 'endEditing');
  fireEvent(reps, 'submitEditing');
  expect(onSave).not.toHaveBeenCalled();
});

test('PT-006: reviewed catalogue exercises map to muscle groups while unknown names still warn', () => {
  const reviewed = [
    'Barbell Bench Press', 'Chest Supported Dumbbell Row', 'Incline Barbell Press',
    'Assisted Pull-up', 'Machine Lateral Raise', 'Barbell Curl', 'Triceps Rope Pushdown',
    'Hack Squat', 'Barbell Romanian Deadlift', 'Leg Press', 'Resistance Band Curl',
    'Dumbbell Floor Press', 'Incline Dumbbell Press', 'EZ Bar Curl', 'Cable Curl',
    'Dumbbell Rear Delt Fly', 'Cable Face Pull',
  ].map(name => ({name}));
  render(<MuscleMap exercises={reviewed} />);
  expect(screen.queryByText('Some exercise targets aren’t mapped yet.')).toBeNull();
  expect(screen.getByLabelText(/Chest/)).toBeTruthy();
  expect(screen.getByLabelText(/Biceps/)).toBeTruthy();
  expect(screen.getByLabelText(/Shoulders/)).toBeTruthy();
  const rearDelt = render(<MuscleMap exercises={[{name: 'Dumbbell Rear Delt Fly'}]} />);
  expect(rearDelt.getByLabelText('Muscles targeted: Shoulders, Back')).toBeTruthy();
  rearDelt.unmount();
  render(<MuscleMap exercises={[{name: 'Barbell Bench Press'}, {name: 'Unlisted Custom Movement'}]} />);
  expect(screen.getByText('Some exercise targets aren’t mapped yet.')).toBeTruthy();
});

test('PT-007: actual RIR lives in the information panel, stays per set and never fills prescribed RIR', async () => {
  const onSave = jest.fn(async (rows: (LoggedSet & {id: string})[]) => savedResult(rows));
  const view = render(<ExerciseSets {...props({onSave})} />);
  expect(screen.queryByRole('button', {name: 'Additional details for set 2'})).toBeNull();
  expect(screen.queryByRole('button', {name: 'Additional details for warm-up 1'})).toBeNull();
  fireEvent.press(screen.getByRole('button', {name: 'Information for Synthetic bench'}));
  expect(screen.getByText('8–12 reps · 90s rest · aim for 2 RIR')).toBeTruthy();
  const warmupRir = screen.getByLabelText('Actual RIR for warm-up 1 (optional)');
  const firstRir = screen.getByLabelText('Actual RIR for set 2 (optional)');
  const secondRir = screen.getByLabelText('Actual RIR for set 3 (optional)');
  expect([warmupRir.props.value, firstRir.props.value, secondRir.props.value]).toEqual(['', '', '']);
  fireEvent.changeText(firstRir, '3');
  fireEvent.changeText(secondRir, '1');
  expect(firstRir.props.value).toBe('3');
  expect(secondRir.props.value).toBe('1');
  expect(screen.getByText('8–12 reps · 90s rest · aim for 2 RIR')).toBeTruthy();

  fireEvent.changeText(screen.getByLabelText('Synthetic bench, set 2, weight in kilograms'), '40');
  fireEvent.changeText(screen.getByLabelText('Synthetic bench, set 2, reps'), '10');
  fireEvent.press(screen.getByRole('checkbox', {name: 'Synthetic bench, set 2 complete'}));
  await waitFor(() => expect(onSave).toHaveBeenCalledTimes(1));
  await act(async () => { await onSave.mock.results[0].value; });
  expect(onSave.mock.calls[0][0][0].rir).toBeNull();
  expect(onSave.mock.calls[0][0][1]).toMatchObject({rir: 3, completed: true});
  expect(onSave.mock.calls[0][0][2]).toMatchObject({rir: null, completed: false});
  const saved = await onSave.mock.results[0].value;
  view.rerender(<ExerciseSets {...props({onSave, saved})} />);
  expect(screen.getByLabelText('Actual RIR for set 2 (optional)').props.value).toBe('3');
  expect(screen.getByLabelText('Actual RIR for set 2 (optional)').props.editable).toBe(true);

  fireEvent.changeText(screen.getByLabelText('Actual RIR for set 2 (optional)'), '2');
  await waitFor(() => expect(screen.getByRole('button', {name: 'Save changes'})).toBeTruthy());
  fireEvent.press(screen.getByRole('button', {name: 'Save changes'}));
  await waitFor(() => expect(onSave).toHaveBeenCalledTimes(2));
  expect(onSave.mock.calls[1][0][1]).toMatchObject({rir: 2, completed: true});
  expect(onSave.mock.calls[1][0][0].rir).toBeNull();
  expect(saved.sets[1].rir).toBe(3);
});
