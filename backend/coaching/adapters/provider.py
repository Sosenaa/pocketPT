"""Injected SDK bridge with fixed model, deadlines and redacted usage records."""
import json
import time
from threading import Lock
from ..contracts import CoachingError

MODEL = 'gpt-4o-mini'


class MiniProvider:
    mode = 'openai'
    def __init__(self, client, *, deadline=None, maximum_calls=16, records=None, lock=None):
        self.client = client
        self.deadline = deadline if deadline is not None else time.monotonic() + 110
        self.maximum_calls = maximum_calls
        self.records = records if records is not None else []
        self.lock = lock if lock is not None else Lock()
        self.responses = self  # Compatibility with the existing SDK-shaped algorithm.

    def with_options(self, **options):
        if options.get('max_retries', 0) != 0:
            raise CoachingError('invalid_provider_options', 'Automatic provider retries are disabled.')
        options['max_retries'] = 0
        options['timeout'] = min(options.get('timeout', 110), max(.01, self.deadline-time.monotonic()))
        client = self.client.with_options(**options) if hasattr(self.client, 'with_options') else self.client
        return MiniProvider(client, deadline=self.deadline, maximum_calls=self.maximum_calls,
                            records=self.records, lock=self.lock)

    def create(self, **options):
        if options.get('model') != MODEL:
            raise CoachingError('unapproved_model', 'Only gpt-4o-mini is approved. No request was sent.')
        tokens = options.get('max_output_tokens')
        if type(tokens) is not int or not 1 <= tokens <= 16000:
            raise CoachingError('invalid_provider_options', 'Choose a bounded output token limit.')
        if time.monotonic() >= self.deadline:
            raise CoachingError('provider_timeout', 'Coaching request deadline reached.')
        with self.lock:
            if len(self.records) >= self.maximum_calls:
                raise CoachingError('provider_budget', 'Coaching request call limit reached.')
            record = {'model': MODEL, 'task': options.get('text', {}).get('format', {}).get('name', 'structured'),
                      'status': 'pending', 'max_output_tokens': tokens}
            self.records.append(record)
        try:
            response = self.client.responses.create(**options)
            usage = getattr(response, 'usage', None)
            if hasattr(usage, 'model_dump'):
                usage = usage.model_dump()
            if isinstance(usage, dict):
                record['usage'] = {k: usage[k] for k in ('input_tokens', 'output_tokens') if k in usage}
            record['status'] = 'completed'
            return response
        except Exception:
            record['status'] = 'failed'  # No sensitive provider/user text retained.
            raise

    def complete(self, task):
        remaining = self.deadline-time.monotonic()
        response = self.with_options(timeout=max(.01, remaining), max_retries=0).create(
            model=MODEL, max_output_tokens=task.max_output_tokens,
            text={'format': {'type': 'json_schema', 'name': task.name, 'strict': True, 'schema': task.schema}},
            instructions=task.instructions, input=json.dumps(task.payload, ensure_ascii=False))
        if getattr(response, 'status', None) == 'incomplete' or not getattr(response, 'output_text', None):
            raise CoachingError('provider_incomplete', 'The structured response did not finish.')
        try:
            data = json.loads(response.output_text)
        except (TypeError, ValueError):
            raise CoachingError('provider_invalid', 'The provider returned invalid JSON.') from None
        if not isinstance(data, dict):
            raise CoachingError('provider_invalid', 'The provider returned an invalid object.')
        return data


class MockProvider:
    """Explicit deterministic task fixtures; never creates a network client."""
    mode = 'fixture'
    def __init__(self, responder):
        self.responder = responder
        self.tasks = []

    def complete(self, task):
        self.tasks.append(task)
        return self.responder(task)
