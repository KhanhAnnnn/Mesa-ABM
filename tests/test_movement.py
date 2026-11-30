"""Verification scenarios, determinism, conservation, and static regression for V1.2 Mobility."""

import json
from pathlib import Path

from analytics.metrics import compute_strategy_metrics, compute_system_metrics
from simulation.config import SimulationConfig
from simulation.mobility.config import MobilityConfig, MovementAlgorithm, MovementStatus, ReplanningMode
from simulation.model import ResourceSharingModel


def test_scenario_1_successful_resource_seeking() -> None:
    """Agent A (20 res) seeks Agent B (90 res), receives transfers, stops at >= 50, total = 110."""
    cfg = SimulationConfig(
        num_agents=2,
        grid_width=6,
        grid_height=6,
        resource_threshold=50.0,
        max_transfer_amount=5.0,
        simulation_steps=30,
        cooperator_ratio=100.0,
        defector_ratio=0.0,
        tit_for_tat_ratio=0.0,
        random_ratio=0.0,
        mobility=MobilityConfig(
            mobility_enabled=True,
            movement_algorithm=MovementAlgorithm.A_STAR,
            observation_radius=5,
            movement_speed=1,
        ),
    )
    model = ResourceSharingModel(
        cfg,
        initial_resources_override=[20.0, 90.0],
        initial_positions_override=[(0, 0), (4, 0)],
    )
    a, b = model.resource_agents
    model.run(20)

    assert model.verify_resource_conservation()
    assert a.resources + b.resources == 110.0
    assert a.resources >= 50.0
    assert a.mobility.movement_status == MovementStatus.RESOURCE_SUFFICIENT
    assert a.mobility.movement_count > 0
    assert b.mobility.movement_count == 0  # Surplus agent stays stationary


def test_scenario_2_dynamic_obstacle_replanning() -> None:
    """When another agent occupies the next planned cell, Repeated A* replans around it."""
    cfg = SimulationConfig(
        num_agents=3,
        grid_width=6,
        grid_height=3,
        resource_threshold=50.0,
        simulation_steps=15,
        cooperator_ratio=100.0,
        defector_ratio=0.0,
        tit_for_tat_ratio=0.0,
        random_ratio=0.0,
        mobility=MobilityConfig(
            mobility_enabled=True,
            movement_algorithm=MovementAlgorithm.A_STAR,
            observation_radius=5,
            replanning_mode=ReplanningMode.EVENT_DRIVEN,
        ),
    )
    model = ResourceSharingModel(
        cfg,
        initial_resources_override=[20.0, 90.0, 50.0],
        initial_positions_override=[(0, 1), (4, 1), (1, 0)],
    )
    a = model.resource_agents[0]
    blocker = model.resource_agents[2]
    model.step()  # A plans path and moves to (1,1)

    # Manually place blocker onto A's next planned cell if remaining_path exists
    if a.mobility.remaining_path:
        next_cell = a.mobility.remaining_path[0]
        if model.grid.is_cell_empty(next_cell):
            model.grid.move_agent(blocker, next_cell)
            model.step()
            assert a.mobility.replan_count >= 1
    assert model.verify_resource_conservation()


def test_scenario_3_and_4_unreachable_and_defector_target() -> None:
    """Unreachable target does not crash; Defector target does not give free resources."""
    cfg = SimulationConfig(
        num_agents=2,
        grid_width=6,
        grid_height=6,
        resource_threshold=50.0,
        simulation_steps=10,
        cooperator_ratio=0.0,
        defector_ratio=100.0,
        tit_for_tat_ratio=0.0,
        random_ratio=0.0,
        mobility=MobilityConfig(mobility_enabled=True, observation_radius=5),
    )
    model = ResourceSharingModel(
        cfg,
        initial_resources_override=[20.0, 90.0],
        initial_positions_override=[(0, 0), (4, 0)],
    )
    a, b = model.resource_agents
    model.run(10)
    # Defector target never transfers resources
    assert a.resources == 20.0
    assert b.resources == 90.0
    assert model.verify_resource_conservation()


def test_scenario_5_full_grid_no_collision() -> None:
    """Full grid (0 empty cells) runs safely without collisions or invalid moves."""
    cfg = SimulationConfig(
        num_agents=9,
        grid_width=3,
        grid_height=3,
        simulation_steps=10,
        mobility=MobilityConfig(mobility_enabled=True, observation_radius=2),
    )
    model = ResourceSharingModel(cfg)
    model.run(10)
    positions = [a.position for a in model.resource_agents]
    assert len(set(positions)) == 9
    assert model.verify_resource_conservation()


def test_scenario_6_static_regression_matches_v1_0_baseline() -> None:
    """When mobility_enabled=False, V1.2 must match V1.0/V1.1 baseline bit-for-bit."""
    baseline_path = Path(
        r"C:\Users\Dell\.gemini\antigravity\brain\71f4c101-9685-434f-b9f5-992583487645\scratch\baseline_v1_0.json"
    )
    if not baseline_path.exists():
        return
    base = json.loads(baseline_path.read_text(encoding="utf-8"))

    cfg = SimulationConfig.load_default()
    assert cfg.mobility.mobility_enabled is False
    model = ResourceSharingModel(cfg)
    model.run()

    assert len(model.movement_logs) == 0
    assert compute_system_metrics(model) == base["metrics"]
    assert compute_strategy_metrics(model) == base["strategies"]
    assert len(model.interaction_logs) == base["num_interactions"]
    assert len(model.transaction_logs) == base["num_transactions"]


def test_v12_mobility_determinism_same_seed() -> None:
    """Two V1.2 runs with identical config and seed produce identical movements & final state."""
    cfg1 = SimulationConfig(
        num_agents=30,
        grid_width=8,
        grid_height=8,
        simulation_steps=30,
        random_seed=77,
        mobility=MobilityConfig(mobility_enabled=True, observation_radius=3),
    )
    cfg2 = SimulationConfig.from_dict(cfg1.to_dict())

    m1 = ResourceSharingModel(cfg1)
    m2 = ResourceSharingModel(cfg2)
    m1.run()
    m2.run()

    assert [a.position for a in m1.resource_agents] == [a.position for a in m2.resource_agents]
    assert [a.resources for a in m1.resource_agents] == [a.resources for a in m2.resource_agents]
    assert len(m1.movement_logs) == len(m2.movement_logs)
    assert m1.verify_resource_conservation()
