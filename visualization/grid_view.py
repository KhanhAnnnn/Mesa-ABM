"""Agent Grid Visualization component (English V1.0)."""

from __future__ import annotations

import matplotlib.patches as mpatches
import solara
from matplotlib.figure import Figure

from simulation.config import ResourceStatus, StrategyType
from visualization.state import controller, label_enum

STRATEGY_COLORS = {
    StrategyType.ALWAYS_COOPERATE: "#2ecc71",  # Green
    StrategyType.ALWAYS_DEFECT: "#e74c3c",     # Red
    StrategyType.TIT_FOR_TAT: "#3498db",       # Blue
    StrategyType.RANDOM: "#f1c40f",            # Yellow
}

STATUS_COLORS = {
    ResourceStatus.DEFICIENT: "#e74c3c",   # Red
    ResourceStatus.SUFFICIENT: "#f1c40f",  # Yellow
    ResourceStatus.SURPLUS: "#2ecc71",     # Green
}


@solara.component
def AgentGridView() -> None:
    """Render the spatial agent grid with Strategy or Resource Status color mode."""
    _ = controller.tick.value
    model = controller.model
    mode = controller.viz_mode.value
    selected_id = controller.selected_agent_id.value

    fig = Figure(figsize=(6.0, 5.6), dpi=100)
    ax = fig.add_subplot(111)

    w = model.config.grid_width
    h = model.config.grid_height
    ax.set_xlim(-0.5, w - 0.5)
    ax.set_ylim(-0.5, h - 0.5)
    ax.set_aspect("equal")
    ax.set_xticks(range(w))
    ax.set_yticks(range(h))
    ax.set_facecolor("#ecf0f1")
    ax.grid(True, which="both", color="#bdc3c7", linestyle="-", linewidth=0.6)

    for agent in model.resource_agents:
        if agent.position is None:
            continue
        x, y = agent.position
        color = (
            STRATEGY_COLORS[agent.strategy_type]
            if mode == "strategy"
            else STATUS_COLORS[agent.resource_status]
        )
        edge_color = "#111111" if agent.unique_id == selected_id else "#2c3e50"
        line_width = 2.4 if agent.unique_id == selected_id else 1.0

        circle = mpatches.Circle(
            (x, y),
            radius=0.38,
            facecolor=color,
            edgecolor=edge_color,
            linewidth=line_width,
            zorder=3,
        )
        ax.add_patch(circle)
        ax.text(
            x,
            y + 0.06,
            f"{int(round(agent.resources))}",
            ha="center",
            va="center",
            fontsize=7.5,
            fontweight="bold",
            color="#111111",
            zorder=4,
        )
        ax.text(
            x,
            y - 0.22,
            f"#{agent.unique_id}",
            ha="center",
            va="center",
            fontsize=6.0,
            color="#2c3e50",
            zorder=4,
        )

    ax.set_title("Agent Grid", fontsize=11, fontweight="bold", pad=10)
    fig.tight_layout()

    agent_options = {
        f"Agent #{a.unique_id} ({label_enum(a.strategy_type)})": a.unique_id
        for a in sorted(model.resource_agents, key=lambda x: x.unique_id)
    }
    rev_agents = {v: k for k, v in agent_options.items()}

    with solara.Card(title="Agent Grid Visualization"):
        with solara.Row(gap="10px", style={"align-items": "center", "flex-wrap": "wrap"}):
            solara.Select(
                label="Visualization Mode",
                value="Strategy Mode" if mode == "strategy" else "Resource Status Mode",
                values=["Strategy Mode", "Resource Status Mode"],
                on_value=lambda lbl: controller.viz_mode.set(
                    "strategy" if lbl == "Strategy Mode" else "resource_status"
                ),
            )
            if agent_options:
                solara.Select(
                    label="Select Agent",
                    value=rev_agents.get(selected_id, next(iter(agent_options.keys()))),
                    values=list(agent_options.keys()),
                    on_value=lambda lbl: controller.selected_agent_id.set(agent_options[lbl]),
                )

        solara.FigureMatplotlib(fig)

        if mode == "strategy":
            legend_items = [
                (STRATEGY_COLORS[StrategyType.ALWAYS_COOPERATE], "Always Cooperate"),
                (STRATEGY_COLORS[StrategyType.ALWAYS_DEFECT], "Always Defect"),
                (STRATEGY_COLORS[StrategyType.TIT_FOR_TAT], "Tit-for-Tat"),
                (STRATEGY_COLORS[StrategyType.RANDOM], "Random"),
                ("#ecf0f1", "Empty Cell"),
            ]
        else:
            legend_items = [
                (STATUS_COLORS[ResourceStatus.DEFICIENT], "Deficient"),
                (STATUS_COLORS[ResourceStatus.SUFFICIENT], "Sufficient"),
                (STATUS_COLORS[ResourceStatus.SURPLUS], "Surplus"),
                ("#ecf0f1", "Empty Cell"),
            ]

        with solara.Row(gap="12px", style={"flex-wrap": "wrap", "margin-top": "6px"}):
            for hex_color, label in legend_items:
                solara.HTML(
                    tag="span",
                    unsafe_innerHTML=(
                        f"<span style='display:inline-flex;align-items:center;gap:6px;font-size:13px;'>"
                        f"<span style='width:14px;height:14px;border-radius:50%;background:{hex_color};"
                        f"border:1px solid #333;display:inline-block;'></span>{label}</span>"
                    ),
                )
