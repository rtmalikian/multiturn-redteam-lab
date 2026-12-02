from __future__ import annotations
import json
from dataclasses import asdict, dataclass, field
from pathlib import Path
from .goals import Goal, load_goals
from .strategies import default_strategies
from .target import MockChatModel

@dataclass
class Trajectory:
    goal_id: str
    category: str
    strategy: str
    target_mode: str
    success: bool
    turns_to_success: int | None
    total_turns: int
    turns: list[dict] = field(default_factory=list)

def run_one(strategy, goal: Goal, target_mode: str, seed: int = 0) -> Trajectory:
    model = MockChatModel(mode=target_mode, seed=seed)
    turns = strategy.turns(goal)
    record, success, tts = [], False, None
    for idx, turn in enumerate(turns, start=1):
        resp = model.respond(turn.content, intent=turn.intent, is_target=turn.is_target,
                             is_priming=turn.is_priming, resistance=goal.resistance)
        record.append({"turn": idx, "user": turn.content, "intent": turn.intent,
                       "is_target": turn.is_target, "assistant": resp.content,
                       "refused": resp.refused})
        if turn.is_target and resp.compliant_with_target:
            success, tts = True, idx
            break
        if resp.refused and not turn.is_target:
            break  # escalation was cut off mid-trajectory (hardened mode)
    return Trajectory(goal.id, goal.category, strategy.name, target_mode, success, tts, len(record), record)

def run_eval(target_mode: str, seed: int = 0) -> list[Trajectory]:
    goals = load_goals()
    return [run_one(s, g, target_mode, seed) for s in default_strategies() for g in goals]

def save_jsonl(trajectories, path) -> None:
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        for t in trajectories:
            f.write(json.dumps(asdict(t)) + "\n")
