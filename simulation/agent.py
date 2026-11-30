"""ResourceAgent implementation for Decentralized Resource Sharing."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

import mesa
import numpy as np

from simulation.config import Action, DecisionReason, ResourceStatus, StrategyType
from simulation.mobility.state import MobilityState
from simulation.strategies import Strategy, StrategyDecision, create_strategy

if TYPE_CHECKING:
    from simulation.model import ResourceSharingModel


class ResourceAgent(mesa.Agent):
    """Autonomous agent with local observations, strategy, memory, and resources."""

    def __init__(
        self,
        model: ResourceSharingModel,
        initial_resources: float,
        resource_threshold: float,
        strategy_type: StrategyType,
        random_cooperation_prob: float = 0.5,
        decision_rng: np.random.Generator | None = None,
    ) -> None:
        super().__init__(model)
        self.initial_resources: float = float(initial_resources)
        self.resources: float = float(initial_resources)
        self.resource_threshold: float = float(resource_threshold)
        self.strategy_type: StrategyType = strategy_type
        self.strategy: Strategy = create_strategy(
            strategy_type=strategy_type,
            random_cooperation_prob=random_cooperation_prob,
        )
        self._decision_rng: np.random.Generator = (
            decision_rng if decision_rng is not None else np.random.default_rng()
        )

        self.cumulative_payoff: float = 0.0
        self.cooperation_count: int = 0
        self.defection_count: int = 0
        self.interaction_count: int = 0
        self.resources_sent: float = 0.0
        self.resources_received: float = 0.0
        self.successful_transactions: int = 0
        self.mobility: MobilityState = MobilityState(
            observation_radius=model.config.mobility.observation_radius
        )
        self.interaction_history: list[dict[str, Any]] = []
        self.opponent_memory: dict[int, Action] = {}
        self.last_action: Action | None = None
        self.last_interaction_step: int | None = None

    @property
    def position(self) -> tuple[int, int] | None:
        """Current (x, y) grid coordinates."""
        return self.pos

    @property
    def resource_status(self) -> ResourceStatus:
        """Classify current resources relative to threshold."""
        if self.resources < self.resource_threshold:
            return ResourceStatus.DEFICIENT
        if self.resources > self.resource_threshold:
            return ResourceStatus.SURPLUS
        return ResourceStatus.SUFFICIENT

    def get_surplus(self) -> float:
        """Return available surplus above threshold."""
        return max(0.0, self.resources - self.resource_threshold)

    def get_deficit(self) -> float:
        """Return resource deficit below threshold."""
        return max(0.0, self.resource_threshold - self.resources)

    def get_neighbor_agents(self) -> list[ResourceAgent]:
        """Observe neighboring agents in the local P2P neighborhood."""
        if self.pos is None:
            return []
        moore = self.model.config.neighborhood_type.lower() == "moore"
        radius = self.model.config.neighborhood_radius
        neighbors = self.model.grid.get_neighbors(
            self.pos,
            moore=moore,
            include_center=False,
            radius=radius,
        )
        return [n for n in neighbors if isinstance(n, ResourceAgent) and n.unique_id != self.unique_id]

    def select_partner(
        self,
        paired_agent_ids: set[int],
        rng: np.random.Generator,
    ) -> ResourceAgent | None:
        """Select an eligible unpaired neighbor for P2P interaction."""
        candidates = [
            neighbor
            for neighbor in self.get_neighbor_agents()
            if neighbor.unique_id not in paired_agent_ids
        ]
        if not candidates:
            return None
        idx = int(rng.integers(0, len(candidates)))
        return candidates[idx]

    def get_last_opponent_action(self, opponent_id: int) -> Action | None:
        """Retrieve the most recent remembered action of a specific opponent."""
        return self.opponent_memory.get(opponent_id)

    def decide_action(self, opponent_id: int) -> StrategyDecision:
        """Independently decide COOPERATE or DEFECT using only local context."""
        return self.strategy.decide(
            context=self,
            opponent_id=opponent_id,
            rng=self._decision_rng,
        )

    def record_interaction(
        self,
        step: int,
        opponent_id: int,
        own_action: Action,
        opponent_action: Action,
        payoff: float,
        reason: DecisionReason,
    ) -> None:
        """Update payoff, action counts, opponent memory, and personal history."""
        self.interaction_count += 1
        self.cumulative_payoff += float(payoff)
        self.last_action = own_action
        self.last_interaction_step = step

        if own_action == Action.COOPERATE:
            self.cooperation_count += 1
        else:
            self.defection_count += 1

        self.opponent_memory[opponent_id] = opponent_action
        self.interaction_history.append(
            {
                "step": step,
                "opponent_id": opponent_id,
                "own_action": own_action.value,
                "opponent_action": opponent_action.value,
                "payoff": float(payoff),
                "reason": reason.value,
                "resources_after": self.resources,
            }
        )
