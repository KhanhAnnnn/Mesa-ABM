"""Tests for research metrics, Gini coefficient, and edge cases."""

import pytest

from analytics.metrics import compute_gini_coefficient, compute_system_metrics
from simulation.config import SimulationConfig
from simulation.model import ResourceSharingModel


def test_gini_zero_when_equal() -> None:
    assert compute_gini_coefficient([50.0, 50.0, 50.0, 50.0]) == 0.0
    assert compute_gini_coefficient([]) == 0.0
    assert compute_gini_coefficient([0.0, 0.0]) == 0.0


def test_metrics_zero_interactions_no_division_by_zero() -> None:
    cfg = SimulationConfig(num_agents=10, grid_width=5, grid_height=5)
    model = ResourceSharingModel(cfg)
    # At step 0, no interactions have occurred yet
    metrics = compute_system_metrics(model)
    assert metrics["cooperation_rate"] is None
    assert metrics["defection_rate"] is None
    assert metrics["step_cooperation_rate"] is None
    assert metrics["step_defection_rate"] is None


def test_step_vs_cumulative_metrics_and_sufficiency() -> None:
    cfg = SimulationConfig(
        num_agents=4,
        grid_width=2,
        grid_height=2,
        resource_threshold=50.0,
        cooperator_ratio=100.0,
        defector_ratio=0.0,
        tit_for_tat_ratio=0.0,
        random_ratio=0.0,
        simulation_steps=5,
    )
    model = ResourceSharingModel(
        cfg,
        initial_resources_override=[50.0, 50.0, 20.0, 80.0],
        initial_positions_override=[(0, 0), (0, 1), (1, 0), (1, 1)],
    )
    m0 = compute_system_metrics(model)
    # 3 of 4 agents >= 50.0 -> 75%
    assert m0["resource_sufficiency_rate"] == pytest.approx(75.0)
    assert m0["resource_std"] == pytest.approx(21.2132034, rel=1e-4)

    model.step()
    m1 = compute_system_metrics(model)
    assert m1["step_cooperation_rate"] == pytest.approx(100.0)
    assert m1["cooperation_rate"] == pytest.approx(100.0)
    assert m1["step_interaction_count"] == m1["interaction_count"]

    model.step()
    m2 = compute_system_metrics(model)
    assert m2["interaction_count"] == m1["interaction_count"] + m2["step_interaction_count"]
