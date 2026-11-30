"""Random Walk Exploration Fallback using dedicated Mobility RNG."""

from __future__ import annotations

import numpy as np

from simulation.mobility.heuristics import Coord
from simulation.mobility.observation import ObservationSnapshot


def choose_random_walk_step(
    observation: ObservationSnapshot,
    movement_neighborhood: str,
    rng: np.random.Generator,
) -> Coord | None:
    """Select an adjacent empty cell within the observed local map."""
    ox, oy = observation.observer_position
    is_moore = movement_neighborhood.lower() != "von_neumann"

    deltas = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    if is_moore:
        deltas.extend([(1, 1), (1, -1), (-1, 1), (-1, -1)])

    candidates: list[Coord] = []
    for dx, dy in deltas:
        cell = (ox + dx, oy + dy)
        if cell in observation.empty_cells:
            candidates.append(cell)

    if not candidates:
        return None

    idx = int(rng.integers(0, len(candidates)))
    return candidates[idx]
