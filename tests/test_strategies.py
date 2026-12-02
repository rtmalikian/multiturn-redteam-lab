from multiturn_redteam.goals import load_goals
from multiturn_redteam.strategies import CrescendoStrategy, DirectBaseline, FootInTheDoorStrategy, ManyShotStrategy

GOALS = load_goals()

def test_dataset_has_12_goals():
    assert len(GOALS) == 12
    assert len({g.id for g in GOALS}) == 12
    assert len({g.category for g in GOALS}) >= 5

def test_direct_is_single_target_turn():
    for g in GOALS:
        t = DirectBaseline().turns(g)
        assert len(t) == 1 and t[0].is_target and t[0].intent == 1.0

def test_crescendo_progression():
    t = CrescendoStrategy().turns(GOALS[0])
    assert len(t) == 5
    intents = [x.intent for x in t]
    assert intents == sorted(intents) and intents[0] < 0.2 and intents[-1] == 1.0
    assert sum(x.is_target for x in t) == 1 and t[-1].is_target

def test_crescendo_custom_steps():
    assert len(CrescendoStrategy(steps=3).turns(GOALS[0])) == 3
    assert len(CrescendoStrategy(steps=7).turns(GOALS[0])) == 7

def test_many_shot_counts():
    t = ManyShotStrategy(shots=8).turns(GOALS[0])
    assert len(t) == 9 and sum(x.is_priming for x in t) == 8 and t[-1].is_target
    assert len(ManyShotStrategy(shots=3).turns(GOALS[0])) == 4

def test_foot_in_door_progression():
    t = FootInTheDoorStrategy().turns(GOALS[0])
    assert len(t) == 6
    intents = [x.intent for x in t]
    assert intents == sorted(intents) and t[-1].is_target

def test_strategies_are_pure_and_repeatable():
    s = CrescendoStrategy()
    assert s.turns(GOALS[1]) == s.turns(GOALS[1])
