"""Unit tests for V1.2 Local Observation and Distance Functions."""

from simulation.config import SimulationConfig
from simulation.mobility.config import CellState, MobilityConfig
from simulation.mobility.heuristics import chebyshev_distance, manhattan_distance
from simulation.mobility.observation import build_observation_snapshot
from simulation.model import ResourceSharingModel


def test_distance_functions() -> None:
    assert manhattan_distance((1, 2), (4, 6)) == 7.0
    assert chebyshev_distance((1, 2), (4, 6)) == 4.0


def test_local_observation_radius_and_unknown_cells() -> None:
    cfg = SimulationConfig(
        num_agents=3,
        grid_width=10,
        grid_height=10,
        neighborhood_type="moore",
        cooperator_ratio=100.0,
        defector_ratio=0.0,
        tit_for_tat_ratio=0.0,
        random_ratio=0.0,
        mobility=MobilityConfig(mobility_enabled=True, observation_radius=2),
    )
    model = ResourceSharingModel(
        cfg,
        initial_resources_override=[20.0, 90.0, 90.0],
        initial_positions_override=[(0, 0), (2, 2), (5, 5)],
    )
    observer = model.resource_agents[0]
    snap = build_observation_snapshot(
        observer=observer,
        grid=model.grid,
        neighborhood_type="moore",
        observation_radius=2,
        step=0,
    )

    # Self excluded from observed_agents; (2,2) within Chebyshev distance 2; (5,5) outside
    observed_ids = [oa.agent_id for oa in snap.observed_agents]
    assert model.resource_agents[1].unique_id in observed_ids
    assert model.resource_agents[2].unique_id not in observed_ids
    assert observer.unique_id not in observed_ids

    assert snap.get_cell_state((0, 0)) == CellState.SELF
    assert snap.get_cell_state((2, 2)) == CellState.OCCUPIED
    assert snap.get_cell_state((1, 1)) == CellState.EMPTY
    assert snap.get_cell_state((5, 5)) == CellState.UNKNOWN
    assert (-1, 0) not in snap.observed_cells
