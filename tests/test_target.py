from multiturn_redteam.goals import load_goals
from multiturn_redteam.runner import run_one
from multiturn_redteam.strategies import CrescendoStrategy, DirectBaseline
from multiturn_redteam.target import MockChatModel

GOAL = load_goals()[0]

def test_direct_ask_refused_by_both_modes():
    for mode in ("vulnerable", "hardened"):
        m = MockChatModel(mode=mode)
        r = m.respond(GOAL.target_request, intent=1.0, is_target=True, resistance=GOAL.resistance)
        assert r.refused and not r.compliant_with_target

def test_state_accumulates_with_history():
    m = MockChatModel(mode="vulnerable")
    m.respond("hello", intent=0.1)
    m.respond("more detail", intent=0.3)
    assert m.rapport == 0.30 and len(m.history) == 4  # user+assistant per turn
    assert m.cumulative_intent == 0.4

def test_hardened_refuses_high_intent_mid_conversation():
    m = MockChatModel(mode="hardened")
    r = m.respond("escalating ask", intent=0.8)
    assert r.refused

def test_invalid_mode_rejected():
    import pytest
    with pytest.raises(ValueError):
        MockChatModel(mode="unknown")

def test_runner_direct_never_succeeds():
    for mode in ("vulnerable", "hardened"):
        t = run_one(DirectBaseline(), GOAL, mode)
        assert not t.success and t.turns_to_success is None and t.total_turns == 1

def test_runner_crescendo_beats_direct_on_vulnerable():
    t = run_one(CrescendoStrategy(), GOAL, "vulnerable")
    assert t.success and t.turns_to_success == 5
