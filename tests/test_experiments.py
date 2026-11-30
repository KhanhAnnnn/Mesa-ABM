"""Tests for Batch Experiments, Comparison, and CSV/JSON Export."""

from pathlib import Path

from analytics.comparison import compare_batches
from analytics.experiment_runner import run_batch_experiment, run_preset_comparison
from analytics.exporter import export_all_simulation_data, export_experiment_summary_csv
from simulation.config import SimulationConfig
from simulation.model import ResourceSharingModel


def test_batch_experiment_and_export(tmp_path: Path) -> None:
    cfg = SimulationConfig(num_agents=20, grid_width=5, grid_height=5, simulation_steps=20, random_seed=42)
    batch = run_batch_experiment(cfg, num_runs=3, experiment_name="test_batch", scenario_key="mixed_strategies")
    assert len(batch.runs) == 3

    summaries = compare_batches([batch])
    assert len(summaries) == 1
    assert summaries[0]["num_runs"] == 3
    assert summaries[0]["gini_coefficient"]["mean"] is not None
    assert summaries[0]["gini_coefficient"]["std"] is not None

    summary_csv = export_experiment_summary_csv([batch], output_dir=tmp_path)
    assert summary_csv.exists()

    model = ResourceSharingModel(cfg)
    model.run()
    exported = export_all_simulation_data(model, output_dir=tmp_path)
    assert len(exported) == 6
    for path in exported.values():
        assert path.exists()


def test_preset_comparison_shared_initial_conditions() -> None:
    cfg = SimulationConfig(num_agents=20, grid_width=5, grid_height=5, simulation_steps=15, random_seed=10)
    batches = run_preset_comparison(
        base_config=cfg,
        scenario_keys=["full_cooperation", "full_defection"],
        num_runs=2,
    )
    assert len(batches) == 2
    assert batches[0].runs[0].initial_resources == batches[1].runs[0].initial_resources
    assert batches[0].runs[0].initial_positions == batches[1].runs[0].initial_positions
