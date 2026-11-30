"""P2P Network topology builder using NetworkX."""

from __future__ import annotations

from typing import TYPE_CHECKING

import networkx as nx

if TYPE_CHECKING:
    from simulation.model import ResourceSharingModel


def build_p2p_network(model: ResourceSharingModel) -> nx.Graph:
    """Build an undirected NetworkX graph of local P2P neighbor relationships.

    There is no central coordinator node; edges exist strictly between
    agents within each other's configured neighborhood.
    """
    graph = nx.Graph()
    for agent in model.resource_agents:
        graph.add_node(
            agent.unique_id,
            strategy=agent.strategy_type.value,
            resources=agent.resources,
            resource_status=agent.resource_status.value,
            pos=agent.position,
        )

    for agent in model.resource_agents:
        for neighbor in agent.get_neighbor_agents():
            if agent.unique_id < neighbor.unique_id:
                graph.add_edge(agent.unique_id, neighbor.unique_id)

    return graph


def update_p2p_network(
    model: ResourceSharingModel,
    previous_graph: nx.Graph,
) -> tuple[nx.Graph, int, int]:
    """Rebuild P2P graph from current agent positions and compute edge churn."""
    new_graph = build_p2p_network(model)
    prev_edges = {tuple(sorted(e)) for e in previous_graph.edges()}
    curr_edges = {tuple(sorted(e)) for e in new_graph.edges()}
    added = len(curr_edges - prev_edges)
    removed = len(prev_edges - curr_edges)
    return new_graph, added, removed
