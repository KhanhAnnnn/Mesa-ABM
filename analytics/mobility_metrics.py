"""Mobility and Search research metrics for V1.2."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

from simulation.mobility.config import MovementStatus

if TYPE_CHECKING:
    from simulation.model import ResourceSharingModel


def compute_mobility_metrics(model: ResourceSharingModel) -> dict[str, Any]:
    """Compute step-level and cumulative mobility, pathfinding, and search metrics."""
    agents = model.resource_agents
    n = len(agents)
    if n == 0:
        return {
            "mobility_enabled": model.config.mobility.mobility_enabled,
            "total_movements": 0,
            "step_movements": 0,
            "moving_agents_count": 0,
            "searching_agents_count": 0,
            "stationary_agents_count": 0,
            "average_distance_traveled": 0.0,
            "total_distance_traveled": 0.0,
            "exploration_movement_count": 0,
            "target_oriented_movement_count": 0,
            "blocked_movement_count": 0,
            "pathfinding_count": 0,
            "replanning_count": 0,
            "successful_pathfinding_count": 0,
            "failed_pathfinding_count": 0,
            "pathfinding_success_rate": None,
            "average_path_length": 0.0,
            "average_expanded_nodes": 0.0,
            "average_pathfinding_execution_time": 0.0,
            "target_reached_count": 0,
            "target_reach_rate": None,
            "resource_acquisition_success_count": 0,
            "search_success_rate": None,
            "average_search_duration": None,
        }

    total_movements = len(model.movement_logs)
    step_movements = len(model.last_step_movements)
    moving_agents_count = len({r.agent_id for r in model.last_step_movements})

    searching_statuses = {
        MovementStatus.OBSERVING,
        MovementStatus.SEARCHING,
        MovementStatus.PATH_PLANNED,
        MovementStatus.MOVING_TO_TARGET,
        MovementStatus.EXPLORING,
        MovementStatus.IN_INTERACTION_RANGE,
        MovementStatus.WAITING_FOR_INTERACTION,
    }
    searching_agents_count = sum(
        1 for a in agents if a.mobility.movement_status in searching_statuses
    )
    stationary_agents_count = n - searching_agents_count

    total_dist = float(sum(a.mobility.total_distance_traveled for a in agents))
    avg_dist = total_dist / n

    exploration_cnt = sum(1 for r in model.movement_logs if r.movement_type == "exploration")
    target_cnt = sum(1 for r in model.movement_logs if r.movement_type == "target_seeking")
    blocked_cnt = sum(
        1 for a in agents if a.mobility.movement_status == MovementStatus.PATH_BLOCKED
    )

    pf_count = sum(a.mobility.pathfinding_count for a in agents)
    replan_count = sum(a.mobility.replan_count for a in agents)
    succ_pf = sum(a.mobility.successful_pathfinding_count for a in agents)
    fail_pf = sum(a.mobility.failed_pathfinding_count for a in agents)
    pf_rate = (succ_pf / pf_count * 100.0) if pf_count > 0 else None

    total_expanded = sum(a.mobility.total_expanded_nodes for a in agents)
    total_dur = sum(a.mobility.total_pathfinding_duration for a in agents)
    avg_expanded = (total_expanded / pf_count) if pf_count > 0 else 0.0
    avg_dur = (total_dur / pf_count) if pf_count > 0 else 0.0

    planned_lengths = [a.mobility.path_length for a in agents if a.mobility.path_length > 0]
    avg_path_len = (sum(planned_lengths) / len(planned_lengths)) if planned_lengths else 0.0

    search_starters = [a for a in agents if a.mobility.search_start_step is not None]
    reached_cnt = sum(1 for a in search_starters if a.mobility.target_reached_count > 0)
    acq_cnt = sum(1 for a in search_starters if a.mobility.first_transfer_step is not None)
    durations = [
        (a.mobility.sufficiency_step - a.mobility.search_start_step)
        for a in search_starters
        if a.mobility.sufficiency_step is not None and a.mobility.search_start_step is not None
    ]

    return {
        "mobility_enabled": model.config.mobility.mobility_enabled,
        "total_movements": total_movements,
        "step_movements": step_movements,
        "moving_agents_count": moving_agents_count,
        "searching_agents_count": searching_agents_count,
        "stationary_agents_count": stationary_agents_count,
        "average_distance_traveled": avg_dist,
        "total_distance_traveled": total_dist,
        "exploration_movement_count": exploration_cnt,
        "target_oriented_movement_count": target_cnt,
        "blocked_movement_count": blocked_cnt,
        "pathfinding_count": pf_count,
        "replanning_count": replan_count,
        "successful_pathfinding_count": succ_pf,
        "failed_pathfinding_count": fail_pf,
        "pathfinding_success_rate": pf_rate,
        "average_path_length": avg_path_len,
        "average_expanded_nodes": avg_expanded,
        "average_pathfinding_execution_time": avg_dur,
        "target_reached_count": reached_cnt,
        "target_reach_rate": (reached_cnt / len(search_starters) * 100.0) if search_starters else None,
        "resource_acquisition_success_count": acq_cnt,
        "search_success_rate": (acq_cnt / len(search_starters) * 100.0) if search_starters else None,
        "average_search_duration": (sum(durations) / len(durations)) if durations else None,
    }
