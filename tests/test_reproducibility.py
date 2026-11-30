"""Reproducibility and state isolation tests."""

from analytics.experiment_runner import run_single_experiment
from analytics.metrics import compute_system_metrics
from simulation.config import SimulationConfig
from simulation.model import ResourceSharingModel


def test_same_seed_produces_identical_results() -> None:
    cfg1 = SimulationConfig(simulation_steps=50, random_seed=123)
    cfg2 = SimulationConfig(simulation_steps=50, random_seed=123)

    m1 = ResourceSharingModel(cfg1)
    m2 = ResourceSharingModel(cfg2)
    m1.run()
    m2.run()

    assert [a.resources for a in m1.resource_agents] == [a.resources for a in m2.resource_agents]
    assert [a.cumulative_payoff for a in m1.resource_agents] == [
        a.cumulative_payoff for a in m2.resource_agents
    ]
    assert compute_system_metrics(m1) == compute_system_metrics(m2)


def test_reset_and_independent_experiments() -> None:
    cfg = SimulationConfig(simulation_steps=20, random_seed=42)
    res1 = run_single_experiment(cfg, experiment_name="exp1")
    res2 = run_single_experiment(cfg, experiment_name="exp2")

    assert res1.final_metrics == res2.final_metrics
    assert res1.initial_resources == res2.initial_resources
