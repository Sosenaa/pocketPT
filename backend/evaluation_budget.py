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
        if isinstance(maximum_usd,bool) or not isinstance(maximum_usd,(int,float)) or not math.isfinite(maximum_usd) or maximum_usd <= 0:
            raise ValueError('Choose a positive explicit evaluation spending cap.')
        self.maximum = maximum_usd
        self.spent = 0.
        self.pending = 0.
        self.exhausted = False
        self.accounting_issues=[]
        self.lock = Lock()

    def reserve(self, options):
        if options.get('model') != 'gpt-4o-mini':
            raise ValueError('Development evaluations allow gpt-4o-mini only. No request was sent.')
        if type(options.get('max_output_tokens')) is not int or not 1<=options['max_output_tokens']<=16000:
            raise ValueError('Use a bounded positive integer output-token limit.')
        maximum_input = len(json.dumps(options,ensure_ascii=False).encode('utf-8')) + 4096
        ceiling = (maximum_input*self.INPUT + options['max_output_tokens']*self.OUTPUT)/1_000_000
        with self.lock:
            if self.exhausted or self.spent+self.pending+ceiling > self.maximum:
                raise BudgetExceeded('Evaluation spending cap reached. No further request was sent.')
            self.pending += ceiling
        return ceiling

    def finish(self, reservation, usage=None, error=None):
        with self.lock:
            if not isinstance(reservation,(int,float)) or not math.isfinite(reservation) or reservation<=0 or reservation>self.pending+1e-9:
                self.exhausted=True
                raise ValueError('Unknown or already-finished evaluation reservation.')
            self.pending -= reservation
            details=usage.get('input_tokens_details') or {} if isinstance(usage,dict) else {}
            cached=details.get('cached_tokens',0) if isinstance(details,dict) else None
            valid=isinstance(usage,dict) and all(type(usage.get(k)) is int and 0<=usage[k]<=1_000_000_000 for k in ('input_tokens','output_tokens'))
            valid=valid and type(cached) is int and 0<=cached<=usage['input_tokens']
            if valid:
                actual = ((usage['input_tokens']-cached)*self.INPUT + cached*self.CACHED + usage['output_tokens']*self.OUTPUT)/1_000_000
                self.spent += actual
                if actual>reservation+1e-9:
                    self.exhausted=True;self.accounting_issues.append('Reported usage exceeded its conservative reservation; further dispatch blocked.')
            else:
                self.spent += reservation
                if usage is not None:
                    self.exhausted=True;self.accounting_issues.append('Malformed usage retained at reserved cost; further dispatch blocked.')
            if getattr(error,'status_code',None)==429:self.exhausted=True

    def summary(self):
        with self.lock:
            return {'maximum_usd':self.maximum,'recorded_or_reserved_usd':round(self.spent,6),
                    'pending_reservations_usd':round(max(0,self.pending),6),'provider_limit_hit':self.exhausted,
                    'accounting_issues':list(self.accounting_issues),
                    'note':'Conservative process-local cap, not the authoritative provider bill.'}

    def stop(self,reason):
        with self.lock:
            self.exhausted=True;self.accounting_issues.append(reason)
