"""Resource Target Selection using A* Path Length and Surplus Scoring."""

from __future__ import annotations

from dataclasses import dataclass

from simulation.mobility.astar import (
    PathfindingResult,
    compute_valid_goal_cells,
    run_multi_goal_astar,
)
from simulation.mobility.observation import ObservationSnapshot, ObservedAgent
from simulation.mobility.search_memory import SearchMemory


@dataclass(frozen=True)
class TargetCandidateResult:
    """Scored candidate target with its optimal A* path."""

    target: ObservedAgent
    score: float
    path_result: PathfindingResult


def select_best_target(
    observation: ObservationSnapshot,
    interaction_radius: int,
    interaction_neighborhood: str,
    movement_neighborhood: str,
    orthogonal_cost: float,
    diagonal_cost: float,
    current_step: int,
    search_memory: SearchMemory | None = None,
    use_search_memory: bool = False,
    record_trace: bool = True,
) -> tuple[TargetCandidateResult | None, int, int, float, int]:
    """Evaluate all observed surplus agents and select the highest-scoring reachable target.

    Score formula: score_ij = surplus_j / (path_length_ij + 1)
    Tie-breaker: (-score, path_length, target.agent_id)

    Returns:
        (best_candidate, astar_runs, total_expanded_nodes, total_duration, failed_runs)
    """
    candidates: list[TargetCandidateResult] = []
    astar_runs = 0
    failed_runs = 0
    total_expanded = 0
    total_duration = 0.0

    for agent in observation.observed_agents:
        if agent.surplus <= 0.0:
            continue
        if use_search_memory and search_memory is not None:
            if search_memory.is_avoided(agent.agent_id, current_step):
                continue

        valid_goals = compute_valid_goal_cells(
            observation=observation,
            target=agent,
            interaction_radius=interaction_radius,
            interaction_neighborhood=interaction_neighborhood,
        )
        astar_runs += 1
        res = run_multi_goal_astar(
            observation=observation,
            valid_goals=valid_goals,
            movement_neighborhood=movement_neighborhood,
            orthogonal_cost=orthogonal_cost,
            diagonal_cost=diagonal_cost,
            record_trace=record_trace,
        )
        total_expanded += res.expanded_nodes_count
        total_duration += res.execution_time

        if not res.success:
            failed_runs += 1
            continue

        score = agent.surplus / (res.path_length + 1.0)
        candidates.append(TargetCandidateResult(target=agent, score=score, path_result=res))

    if not candidates:
        return None, astar_runs, total_expanded, total_duration, failed_runs

    candidates.sort(key=lambda c: (-c.score, c.path_result.path_length, c.target.agent_id))
    return candidates[0], astar_runs, total_expanded, total_duration, failed_runs
