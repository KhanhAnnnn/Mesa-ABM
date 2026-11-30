"""Experiment Lab and Experiment Comparison components (English V1.0)."""

from __future__ import annotations

import solara
from matplotlib.figure import Figure

from analytics.comparison import compare_batches
from analytics.experiment_runner import (
    run_batch_experiment,
    run_preset_comparison,
    run_single_experiment,
)
from analytics.exporter import export_all_simulation_data, export_experiment_summary_csv
from simulation.config import SimulationConfig, load_preset_scenarios
from visualization.state import controller, fmt_int, fmt_num, fmt_pct, label_enum


@solara.component
def ExperimentLabView() -> None:
    """Interactive Experiment Lab for running preset and batch experiments."""
    _ = controller.exp_tick.value
    presets = load_preset_scenarios()

    scenario_map = {label_enum(k): k for k in presets.keys()}
    scenario_map["Custom Scenario"] = "custom_scenario"
    rev_scenario = {v: k for k, v in scenario_map.items()}

    selected_key, set_selected_key = solara.use_state("mixed_strategies")
    exp_name, set_exp_name = solara.use_state("Mixed Strategies")
    num_runs, set_num_runs = solara.use_state(10)

    def _build_scenario_config(key: str) -> SimulationConfig:
        cfg_dict = controller.config.to_dict()
        if key in presets:
            p = presets[key]
            cfg_dict["cooperator_ratio"] = p["cooperator_ratio"]
            cfg_dict["defector_ratio"] = p["defector_ratio"]
            cfg_dict["tit_for_tat_ratio"] = p["tit_for_tat_ratio"]
            cfg_dict["random_ratio"] = p["random_ratio"]
        return SimulationConfig.from_dict(cfg_dict)

    def _on_select_scenario(label: str) -> None:
        key = scenario_map[label]
        set_selected_key(key)
        set_exp_name(label)

    def _run_single() -> None:
        cfg = _build_scenario_config(selected_key)
        res = run_single_experiment(cfg, experiment_name=exp_name, scenario_key=selected_key)
        controller.experiment_history.append(res)
        controller.exp_tick.set(controller.exp_tick.value + 1)
        controller.notify(f"Completed experiment '{exp_name}' (1 run).", "success")

    def _run_batch() -> None:
        cfg = _build_scenario_config(selected_key)
        batch = run_batch_experiment(
            base_config=cfg,
            num_runs=max(1, int(num_runs)),
            experiment_name=exp_name,
            scenario_key=selected_key,
        )
        controller.batch_results.append(batch)
        controller.experiment_history.extend(batch.runs)
        controller.exp_tick.set(controller.exp_tick.value + 1)
        controller.notify(f"Completed batch '{exp_name}' ({batch.num_runs} runs).", "success")

    def _run_all_presets() -> None:
        batches = run_preset_comparison(
            base_config=controller.config,
            num_runs=max(1, int(num_runs)),
        )
        controller.batch_results.extend(batches)
        for b in batches:
            controller.experiment_history.extend(b.runs)
        controller.exp_tick.set(controller.exp_tick.value + 1)
        controller.notify(
            f"Completed all 6 preset scenarios ({len(batches) * max(1, int(num_runs))} total runs).",
            "success",
        )

    def _export_all() -> None:
        paths = export_all_simulation_data(controller.model)
        controller.notify(f"Exported all simulation files to: {paths['system_metrics'].parent}", "success")

    with solara.Column(gap="12px"):
        with solara.Card(title="Experiment Lab"):
            solara.Warning("Do not conclude a best strategy from a single run; use Batch Experiments across multiple seeds.")
            with solara.Row(gap="10px", style={"flex-wrap": "wrap", "align-items": "center"}):
                solara.Select(
                    label="Preset Scenario",
                    value=rev_scenario.get(selected_key, "Mixed Strategies"),
                    values=list(scenario_map.keys()),
                    on_value=_on_select_scenario,
                )
                solara.InputText("Experiment Name", value=exp_name, on_value=set_exp_name, continuous_update=True)
                solara.InputInt("Runs per Batch", value=num_runs, on_value=set_num_runs, continuous_update=True)

            with solara.Row(gap="8px", style={"flex-wrap": "wrap", "margin-top": "8px"}):
                solara.Button("Run Experiment", on_click=_run_single, color="primary")
                solara.Button("Run Batch Experiment", on_click=_run_batch, color="success")
                solara.Button("Run All 6 Presets", on_click=_run_all_presets, color="secondary")
                solara.Button("Export All", on_click=_export_all)

        with solara.Card(title="Experiment History"):
            if not controller.experiment_history:
                solara.Info("No experiments run yet.")
            else:
                recent = list(reversed(controller.experiment_history[-20:]))
                headers = (
                    "| ID | Name | Seed | Cooperation Rate | Gini | Sufficiency Rate | "
                    "Average Payoff | Duration (s) | Status |"
                )
                sep = "|---|---|---|---|---|---|---|---|---|"
                rows = [
                    f"| {r.experiment_id} | {r.experiment_name} | {r.random_seed} | "
                    f"{fmt_pct(r.final_metrics.get('cooperation_rate'))} | "
                    f"{fmt_num(r.final_metrics.get('gini_coefficient'), 4)} | "
                    f"{fmt_pct(r.final_metrics.get('resource_sufficiency_rate'))} | "
                    f"{fmt_num(r.final_metrics.get('average_payoff'))} | "
                    f"{fmt_num(r.duration_seconds, 3)} | "
                    f"{label_enum(r.execution_status)} |"
                    for r in recent
                ]
                solara.Markdown(headers + "\n" + sep + "\n" + "\n".join(rows))


@solara.component
def ExperimentComparisonView() -> None:
    """Compare batch experiment results with Mean, Std, Min, Max and charts."""
    _ = controller.exp_tick.value
    batches = controller.batch_results

    def _export_summary() -> None:
        if not batches:
            return
        path = export_experiment_summary_csv(batches)
        controller.notify(f"Exported Experiment Summary to: {path}", "success")

    with solara.Card(title="Experiment Comparison"):
        if not batches:
            solara.Info("No batch experiments to compare yet. Run a batch in Experiment Lab.")
            return

        solara.Button("Export Summary CSV", on_click=_export_summary, color="primary")
        summaries = compare_batches(batches)

        headers = (
            "| Scenario | Runs | Cooperation Rate (Mean ± Std) | Gini (Mean ± Std) | "
            "Sufficiency Rate (Mean) | Avg Payoff (Mean) | Transferred Resources (Mean) | Transactions (Mean) |"
        )
        sep = "|---|---|---|---|---|---|---|---|"
        rows = []
        for s in summaries:
            label = label_enum(s["scenario_key"])
            coop = s["cooperation_rate"]
            gini = s["gini_coefficient"]
            suff = s["resource_sufficiency_rate"]
            payoff = s["average_payoff"]
            trans = s["total_transferred_resources"]
            txc = s["successful_transaction_count"]
            rows.append(
                f"| {label} | {fmt_int(s['num_runs'])} | "
                f"{fmt_pct(coop['mean'])} ± {fmt_num(coop['std'])} | "
                f"{fmt_num(gini['mean'], 4)} ± {fmt_num(gini['std'], 4)} | "
                f"{fmt_pct(suff['mean'])} | "
                f"{fmt_num(payoff['mean'])} | "
                f"{fmt_num(trans['mean'])} | "
                f"{fmt_num(txc['mean'], 1)} |"
            )
        solara.Markdown(headers + "\n" + sep + "\n" + "\n".join(rows))

        solara.Markdown("#### Min / Max Range")
        mm_headers = "| Scenario | Cooperation Rate (Min / Max) | Gini (Min / Max) | Sufficiency Rate (Min / Max) |"
        mm_sep = "|---|---|---|---|"
        mm_rows = [
            f"| {label_enum(s['scenario_key'])} | "
            f"{fmt_pct(s['cooperation_rate']['min'])} / {fmt_pct(s['cooperation_rate']['max'])} | "
            f"{fmt_num(s['gini_coefficient']['min'], 4)} / {fmt_num(s['gini_coefficient']['max'], 4)} | "
            f"{fmt_pct(s['resource_sufficiency_rate']['min'])} / {fmt_pct(s['resource_sufficiency_rate']['max'])} |"
            for s in summaries
        ]
        solara.Markdown(mm_headers + "\n" + mm_sep + "\n" + "\n".join(mm_rows))

        fig = Figure(figsize=(8.0, 4.0), dpi=100)
        ax1 = fig.add_subplot(121)
        ax2 = fig.add_subplot(122)

        labels = [label_enum(s["scenario_key"]) for s in summaries]
        coop_means = [s["cooperation_rate"]["mean"] or 0.0 for s in summaries]
        gini_means = [s["gini_coefficient"]["mean"] or 0.0 for s in summaries]

        ax1.bar(range(len(labels)), coop_means, color="#27ae60", edgecolor="#2c3e50")
        ax1.set_xticks(range(len(labels)))
        ax1.set_xticklabels(labels, rotation=25, ha="right", fontsize=7.5)
        ax1.set_title("Cooperation Rate", fontsize=9.5, fontweight="bold")
        ax1.set_ylabel("Rate (%)", fontsize=8.5)
        ax1.set_ylim(0, 105)
        ax1.grid(True, axis="y", linestyle=":", alpha=0.5)

        ax2.bar(range(len(labels)), gini_means, color="#8e44ad", edgecolor="#2c3e50")
        ax2.set_xticks(range(len(labels)))
        ax2.set_xticklabels(labels, rotation=25, ha="right", fontsize=7.5)
        ax2.set_title("Gini Coefficient", fontsize=9.5, fontweight="bold")
        ax2.set_ylabel("Gini (0 - 1)", fontsize=8.5)
        ax2.set_ylim(0, 1.0)
        ax2.grid(True, axis="y", linestyle=":", alpha=0.5)

        fig.suptitle("Experiment Comparison", fontsize=11, fontweight="bold")
        fig.tight_layout()
        solara.FigureMatplotlib(fig)
