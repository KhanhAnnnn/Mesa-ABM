"""System, agent, and strategy-level research metrics."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

import numpy as np

from simulation.config import Action, StrategyType, TransactionStatus

if TYPE_CHECKING:
    from simulation.model import ResourceSharingModel


def compute_gini_coefficient(values: list[float]) -> float:
    """Compute Gini coefficient G = sum(|xi - xj|) / (2 * n^2 * mean(x))."""
    n = len(values)
    if n == 0:
        return 0.0
    arr = np.asarray(values, dtype=float)
    mean_val = float(np.mean(arr))
    if mean_val <= 0.0:
        return 0.0
    diff_matrix = np.abs(arr[:, None] - arr[None, :])
    gini = float(np.sum(diff_matrix)) / (2.0 * (n ** 2) * mean_val)
    return max(0.0, min(1.0, gini))


def compute_system_metrics(model: ResourceSharingModel) -> dict[str, Any]:
    """Compute both step-level and cumulative system metrics."""
    agents = model.resource_agents
    n = len(agents)
    if n == 0:
        return {
            "step": model.current_step,
            "total_agents": 0,
            "total_resources": 0.0,
            "average_resources": 0.0,
            "resource_std": 0.0,
            "min_resources": 0.0,
            "max_resources": 0.0,
            "gini_coefficient": 0.0,
            "resource_sufficiency_rate": None,
            "resource_deficiency_rate": None,
            "step_cooperation_rate": None,
            "step_defection_rate": None,
            "cooperation_rate": None,
            "defection_rate": None,
            "total_payoff": 0.0,
            "average_payoff": 0.0,
            "step_interaction_count": 0,
            "interaction_count": 0,
            "step_successful_transaction_count": 0,
            "successful_transaction_count": 0,
            "step_transferred_resources": 0.0,
            "total_transferred_resources": 0.0,
        }

    resources = [a.resources for a in agents]
    arr = np.asarray(resources, dtype=float)
    sufficient_count = sum(1 for a in agents if a.resources >= a.resource_threshold)
    deficient_count = n - sufficient_count

    # Step-level action counts
    step_coop = 0
    step_defect = 0
    for rec in model.last_step_interactions:
        step_coop += int(rec.action_a == Action.COOPERATE) + int(rec.action_b == Action.COOPERATE)
        step_defect += int(rec.action_a == Action.DEFECT) + int(rec.action_b == Action.DEFECT)
    step_actions = step_coop + step_defect

    # Cumulative action counts
    cum_coop = sum(a.cooperation_count for a in agents)
    cum_defect = sum(a.defection_count for a in agents)
    cum_actions = cum_coop + cum_defect

    total_payoff = float(sum(a.cumulative_payoff for a in agents))

    step_success_tx = sum(
        1 for tx in model.last_step_transactions if tx.status == TransactionStatus.SUCCESS
    )
    cum_success_tx = sum(
        1 for tx in model.transaction_logs if tx.status == TransactionStatus.SUCCESS
    )
    step_transferred = float(sum(tx.transfer_amount for tx in model.last_step_transactions))
    cum_transferred = float(sum(tx.transfer_amount for tx in model.transaction_logs))

    return {
        "step": model.current_step,
        "total_agents": n,
        "total_resources": float(np.sum(arr)),
        "average_resources": float(np.mean(arr)),
        "resource_std": float(np.std(arr, ddof=0)),
        "min_resources": float(np.min(arr)),
        "max_resources": float(np.max(arr)),
        "gini_coefficient": compute_gini_coefficient(resources),
        "resource_sufficiency_rate": (sufficient_count / n) * 100.0,
        "resource_deficiency_rate": (deficient_count / n) * 100.0,
        "step_cooperation_rate": (step_coop / step_actions) * 100.0 if step_actions > 0 else None,
        "step_defection_rate": (step_defect / step_actions) * 100.0 if step_actions > 0 else None,
        "cooperation_rate": (cum_coop / cum_actions) * 100.0 if cum_actions > 0 else None,
        "defection_rate": (cum_defect / cum_actions) * 100.0 if cum_actions > 0 else None,
        "total_payoff": total_payoff,
        "average_payoff": total_payoff / n,
        "step_interaction_count": len(model.last_step_interactions),
        "interaction_count": len(model.interaction_logs),
        "step_successful_transaction_count": step_success_tx,
        "successful_transaction_count": cum_success_tx,
        "step_transferred_resources": step_transferred,
        "total_transferred_resources": cum_transferred,
    }


def compute_agent_metrics(model: ResourceSharingModel) -> list[dict[str, Any]]:
    """Collect agent-level metrics for all agents."""
    rows: list[dict[str, Any]] = []
    for a in sorted(model.resource_agents, key=lambda x: x.unique_id):
        rows.append(
            {
                "agent_id": a.unique_id,
                "strategy": a.strategy_type.value,
                "position": a.position,
                "initial_resources": a.initial_resources,
                "current_resources": a.resources,
                "resource_status": a.resource_status.value,
                "cumulative_payoff": a.cumulative_payoff,
                "cooperation_count": a.cooperation_count,
                "defection_count": a.defection_count,
                "interaction_count": a.interaction_count,
                "resources_sent": a.resources_sent,
                "resources_received": a.resources_received,
                "successful_transactions": a.successful_transactions,
                "last_action": a.last_action.value if a.last_action else None,
            }
        )
    return rows


def compute_strategy_metrics(model: ResourceSharingModel) -> list[dict[str, Any]]:
    """Aggregate metrics grouped by strategy."""
    rows: list[dict[str, Any]] = []
    for strategy in StrategyType:
        group = [a for a in model.resource_agents if a.strategy_type == strategy]
        count = len(group)
        if count == 0:
            rows.append(
                {
                    "strategy": strategy.value,
                    "agent_count": 0,
                    "average_resources": None,
                    "average_cumulative_payoff": None,
                    "average_payoff_per_interaction": None,
                    "cooperation_rate": None,
                    "average_resources_sent": None,
                    "average_resources_received": None,
                    "resource_sufficiency_rate": None,
                    "total_transactions": 0,
                }
            )
            continue

        total_payoff = sum(a.cumulative_payoff for a in group)
        total_interactions = sum(a.interaction_count for a in group)
        total_coop = sum(a.cooperation_count for a in group)
        total_actions = sum(a.cooperation_count + a.defection_count for a in group)
        sufficient = sum(1 for a in group if a.resources >= a.resource_threshold)

        rows.append(
            {
                "strategy": strategy.value,
                "agent_count": count,
                "average_resources": float(np.mean([a.resources for a in group])),
                "average_cumulative_payoff": total_payoff / count,
                "average_payoff_per_interaction": (
                    total_payoff / total_interactions if total_interactions > 0 else None
                ),
                "cooperation_rate": (
                    (total_coop / total_actions) * 100.0 if total_actions > 0 else None
                ),
                "average_resources_sent": float(np.mean([a.resources_sent for a in group])),
                "average_resources_received": float(np.mean([a.resources_received for a in group])),
                "resource_sufficiency_rate": (sufficient / count) * 100.0,
                "total_transactions": sum(a.successful_transactions for a in group),
            }
        )
    return rows
