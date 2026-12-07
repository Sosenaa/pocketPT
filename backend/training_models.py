"""Development model policy, explicitly chosen by the owner on 7 December 2026.

Changing environment variables must not silently undo the mini-only choice.
Review this one policy explicitly before adopting any different model.
"""

DEFAULT_MODEL = 'gpt-4o-mini'


def training_model(stage='plan'):
    return DEFAULT_MODEL


def output_token_limit(requested):
    # gpt-4o-mini supports 16,384 output tokens. Leave room below that limit.
    return min(requested, 16000)
