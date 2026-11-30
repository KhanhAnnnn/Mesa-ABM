"""Integration tests for ResourceSharingModel and all 6 preset scenarios."""

import pytest

from analytics.metrics import compute_strategy_metrics, compute_system_metrics
from simulation.config import SimulationConfig, SimulationStatus, load_preset_scenarios
from simulation.model import ResourceSharingModel


def test_default_50_agents_500_steps_integration() -> None:
    cfg = SimulationConfig.load_default()
    model = ResourceSharingModel(cfg)
    assert len(model.resource_agents) == 50
    model.run()

    assert model.current_step == 500
    assert model.status == SimulationStatus.COMPLETED
    assert model.verify_resource_conservation()
    for a in model.resource_agents:
        assert a.resources >= 0.0

    df = model.datacollector.get_model_vars_dataframe()
    assert len(df) == 501  # Step 0 + 500 steps
    sys_metrics = compute_system_metrics(model)
    assert sys_metrics["interaction_count"] > 0
    strat_metrics = compute_strategy_metrics(model)
    assert sum(r["agent_count"] for r in strat_metrics) == 50


def test_decimal_strategy_allocation_exact_sum() -> None:
    cfg = SimulationConfig(
        num_agents=17,
        grid_width=5,
        grid_height=5,
        cooperator_ratio=33.3,
        defector_ratio=33.3,
        tit_for_tat_ratio=16.7,
        random_ratio=16.7,
    )
    counts = cfg.allocate_strategy_counts()
    assert sum(counts.values()) == 17


@pytest.mark.parametrize("scenario_key", list(load_preset_scenarios().keys()))
def test_all_six_preset_scenarios(scenario_key: str) -> None:
    presets = load_preset_scenarios()
    p = presets[scenario_key]
    cfg = SimulationConfig(
        num_agents=50,
        grid_width=10,
        grid_height=10,
        simulation_steps=100,
        cooperator_ratio=p["cooperator_ratio"],
        defector_ratio=p["defector_ratio"],
        tit_for_tat_ratio=p["tit_for_tat_ratio"],
        random_ratio=p["random_ratio"],
    )
    model = ResourceSharingModel(cfg)
    model.run()
    assert model.current_step == 100
    assert model.verify_resource_conservation()
