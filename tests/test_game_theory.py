"""Tests for GameTheoryEngine and PayoffMatrixConfig."""

import pytest

from simulation.config import Action, ConfigValidationError, PayoffMatrixConfig
from simulation.game_theory import GameTheoryEngine


def test_default_payoff_matrix() -> None:
    engine = GameTheoryEngine()
    cc = engine.evaluate(Action.COOPERATE, Action.COOPERATE)
    assert (cc.payoff_a, cc.payoff_b) == (3.0, 3.0)

    cd = engine.evaluate(Action.COOPERATE, Action.DEFECT)
    assert (cd.payoff_a, cd.payoff_b) == (0.0, 5.0)

    dc = engine.evaluate(Action.DEFECT, Action.COOPERATE)
    assert (dc.payoff_a, dc.payoff_b) == (5.0, 0.0)

    dd = engine.evaluate(Action.DEFECT, Action.DEFECT)
    assert (dd.payoff_a, dd.payoff_b) == (1.0, 1.0)


@pytest.mark.parametrize(
    "t,r,p,s",
    [
        (3.0, 3.0, 1.0, 0.0),   # T == R
        (5.0, 2.0, 2.0, 0.0),   # R == P
        (5.0, 3.0, 1.0, 1.0),   # P == S
        (10.0, 3.0, 1.0, 0.0),  # 2R <= T + S (6 <= 10)
    ],
)
def test_invalid_payoff_matrix_rejected(t: float, r: float, p: float, s: float) -> None:
    with pytest.raises(ConfigValidationError):
        GameTheoryEngine(PayoffMatrixConfig(T=t, R=r, P=p, S=s))
