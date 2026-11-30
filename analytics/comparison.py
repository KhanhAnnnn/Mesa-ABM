"""Statistical comparison utilities for Batch Experiments."""

from __future__ import annotations

from typing import Any

import numpy as np

from analytics.experiment_runner import BatchExperimentResult
from simulation.config import StrategyType


def _summarize(values: list[float | None]) -> dict[str, float | None]:
    valid = [float(v) for v in values if v is not None]
    if not valid:
        return {"mean": None, "std": None, "min": None, "max": None}
    arr = np.asarray(valid, dtype=float)
    return {
        "mean": float(np.mean(arr)),
        "std": float(np.std(arr, ddof=0)),
        "min": float(np.min(arr)),
        "max": float(np.max(arr)),
    }


def summarize_batch_result(batch: BatchExperimentResult) -> dict[str, Any]:
    """Compute Mean, Std, Min, Max across all runs in a BatchExperimentResult."""
    coop_rates = [r.final_metrics.get("cooperation_rate") for r in batch.runs]
    ginis = [r.final_metrics.get("gini_coefficient") for r in batch.runs]
    suff_rates = [r.final_metrics.get("resource_sufficiency_rate") for r in batch.runs]
    avg_payoffs = [r.final_metrics.get("average_payoff") for r in batch.runs]
    transferred = [r.final_metrics.get("total_transferred_resources") for r in batch.runs]
    tx_counts = [r.final_metrics.get("successful_transaction_count") for r in batch.runs]

    strategy_payoff_per_interaction: dict[str, dict[str, float | None]] = {}
    for st in StrategyType:
        vals: list[float | None] = []
        for run in batch.runs:
            for row in run.strategy_metrics:
                if row["strategy"] == st.value:
                    vals.append(row["average_payoff_per_interaction"])
        strategy_payoff_per_interaction[st.value] = _summarize(vals)

    return {
        "batch_id": batch.batch_id,
        "scenario_key": batch.scenario_key,
        "experiment_name": batch.experiment_name,
        "num_runs": batch.num_runs,
        "duration_seconds": batch.duration_seconds,
        "cooperation_rate": _summarize(coop_rates),
        "gini_coefficient": _summarize(ginis),
        "resource_sufficiency_rate": _summarize(suff_rates),
        "average_payoff": _summarize(avg_payoffs),
        "total_transferred_resources": _summarize(transferred),
        "successful_transaction_count": _summarize(tx_counts),
        "strategy_payoff_per_interaction": strategy_payoff_per_interaction,
    }


def compare_batches(batches: list[BatchExperimentResult]) -> list[dict[str, Any]]:
    """Produce comparison summaries for multiple batch experiments."""
    return [summarize_batch_result(b) for b in batches]
