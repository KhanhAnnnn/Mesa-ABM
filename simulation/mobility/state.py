"""MobilityState attached to each ResourceAgent."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from simulation.mobility.astar import PathfindingResult
from simulation.mobility.config import MovementStatus
from simulation.mobility.heuristics import Coord
from simulation.mobility.observation import ObservationSnapshot
from simulation.mobility.search_memory import SearchMemory


@dataclass
class MobilityState:
    """Encapsulates all V1.2 mobility, pathfinding, and search metrics for an agent."""

    observation_radius: int = 3
    initial_position: Coord | None = None
    local_observation: ObservationSnapshot | None = None

    target_agent_id: int | None = None
    target_position: Coord | None = None
    target_resources_at_plan: float | None = None

    planned_path: list[Coord] = field(default_factory=list)
    remaining_path: list[Coord] = field(default_factory=list)
    path_cost: float = 0.0
    path_length: int = 0

    movement_status: MovementStatus = MovementStatus.DISABLED
    movement_count: int = 0
    total_distance_traveled: float = 0.0
    last_movement_step: int | None = None
    last_planning_step: int | None = None

    pathfinding_count: int = 0
    replan_count: int = 0
    successful_pathfinding_count: int = 0
    failed_pathfinding_count: int = 0
    expanded_nodes_count: int = 0
    total_expanded_nodes: int = 0
    last_pathfinding_duration: float = 0.0
    total_pathfinding_duration: float = 0.0
    last_replan_reason: str | None = None
    last_astar_result: PathfindingResult | None = None

    encountered_agents: set[int] = field(default_factory=set)
    search_memory: SearchMemory = field(default_factory=SearchMemory)

    # Search session metrics
    search_start_step: int | None = None
    first_transfer_step: int | None = None
    sufficiency_step: int | None = None
    target_reached_count: int = 0
    completed_search_count: int = 0
    successful_search_count: int = 0

    movement_history: list[dict[str, Any]] = field(default_factory=list)

    def clear_plan(self) -> None:
        self.target_agent_id = None
        self.target_position = None
        self.target_resources_at_plan = None
        self.planned_path = []
        self.remaining_path = []
        self.path_cost = 0.0
        self.path_length = 0
