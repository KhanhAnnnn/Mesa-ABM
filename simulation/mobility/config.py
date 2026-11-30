"""Configuration and enums for V1.2 Agent Mobility and A* Pathfinding."""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum


class MovementAlgorithm(str, Enum):
    A_STAR = "a_star"
    RANDOM_WALK = "random_walk"


class MovementEligibility(str, Enum):
    DEFICIENT_ONLY = "deficient_only"


class ReplanningMode(str, Enum):
    EVENT_DRIVEN = "event_driven"
    EVERY_STEP = "every_step"


class MovementStatus(str, Enum):
    DISABLED = "disabled"
    STATIONARY = "stationary"
    OBSERVING = "observing"
    SEARCHING = "searching"
    PATH_PLANNED = "path_planned"
    MOVING_TO_TARGET = "moving_to_target"
    EXPLORING = "exploring"
    IN_INTERACTION_RANGE = "in_interaction_range"
    WAITING_FOR_INTERACTION = "waiting_for_interaction"
    PATH_BLOCKED = "path_blocked"
    NO_VALID_TARGET = "no_valid_target"
    NO_VALID_PATH = "no_valid_path"
    RESOURCE_SUFFICIENT = "resource_sufficient"


class CellState(str, Enum):
    EMPTY = "empty"
    OCCUPIED = "occupied"
    SELF = "self"
    UNKNOWN = "unknown"


@dataclass
class MobilityConfig:
    """Mobility parameters (disabled by default to preserve V1.1 behavior)."""

    mobility_enabled: bool = False
    movement_algorithm: MovementAlgorithm = MovementAlgorithm.A_STAR
    movement_eligibility: MovementEligibility = MovementEligibility.DEFICIENT_ONLY
    observation_radius: int = 3
    movement_speed: int = 1
    movement_neighborhood: str = "same_as_interaction"
    orthogonal_movement_cost: float = 1.0
    diagonal_movement_cost: float = 1.0
    replanning_mode: ReplanningMode = ReplanningMode.EVENT_DRIVEN
    exploration_enabled: bool = True
    exploration_algorithm: str = "random_walk"
    resource_search_memory: bool = False
    failed_request_limit: int = 3
    target_cooldown_steps: int = 10
    resource_movement_cost: float = 0.0
    record_astar_trace: bool = True

    def validate(self) -> None:
        if self.observation_radius < 1:
            raise ValueError("observation_radius must be >= 1")
        if self.movement_speed < 1:
            raise ValueError("movement_speed must be >= 1")
        if self.orthogonal_movement_cost <= 0 or self.diagonal_movement_cost <= 0:
            raise ValueError("Movement costs must be > 0")
        if self.failed_request_limit < 1:
            raise ValueError("failed_request_limit must be >= 1")
        if self.target_cooldown_steps < 1:
            raise ValueError("target_cooldown_steps must be >= 1")
        if self.resource_movement_cost != 0.0:
            raise ValueError("resource_movement_cost must be 0 in V1.2")
