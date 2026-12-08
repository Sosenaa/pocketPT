"""Preserve the existing generation algorithm and payload exactly."""
from copy import deepcopy
from ..contracts import Manifest, Outcome, Request, Owner
from ..registry import Registry
from ..orchestrator import generate
from .provider import MiniProvider


class LegacyResistance:
    manifest = Manifest('legacy-resistance', '1.0.0', ('legacy',), ('legacy.targets',), {}, 'legacy-2026-12-07')

    def __init__(self, callback):
        self.callback = callback

    def generate(self, request, provider):
        payload = self.callback(provider, dict(request.context))
        status = {'keep': 'hold', 'needs_information': 'needs_information'}.get(payload.get('decision'), 'proposal')
        return Outcome(status, payload)

    def read_history(self, payload):
        return deepcopy(payload)


def generate_legacy(client, context, callback):
    registry = Registry()
    registry.register(LegacyResistance(callback))
    owner_id = context.get('_owner_id')
    request = Request('legacy-resistance', context, Owner(owner_id) if owner_id is not None else None)
    # The adapter also preserves existing non-resistance legacy routing. No new
    # specialist semantics are selected by this compatibility entry point.
    return generate(request, registry, MiniProvider(client)).payload
