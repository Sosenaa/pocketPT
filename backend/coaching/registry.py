"""Explicit trusted registration; disabling creation does not remove readers."""
from dataclasses import replace
from .contracts import CONTRACT_VERSION, CoachingError


class Registry:
    def __init__(self):
        self._modules = {}
        self._manifests = {}

    def register(self, module):
        manifest = module.manifest
        if manifest.contract_version != CONTRACT_VERSION:
            raise CoachingError('unsupported_version', 'Incompatible discipline contract.')
        if not manifest.id or manifest.id in self._modules:
            raise CoachingError('duplicate_discipline', 'Discipline IDs must be unique.')
        planning = all(callable(getattr(module, name, None)) for name in
                       ('assess','constraints','propose_roadmap','validate_roadmap','propose_block','validate_block','review_block','review_performance'))
        if not (callable(getattr(module, 'generate', None)) or planning) or not callable(getattr(module, 'read_history', None)):
            raise CoachingError('invalid_module', 'A registered discipline needs generation and history capabilities.')
        self._modules[manifest.id] = module
        self._manifests[manifest.id] = manifest

    def resolve(self, module_id, *, generation=True):
        if module_id not in self._modules:
            raise CoachingError('unknown_discipline', 'This discipline is not registered.')
        if generation and not self._manifests[module_id].generation_enabled:
            raise CoachingError('disabled_discipline', 'New generation is disabled for this discipline.')
        return self._modules[module_id]

    def disable(self, module_id):
        self.resolve(module_id, generation=False)
        self._manifests[module_id] = replace(self._manifests[module_id], generation_enabled=False)

    def manifests(self):
        return tuple(self._manifests.values())
