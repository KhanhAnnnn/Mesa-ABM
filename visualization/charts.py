"""Research Charts component rendering all 10 matplotlib charts (English V1.0)."""

from __future__ import annotations

import pandas as pd
import solara
from matplotlib.figure import Figure

from analytics.metrics import compute_strategy_metrics
from simulation.config import StrategyType
from visualization.grid_view import STRATEGY_COLORS
from visualization.state import controller, label_enum


def _make_line_fig(
    df: pd.DataFrame,
    col: str,
    title: str,
    ylabel: str,
    color: str = "#2980b9",
    ylim: tuple[float, float] | None = None,
    ref_line: tuple[float, str] | None = None,
) -> Figure:
    fig = Figure(figsize=(5.5, 3.6), dpi=100)
    ax = fig.add_subplot(111)
    if df.empty or col not in df.columns or df[col].dropna().empty:
        ax.text(0.5, 0.5, "No data available", ha="center", va="center", transform=ax.transAxes)
    else:
        valid = df[["step", col]].dropna()
        ax.plot(valid["step"], valid[col], color=color, linewidth=2.0)
        if ref_line is not None:
            ref_val, ref_label = ref_line
            ax.axhline(ref_val, color="#e74c3c", linestyle="--", linewidth=1.2, label=ref_label)
            ax.legend(fontsize=8)
    if ylim is not None:
        ax.set_ylim(ylim)
    ax.set_title(title, fontsize=10, fontweight="bold")
    ax.set_xlabel("Simulation Step", fontsize=8.5)
    ax.set_ylabel(ylabel, fontsize=8.5)
    ax.grid(True, linestyle=":", alpha=0.5)
    fig.tight_layout()
    return fig


@solara.component
def ResearchChartsView() -> None:
    """Render all 10 required research charts from live simulation data."""
    _ = controller.tick.value
    model = controller.model
    df = model.datacollector.get_model_vars_dataframe()
    strat_rows = compute_strategy_metrics(model)

    fig_coop = _make_line_fig(
        df, "cooperation_rate", "Cooperation Rate Over Time", "Rate (%)",
        color="#27ae60", ylim=(0, 105),
    )
    fig_defect = _make_line_fig(
        df, "defection_rate", "Defection Rate Over Time", "Rate (%)",
        color="#e74c3c", ylim=(0, 105),
    )
    fig_gini = _make_line_fig(
        df, "gini_coefficient", "Gini Coefficient Over Time", "Gini (0 - 1)",
        color="#8e44ad", ylim=(0, 1.0),
    )
    fig_suff = _make_line_fig(
        df, "resource_sufficiency_rate", "Resource Sufficiency Rate Over Time", "Rate (%)",
        color="#2980b9", ylim=(0, 105),
    )
    fig_std = _make_line_fig(
        df, "resource_std", "Resource Standard Deviation Over Time", "Resources",
        color="#d35400",
    )

    fig_strat_payoff = Figure(figsize=(5.5, 3.6), dpi=100)
    ax6 = fig_strat_payoff.add_subplot(111)
    active_strats = [r for r in strat_rows if r["agent_count"] > 0]
    if active_strats:
        labels = [label_enum(r["strategy"]) for r in active_strats]
        vals = [r["average_cumulative_payoff"] or 0.0 for r in active_strats]
        colors = [STRATEGY_COLORS[StrategyType(r["strategy"])] for r in active_strats]
        ax6.bar(labels, vals, color=colors, edgecolor="#2c3e50")
    else:
        ax6.text(0.5, 0.5, "No data available", ha="center", va="center", transform=ax6.transAxes)
    ax6.set_title("Average Payoff by Strategy", fontsize=10, fontweight="bold")
    ax6.set_xlabel("Strategy", fontsize=8.5)
    ax6.set_ylabel("Average Payoff", fontsize=8.5)
    ax6.tick_params(axis="x", labelsize=8)
    ax6.grid(True, axis="y", linestyle=":", alpha=0.5)
    fig_strat_payoff.tight_layout()

    fig_strat_res = Figure(figsize=(5.5, 3.6), dpi=100)
    ax7 = fig_strat_res.add_subplot(111)
    if active_strats:
        labels = [label_enum(r["strategy"]) for r in active_strats]
        vals = [r["average_resources"] or 0.0 for r in active_strats]
        colors = [STRATEGY_COLORS[StrategyType(r["strategy"])] for r in active_strats]
        ax7.bar(labels, vals, color=colors, edgecolor="#2c3e50")
        ax7.axhline(
            model.config.resource_threshold,
            color="#e74c3c",
            linestyle="--",
            linewidth=1.2,
            label="Resource Threshold",
        )
        ax7.legend(fontsize=8)
    else:
        ax7.text(0.5, 0.5, "No data available", ha="center", va="center", transform=ax7.transAxes)
    ax7.set_title("Average Resources by Strategy", fontsize=10, fontweight="bold")
    ax7.set_xlabel("Strategy", fontsize=8.5)
    ax7.set_ylabel("Average Resources", fontsize=8.5)
    ax7.tick_params(axis="x", labelsize=8)
    ax7.grid(True, axis="y", linestyle=":", alpha=0.5)
    fig_strat_res.tight_layout()

    fig_hist = Figure(figsize=(5.5, 3.6), dpi=100)
    ax8 = fig_hist.add_subplot(111)
    res_vals = [a.resources for a in model.resource_agents]
    if res_vals:
        ax8.hist(res_vals, bins=12, color="#3498db", edgecolor="#2c3e50", alpha=0.85)
        ax8.axvline(
            model.config.resource_threshold,
            color="#e74c3c",
            linestyle="--",
            linewidth=1.4,
            label="Resource Threshold",
        )
        ax8.legend(fontsize=8)
    else:
        ax8.text(0.5, 0.5, "No data available", ha="center", va="center", transform=ax8.transAxes)
    ax8.set_title("Resource Distribution Histogram", fontsize=10, fontweight="bold")
    ax8.set_xlabel("Resources", fontsize=8.5)
    ax8.set_ylabel("Agent Count", fontsize=8.5)
    ax8.grid(True, axis="y", linestyle=":", alpha=0.5)
    fig_hist.tight_layout()

    fig_tx = _make_line_fig(
        df, "successful_transaction_count", "Cumulative Transactions Over Time", "Transactions",
        color="#16a085",
    )

    fig_total = _make_line_fig(
        df,
        "total_resources",
        "Total Resources Over Time",
        "Total Resources",
        color="#2c3e50",
        ref_line=(model.initial_total_resources, "Initial Total Resources (Conservation)"),
    )

    with solara.Column(gap="12px"):
        with solara.Columns([1, 1]):
            solara.FigureMatplotlib(fig_coop)
            solara.FigureMatplotlib(fig_defect)
        with solara.Columns([1, 1]):
            solara.FigureMatplotlib(fig_gini)
            solara.FigureMatplotlib(fig_suff)
        with solara.Columns([1, 1]):
            solara.FigureMatplotlib(fig_std)
            solara.FigureMatplotlib(fig_tx)
        with solara.Columns([1, 1]):
            solara.FigureMatplotlib(fig_strat_payoff)
            solara.FigureMatplotlib(fig_strat_res)
        with solara.Columns([1, 1]):
            solara.FigureMatplotlib(fig_hist)
            solara.FigureMatplotlib(fig_total)
