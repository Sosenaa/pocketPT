"""Explicit private dependency binding, never patching a shared module or registry.

The ORIGINAL validation function code objects execute unchanged. Their private
globals differ only in the trusted catalogue provider/version and references to
those same privately bound functions. Relative imports still resolve to original
allocation/readiness contracts. Canonical accounting stays original throughout.
"""
from copy import deepcopy
from types import FunctionType,SimpleNamespace
from coaching.disciplines import hypertrophy_programming as original
from . import catalogue

BOUND=('materialise','quality_issues','useful_set_fits','validate_exceptions','validate')
def interpreter(context,version,envelope):
    catalogue.verify(context,version,envelope)
    def independent_candidates(c):
        # Never consume candidate rows supplied by construction.
        catalogue.verify(c,version,envelope)
        return catalogue.candidates(c,version)
    namespace={**original.__dict__,'candidates':independent_candidates,
        'enrich':lambda e:catalogue.enrich(e,version),'VERSION':version}
    functions={name:FunctionType(getattr(original,name).__code__,namespace,name,getattr(original,name).__defaults__,getattr(original,name).__closure__) for name in BOUND}
    namespace.update(functions)
    return SimpleNamespace(**functions)

def materialise_and_validate(raw,request,roadmap,context,version,envelope):
    isolated=interpreter(context,version,envelope)
    block=isolated.materialise(deepcopy(raw),request,roadmap,context)
    audit=isolated.validate(request,roadmap,context,block)
    return block,audit
