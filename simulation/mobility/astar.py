"""Module 2: Multi-Goal A* Pathfinding on Observed Local Map."""

from __future__ import annotations

import heapq
import time
from dataclasses import dataclass, field

from simulation.mobility.heuristics import Coord, grid_distance, multi_goal_heuristic
from simulation.mobility.observation import ObservationSnapshot, ObservedAgent


@dataclass(frozen=True)
class AStarNodeTrace:
    """Real A* evaluation scores for a visited node."""

    position: Coord
    g: float
    h: float
    f: float
    parent: Coord | None


@dataclass
class PathfindingResult:
    """Complete output of a Multi-Goal A* search."""

    success: bool
    start_position: Coord
    goal_position: Coord | None
    path: list[Coord]
    path_cost: float
    path_length: int
    expanded_nodes_count: int
    expanded_nodes: list[Coord]
    execution_time: float
    failure_reason: str | None = None
    valid_goals: list[Coord] = field(default_factory=list)
    node_traces: dict[Coord, AStarNodeTrace] = field(default_factory=dict)


def compute_valid_goal_cells(
    observation: ObservationSnapshot,
    target: ObservedAgent,
    interaction_radius: int,
    interaction_neighborhood: str,
) -> list[Coord]:
    """Identify all observed, traversable cells within interaction range of target."""
    goals: list[Coord] = []
    for cell in observation.observed_cells:
        if cell == target.position:
            continue
        if cell != observation.observer_position and cell not in observation.empty_cells:
            continue
        if grid_distance(cell, target.position, interaction_neighborhood) <= interaction_radius:
            goals.append(cell)
    goals.sort()
    return goals


def _get_step_neighbors(
    pos: Coord,
    observation: ObservationSnapshot,
    movement_neighborhood: str,
    orthogonal_cost: float,
    diagonal_cost: float,
) -> list[tuple[Coord, float]]:
    x, y = pos
    is_moore = movement_neighborhood.lower() != "von_neumann"
    deltas = [
        (1, 0, orthogonal_cost),
        (-1, 0, orthogonal_cost),
        (0, 1, orthogonal_cost),
        (0, -1, orthogonal_cost),
    ]
    if is_moore:
        deltas.extend(
            [
                (1, 1, diagonal_cost),
                (1, -1, diagonal_cost),
                (-1, 1, diagonal_cost),
                (-1, -1, diagonal_cost),
            ]
        )

    neighbors: list[tuple[Coord, float]] = []
    for dx, dy, cost in deltas:
        nxt = (x + dx, y + dy)
        if nxt not in observation.observed_cells:
            continue
        if nxt != observation.observer_position and nxt not in observation.empty_cells:
            continue
        neighbors.append((nxt, cost))
    return neighbors


def run_multi_goal_astar(
    observation: ObservationSnapshot,
    valid_goals: list[Coord],
    movement_neighborhood: str = "moore",
    orthogonal_cost: float = 1.0,
    diagonal_cost: float = 1.0,
    record_trace: bool = True,
) -> PathfindingResult:
    """Execute Multi-Goal A* using heapq priority queue on the observed local map."""
    t0 = time.perf_counter()
    start = observation.observer_position

    if not valid_goals:
        return PathfindingResult(
            success=False,
            start_position=start,
            goal_position=None,
            path=[],
            path_cost=0.0,
            path_length=0,
            expanded_nodes_count=0,
            expanded_nodes=[],
            execution_time=time.perf_counter() - t0,
            failure_reason="no_valid_goal_cells",
            valid_goals=[],
        )

    goal_set = set(valid_goals)
    if start in goal_set:
        h0 = 0.0
        traces = (
            {start: AStarNodeTrace(position=start, g=0.0, h=h0, f=0.0, parent=None)}
            if record_trace
            else {}
        )
        return PathfindingResult(
            success=True,
            start_position=start,
            goal_position=start,
            path=[start],
            path_cost=0.0,
            path_length=0,
            expanded_nodes_count=0,
            expanded_nodes=[],
            execution_time=time.perf_counter() - t0,
            valid_goals=list(valid_goals),
            node_traces=traces,
        )

    min_step_cost = (
        min(orthogonal_cost, diagonal_cost)
        if movement_neighborhood.lower() != "von_neumann"
        else orthogonal_cost
    )
    h_start = multi_goal_heuristic(start, valid_goals, movement_neighborhood, min_step_cost)

    open_heap: list[tuple[float, int, Coord]] = []
    tie_counter = 0
    heapq.heappush(open_heap, (h_start, tie_counter, start))

    g_score: dict[Coord, float] = {start: 0.0}
    parent: dict[Coord, Coord | None] = {start: None}
    closed_set: set[Coord] = set()
    expanded_nodes: list[Coord] = []
    node_traces: dict[Coord, AStarNodeTrace] = {}
    if record_trace:
        node_traces[start] = AStarNodeTrace(
            position=start, g=0.0, h=h_start, f=h_start, parent=None
        )

    while open_heap:
        _, _, current = heapq.heappop(open_heap)
        if current in closed_set:
            continue

        closed_set.add(current)
        expanded_nodes.append(current)

        if current in goal_set:
            # Reconstruct optimal path from start to current
            path: list[Coord] = []
            cursor: Coord | None = current
            while cursor is not None:
                path.append(cursor)
                cursor = parent[cursor]
            path.reverse()
            total_cost = g_score[current]
            return PathfindingResult(
                success=True,
                start_position=start,
                goal_position=current,
                path=path,
                path_cost=total_cost,
                path_length=max(0, len(path) - 1),
                expanded_nodes_count=len(expanded_nodes),
                expanded_nodes=expanded_nodes,
                execution_time=time.perf_counter() - t0,
                valid_goals=list(valid_goals),
                node_traces=node_traces,
            )

        for nxt, step_cost in _get_step_neighbors(
            current,
            observation,
            movement_neighborhood,
            orthogonal_cost,
            diagonal_cost,
        ):
            if nxt in closed_set:
                continue
            tentative_g = g_score[current] + step_cost
            if tentative_g < g_score.get(nxt, float("inf")):
                g_score[nxt] = tentative_g
                parent[nxt] = current
                h_val = multi_goal_heuristic(nxt, valid_goals, movement_neighborhood, min_step_cost)
                f_val = tentative_g + h_val
                tie_counter += 1
                heapq.heappush(open_heap, (f_val, tie_counter, nxt))
                if record_trace:
                    node_traces[nxt] = AStarNodeTrace(
                        position=nxt, g=tentative_g, h=h_val, f=f_val, parent=current
                    )

    return PathfindingResult(
        success=False,
        start_position=start,
        goal_position=None,
        path=[],
        path_cost=0.0,
        path_length=0,
        expanded_nodes_count=len(expanded_nodes),
        expanded_nodes=expanded_nodes,
        execution_time=time.perf_counter() - t0,
        failure_reason="no_path_found",
        valid_goals=list(valid_goals),
        node_traces=node_traces,
    )
