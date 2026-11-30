"""Tests for the V1.2 Mobility comparison presets (A-F).

Covers configs/mobility_scenarios.json, the loader, the config builder,
the comparison runner, and static-baseline reproduction for preset A.
"""

from __future__ import annotations

import pytest

from analytics.experiment_runner import build_mobility_config, run_mobility_comparison
from simulation.config import SimulationConfig, load_mobility_scenarios
from simulation.mobility.config import MovementAlgorithm, ReplanningMode

EXPECTED_KEYS = [
    "A_static",
    "B_random_walk",
    "C_astar_r3",
    "D_astar_r5",
    "E_astar_memory",
    "F_astar_every_step",
]

# (mobility_enabled, algorithm, observation_radius, replanning_mode, search_memory)
EXPECTED_MOBILITY = {
    "A_static": (False, MovementAlgorithm.A_STAR, 3, ReplanningMode.EVENT_DRIVEN, False),
    "B_random_walk": (True, MovementAlgorithm.RANDOM_WALK, 3, ReplanningMode.EVENT_DRIVEN, False),
    "C_astar_r3": (True, MovementAlgorithm.A_STAR, 3, ReplanningMode.EVENT_DRIVEN, False),
    "D_astar_r5": (True, MovementAlgorithm.A_STAR, 5, ReplanningMode.EVENT_DRIVEN, False),
    "E_astar_memory": (True, MovementAlgorithm.A_STAR, 3, ReplanningMode.EVENT_DRIVEN, True),
    "F_astar_every_step": (True, MovementAlgorithm.A_STAR, 3, ReplanningMode.EVERY_STEP, False),
}


def test_loader_returns_six_presets_in_order() -> None:
    presets = load_mobility_scenarios()
    assert list(presets.keys()) == EXPECTED_KEYS


def test_each_preset_builds_valid_config_with_expected_mobility() -> None:
    base = SimulationConfig.load_default()
    presets = load_mobility_scenarios()
    for key, (enabled, algo, radius, replanning, memory) in EXPECTED_MOBILITY.items():
        cfg = build_mobility_config(base, presets[key])
        cfg.validate()
        mob = cfg.mobility
        assert mob.mobility_enabled is enabled, key
        assert mob.movement_algorithm == algo, key
        assert mob.observation_radius == radius, key
        assert mob.replanning_mode == replanning, key
        assert mob.resource_search_memory is memory, key


def test_presets_keep_base_simulation_parameters() -> None:
    base = SimulationConfig.load_default()
    presets = load_mobility_scenarios()
    for key in EXPECTED_KEYS:
        cfg = build_mobility_config(base, presets[key])
        assert cfg.num_agents == 50, key
        assert (cfg.grid_width, cfg.grid_height) == (10, 10), key
        assert cfg.resource_threshold == 50.0, key
        assert cfg.max_transfer_amount == 5.0, key
        assert cfg.simulation_steps == 500, key
        assert cfg.cooperator_ratio == 30.0, key
        assert cfg.defector_ratio == 30.0, key
        assert cfg.tit_for_tat_ratio == 20.0, key
        assert cfg.random_ratio == 20.0, key
        assert (cfg.payoff_matrix.T, cfg.payoff_matrix.R) == (5.0, 3.0), key
        assert (cfg.payoff_matrix.P, cfg.payoff_matrix.S) == (1.0, 0.0), key


def test_presets_are_pairwise_distinct_in_mobility_fields() -> None:
    presets = load_mobility_scenarios()
    seen = [tuple(sorted(presets[key]["mobility"].items())) for key in EXPECTED_KEYS]
    assert len(set(seen)) == 6


def test_mobility_comparison_smoke_small_run() -> None:
    base = SimulationConfig.load_default()
    base.simulation_steps = 20
    base.random_seed = 42
    batches = run_mobility_comparison(
        base_config=base,
        scenario_keys=["B_random_walk", "C_astar_r3"],
        num_runs=2,
    )
    assert [b.scenario_key for b in batches] == ["B_random_walk", "C_astar_r3"]
    for batch in batches:
        assert batch.num_runs == 2
        for run in batch.runs:
            assert run.steps_executed == 20
            assert "total_movements" in run.mobility_metrics
            assert "pathfinding_count" in run.mobility_metrics
            assert "replanning_count" in run.mobility_metrics


def test_preset_a_reproduces_static_baseline_seed42() -> None:
    """Preset A (mobility off) must reproduce the verified V1.1 baseline exactly.

    Full 500-step run with the model's own seed-42 initial conditions
    (no shared-condition overrides), matching the numbers verified from the
    V1.1 dashboard: cooperation 51.5806%, Gini 0.1875, sufficiency 76%,
    average payoff 941.40, 10787 interactions, 51 successful transactions.
    """
    from analytics.experiment_runner import run_single_experiment

    base = SimulationConfig.load_default()
    base.random_seed = 42
    cfg = build_mobility_config(base, load_mobility_scenarios()["A_static"])
    result = run_single_experiment(config=cfg, scenario_key="A_static")
    m = result.final_metrics
    assert m["interaction_count"] == 10787
    assert m["successful_transaction_count"] == 51
    assert m["cooperation_rate"] == pytest.approx(51.5806, abs=0.001)
    assert m["gini_coefficient"] == pytest.approx(0.1875, abs=0.0001)
    assert m["resource_sufficiency_rate"] == pytest.approx(76.0)
    assert m["average_payoff"] == pytest.approx(941.40)
    assert result.mobility_metrics["total_movements"] == 0
