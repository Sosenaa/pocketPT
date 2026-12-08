"""Shared capability dispatch. No discipline-specific programming branches."""
from .contracts import CONTRACT_VERSION, CoachingError, Outcome


def generate(request, registry, provider):
    if request.contract_version != CONTRACT_VERSION:
        raise CoachingError('unsupported_version', 'Unsupported coaching request version.')
    module = registry.resolve(request.discipline_id)
    if not callable(getattr(module,'generate',None)):
        raise CoachingError('unsupported_operation','Use the roadmap-first planning lifecycle for this discipline.')
    result = module.generate(request, provider)
    if not isinstance(result, Outcome) or result.contract_version != CONTRACT_VERSION:
        raise CoachingError('invalid_result', 'The discipline returned an incompatible outcome.')
    return result


def read_history(module_id, payload, registry):
    return registry.resolve(module_id, generation=False).read_history(payload)
