"""Main Solara Dashboard layout (English V1.0) with wrapping navigation tabs."""

from __future__ import annotations

import solara

from analytics.exporter import export_all_simulation_data
from analytics.metrics import compute_system_metrics
from visualization.agent_inspector import AgentInspectorView
from visualization.charts import ResearchChartsView
from visualization.controls import SimulationControls
from visualization.experiment_lab import ExperimentComparisonView, ExperimentLabView
from visualization.grid_view import AgentGridView
from visualization.journals import InteractionJournalView, TransactionJournalView
from visualization.network_view import P2PNetworkView
from visualization.state import controller, fmt_int, fmt_num, fmt_pct, label_enum


@solara.component
def SystemOverviewKPIs() -> None:
    """Display system-level KPI cards."""
    _ = controller.tick.value
    model = controller.model
    metrics = compute_system_metrics(model)

    kpis = [
        ("Current Step", f"{fmt_int(metrics['step'])} / {fmt_int(model.config.simulation_steps)}"),
        ("Simulation Status", label_enum(model.status)),
        ("Total Agents", fmt_int(metrics["total_agents"])),
        ("Total Resources", fmt_num(metrics["total_resources"])),
        ("Cooperation Rate", fmt_pct(metrics["cooperation_rate"])),
        ("Resource Sufficiency Rate", fmt_pct(metrics["resource_sufficiency_rate"])),
        ("Gini Coefficient", fmt_num(metrics["gini_coefficient"], 4)),
        ("Average Payoff", fmt_num(metrics["average_payoff"])),
        ("Total Transactions", fmt_int(metrics["successful_transaction_count"])),
    ]

    with solara.Row(gap="10px", style={"flex-wrap": "wrap"}):
        for title, value in kpis:
            solara.HTML(
                tag="div",
                unsafe_innerHTML=(
                    "<div style='border:1px solid #d5dbdb;border-radius:8px;padding:10px 14px;"
                    "min-width:150px;background:#ffffff;box-shadow:0 1px 3px rgba(0,0,0,0.06);'>"
                    f"<div style='font-size:12px;color:#5d6d7e;'>{title}</div>"
                    f"<div style='font-size:18px;font-weight:bold;color:#1b2631;margin-top:4px;'>{value}</div>"
                    "</div>"
                ),
            )


@solara.component
def GameTheoryPanelView() -> None:
    """Display Payoff Matrix and latest interaction explanation."""
    _ = controller.tick.value
    model = controller.model
    pm = model.config.payoff_matrix

    with solara.Card(title="Game Theory Panel (Iterated Prisoner's Dilemma)"):
        solara.Info(
            "Scientific Note: Payoff is an abstract game-theoretic score evaluating strategy performance "
            "and is strictly separated from actual agent resources."
        )
        solara.Markdown(
            "| Agent A \\ Agent B | Cooperate | Defect |\n"
            "|---|---|---|\n"
            f"| **Cooperate** | {fmt_num(pm.R)} / {fmt_num(pm.R)} | {fmt_num(pm.S)} / {fmt_num(pm.T)} |\n"
            f"| **Defect** | {fmt_num(pm.T)} / {fmt_num(pm.S)} | {fmt_num(pm.P)} / {fmt_num(pm.P)} |"
        )

        solara.Markdown("#### Latest Interaction")
        if not model.interaction_logs:
            solara.Info("No interactions recorded yet.")
            return

        rec = model.interaction_logs[-1]
        solara.Markdown(
            f"- **Step**: {fmt_int(rec.step)} | **Interaction ID**: #{fmt_int(rec.interaction_id)}\n"
            f"- **Agent A**: #{rec.agent_a_id} ({label_enum(rec.strategy_a)}) → "
            f"**{label_enum(rec.action_a)}** (Payoff: {fmt_num(rec.payoff_a)}) — "
            f"Reason: {label_enum(rec.reason_a)}\n"
            f"- **Agent B**: #{rec.agent_b_id} ({label_enum(rec.strategy_b)}) → "
            f"**{label_enum(rec.action_b)}** (Payoff: {fmt_num(rec.payoff_b)}) — "
            f"Reason: {label_enum(rec.reason_b)}\n"
            f"- **Transferred Resources**: {fmt_num(rec.transferred_resources)} ({label_enum(rec.transaction_status)})"
        )


@solara.component
def DocumentationView() -> None:
    """Documentation and V1.0 scientific limitations view."""
    with solara.Card(title="Documentation & Scientific Limitations (V1.0)"):
        solara.Markdown(
            "### Decentralized Resource Sharing Simulation\n"
            "Agent-Based Modeling and Game Theory for Cooperation and Competition in Decentralized Resource Sharing Systems.\n\n"
            "#### Quick Start\n"
            "1. Configure parameters in the left sidebar and click **Initialize**.\n"
            "2. Click **Start** or **Step** to observe local P2P interactions.\n"
            "3. Explore **Research Charts**, **Agent Inspector**, **Journals**, and **Experiment Lab**."
        )
        solara.Warning(
            "Known Limitations (V1.0):\n"
            "- Agent strategies are fixed (no evolutionary adaptation or RL).\n"
            "- Closed resource system (total resources are strictly conserved).\n"
            "- Agents do not move on the grid.\n"
            "- Payoff is separated from actual resources."
        )


_TABS = [
    ("Simulation", "simulation"),
    ("Research Charts", "charts"),
    ("Agent Inspector", "inspector"),
    ("Game Theory", "game_theory"),
    ("Interaction Journal", "interaction_journal"),
    ("Transaction Journal", "transaction_journal"),
    ("Experiment Lab", "experiment_lab"),
    ("Experiment Comparison", "experiment_comparison"),
    ("Documentation", "docs"),
]


@solara.component
def DashboardPage() -> None:
    """Root Solara page with Sidebar Controls and responsive multi-tab workspace."""
    _ = controller.tick.value
    active_idx = controller.active_tab.value
    msg, level = controller.notification.value

    def _export_all() -> None:
        paths = export_all_simulation_data(controller.model)
        controller.notify(f"Exported all simulation files to: {paths['system_metrics'].parent}", "success")

    with solara.AppLayout(title="Decentralized Resource Sharing Simulation"):
        with solara.Sidebar():
            SimulationControls()

        with solara.Column(gap="12px", style={"padding": "8px"}):
            solara.Markdown(
                "## Decentralized Resource Sharing Simulation\n"
                "*Agent-Based Modeling and Game Theory for Cooperation and Competition in Decentralized Resource Sharing Systems*"
            )

            if msg:
                if level == "error":
                    solara.Error(msg)
                elif level == "warning":
                    solara.Warning(msg)
                elif level == "success":
                    solara.Success(msg)
                else:
                    solara.Info(msg)

            SystemOverviewKPIs()

            with solara.Row(gap="8px", style={"flex-wrap": "wrap"}):
                solara.Button("Export All Data (CSV/JSON)", on_click=_export_all, color="primary")

            # Wrapping tab bar prevents horizontal tab clipping and ensures immediate rendering
            with solara.Row(gap="6px", style={"flex-wrap": "wrap", "border-bottom": "1px solid #d5dbdb", "padding-bottom": "8px"}):
                for idx, (label, _) in enumerate(_TABS):
                    is_active = idx == active_idx
                    solara.Button(
                        label,
                        on_click=lambda i=idx: controller.active_tab.set(i),
                        color="primary" if is_active else None,
                        outlined=not is_active,
                    )

            tab_key = _TABS[active_idx][1] if 0 <= active_idx < len(_TABS) else "simulation"
            if tab_key == "simulation":
                with solara.Columns([1, 1]):
                    AgentGridView()
                    P2PNetworkView()
                GameTheoryPanelView()
            elif tab_key == "charts":
                ResearchChartsView()
            elif tab_key == "inspector":
                AgentInspectorView()
            elif tab_key == "game_theory":
                GameTheoryPanelView()
            elif tab_key == "interaction_journal":
                InteractionJournalView()
            elif tab_key == "transaction_journal":
                TransactionJournalView()
            elif tab_key == "experiment_lab":
                ExperimentLabView()
            elif tab_key == "experiment_comparison":
                ExperimentComparisonView()
            elif tab_key == "docs":
                DocumentationView()
