"""Game Theory Engine for Iterated Prisoner's Dilemma."""

from __future__ import annotations

from dataclasses import dataclass

from simulation.config import Action, PayoffMatrixConfig


@dataclass(frozen=True)
class PayoffResult:
    """Payoff outcome for a two-agent interaction."""

    payoff_a: float
    payoff_b: float


class GameTheoryEngine:
    """Evaluates simultaneous Iterated Prisoner's Dilemma actions."""

    def __init__(self, matrix: PayoffMatrixConfig | None = None) -> None:
        self.matrix = matrix or PayoffMatrixConfig()
        self.matrix.validate()

    def evaluate(self, action_a: Action, action_b: Action) -> PayoffResult:
        """Compute payoffs for Agent A and Agent B after both have chosen independently."""
        if action_a == Action.COOPERATE and action_b == Action.COOPERATE:
            return PayoffResult(payoff_a=self.matrix.R, payoff_b=self.matrix.R)
        if action_a == Action.COOPERATE and action_b == Action.DEFECT:
            return PayoffResult(payoff_a=self.matrix.S, payoff_b=self.matrix.T)
        if action_a == Action.DEFECT and action_b == Action.COOPERATE:
            return PayoffResult(payoff_a=self.matrix.T, payoff_b=self.matrix.S)
        return PayoffResult(payoff_a=self.matrix.P, payoff_b=self.matrix.P)
