"""Trusted composition root; no user-controlled imports or automatic discovery."""
import json
from pathlib import Path
from ..registry import Registry
from ..disciplines.hypertrophy import Hypertrophy


def default_registry():
    root=Path(__file__).resolve().parents[1]/'disciplines'
    knowledge=json.loads((root/'hypertrophy_evidence.json').read_text(encoding='utf-8'))
    rubric=json.loads((root/'hypertrophy_review_rubric.json').read_text(encoding='utf-8'))
    registry=Registry()
    registry.register(Hypertrophy(knowledge,rubric))
    return registry
