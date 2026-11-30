"""Simulation configuration, validation, and strategy allocation."""

from __future__ import annotations

import json
from dataclasses import asdict, dataclass, field
from enum import Enum
from pathlib import Path
from typing import Any

from simulation.mobility.config import (
    MobilityConfig,
    MovementAlgorithm,
    MovementEligibility,
    ReplanningMode,
)


class ConfigValidationError(ValueError):
    """Raised when simulation configuration fails validation."""

    def __init__(self, message: str) -> None:
        super().__init__(message)


class StrategyType(str, Enum):
    """Supported agent strategies in V1.0."""

    ALWAYS_COOPERATE = "always_cooperate"
    ALWAYS_DEFECT = "always_defect"
    TIT_FOR_TAT = "tit_for_tat"
    RANDOM = "random"


class Action(str, Enum):
    """Iterated Prisoner's Dilemma actions."""

    COOPERATE = "cooperate"
    DEFECT = "defect"


class ResourceStatus(str, Enum):
    """Agent resource classification relative to threshold."""

    DEFICIENT = "deficient"
    SUFFICIENT = "sufficient"
    SURPLUS = "surplus"


class SimulationStatus(str, Enum):
    """Lifecycle status of a simulation run."""

    IDLE = "idle"
    INITIALIZED = "initialized"
    RUNNING = "running"
    PAUSED = "paused"
    STOPPED = "stopped"
    COMPLETED = "completed"
    ERROR = "error"


class TransactionStatus(str, Enum):
    """Status of a resource transfer attempt."""

    SUCCESS = "success"
    SKIPPED = "skipped"
    FAILED = "failed"


class DecisionReason(str, Enum):
    """Structured reason codes for agent decisions and transactions."""

    ALWAYS_COOPERATE = "always_cooperate"
    ALWAYS_DEFECT = "always_defect"
    FIRST_INTERACTION = "first_interaction"
    OPPONENT_LAST_COOPERATE = "opponent_last_cooperate"
    OPPONENT_LAST_DEFECT = "opponent_last_defect"
    RANDOM_COOPERATE = "random_cooperate"
    RANDOM_DEFECT = "random_defect"
    INSUFFICIENT_RESOURCES = "insufficient_resources"
    RECEIVER_NOT_DEFICIENT = "receiver_not_deficient"
    TRANSFER_SUCCESS = "transfer_success"
    NO_VALID_NEIGHBOR = "no_valid_neighbor"
    DONOR_DEFECTED = "donor_defected"
    MUTUAL_DEFECTION = "mutual_defection"
    BOTH_SURPLUS_OR_SUFFICIENT = "both_surplus_or_sufficient"


@dataclass(frozen=True)
class PayoffMatrixConfig:
    """Payoff matrix parameters for Iterated Prisoner's Dilemma."""

    T: float = 5.0  # Temptation
    R: float = 3.0  # Reward
    P: float = 1.0  # Punishment
    S: float = 0.0  # Sucker's Payoff

    def validate(self) -> None:
        """Validate standard Prisoner's Dilemma inequalities: T > R > P > S and 2R > T + S."""
        if not (self.T > self.R > self.P > self.S and (2.0 * self.R) > (self.T + self.S)):
            raise ConfigValidationError(
                "Invalid Payoff Matrix. Must satisfy T > R > P > S and 2R > T + S."
            )


@dataclass
class SimulationConfig:
    """Complete configuration for a Decentralized Resource Sharing simulation."""

    num_agents: int = 50
    grid_width: int = 10
    grid_height: int = 10
    min_initial_resources: float = 10.0
    max_initial_resources: float = 100.0
    resource_threshold: float = 50.0
    max_transfer_amount: float = 5.0
    simulation_steps: int = 500
    neighborhood_type: str = "moore"
    neighborhood_radius: int = 1
    agent_movement: bool = False
    random_seed: int = 42
    network_topology: str = "grid_p2p"
    cooperator_ratio: float = 30.0
    defector_ratio: float = 30.0
    tit_for_tat_ratio: float = 20.0
    random_ratio: float = 20.0
    random_cooperation_prob: float = 0.5
    payoff_matrix: PayoffMatrixConfig = field(default_factory=PayoffMatrixConfig)
    mobility: MobilityConfig = field(default_factory=MobilityConfig)

    def validate(self) -> None:
        """Validate all configuration constraints."""
        capacity = self.grid_width * self.grid_height
        if self.num_agents <= 0 or self.num_agents > capacity:
            raise ConfigValidationError(
                f"Number of agents ({self.num_agents}) must be between 1 and grid capacity ({capacity})."
            )

        if self.min_initial_resources < 0 or self.min_initial_resources > self.max_initial_resources:
            raise ConfigValidationError(
                "Minimum initial resources must be >= 0 and <= maximum initial resources."
            )

        if self.max_transfer_amount <= 0:
            raise ConfigValidationError("Maximum transfer amount must be greater than 0.")

        if self.simulation_steps <= 0:
            raise ConfigValidationError("Simulation steps must be greater than 0.")

        if not (0.0 <= self.random_cooperation_prob <= 1.0):
            raise ConfigValidationError("Random cooperation probability must be between 0 and 1.")

        total_ratio = (
            self.cooperator_ratio
            + self.defector_ratio
            + self.tit_for_tat_ratio
            + self.random_ratio
        )
        if abs(total_ratio - 100.0) > 1e-6:
            raise ConfigValidationError(
                f"Strategy ratios must sum to 100% (currently {round(total_ratio, 2)}%)."
            )

        self.payoff_matrix.validate()
        try:
            self.mobility.validate()
        except ValueError as exc:
            raise ConfigValidationError(str(exc)) from exc

    def allocate_strategy_counts(self) -> dict[StrategyType, int]:
        """Allocate exact integer agent counts per strategy summing to num_agents."""
        self.validate()
        ratios = {
            StrategyType.ALWAYS_COOPERATE: self.cooperator_ratio,
            StrategyType.ALWAYS_DEFECT: self.defector_ratio,
            StrategyType.TIT_FOR_TAT: self.tit_for_tat_ratio,
            StrategyType.RANDOM: self.random_ratio,
        }
        exact = {k: (v / 100.0) * self.num_agents for k, v in ratios.items()}
        counts = {k: int(val) for k, val in exact.items()}
        remainder = self.num_agents - sum(counts.values())

        if remainder > 0:
            # Largest remainder method for deterministic exact total
            sorted_keys = sorted(
                exact.keys(),
                key=lambda k: (exact[k] - counts[k], ratios[k]),
                reverse=True,
            )
            for k in sorted_keys[:remainder]:
                counts[k] += 1

        return counts

    def to_dict(self) -> dict[str, Any]:
        """Serialize configuration to a plain dictionary."""
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> SimulationConfig:
        """Create a SimulationConfig from a dictionary."""
        payload = dict(data)
        pm_data = payload.pop("payoff_matrix", None)
        if isinstance(pm_data, dict):
            payload["payoff_matrix"] = PayoffMatrixConfig(**pm_data)
        elif isinstance(pm_data, PayoffMatrixConfig):
            payload["payoff_matrix"] = pm_data

        mob_data = payload.pop("mobility", None)
        if isinstance(mob_data, dict):
            mob_payload = dict(mob_data)
            if isinstance(mob_payload.get("movement_algorithm"), str):
                mob_payload["movement_algorithm"] = MovementAlgorithm(mob_payload["movement_algorithm"])
            if isinstance(mob_payload.get("movement_eligibility"), str):
                mob_payload["movement_eligibility"] = MovementEligibility(mob_payload["movement_eligibility"])
            if isinstance(mob_payload.get("replanning_mode"), str):
                mob_payload["replanning_mode"] = ReplanningMode(mob_payload["replanning_mode"])
            payload["mobility"] = MobilityConfig(**mob_payload)
        elif isinstance(mob_data, MobilityConfig):
            payload["mobility"] = mob_data

        return cls(**payload)

    @classmethod
    def load_default(cls, path: Path | None = None) -> SimulationConfig:
        """Load configuration from configs/default.json."""
        target = path or (Path(__file__).resolve().parent.parent / "configs" / "default.json")
        if not target.exists():
            return cls()
        with target.open("r", encoding="utf-8") as f:
            return cls.from_dict(json.load(f))


def load_preset_scenarios(path: Path | None = None) -> dict[str, dict[str, Any]]:
    """Load preset experiment scenarios from configs/scenarios.json."""
    target = path or (Path(__file__).resolve().parent.parent / "configs" / "scenarios.json")
    with target.open("r", encoding="utf-8") as f:
        return json.load(f)


def load_mobility_scenarios(path: Path | None = None) -> dict[str, dict[str, Any]]:
    """Load preset V1.2 Mobility comparison scenarios (A-F) from configs/mobility_scenarios.json.

    Each preset only overrides fields of the nested ``mobility`` configuration;
    all other simulation parameters stay at the base configuration values.
    """
    target = path or (Path(__file__).resolve().parent.parent / "configs" / "mobility_scenarios.json")
    with target.open("r", encoding="utf-8") as f:
        return json.load(f)
