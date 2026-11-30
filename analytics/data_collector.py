"""Mesa DataCollector integration for system and agent metrics."""

from __future__ import annotations

import mesa

from analytics.metrics import compute_system_metrics
from analytics.mobility_metrics import compute_mobility_metrics
from analytics.network_metrics import compute_dynamic_network_metrics


def create_data_collector() -> mesa.DataCollector:
    """Create a Mesa DataCollector tracking all required system and agent metrics."""
    model_reporters = {
        "step": lambda m: compute_system_metrics(m)["step"],
        "total_agents": lambda m: compute_system_metrics(m)["total_agents"],
        "total_resources": lambda m: compute_system_metrics(m)["total_resources"],
        "average_resources": lambda m: compute_system_metrics(m)["average_resources"],
        "resource_std": lambda m: compute_system_metrics(m)["resource_std"],
        "min_resources": lambda m: compute_system_metrics(m)["min_resources"],
        "max_resources": lambda m: compute_system_metrics(m)["max_resources"],
        "gini_coefficient": lambda m: compute_system_metrics(m)["gini_coefficient"],
        "resource_sufficiency_rate": lambda m: compute_system_metrics(m)["resource_sufficiency_rate"],
        "resource_deficiency_rate": lambda m: compute_system_metrics(m)["resource_deficiency_rate"],
        "step_cooperation_rate": lambda m: compute_system_metrics(m)["step_cooperation_rate"],
        "step_defection_rate": lambda m: compute_system_metrics(m)["step_defection_rate"],
        "cooperation_rate": lambda m: compute_system_metrics(m)["cooperation_rate"],
        "defection_rate": lambda m: compute_system_metrics(m)["defection_rate"],
        "total_payoff": lambda m: compute_system_metrics(m)["total_payoff"],
        "average_payoff": lambda m: compute_system_metrics(m)["average_payoff"],
        "step_interaction_count": lambda m: compute_system_metrics(m)["step_interaction_count"],
        "interaction_count": lambda m: compute_system_metrics(m)["interaction_count"],
        "step_successful_transaction_count": lambda m: compute_system_metrics(m)[
            "step_successful_transaction_count"
        ],
        "successful_transaction_count": lambda m: compute_system_metrics(m)[
            "successful_transaction_count"
        ],
        "step_transferred_resources": lambda m: compute_system_metrics(m)[
            "step_transferred_resources"
        ],
        "total_transferred_resources": lambda m: compute_system_metrics(m)[
            "total_transferred_resources"
        ],
        # V1.2 Mobility & Dynamic Network Reporters
        "total_movements": lambda m: compute_mobility_metrics(m)["total_movements"],
        "step_movements": lambda m: compute_mobility_metrics(m)["step_movements"],
        "searching_agents_count": lambda m: compute_mobility_metrics(m)["searching_agents_count"],
        "average_distance_traveled": lambda m: compute_mobility_metrics(m)["average_distance_traveled"],
        "pathfinding_count": lambda m: compute_mobility_metrics(m)["pathfinding_count"],
        "replanning_count": lambda m: compute_mobility_metrics(m)["replanning_count"],
        "pathfinding_success_rate": lambda m: compute_mobility_metrics(m)["pathfinding_success_rate"],
        "target_reach_rate": lambda m: compute_mobility_metrics(m)["target_reach_rate"],
        "search_success_rate": lambda m: compute_mobility_metrics(m)["search_success_rate"],
        "average_search_duration": lambda m: compute_mobility_metrics(m)["average_search_duration"],
        "edge_count": lambda m: compute_dynamic_network_metrics(m)["edge_count"],
        "network_density": lambda m: compute_dynamic_network_metrics(m)["network_density"],
        "isolated_agent_count": lambda m: compute_dynamic_network_metrics(m)["isolated_agent_count"],
    }

    agent_reporters = {
        "strategy": lambda a: a.strategy_type.value,
        "resources": lambda a: a.resources,
        "resource_status": lambda a: a.resource_status.value,
        "cumulative_payoff": lambda a: a.cumulative_payoff,
        "cooperation_count": lambda a: a.cooperation_count,
        "defection_count": lambda a: a.defection_count,
        "interaction_count": lambda a: a.interaction_count,
        "resources_sent": lambda a: a.resources_sent,
        "resources_received": lambda a: a.resources_received,
    }

    return mesa.DataCollector(
        model_reporters=model_reporters,
        agent_reporters=agent_reporters,
    )
