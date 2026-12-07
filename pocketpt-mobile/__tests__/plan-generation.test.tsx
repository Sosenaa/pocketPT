import React from 'react';
import { AccessibilityInfo, Animated } from 'react-native';
import { act, render, renderHook, screen } from '@testing-library/react-native';
import { api } from '../src/api';
import { generationMessage, usePlanGeneration } from '../src/planGeneration';
import { ProfessorProgress } from '../src/ProfessorProgress';

jest.mock('../src/api', () => ({api: jest.fn()}));
jest.mock('expo-crypto', () => ({randomUUID: () => 'test-plan-generation-request-123'}));
jest.mock('@expo/vector-icons/Ionicons', () => 'Icon');
jest.mock('@react-native-community/datetimepicker', () => 'DateTimePicker');
const request = jest.mocked(api);

describe('Plan preparation', () => {
  beforeEach(() => { jest.useFakeTimers(); request.mockReset(); });
  afterEach(() => { jest.clearAllTimers(); jest.useRealTimers(); jest.restoreAllMocks(); });

  it('changes phases only after actual server status, then stops polling when the request completes', async () => {
    let finish!: (value: object) => void;
    const pending = new Promise(resolve => { finish = resolve; });
    request.mockImplementation((path) => path.startsWith('planGeneration/') ? Promise.resolve({stage: 'checking'}) : pending);
    const { result } = renderHook(usePlanGeneration);
    let running!: Promise<unknown>;
    await act(async () => { running = result.current.run('generateTrainingPlan'); });
    expect(result.current.stage).toBe('starting');
    await act(async () => { jest.advanceTimersByTime(1000); });
    expect(result.current.stage).toBe('starting');
    await act(async () => { jest.advanceTimersByTime(200); });
    expect(result.current.stage).toBe('checking');
    expect(request.mock.calls[0][1]?.generationId).toBe('test-plan-generation-request-123');
    await act(async () => { finish({id: 2}); await running; });
    expect(result.current.active).toBe(false);
    expect(result.current.stage).toBe('ready');
    const calls = request.mock.calls.length;
    await act(async () => { jest.advanceTimersByTime(10000); });
    expect(request).toHaveBeenCalledTimes(calls);
  });

  it('keeps generation working if the progress endpoint is temporarily unavailable', async () => {
    let finish!: (value: object) => void;
    const pending = new Promise(resolve => { finish = resolve; });
    request.mockImplementation(path => path.startsWith('planGeneration/') ? Promise.reject(new Error('unavailable')) : pending);
    const {result} = renderHook(usePlanGeneration);
    let running!: Promise<unknown>;
    await act(async () => { running = result.current.run('trainingCoach/review'); });
    await act(async () => { jest.advanceTimersByTime(1200); });
    expect(result.current.active).toBe(true); expect(result.current.stage).toBe('starting');
    await act(async () => { finish({programme: {decision: 'keep'}}); await running; });
    expect(result.current.stage).toBe('unchanged');
  });

  it('reports a failed request without pretending the plan is ready', async () => {
    request.mockRejectedValue(new Error('Could not prepare your plan.'));
    const {result} = renderHook(usePlanGeneration);
    await act(async () => {
      await expect(result.current.run('generateTrainingPlan')).rejects.toThrow('Could not prepare');
    });
    expect(result.current.stage).toBe('failed'); expect(result.current.active).toBe(false);
  });

  it('aborts outstanding requests and polling when the screen unmounts', async () => {
    let finish!: (value: object) => void;
    request.mockReturnValue(new Promise(resolve => { finish = resolve; }));
    const {result, unmount} = renderHook(usePlanGeneration);
    let running!: Promise<unknown>;
    await act(async () => { running = result.current.run('mobile/setup/complete'); });
    const signal = request.mock.calls[0][1]?.signal;
    unmount();
    expect(signal?.aborted).toBe(true);
    await act(async () => { finish({status: 'complete'}); await running; jest.advanceTimersByTime(5000); });
    expect(request).toHaveBeenCalledTimes(1);
  });

  it('uses goal-specific copy without claiming completion during preparation', () => {
    expect(generationMessage('building', 'hypertrophy')).toContain('muscle');
    expect(generationMessage('building', 'strength')).toContain('strength');
    expect(generationMessage('building', 'strength', true)).toContain('recent results');
    expect(generationMessage('refining')).not.toContain('ready');
  });

  it('shows the professor and actual phase while respecting reduced motion', async () => {
    jest.spyOn(AccessibilityInfo, 'isReduceMotionEnabled').mockResolvedValue(true);
    const loop = jest.spyOn(Animated, 'loop');
    const {rerender} = render(<ProfessorProgress stage="checking" />);
    await act(async () => {});
    expect(screen.getByText('PROFESSOR POCKETPT')).toBeTruthy();
    expect(screen.getByText('Checking the workload, recovery and session times…')).toBeTruthy();
    expect(loop).not.toHaveBeenCalled();
    rerender(<ProfessorProgress stage="meals" />);
    expect(screen.getByText('Putting your meal plan together…')).toBeTruthy();
  });
});
