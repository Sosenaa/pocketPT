import { useEffect, useRef, useState } from 'react';
import * as Crypto from 'expo-crypto';
import { api } from './api';

export type GenerationStage = 'starting' | 'reviewing' | 'building' | 'checking' | 'refining'
  | 'saving' | 'meals' | 'ready' | 'needs_information' | 'unchanged' | 'failed';
const stages = new Set<GenerationStage>(['reviewing', 'building', 'checking', 'refining', 'saving',
  'meals', 'ready', 'needs_information', 'unchanged', 'failed']);
type GenerationOperation = { controller: AbortController; timer?: ReturnType<typeof setTimeout> };

export function generationMessage(stage: GenerationStage, goal?: string, review = false) {
  switch (stage) {
    case 'starting': return review ? 'Let’s take a look at your training…' : 'Let’s put your plan together…';
    case 'reviewing': return 'Reviewing your information and training preferences…';
    case 'building':
      if (review) return 'Looking at your routine and recent results…';
      return ({ hypertrophy: 'Building your muscle-building sessions…', strength: 'Putting your strength sessions together…',
        endurance: 'Building around your endurance goal…', maintenance: 'Putting your fitness routine together…',
        mixed: 'Bringing your training goals together…' } as Record<string, string>)[goal || ''] || 'Putting your training sessions together…';
    case 'checking': return 'Checking the workload, recovery and session times…';
    case 'refining': return 'A few details need another look. Making adjustments…';
    case 'saving': return 'Saving your plan…';
    case 'meals': return 'Putting your meal plan together…';
    case 'ready': return review ? 'Your review is ready.' : 'Your plan is ready.';
    case 'needs_information': return 'I need a little more information before we continue.';
    case 'unchanged': return 'Keep going with your current plan.';
    case 'failed': return 'We couldn’t finish this time. You can try again.';
  }
}

/** Only server snapshots advance the message; elapsed time never invents a phase. */
export function usePlanGeneration() {
  const [stage, setStage] = useState<GenerationStage>('starting');
  const [active, setActive] = useState(false);
  const current = useRef<GenerationOperation | null>(null);
  useEffect(() => () => {
    const operation = current.current;
    current.current = null;
    operation?.controller.abort();
    if (operation?.timer) clearTimeout(operation.timer);
  }, []);

  async function run<T>(path: string, options: {body?: unknown; timeout?: number} = {}): Promise<T> {
    if (current.current) throw new Error('Your plan request is already running.');
    const id = Crypto.randomUUID();
    const operation: GenerationOperation = { controller: new AbortController() };
    current.current = operation;
    setStage('starting'); setActive(true);
    async function poll() {
      try {
        const progress = await api<{stage: GenerationStage}>(`planGeneration/progress/${id}`, {
          signal: operation.controller.signal, timeout: 5000,
        });
        if (current.current === operation && stages.has(progress.stage)) setStage(progress.stage);
      } catch {
        // Old deployments and temporarily unavailable progress must not fail generation.
      } finally {
        if (current.current === operation) operation.timer = setTimeout(poll, 2500);
      }
    }
    operation.timer = setTimeout(poll, 1200);
    try {
      const result = await api<T>(path, { method: 'POST', body: options.body ?? {},
        timeout: options.timeout ?? 140000, generationId: id, signal: operation.controller.signal });
      if (current.current === operation) {
        const decision = (result as {programme?: {decision?: string}})?.programme?.decision;
        setStage(decision === 'keep' ? 'unchanged' : decision === 'needs_information' ? 'needs_information' : 'ready');
      }
      return result;
    } catch (error) {
      if (current.current === operation) setStage('failed');
      throw error;
    } finally {
      if (current.current === operation) {
        current.current = null;
        setActive(false);
      }
      operation.controller.abort();
      if (operation.timer) clearTimeout(operation.timer);
    }
  }
  return { stage, active, run };
}
