"""Decentralization and Agent behavior tests."""

from simulation.config import SimulationConfig
from simulation.model import ResourceSharingModel


def test_only_neighbors_interact_and_no_self_or_duplicate_pairing() -> None:
    cfg = SimulationConfig(num_agents=20, grid_width=5, grid_height=5, simulation_steps=20, random_seed=7)
    model = ResourceSharingModel(cfg)

    for _ in range(20):
        model.step()
        seen_in_step: set[int] = set()
        for rec in model.last_step_interactions:
            assert rec.agent_a_id != rec.agent_b_id
            assert rec.agent_a_id not in seen_in_step
            assert rec.agent_b_id not in seen_in_step
            seen_in_step.add(rec.agent_a_id)
            seen_in_step.add(rec.agent_b_id)

            agent_a = model.get_agent_by_id(rec.agent_a_id)
            agent_b = model.get_agent_by_id(rec.agent_b_id)
            assert agent_a is not None and agent_b is not None
            assert agent_b in agent_a.get_neighbor_agents()


def test_isolated_agent_with_no_neighbors_is_safe() -> None:
    cfg = SimulationConfig(
        num_agents=2,
        grid_width=10,
        grid_height=10,
        neighborhood_radius=1,
        simulation_steps=10,
    )
    model = ResourceSharingModel(
        cfg,
        initial_resources_override=[80.0, 20.0],
        initial_positions_override=[(0, 0), (9, 9)],
    )
    model.run(5)
    assert model.current_step == 5
    assert len(model.interaction_logs) == 0
    assert model.verify_resource_conservation()
