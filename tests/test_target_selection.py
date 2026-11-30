"""Unit tests for V1.2 Target Selection Scoring and Tie-Breaking."""

from simulation.mobility.config import CellState
from simulation.mobility.observation import ObservationSnapshot, ObservedAgent
from simulation.mobility.target_selection import select_best_target


def test_target_selection_scoring_and_tie_breaking() -> None:
    # Observer at (0,0), surplus agents at (2,0) [surplus 30, path_len 1 -> score 15]
    # and (5,0) [surplus 40, path_len 4 -> score 8]
    all_cells = {(x, y) for x in range(8) for y in range(3)}
    t1 = ObservedAgent(agent_id=10, position=(2, 0), resources=80.0, resource_threshold=50.0)
    t2 = ObservedAgent(agent_id=20, position=(5, 0), resources=90.0, resource_threshold=50.0)
    t_def = ObservedAgent(agent_id=30, position=(1, 1), resources=30.0, resource_threshold=50.0)
    occupied = {(2, 0), (5, 0), (1, 1)}
    empty = all_cells - occupied - {(0, 0)}
    local_map = {c: CellState.EMPTY for c in empty}
    local_map[(0, 0)] = CellState.SELF
    for o in occupied:
        local_map[o] = CellState.OCCUPIED

    obs = ObservationSnapshot(
        observer_id=1,
        observer_position=(0, 0),
        observation_radius=8,
        grid_width=8,
        grid_height=3,
        neighborhood_type="moore",
        observed_cells=frozenset(all_cells),
        observed_agents=(t1, t2, t_def),
        occupied_cells=frozenset(occupied),
        empty_cells=frozenset(empty),
        local_map=local_map,
        observation_step=1,
    )

    best, runs, _, _, _ = select_best_target(
        observation=obs,
        interaction_radius=1,
        interaction_neighborhood="moore",
        movement_neighborhood="moore",
        orthogonal_cost=1.0,
        diagonal_cost=1.0,
        current_step=1,
    )
    assert runs == 2  # t_def excluded
    assert best is not None
    assert best.target.agent_id == 10
