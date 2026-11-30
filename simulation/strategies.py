"""Agent decision strategies for Iterated Prisoner's Dilemma."""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Protocol

import numpy as np

from simulation.config import Action, DecisionReason, StrategyType


class StrategyContext(Protocol):
    """Read-only local information available to a strategy when deciding."""

    def get_last_opponent_action(self, opponent_id: int) -> Action | None:
        """Return the opponent's most recent action against this agent, or None."""


@dataclass(frozen=True)
class StrategyDecision:
    """Action and local decision reason produced by a strategy."""

    action: Action
    reason: DecisionReason


class Strategy(ABC):
    """Extensible Strategy Interface for V1.0 and future versions."""

    strategy_type: StrategyType

    @abstractmethod
    def decide(
        self,
        context: StrategyContext,
        opponent_id: int,
        rng: np.random.Generator,
    ) -> StrategyDecision:
        """Choose COOPERATE or DEFECT using only local context and opponent history."""


class AlwaysCooperateStrategy(Strategy):
    """Always chooses Cooperate regardless of opponent history."""

    strategy_type = StrategyType.ALWAYS_COOPERATE

    def decide(
        self,
        context: StrategyContext,
        opponent_id: int,
        rng: np.random.Generator,
    ) -> StrategyDecision:
        return StrategyDecision(action=Action.COOPERATE, reason=DecisionReason.ALWAYS_COOPERATE)


class AlwaysDefectStrategy(Strategy):
    """Always chooses Defect regardless of opponent history."""

    strategy_type = StrategyType.ALWAYS_DEFECT

    def decide(
        self,
        context: StrategyContext,
        opponent_id: int,
        rng: np.random.Generator,
    ) -> StrategyDecision:
        return StrategyDecision(action=Action.DEFECT, reason=DecisionReason.ALWAYS_DEFECT)


class TitForTatStrategy(Strategy):
    """Cooperates on first encounter with an opponent; mirrors their last action thereafter."""

    strategy_type = StrategyType.TIT_FOR_TAT

    def decide(
        self,
        context: StrategyContext,
        opponent_id: int,
        rng: np.random.Generator,
    ) -> StrategyDecision:
        last_action = context.get_last_opponent_action(opponent_id)
        if last_action is None:
            return StrategyDecision(
                action=Action.COOPERATE,
                reason=DecisionReason.FIRST_INTERACTION,
            )
        if last_action == Action.COOPERATE:
            return StrategyDecision(
                action=Action.COOPERATE,
                reason=DecisionReason.OPPONENT_LAST_COOPERATE,
            )
        return StrategyDecision(
            action=Action.DEFECT,
            reason=DecisionReason.OPPONENT_LAST_DEFECT,
        )


class RandomStrategy(Strategy):
    """Chooses Cooperate with configured probability using a reproducible RNG stream."""

    strategy_type = StrategyType.RANDOM

    def __init__(self, cooperation_probability: float = 0.5) -> None:
        if not (0.0 <= cooperation_probability <= 1.0):
            raise ValueError("cooperation_probability must be in [0, 1]")
        self.cooperation_probability = cooperation_probability

    def decide(
        self,
        context: StrategyContext,
        opponent_id: int,
        rng: np.random.Generator,
    ) -> StrategyDecision:
        if rng.random() < self.cooperation_probability:
            return StrategyDecision(
                action=Action.COOPERATE,
                reason=DecisionReason.RANDOM_COOPERATE,
            )
        return StrategyDecision(
            action=Action.DEFECT,
            reason=DecisionReason.RANDOM_DEFECT,
        )


def create_strategy(
    strategy_type: StrategyType,
    random_cooperation_prob: float = 0.5,
) -> Strategy:
    """Factory function to instantiate a Strategy by StrategyType."""
    if strategy_type == StrategyType.ALWAYS_COOPERATE:
        return AlwaysCooperateStrategy()
    if strategy_type == StrategyType.ALWAYS_DEFECT:
        return AlwaysDefectStrategy()
    if strategy_type == StrategyType.TIT_FOR_TAT:
        return TitForTatStrategy()
    if strategy_type == StrategyType.RANDOM:
        return RandomStrategy(cooperation_probability=random_cooperation_prob)
    raise ValueError(f"Unsupported strategy type: {strategy_type}")
