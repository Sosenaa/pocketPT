"""Slice A parity/ownership/provider contracts. All model responses are fixtures."""
from copy import deepcopy
from dataclasses import replace
from pathlib import Path
from types import SimpleNamespace
import ast
import json
import sqlite3
import time
import unittest
from unittest.mock import patch

from coaching.contracts import Manifest, Outcome, Owner, Request, ProviderTask, CoachingError
from coaching.registry import Registry
from coaching.orchestrator import generate, read_history
from coaching.feature import require_new_creation
from coaching.adapters.provider import MiniProvider, MockProvider
from coaching.adapters.repository import LegacyProgrammeReader
from scripts.audit_coaching_baseline import report, ROOT
import training_coach as coach


class RowingSeam:
    manifest = Manifest('test-rowing', 'fixture-1', ('practice',), ('timed.distance',),
                        {'type': 'object', 'properties': {'comfortable_seconds': {'type': 'integer'}}}, 'fixture-only')

    def generate(self, request, provider):
        return Outcome('proposal', {'seconds': request.context['comfortable_seconds']})

    def read_history(self, payload):
        return deepcopy(payload)


class FoundationTests(unittest.TestCase):
    def test_registry_dispatch_version_duplicate_disable_and_history(self):
        registry = Registry(); registry.register(RowingSeam())
        self.assertEqual(generate(Request('test-rowing', {'comfortable_seconds': 900}), registry, None).payload, {'seconds':900})
        with self.assertRaisesRegex(CoachingError, 'unique'): registry.register(RowingSeam())
        with self.assertRaisesRegex(CoachingError, 'version'): generate(Request('test-rowing', {}, contract_version=99), registry, None)
        module = RowingSeam(); module.manifest = replace(module.manifest, contract_version=99)
        with self.assertRaisesRegex(CoachingError, 'Incompatible'): Registry().register(module)
        registry.disable('test-rowing')
        with self.assertRaisesRegex(CoachingError, 'disabled'): generate(Request('test-rowing', {}), registry, None)
        self.assertEqual(read_history('test-rowing', {'seconds':900}, registry), {'seconds':900})
        with self.assertRaisesRegex(CoachingError, 'not registered'): registry.resolve('untrusted')

    def test_new_creation_is_off_and_requires_explicit_boolean_opt_in(self):
        for value in (None, False, 'true', '1', 1):
            with self.assertRaisesRegex(CoachingError, 'awaiting review'):
                require_new_creation({'COACHING_V2_ENABLED': value})
        require_new_creation({'COACHING_V2_ENABLED': True})

    def test_provider_model_deadline_call_limit_usage_and_failures(self):
        calls = []
        def create(**options):
            calls.append(options)
            return SimpleNamespace(output_text='{"ok":true}', usage={'input_tokens':10,'output_tokens':4})
        provider = MiniProvider(SimpleNamespace(responses=SimpleNamespace(create=create)), maximum_calls=1)
        task = ProviderTask('fixture', 'Fixture only.', {}, {'type':'object'}, 100)
        self.assertEqual(provider.complete(task), {'ok':True})
        self.assertEqual(provider.records[0]['usage'], {'input_tokens':10,'output_tokens':4})
        with self.assertRaisesRegex(CoachingError, 'call limit'): provider.complete(task)
        with self.assertRaisesRegex(CoachingError, 'Only gpt-4o-mini'): provider.create(model='unapproved', max_output_tokens=100)
        expired = MiniProvider(provider.client, deadline=time.monotonic()-1)
        with self.assertRaisesRegex(CoachingError, 'deadline'): expired.complete(task)
        self.assertEqual(len(calls), 1)
        def fail(**options): raise RuntimeError('provider unavailable')
        failed = MiniProvider(SimpleNamespace(responses=SimpleNamespace(create=fail)))
        with self.assertRaisesRegex(RuntimeError, 'unavailable'): failed.complete(task)
        self.assertEqual(failed.records[0]['status'], 'failed')
        mock = MockProvider(lambda t: {'task':t.name})
        self.assertEqual(mock.complete(task), {'task':'fixture'})

    def test_repository_owner_scope_preserves_historical_payload(self):
        con = sqlite3.connect(':memory:'); con.row_factory = sqlite3.Row
        try:
            con.execute('CREATE TABLE training_plans(id,user_id,plan_name,effective_from,coaching_json)')
            con.execute('INSERT INTO training_plans VALUES (1,7,?,?,?)', ('Old plan','2026-12-01',json.dumps({'legacy':True})))
            reader = LegacyProgrammeReader(con)
            self.assertEqual(reader.read(Owner(7),1)['programme'], {'legacy':True})
            for owner in (Owner(8), None):
                with self.assertRaisesRegex(CoachingError, 'not found'): reader.read(owner,1)
            for invalid in (0, -1, True, '7'):
                with self.assertRaises(CoachingError): Owner(invalid)
            self.assertEqual(con.execute('SELECT COUNT(*) FROM training_plans').fetchone()[0], 1)
        finally:
            con.close()

    def test_all_retained_cases_preserve_semantics_despite_explained_source_hash(self):
        old = json.loads((ROOT/'docs/baselines/coaching-2026-12-08.json').read_text(encoding='utf-8'))
        current = report()
        # Four later optional intent fields are empty in the historical
        # fixtures. Compare the original schema exactly, then verify their
        # defaults independently without rewriting the frozen baseline.
        original_schema=deepcopy(current['results'])
        for case in original_schema:
            for field in ('primary_priority_kind','primary_priority','secondary_priority_kind','secondary_priority'):
                self.assertEqual(case['profile'].pop(field), '')
        self.assertEqual(original_schema, old['results'])
        self.assertEqual(current['original_reproduction'], old['original_reproduction'])
        self.assertNotEqual(current['source_sha256']['training_coach.py'], old['source_sha256']['training_coach.py'])
        # The actual registered entry point and original algorithm must agree,
        # including their validation/metadata, on both controlled candidate policies.
        for case in old['results']:
            with self.subTest(case=case['case'], policy=case['selection_policy']):
                ctx = {'profile':case['profile'], 'body_details':{'trainingEnvironment':case['environment']},
                       'effective_from':'2026-12-08','recent_results':[], 'checkins':[],
                       'feedback':'','previous_programme':None}
                if case['case']=='poor_recovery': ctx['checkins']=[{'energy':'low','recovery':'poor'}]
                def create(**options):
                    name = options['text']['format']['name']
                    if name=='resistance_exercise_choices':
                        props=options['text']['format']['schema']['properties']['result']['anyOf'][0]['properties']['selections']['properties']
                        picks={}
                        for key,schema in props.items():
                            values=schema['enum']; preferred=next((k for k in ('deadlift','lying_leg_curl','cable_crunch') if k in values),None)
                            picks[key]=preferred if case['selection_policy']=='available_deadlift_variant' and preferred else values[0]
                        result={'decision':'select','assessment':'Synthetic controlled selections for compatibility verification.', 'selections':picks}
                    elif name=='training_quality_review':
                        result={'decision':'approve','assessment':'Fixture validates the compatibility path only.','issues':[],'questions':[]}
                    else: raise AssertionError(name)
                    return SimpleNamespace(output_text=json.dumps({'result':result}))
                client=SimpleNamespace(responses=SimpleNamespace(create=create))
                with patch('socket.socket.connect', side_effect=AssertionError('Network forbidden')):
                    expected=coach._generate_legacy_validated(client,deepcopy(ctx))
                    actual=coach.generate_validated(client,deepcopy(ctx))
                self.assertEqual(actual,expected)

    def test_domain_and_orchestration_have_no_infrastructure_imports(self):
        for path in (ROOT/'backend/coaching').glob('*.py'):
            tree=ast.parse(path.read_text(encoding='utf-8'))
            for node in ast.walk(tree):
                names=[alias.name for alias in node.names] if isinstance(node,ast.Import) else [node.module or ''] if isinstance(node,ast.ImportFrom) else []
                self.assertFalse(any(n.split('.')[0] in ('flask','sqlite3','openai','database') for n in names),str(path))


if __name__=='__main__': unittest.main()
