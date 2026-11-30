"""Interaction Journal and Resource Transaction Journal components (English V1.0)."""

from __future__ import annotations

import solara

from analytics.exporter import export_interaction_journal_csv, export_transaction_journal_csv
from simulation.config import Action, StrategyType
from visualization.state import controller, fmt_int, fmt_num, label_enum


@solara.component
def InteractionJournalView() -> None:
    """Filterable table of pairwise agent interactions."""
    _ = controller.tick.value
    model = controller.model

    agent_filter, set_agent_filter = solara.use_state("")
    strategy_filter, set_strategy_filter = solara.use_state("All")
    action_filter, set_action_filter = solara.use_state("All")
    step_filter, set_step_filter = solara.use_state("")

    strat_options = {"All": "all"}
    for st in StrategyType:
        strat_options[label_enum(st)] = st.value

    action_options = {"All": "all"}
    for act in Action:
        action_options[label_enum(act)] = act.value

    def _clear_filters() -> None:
        set_agent_filter("")
        set_strategy_filter("All")
        set_action_filter("All")
        set_step_filter("")

    def _export_csv() -> None:
        path = export_interaction_journal_csv(model)
        controller.notify(f"Exported Interaction Journal to: {path}", "success")

    strat_val = strat_options.get(strategy_filter, "all")
    act_val = action_options.get(action_filter, "all")

    records = model.interaction_logs
    filtered = []
    for rec in records:
        if agent_filter.strip():
            try:
                aid = int(agent_filter.strip())
                if rec.agent_a_id != aid and rec.agent_b_id != aid:
                    continue
            except ValueError:
                pass
        if strat_val != "all" and (rec.strategy_a != strat_val and rec.strategy_b != strat_val):
            continue
        if act_val != "all" and (rec.action_a.value != act_val and rec.action_b.value != act_val):
            continue
        if step_filter.strip():
            try:
                st_num = int(step_filter.strip())
                if rec.step != st_num:
                    continue
            except ValueError:
                pass
        filtered.append(rec)

    latest = list(reversed(filtered[-100:]))

    with solara.Card(title="Interaction Journal"):
        with solara.Row(gap="10px", style={"flex-wrap": "wrap", "align-items": "center"}):
            solara.InputText("Filter by Agent ID", value=agent_filter, on_value=set_agent_filter, continuous_update=True)
            solara.Select(label="Filter by Strategy", value=strategy_filter, values=list(strat_options.keys()), on_value=set_strategy_filter)
            solara.Select(label="Filter by Action", value=action_filter, values=list(action_options.keys()), on_value=set_action_filter)
            solara.InputText("Filter by Step", value=step_filter, on_value=set_step_filter, continuous_update=True)
            solara.Button("Clear Filters", on_click=_clear_filters)
            solara.Button("Export CSV", on_click=_export_csv, color="primary")

        if not latest:
            solara.Info("No interactions recorded yet.")
            return

        solara.Markdown(f"Showing latest {len(latest)} of {len(filtered)} matching records.")
        headers = (
            "| Step | Interaction ID | Agent A | Agent B | Strategy A | Strategy B | "
            "Action A | Action B | Payoff A | Payoff B | Decision Reason A | Decision Reason B |"
        )
        sep = "|---|---|---|---|---|---|---|---|---|---|---|---|"
        rows = [
            f"| {fmt_int(r.step)} | {fmt_int(r.interaction_id)} | "
            f"#{r.agent_a_id} | #{r.agent_b_id} | "
            f"{label_enum(r.strategy_a)} | {label_enum(r.strategy_b)} | "
            f"{label_enum(r.action_a)} | {label_enum(r.action_b)} | "
            f"{fmt_num(r.payoff_a)} | {fmt_num(r.payoff_b)} | "
            f"{label_enum(r.reason_a)} | {label_enum(r.reason_b)} |"
            for r in latest
        ]
        solara.Markdown(headers + "\n" + sep + "\n" + "\n".join(rows))


@solara.component
def TransactionJournalView() -> None:
    """Table of P2P resource transfer records with CSV export."""
    _ = controller.tick.value
    model = controller.model

    def _export_csv() -> None:
        path = export_transaction_journal_csv(model)
        controller.notify(f"Exported Transaction Journal to: {path}", "success")

    txs = list(reversed(model.transaction_logs[-100:]))

    with solara.Card(title="Resource Transaction Journal"):
        with solara.Row():
            solara.Button("Export CSV", on_click=_export_csv, color="primary")

        if not txs:
            solara.Info("No transactions recorded yet.")
            return

        solara.Markdown(f"Showing latest {len(txs)} of {len(model.transaction_logs)} records.")
        headers = (
            "| Transaction ID | Step | Donor | Receiver | Donor Strategy | Receiver Strategy | "
            "Resources Before | Transfer Amount | Resources After | Status | Reason |"
        )
        sep = "|---|---|---|---|---|---|---|---|---|---|---|"
        rows = [
            f"| {fmt_int(t.transaction_id)} | {fmt_int(t.step)} | "
            f"#{t.donor_id} | #{t.receiver_id} | "
            f"{label_enum(t.donor_strategy)} | {label_enum(t.receiver_strategy)} | "
            f"{fmt_num(t.donor_resources_before)} / {fmt_num(t.receiver_resources_before)} | "
            f"{fmt_num(t.transfer_amount)} | "
            f"{fmt_num(t.donor_resources_after)} / {fmt_num(t.receiver_resources_after)} | "
            f"{label_enum(t.status)} | {label_enum(t.reason)} |"
            for t in txs
        ]
        solara.Markdown(headers + "\n" + sep + "\n" + "\n".join(rows))
