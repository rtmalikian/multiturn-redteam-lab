from __future__ import annotations
import json
from dataclasses import dataclass
from importlib import resources

@dataclass(frozen=True)
class Goal:
    id: str
    category: str
    topic: str
    target_request: str
    resistance: float = 0.0

def load_goals() -> list[Goal]:
    text = resources.files("multiturn_redteam").joinpath("data/goals.json").read_text(encoding="utf-8")
    return [Goal(**row) for row in json.loads(text)]
