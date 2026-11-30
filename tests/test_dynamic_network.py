"""Tests for Dynamic P2P Network, Tit-for-Tat Memory Persistence, and Search Memory."""

from simulation.config import Action, SimulationConfig, StrategyType
from simulation.mobility.config import MobilityConfig
from simulation.model import ResourceSharingModel


def test_dynamic_p2p_edges_and_tft_memory_persistence() -> None:
    """Moving out of range removes P2P edge, but Tit-for-Tat opponent_memory persists."""
    cfg = SimulationConfig(
        num_agents=2,
        grid_width=6,
        grid_height=6,
        neighborhood_radius=1,
        cooperator_ratio=0.0,
        defector_ratio=0.0,
        tit_for_tat_ratio=100.0,
        random_ratio=0.0,
        mobility=MobilityConfig(mobility_enabled=True, observation_radius=4),
    )
    model = ResourceSharingModel(
        cfg,
        initial_resources_override=[50.0, 50.0],
        initial_positions_override=[(0, 0), (1, 0)],
    )
    a, b = model.resource_agents
    assert model.p2p_graph.number_of_edges() == 1

    # Seed TFT memory: A remembers B defected
    a.opponent_memory[b.unique_id] = Action.DEFECT

    # Move B away to (5, 5) and update network
    model.grid.move_agent(b, (5, 5))
    from simulation.network import update_p2p_network

    model.p2p_graph, added, removed = update_p2p_network(model, model.p2p_graph)
    assert removed == 1
    assert model.p2p_graph.number_of_edges() == 0
    # Opponent memory must remain intact!
    assert a.opponent_memory[b.unique_id] == Action.DEFECT


def test_search_memory_cooldown_after_refusals() -> None:
    """After failed_request_limit consecutive refusals, target is avoided for cooldown steps."""
    cfg = SimulationConfig(
        num_agents=2,
        grid_width=4,
        grid_height=4,
        cooperator_ratio=0.0,
        defector_ratio=100.0,
        tit_for_tat_ratio=0.0,
        random_ratio=0.0,
        mobility=MobilityConfig(
            mobility_enabled=True,
            resource_search_memory=True,
            failed_request_limit=2,
            target_cooldown_steps=5,
        ),
    )
    model = ResourceSharingModel(
        cfg,
        initial_resources_override=[20.0, 90.0],
        initial_positions_override=[(0, 0), (1, 0)],
    )
    a, b = model.resource_agents
    a.strategy_type = StrategyType.ALWAYS_COOPERATE

    model.step()
    model.step()
    assert a.mobility.search_memory.is_avoided(b.unique_id, model.current_step)
    assert not a.mobility.search_memory.is_avoided(b.unique_id, model.current_step + 10)
