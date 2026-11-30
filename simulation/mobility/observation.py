"""Module 1: Local Observation & Local Map for decentralized agents."""

from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING

from simulation.mobility.config import CellState
from simulation.mobility.heuristics import Coord, grid_distance

if TYPE_CHECKING:
    import mesa
    from simulation.agent import ResourceAgent


@dataclass(frozen=True)
class ObservedAgent:
    """Strictly local public information about an observed neighbor agent.

    Never exposes internal strategy, opponent memory, or unannounced actions.
    """

    agent_id: int
    position: Coord
    resources: float
    resource_threshold: float

    @property
    def surplus(self) -> float:
        return max(0.0, self.resources - self.resource_threshold)


@dataclass(frozen=True)
class ObservationSnapshot:
    """Self-contained local observation passed to the Movement Decision Engine."""

    observer_id: int
    observer_position: Coord
    observation_radius: int
    grid_width: int
    grid_height: int
    neighborhood_type: str
    observed_cells: frozenset[Coord]
    observed_agents: tuple[ObservedAgent, ...]
    occupied_cells: frozenset[Coord]
    empty_cells: frozenset[Coord]
    local_map: dict[Coord, CellState]
    observation_step: int

    def get_cell_state(self, pos: Coord) -> CellState:
        """Return cell state; cells outside observation radius are UNKNOWN."""
        return self.local_map.get(pos, CellState.UNKNOWN)


def build_observation_snapshot(
    observer: ResourceAgent,
    grid: mesa.space.SingleGrid,
    neighborhood_type: str,
    observation_radius: int,
    step: int,
) -> ObservationSnapshot:
    """Observe only grid cells within `observation_radius` of `observer`."""
    if observer.position is None:
        raise ValueError("Observer agent must be placed on the grid.")

    ox, oy = observer.position
    width = grid.width
    height = grid.height

    observed_cells: set[Coord] = set()
    occupied_cells: set[Coord] = set()
    empty_cells: set[Coord] = set()
    observed_agents: list[ObservedAgent] = []
    local_map: dict[Coord, CellState] = {}

    min_x = max(0, ox - observation_radius)
    max_x = min(width - 1, ox + observation_radius)
    min_y = max(0, oy - observation_radius)
    max_y = min(height - 1, oy + observation_radius)

    for x in range(min_x, max_x + 1):
        for y in range(min_y, max_y + 1):
            coord = (x, y)
            if grid_distance((ox, oy), coord, neighborhood_type) > observation_radius:
                continue

            observed_cells.add(coord)
            if coord == (ox, oy):
                local_map[coord] = CellState.SELF
                continue

            contents = grid.get_cell_list_contents([coord])
            if not contents:
                empty_cells.add(coord)
                local_map[coord] = CellState.EMPTY
            else:
                occupied_cells.add(coord)
                local_map[coord] = CellState.OCCUPIED
                occupant = contents[0]
                if hasattr(occupant, "unique_id") and occupant.unique_id != observer.unique_id:
                    observed_agents.append(
                        ObservedAgent(
                            agent_id=occupant.unique_id,
                            position=coord,
                            resources=float(occupant.resources),
                            resource_threshold=float(occupant.resource_threshold),
                        )
                    )

    return ObservationSnapshot(
        observer_id=observer.unique_id,
        observer_position=(ox, oy),
        observation_radius=observation_radius,
        grid_width=width,
        grid_height=height,
        neighborhood_type=neighborhood_type,
        observed_cells=frozenset(observed_cells),
        observed_agents=tuple(observed_agents),
        occupied_cells=frozenset(occupied_cells),
        empty_cells=frozenset(empty_cells),
        local_map=local_map,
        observation_step=step,
    )
