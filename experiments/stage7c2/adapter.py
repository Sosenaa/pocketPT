"""Opt-in Responses sender. Raw evidence first; never calls a constructor/solver."""
from copy import deepcopy
import hashlib, time
from .ledger import fail, CANDIDATES
from .manifest import authority
from experiments.stage7c1.independent import assess, unpack
from experiments.stage7c1.pilot import MODEL, OUTPUT
from experiments.stage6e.ledger import durable_file
from experiments.stage6e2.adapter import decode_envelope, response_text
from experiments.stage6d.contracts import canonical


def live_client_factory():
    # Never invoked by readiness preparation/tests; only after live approval claim.
    from openai import OpenAI
    return OpenAI(max_retries=0, timeout=300, base_url='https://api.openai.com/v1')


def dispatch(session, slot, *, factory=None, operation='initial'):
    from experiments.stage6e.fixtures import RecordedFactory
    r = None; client = None; saved = False; started = time.perf_counter()
    try:
        session.active()
        if session.ledger.offline:
            if type(factory) is not RecordedFactory: fail('offline_transport_forbidden', 'Mock authority permits only exact transport-free RecordedFactory.')
        elif factory is not None: fail('transport_configuration', 'Live scope uses reviewed fixed SDK factory only.')
        row = session.manifest.row(slot)
        r = session.reserve(slot, operation=operation)
        # The fsynced reservation and consumed approval precede even SDK construction.
        session.active(); client = factory() if session.ledger.offline else live_client_factory()
        if type(getattr(client, 'max_retries', None)) is not int or client.max_retries != 0: fail('retries_forbidden', 'SDK retries must be zero.')
        if not session.ledger.offline and str(getattr(client, 'base_url', '')).rstrip('/') != 'https://api.openai.com/v1': fail('endpoint_configuration', 'Standard reviewed OpenAI endpoint only.')
        session.active()
        response = client.responses.with_raw_response.create(**deepcopy(row['prepared_request']))
        http = response.http_response; raw = http.content
        if not isinstance(raw, bytes): fail('raw_response_invalid', 'Exact HTTP bytes required.')
        durable_file(session.folder / (slot + '-response.raw'), raw); saved = True
        r.update(raw_sha256=hashlib.sha256(raw).hexdigest(), http_status=http.status_code,
                 request_id=dict(http.headers).get('x-request-id'), latency_seconds=time.perf_counter() - started)
        session.ledger.append(session.state, 'raw_response_retained_before_interpretation')
        value = decode_envelope(raw)
        r.update(response_id=value.get('id'), response_model=value.get('model'), provider_status=value.get('status'),
                 reported_usage=deepcopy(value.get('usage')))
        session.ledger.append(session.state, 'complete_provider_usage_retained')
        if http.status_code != 200 or value.get('error'): fail('provider_error', 'Provider error retained; no retry.')
        if value.get('model') != MODEL: fail('unexpected_model', 'No fallback, snapshot substitution or model change.')
        if not isinstance(value.get('reasoning'), dict) or value['reasoning'].get('effort') != session.manifest.data['effort']: fail('unexpected_effort', 'Provider must report the exact reviewed reasoning effort.')
        if value.get('max_output_tokens') != OUTPUT or value.get('service_tier') not in (None, 'default'): fail('provider_configuration', 'Unreviewed output budget or service tier.')
        if not isinstance(value.get('id'), str) or not value['id']: fail('provider_identity', 'Unambiguous provider response ID required.')
        # Account known usage even if later completion/refusal checking stops scope.
        session.reconcile(r, value.get('usage'))
        text = response_text(value)
        durable_file(session.folder / (slot + '-prescription.raw.txt'), text.encode('utf-8'))
        unpack(text)  # duplicate/nonfinite/malformed JSON is operational, not candidate failure
        session.active()
        a = authority(row)
        if a.token != row['authority_sha256']: fail('integrity_failure', 'Independent athlete authority changed.')
        result = assess(a, text)
        result.update(mode='transport_free_test' if session.ledger.offline else 'live_AI_led_initial_prescription',
                      request_sha256=row['request_sha256'], manifest_sha256=session.manifest.hash,
                      model=MODEL, effort=session.manifest.data['effort'], accepted=False, publication=None,
                      paid_calls=0 if session.ledger.offline else 1, ready_for_acceptance=False)
        # Includes exact proposal, all successful materialisations, failed shared
        # strict checks, contextual concerns and independent calculation findings.
        durable_file(session.folder / (slot + '-result.json'), (canonical(result) + '\n').encode())
        if result['status'] not in CANDIDATES: fail('assessment_operational_failure', 'Integrity or unexpected assessment failure; no next slot.')
        session.completed(r, result); return result
    except BaseException as e:
        http = getattr(e, 'response', None)
        if r is not None and not saved and isinstance(getattr(http, 'content', None), bytes):
            durable_file(session.folder / (slot + '-response.raw'), http.content)
            r['raw_sha256'] = hashlib.sha256(http.content).hexdigest()
        if r is not None:
            r.update(status='failed_reconciled' if 'cost' in r else 'failed_reservation_retained',
                     failure={'code': getattr(e, 'code', 'execution_failure'), 'type': type(e).__name__},
                     total_execution_seconds=time.perf_counter() - started)
        if not session.closed and session.lock.file is not None and session.run['status'] == 'active':
            session.stop('stopped', getattr(e, 'code', 'execution_failure'))
        raise
    finally:
        if client is not None and hasattr(client, 'close'):
            try: client.close()
            except BaseException:
                if not session.closed and session.lock.file is not None: session.stop('stopped', 'client_close_failure')
                raise
