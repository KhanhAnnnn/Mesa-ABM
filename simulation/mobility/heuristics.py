"""Distance functions and admissible A* heuristics."""

from __future__ import annotations

from typing import Iterable


Coord = tuple[int, int]


def manhattan_distance(a: Coord, b: Coord) -> float:
    """L1 distance for 4-directional Von Neumann movement."""
    return float(abs(a[0] - b[0]) + abs(a[1] - b[1]))


def chebyshev_distance(a: Coord, b: Coord) -> float:
    """L-infinity distance for 8-directional Moore movement with uniform step cost."""
    return float(max(abs(a[0] - b[0]), abs(a[1] - b[1])))


def grid_distance(a: Coord, b: Coord, neighborhood_type: str = "moore") -> float:
    """Select exact grid distance matching the neighborhood topology."""
    if neighborhood_type.lower() == "von_neumann":
        return manhattan_distance(a, b)
    return chebyshev_distance(a, b)


def multi_goal_heuristic(
    pos: Coord,
    valid_goals: Iterable[Coord],
    neighborhood_type: str = "moore",
    step_cost: float = 1.0,
) -> float:
    """Admissible multi-goal heuristic: min distance to any valid goal cell."""
    goals = list(valid_goals)
    if not goals:
        return 0.0
    return min(grid_distance(pos, g, neighborhood_type) for g in goals) * step_cost
