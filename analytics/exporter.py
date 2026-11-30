"""CSV and JSON data export utilities."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import pandas as pd

from analytics.comparison import compare_batches
from analytics.experiment_runner import BatchExperimentResult
from analytics.metrics import compute_agent_metrics, compute_strategy_metrics
from simulation.config import SimulationConfig
from simulation.model import ResourceSharingModel


def _ensure_output_dir(output_dir: Path | None = None) -> Path:
    target = output_dir or (Path(__file__).resolve().parent.parent / "outputs")
    target.mkdir(parents=True, exist_ok=True)
    return target


def export_config_json(
    config: SimulationConfig,
    filename: str = "configuration.json",
    output_dir: Path | None = None,
) -> Path:
    """Export simulation configuration to JSON."""
    out = _ensure_output_dir(output_dir) / filename
    with out.open("w", encoding="utf-8") as f:
        json.dump(config.to_dict(), f, indent=2, ensure_ascii=False)
    return out


def export_system_metrics_csv(
    model: ResourceSharingModel,
    filename: str = "system_metrics.csv",
    output_dir: Path | None = None,
) -> Path:
    """Export step-by-step system metrics from Mesa DataCollector to CSV."""
    out = _ensure_output_dir(output_dir) / filename
    df = model.datacollector.get_model_vars_dataframe()
    df.to_csv(out, index=False, encoding="utf-8-sig")
    return out


def export_agent_metrics_csv(
    model: ResourceSharingModel,
    filename: str = "agent_metrics.csv",
    output_dir: Path | None = None,
) -> Path:
    """Export final agent-level metrics to CSV."""
    out = _ensure_output_dir(output_dir) / filename
    df = pd.DataFrame(compute_agent_metrics(model))
    df.to_csv(out, index=False, encoding="utf-8-sig")
    return out


def export_strategy_metrics_csv(
    model: ResourceSharingModel,
    filename: str = "strategy_metrics.csv",
    output_dir: Path | None = None,
) -> Path:
    """Export strategy-level aggregated metrics to CSV."""
    out = _ensure_output_dir(output_dir) / filename
    df = pd.DataFrame(compute_strategy_metrics(model))
    df.to_csv(out, index=False, encoding="utf-8-sig")
    return out


def export_interaction_journal_csv(
    model: ResourceSharingModel,
    filename: str = "interaction_journal.csv",
    output_dir: Path | None = None,
) -> Path:
    """Export interaction log to CSV."""
    out = _ensure_output_dir(output_dir) / filename
    rows = [
        {
            "interaction_id": r.interaction_id,
            "step": r.step,
            "agent_a_id": r.agent_a_id,
            "agent_b_id": r.agent_b_id,
            "strategy_a": r.strategy_a,
            "strategy_b": r.strategy_b,
            "action_a": r.action_a.value,
            "action_b": r.action_b.value,
            "payoff_a": r.payoff_a,
            "payoff_b": r.payoff_b,
            "reason_a": r.reason_a.value,
            "reason_b": r.reason_b.value,
            "transferred_resources": r.transferred_resources,
            "transaction_status": r.transaction_status.value,
        }
        for r in model.interaction_logs
    ]
    df = pd.DataFrame(rows)
    df.to_csv(out, index=False, encoding="utf-8-sig")
    return out


def export_transaction_journal_csv(
    model: ResourceSharingModel,
    filename: str = "transaction_journal.csv",
    output_dir: Path | None = None,
) -> Path:
    """Export resource transaction log to CSV."""
    out = _ensure_output_dir(output_dir) / filename
    rows = [
        {
            "transaction_id": tx.transaction_id,
            "step": tx.step,
            "donor_id": tx.donor_id,
            "receiver_id": tx.receiver_id,
            "donor_strategy": tx.donor_strategy,
            "receiver_strategy": tx.receiver_strategy,
            "donor_resources_before": tx.donor_resources_before,
            "receiver_resources_before": tx.receiver_resources_before,
            "transfer_amount": tx.transfer_amount,
            "donor_resources_after": tx.donor_resources_after,
            "receiver_resources_after": tx.receiver_resources_after,
            "status": tx.status.value,
            "reason": tx.reason.value,
        }
        for tx in model.transaction_logs
    ]
    df = pd.DataFrame(rows)
    df.to_csv(out, index=False, encoding="utf-8-sig")
    return out


def export_experiment_summary_csv(
    batches: list[BatchExperimentResult],
    filename: str = "experiment_summary.csv",
    output_dir: Path | None = None,
) -> Path:
    """Export aggregated batch experiment comparison summary to CSV."""
    out = _ensure_output_dir(output_dir) / filename
    summaries = compare_batches(batches)
    flat_rows: list[dict[str, Any]] = []
    for s in summaries:
        flat_rows.append(
            {
                "batch_id": s["batch_id"],
                "scenario_key": s["scenario_key"],
                "num_runs": s["num_runs"],
                "duration_seconds": round(s["duration_seconds"], 4),
                "cooperation_rate_mean": s["cooperation_rate"]["mean"],
                "cooperation_rate_std": s["cooperation_rate"]["std"],
                "gini_mean": s["gini_coefficient"]["mean"],
                "gini_std": s["gini_coefficient"]["std"],
                "sufficiency_rate_mean": s["resource_sufficiency_rate"]["mean"],
                "sufficiency_rate_std": s["resource_sufficiency_rate"]["std"],
                "average_payoff_mean": s["average_payoff"]["mean"],
                "average_payoff_std": s["average_payoff"]["std"],
                "transferred_resources_mean": s["total_transferred_resources"]["mean"],
                "transactions_mean": s["successful_transaction_count"]["mean"],
            }
        )
    df = pd.DataFrame(flat_rows)
    df.to_csv(out, index=False, encoding="utf-8-sig")
    return out


MOBILITY_SUMMARY_SYSTEM_METRICS = [
    "cooperation_rate",
    "gini_coefficient",
    "resource_sufficiency_rate",
    "average_payoff",
    "successful_transaction_count",
    "interaction_count",
    "total_transferred_resources",
]

MOBILITY_SUMMARY_MOBILITY_METRICS = [
    "total_movements",
    "total_distance_traveled",
    "pathfinding_count",
    "replanning_count",
    "pathfinding_success_rate",
    "target_reach_rate",
    "search_success_rate",
]


def _sample_stats(values: list[Any]) -> dict[str, float | None]:
    """Mean, sample standard deviation (ddof=1), min, max over valid values."""
    import numpy as np

    valid = [float(v) for v in values if v is not None]
    if not valid:
        return {"mean": None, "std": None, "min": None, "max": None}
    arr = np.asarray(valid, dtype=float)
    return {
        "mean": float(np.mean(arr)),
        "std": float(np.std(arr, ddof=1)) if len(valid) > 1 else 0.0,
        "min": float(np.min(arr)),
        "max": float(np.max(arr)),
    }


def export_mobility_experiment_summary_csv(
    batches: list[BatchExperimentResult],
    filename: str = "mobility_experiment_summary.csv",
    output_dir: Path | None = None,
) -> Path:
    """Export the V1.2 Mobility comparison (A-F) summary to CSV.

    One row per scenario; each metric is reported as mean, sample std
    (ddof=1), min and max across the batch runs.
    """
    out = _ensure_output_dir(output_dir) / filename
    rows: list[dict[str, Any]] = []
    for batch in batches:
        row: dict[str, Any] = {
            "scenario_key": batch.scenario_key,
            "num_runs": batch.num_runs,
            "duration_seconds": round(batch.duration_seconds, 4),
        }
        for metric in MOBILITY_SUMMARY_SYSTEM_METRICS:
            stats = _sample_stats([r.final_metrics.get(metric) for r in batch.runs])
            for stat_name, stat_val in stats.items():
                row[f"{metric}_{stat_name}"] = stat_val
        for metric in MOBILITY_SUMMARY_MOBILITY_METRICS:
            stats = _sample_stats([r.mobility_metrics.get(metric) for r in batch.runs])
            for stat_name, stat_val in stats.items():
                row[f"{metric}_{stat_name}"] = stat_val
        rows.append(row)
    pd.DataFrame(rows).to_csv(out, index=False, encoding="utf-8-sig")
    return out


def export_all_simulation_data(
    model: ResourceSharingModel,
    output_dir: Path | None = None,
) -> dict[str, Path]:
    """Export all simulation artifacts (JSON + CSVs) to the outputs directory."""
    return {
        "configuration": export_config_json(model.config, output_dir=output_dir),
        "system_metrics": export_system_metrics_csv(model, output_dir=output_dir),
        "agent_metrics": export_agent_metrics_csv(model, output_dir=output_dir),
        "strategy_metrics": export_strategy_metrics_csv(model, output_dir=output_dir),
        "interaction_journal": export_interaction_journal_csv(model, output_dir=output_dir),
        "transaction_journal": export_transaction_journal_csv(model, output_dir=output_dir),
    }
