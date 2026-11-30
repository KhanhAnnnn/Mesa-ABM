"""Dynamic P2P Network metrics for V1.2."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

import networkx as nx

if TYPE_CHECKING:
    from simulation.model import ResourceSharingModel


def compute_dynamic_network_metrics(model: ResourceSharingModel) -> dict[str, Any]:
    """Compute structural metrics on the current dynamic P2P graph G(t)."""
    graph = model.p2p_graph
    n = graph.number_of_nodes()
    e = graph.number_of_edges()

    if n == 0:
        return {
            "edge_count": 0,
            "new_edge_count": model.last_added_edges,
            "removed_edge_count": model.last_removed_edges,
            "average_degree": 0.0,
            "network_density": 0.0,
            "connected_components_count": 0,
            "isolated_agent_count": 0,
            "isolated_agent_rate": 0.0,
            "average_unique_neighbors": 0.0,
        }

    avg_degree = (2.0 * e) / n
    density = (2.0 * e) / (n * (n - 1)) if n > 1 else 0.0
    components = nx.number_connected_components(graph)
    isolated_count = sum(1 for _, deg in graph.degree() if deg == 0)
    isolated_rate = (isolated_count / n) * 100.0

    # Unique neighbors encountered across history
    unique_neighbors_counts = []
    for a in model.resource_agents:
        curr_n = {nb.unique_id for nb in a.get_neighbor_agents()}
        hist_n = set(a.opponent_memory.keys())
        unique_neighbors_counts.append(len(curr_n | hist_n | a.mobility.encountered_agents))
    avg_unique = sum(unique_neighbors_counts) / len(unique_neighbors_counts)

    return {
        "edge_count": e,
        "new_edge_count": model.last_added_edges,
        "removed_edge_count": model.last_removed_edges,
        "average_degree": avg_degree,
        "network_density": density,
        "connected_components_count": components,
        "isolated_agent_count": isolated_count,
        "isolated_agent_rate": isolated_rate,
        "average_unique_neighbors": avg_unique,
    }
