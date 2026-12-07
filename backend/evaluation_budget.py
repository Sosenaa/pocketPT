"""Conservative, thread-safe spending cap for opt-in development evaluations.

Reserve a full request ceiling before dispatch; include pending requests in the cap.
Token upper bounds use UTF-8 bytes plus protocol allowance. Unknown error charges keep
their reservation, so a network timeout cannot silently make more budget available.
This cap covers this process only; it is not an account-wide billing limit.
"""
import json
import math
from threading import Lock


class BudgetExceeded(RuntimeError):
    pass


class EvaluationBudget:
    # USD per million tokens; official gpt-4o-mini pricing reviewed 7 Dec 2026.
    INPUT, CACHED, OUTPUT = .15, .075, .60

    def __init__(self, maximum_usd):
        if not math.isfinite(maximum_usd) or maximum_usd <= 0:
            raise ValueError('Choose a positive explicit evaluation spending cap.')
        self.maximum = maximum_usd
        self.spent = 0.
        self.pending = 0.
        self.exhausted = False
        self.lock = Lock()

    def reserve(self, options):
        if options.get('model') != 'gpt-4o-mini':
            raise ValueError('Development evaluations allow gpt-4o-mini only. No request was sent.')
        maximum_input = len(json.dumps(options,ensure_ascii=False).encode('utf-8')) + 4096
        ceiling = (maximum_input*self.INPUT + options['max_output_tokens']*self.OUTPUT)/1_000_000
        with self.lock:
            if self.exhausted or self.spent+self.pending+ceiling > self.maximum:
                raise BudgetExceeded('Evaluation spending cap reached. No further request was sent.')
            self.pending += ceiling
        return ceiling

    def finish(self, reservation, usage=None, error=None):
        with self.lock:
            self.pending -= reservation
            if usage is not None:
                cached = (usage.get('input_tokens_details') or {}).get('cached_tokens',0)
                actual = ((usage['input_tokens']-cached)*self.INPUT + cached*self.CACHED + usage['output_tokens']*self.OUTPUT)/1_000_000
                self.spent += actual
            else:
                self.spent += reservation
                if getattr(error,'status_code',None) == 429:
                    self.exhausted = True

    def summary(self):
        with self.lock:
            return {'maximum_usd':self.maximum,'recorded_or_reserved_usd':round(self.spent,6),
                    'pending_reservations_usd':round(max(0,self.pending),6),'provider_limit_hit':self.exhausted,
                    'note':'Conservative process-local cap, not the authoritative provider bill.'}
