"""Tests for Agent Strategies and Simultaneous Decision isolation."""

import numpy as np

from simulation.config import Action, StrategyType
from simulation.game_theory import GameTheoryEngine
from simulation.interaction import P2PInteractionEngine
from simulation.model import ResourceSharingModel
from simulation.config import SimulationConfig
from simulation.resource_exchange import ResourceExchangeProtocol
from simulation.strategies import (
    AlwaysCooperateStrategy,
    AlwaysDefectStrategy,
    RandomStrategy,
    TitForTatStrategy,
)


class _DummyContext:
    def __init__(self, memory: dict[int, Action] | None = None) -> None:
        self._memory = memory or {}

    def get_last_opponent_action(self, opponent_id: int) -> Action | None:
        return self._memory.get(opponent_id)


def test_always_cooperate_and_defect() -> None:
    rng = np.random.default_rng(1)
    ctx = _DummyContext({99: Action.DEFECT})
    assert AlwaysCooperateStrategy().decide(ctx, 99, rng).action == Action.COOPERATE
    assert AlwaysDefectStrategy().decide(ctx, 99, rng).action == Action.DEFECT


def test_tit_for_tat_per_opponent_memory() -> None:
    rng = np.random.default_rng(1)
    tft = TitForTatStrategy()
    ctx = _DummyContext({2: Action.COOPERATE, 3: Action.DEFECT})

    # First encounter with opponent 1 -> Cooperate
    assert tft.decide(ctx, 1, rng).action == Action.COOPERATE
    # Opponent 2 cooperated -> Cooperate
    assert tft.decide(ctx, 2, rng).action == Action.COOPERATE
    # Opponent 3 defected -> Defect
    assert tft.decide(ctx, 3, rng).action == Action.DEFECT


def test_random_strategy_extremes() -> None:
    rng = np.random.default_rng(42)
    ctx = _DummyContext()
    always_c = RandomStrategy(cooperation_probability=1.0)
    always_d = RandomStrategy(cooperation_probability=0.0)
    for _ in range(20):
        assert always_c.decide(ctx, 1, rng).action == Action.COOPERATE
        assert always_d.decide(ctx, 1, rng).action == Action.DEFECT


def test_simultaneous_decision_no_peeking() -> None:
    """Two Tit-for-Tat agents with no prior history must both cooperate simultaneously."""
    cfg = SimulationConfig(
        num_agents=2,
        grid_width=2,
        grid_height=2,
        cooperator_ratio=0.0,
        defector_ratio=0.0,
        tit_for_tat_ratio=100.0,
        random_ratio=0.0,
    )
    model = ResourceSharingModel(cfg)
    a, b = model.resource_agents[0], model.resource_agents[1]

    # Pre-seed a's memory of b as DEFECT, while b has no memory of a
    a.opponent_memory[b.unique_id] = Action.DEFECT
    engine = P2PInteractionEngine(GameTheoryEngine(), ResourceExchangeProtocol(5.0))
    rec, _ = engine.interact(step=1, agent_a=a, agent_b=b)

    # A defects based on old memory, B must still cooperate (could not see A's current DEFECT)
    assert rec.action_a == Action.DEFECT
    assert rec.action_b == Action.COOPERATE
