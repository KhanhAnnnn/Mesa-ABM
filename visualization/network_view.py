"""P2P Network Visualization component using NetworkX and Matplotlib (English V1.0)."""

from __future__ import annotations

import networkx as nx
import solara
from matplotlib.figure import Figure

from simulation.config import TransactionStatus
from visualization.grid_view import STRATEGY_COLORS
from visualization.state import controller


@solara.component
def P2PNetworkView() -> None:
    """Render the decentralized P2P neighbor graph with active interaction highlights."""
    _ = controller.tick.value
    model = controller.model
    graph = model.p2p_graph

    fig = Figure(figsize=(6.0, 5.6), dpi=100)
    ax = fig.add_subplot(111)

    pos = {
        a.unique_id: a.position
        for a in model.resource_agents
        if a.position is not None
    }

    active_pairs = {
        tuple(sorted((rec.agent_a_id, rec.agent_b_id))): rec.transaction_status
        for rec in model.last_step_interactions
    }

    normal_edges = []
    tx_edges = []
    interact_edges = []

    for u, v in graph.edges():
        key = tuple(sorted((u, v)))
        if key in active_pairs:
            if active_pairs[key] == TransactionStatus.SUCCESS:
                tx_edges.append((u, v))
            else:
                interact_edges.append((u, v))
        else:
            normal_edges.append((u, v))

    nx.draw_networkx_edges(graph, pos, edgelist=normal_edges, ax=ax, edge_color="#bdc3c7", width=0.8, alpha=0.6)
    if interact_edges:
        nx.draw_networkx_edges(graph, pos, edgelist=interact_edges, ax=ax, edge_color="#f39c12", width=2.2)
    if tx_edges:
        nx.draw_networkx_edges(graph, pos, edgelist=tx_edges, ax=ax, edge_color="#27ae60", width=2.8)

    node_colors = [
        STRATEGY_COLORS[model.get_agent_by_id(n).strategy_type]  # type: ignore[union-attr]
        for n in graph.nodes()
    ]
    nx.draw_networkx_nodes(
        graph,
        pos,
        ax=ax,
        node_color=node_colors,
        node_size=260,
        edgecolors="#2c3e50",
        linewidths=1.0,
    )
    nx.draw_networkx_labels(
        graph,
        pos,
        ax=ax,
        font_size=7,
        font_color="#111111",
        font_weight="bold",
    )

    ax.set_title("P2P Network Topology", fontsize=11, fontweight="bold", pad=10)
    ax.set_axis_off()
    fig.tight_layout()

    with solara.Card(title="P2P Network Visualization"):
        solara.FigureMatplotlib(fig)
        solara.Markdown(
            "- **Neighbor Edge**: Light Gray\n"
            "- **Active Step Pair**: Orange (interaction) / Green (resource transfer)\n"
            "- *No central coordinator node*"
        )
