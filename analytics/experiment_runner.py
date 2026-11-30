"""Experiment Runner for single runs and multi-seed batch experiments."""

from __future__ import annotations

import time
import uuid
from dataclasses import dataclass, field
from typing import Any

import numpy as np

from analytics.metrics import compute_strategy_metrics, compute_system_metrics
from analytics.mobility_metrics import compute_mobility_metrics
from simulation.config import (
    SimulationConfig,
    SimulationStatus,
    load_mobility_scenarios,
    load_preset_scenarios,
)
from simulation.model import ResourceSharingModel


@dataclass
class ExperimentRunResult:
    """Result of a single simulation experiment run."""

    experiment_id: str
    experiment_name: str
    scenario_key: str
    config: SimulationConfig
    random_seed: int
    initial_resources: list[float]
    initial_positions: list[tuple[int, int]]
    steps_executed: int
    final_metrics: dict[str, Any]
    strategy_metrics: list[dict[str, Any]]
    execution_status: SimulationStatus
    duration_seconds: float
    model_history: list[dict[str, Any]] = field(default_factory=list)
    mobility_metrics: dict[str, Any] = field(default_factory=dict)


@dataclass
class BatchExperimentResult:
    """Aggregated result of running a scenario across multiple random seeds."""

    batch_id: str
    experiment_name: str
    scenario_key: str
    num_runs: int
    runs: list[ExperimentRunResult]
    duration_seconds: float


def run_single_experiment(
    config: SimulationConfig,
    experiment_name: str = "custom_scenario",
    scenario_key: str = "custom_scenario",
    initial_resources_override: list[float] | None = None,
    initial_positions_override: list[tuple[int, int]] | None = None,
    keep_history: bool = False,
) -> ExperimentRunResult:
    """Execute a single headless simulation experiment."""
    start = time.perf_counter()
    exp_id = str(uuid.uuid4())[:8]

    model = ResourceSharingModel(
        config=config,
        initial_resources_override=initial_resources_override,
        initial_positions_override=initial_positions_override,
    )
    model.run()
    duration = time.perf_counter() - start

    final_metrics = compute_system_metrics(model)
    mobility_metrics = compute_mobility_metrics(model)
    strategy_metrics = compute_strategy_metrics(model)
    history = model.datacollector.get_model_vars_dataframe().to_dict("records") if keep_history else []

    return ExperimentRunResult(
        experiment_id=exp_id,
        experiment_name=experiment_name,
        scenario_key=scenario_key,
        config=config,
        random_seed=config.random_seed,
        initial_resources=model.initial_resources_snapshot,
        initial_positions=model.initial_positions_snapshot,
        steps_executed=model.current_step,
        final_metrics=final_metrics,
        strategy_metrics=strategy_metrics,
        execution_status=model.status,
        duration_seconds=duration,
        model_history=history,
        mobility_metrics=mobility_metrics,
    )


def run_batch_experiment(
    base_config: SimulationConfig,
    num_runs: int = 10,
    experiment_name: str = "batch_experiment",
    scenario_key: str = "custom_scenario",
    shared_initial_conditions: list[tuple[list[float], list[tuple[int, int]]]] | None = None,
) -> BatchExperimentResult:
    """Execute a scenario across `num_runs` distinct seeds."""
    start = time.perf_counter()
    batch_id = str(uuid.uuid4())[:8]
    runs: list[ExperimentRunResult] = []

    for i in range(num_runs):
        seed = base_config.random_seed + i
        cfg_dict = base_config.to_dict()
        cfg_dict["random_seed"] = seed
        run_cfg = SimulationConfig.from_dict(cfg_dict)

        res_override = None
        pos_override = None
        if shared_initial_conditions is not None and i < len(shared_initial_conditions):
            res_override, pos_override = shared_initial_conditions[i]

        run_result = run_single_experiment(
            config=run_cfg,
            experiment_name=f"{experiment_name} #{i + 1}",
            scenario_key=scenario_key,
            initial_resources_override=res_override,
            initial_positions_override=pos_override,
        )
        runs.append(run_result)

    return BatchExperimentResult(
        batch_id=batch_id,
        experiment_name=experiment_name,
        scenario_key=scenario_key,
        num_runs=num_runs,
        runs=runs,
        duration_seconds=time.perf_counter() - start,
    )


def generate_shared_initial_conditions(
    base_config: SimulationConfig,
    num_runs: int = 10,
) -> list[tuple[list[float], list[tuple[int, int]]]]:
    """Generate deterministic initial resources and placements per seed for fair scenario comparison."""
    conditions: list[tuple[list[float], list[tuple[int, int]]]] = []
    all_cells = [
        (x, y)
        for x in range(base_config.grid_width)
        for y in range(base_config.grid_height)
    ]

    for i in range(num_runs):
        seed = base_config.random_seed + i
        rng = np.random.default_rng(seed)
        chosen_indices = rng.choice(len(all_cells), size=base_config.num_agents, replace=False)
        positions = [all_cells[int(idx)] for idx in chosen_indices]
        resources = [
            round(float(v), 2)
            for v in rng.uniform(
                low=base_config.min_initial_resources,
                high=base_config.max_initial_resources,
                size=base_config.num_agents,
            )
        ]
        conditions.append((resources, positions))
    return conditions


def run_preset_comparison(
    base_config: SimulationConfig | None = None,
    scenario_keys: list[str] | None = None,
    num_runs: int = 10,
) -> list[BatchExperimentResult]:
    """Run batch experiments across preset scenarios using identical seeds and initial conditions."""
    cfg_base = base_config or SimulationConfig.load_default()
    presets = load_preset_scenarios()
    selected = scenario_keys or list(presets.keys())
    shared_conditions = generate_shared_initial_conditions(cfg_base, num_runs=num_runs)

    results: list[BatchExperimentResult] = []
    for key in selected:
        if key not in presets:
            continue
        preset = presets[key]
        cfg_dict = cfg_base.to_dict()
        cfg_dict["cooperator_ratio"] = preset["cooperator_ratio"]
        cfg_dict["defector_ratio"] = preset["defector_ratio"]
        cfg_dict["tit_for_tat_ratio"] = preset["tit_for_tat_ratio"]
        cfg_dict["random_ratio"] = preset["random_ratio"]
        scenario_cfg = SimulationConfig.from_dict(cfg_dict)

        batch = run_batch_experiment(
            base_config=scenario_cfg,
            num_runs=num_runs,
            experiment_name=key,
            scenario_key=key,
            shared_initial_conditions=shared_conditions,
        )
        results.append(batch)

    return results


def build_mobility_config(
    base_config: SimulationConfig,
    preset: dict[str, Any],
) -> SimulationConfig:
    """Apply a Mobility preset's ``mobility`` overrides on top of a base configuration.

    Only nested MobilityConfig fields are overridden; every other simulation
    parameter (agents, grid, threshold, transfer limit, steps, strategy mix)
    is inherited unchanged from ``base_config``.
    """
    cfg_dict = base_config.to_dict()
    cfg_dict["mobility"] = {**cfg_dict.get("mobility", {}), **preset.get("mobility", {})}
    scenario_cfg = SimulationConfig.from_dict(cfg_dict)
    scenario_cfg.validate()
    return scenario_cfg


def run_mobility_comparison(
    base_config: SimulationConfig | None = None,
    scenario_keys: list[str] | None = None,
    num_runs: int = 10,
) -> list[BatchExperimentResult]:
    """Run batch experiments across the V1.2 Mobility presets (A-F).

    Uses the exact same fairness mechanism as :func:`run_preset_comparison`:
    identical seeds and identical shared initial conditions for every scenario.
    """
    cfg_base = base_config or SimulationConfig.load_default()
    presets = load_mobility_scenarios()
    selected = scenario_keys or list(presets.keys())
    shared_conditions = generate_shared_initial_conditions(cfg_base, num_runs=num_runs)

    results: list[BatchExperimentResult] = []
    for key in selected:
        if key not in presets:
            continue
        scenario_cfg = build_mobility_config(cfg_base, presets[key])

        batch = run_batch_experiment(
            base_config=scenario_cfg,
            num_runs=num_runs,
            experiment_name=key,
            scenario_key=key,
            shared_initial_conditions=shared_conditions,
        )
        results.append(batch)

    return results
