"""Agent Inspector component (English V1.0)."""

from __future__ import annotations

import solara

from visualization.state import controller, fmt_int, fmt_num, label_enum


@solara.component
def AgentInspectorView() -> None:
    """Inspect detailed local state, memory, and history of a selected agent."""
    _ = controller.tick.value
    model = controller.model
    selected_id = controller.selected_agent_id.value
    agent = model.get_agent_by_id(selected_id)

    agent_options = {
        f"Agent #{a.unique_id} ({label_enum(a.strategy_type)})": a.unique_id
        for a in sorted(model.resource_agents, key=lambda x: x.unique_id)
    }
    rev_agents = {v: k for k, v in agent_options.items()}

    with solara.Card(title="Agent Inspector"):
        if agent_options:
            solara.Select(
                label="Select Agent",
                value=rev_agents.get(selected_id, next(iter(agent_options.keys()))),
                values=list(agent_options.keys()),
                on_value=lambda lbl: controller.selected_agent_id.set(agent_options[lbl]),
            )

        if agent is None:
            solara.Info("No agent selected.")
            return

        neighbors = agent.get_neighbor_agents()
        neighbor_text = (
            ", ".join(f"#{n.unique_id}" for n in sorted(neighbors, key=lambda x: x.unique_id))
            if neighbors
            else "None"
        )
        last_step_text = (
            f"Step {fmt_int(agent.last_interaction_step)}"
            if agent.last_interaction_step is not None
            else "N/A"
        )

        with solara.Columns([1, 1]):
            with solara.Column():
                solara.Markdown(
                    f"- **Agent ID**: #{agent.unique_id}\n"
                    f"- **Strategy**: {label_enum(agent.strategy_type)}\n"
                    f"- **Position**: {agent.position}\n"
                    f"- **Initial Resources**: {fmt_num(agent.initial_resources)}\n"
                    f"- **Current Resources**: {fmt_num(agent.resources)}\n"
                    f"- **Resource Status**: {label_enum(agent.resource_status)}\n"
                    f"- **Last Action**: {label_enum(agent.last_action)}\n"
                    f"- **Last Interaction Step**: {last_step_text}\n"
                )
            with solara.Column():
                solara.Markdown(
                    f"- **Cumulative Payoff**: {fmt_num(agent.cumulative_payoff)}\n"
                    f"- **Cooperation Count**: {fmt_int(agent.cooperation_count)}\n"
                    f"- **Defection Count**: {fmt_int(agent.defection_count)}\n"
                    f"- **Interaction Count**: {fmt_int(agent.interaction_count)}\n"
                    f"- **Resources Sent**: {fmt_num(agent.resources_sent)}\n"
                    f"- **Resources Received**: {fmt_num(agent.resources_received)}\n"
                    f"- **Successful Transactions**: {fmt_int(agent.successful_transactions)}\n"
                    f"- **Neighbors**: {neighbor_text}\n"
                )

        solara.Markdown("#### Opponent Memory")
        if not agent.opponent_memory:
            solara.Info("No opponent memory recorded yet.")
        else:
            mem_rows = [
                f"| Agent #{opp_id} | {label_enum(act)} |"
                for opp_id, act in sorted(agent.opponent_memory.items())
            ]
            solara.Markdown("| Opponent | Last Remembered Action |\n|---|---|\n" + "\n".join(mem_rows))

        solara.Markdown("#### Recent Interaction History")
        if not agent.interaction_history:
            solara.Info("No interaction history yet.")
        else:
            recent = list(reversed(agent.interaction_history[-10:]))
            hist_rows = [
                f"| {fmt_int(h['step'])} | #{h['opponent_id']} | "
                f"{label_enum(h['own_action'])} | {label_enum(h['opponent_action'])} | "
                f"{fmt_num(h['payoff'])} | {label_enum(h['reason'])} |"
                for h in recent
            ]
            solara.Markdown(
                "| Step | Opponent | Own Action | Opponent Action | Payoff | Decision Reason |\n"
                "|---|---|---|---|---|---|\n"
                + "\n".join(hist_rows)
            )
