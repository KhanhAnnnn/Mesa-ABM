"""Headless CLI runner for single simulations and preset batch experiments."""

from __future__ import annotations

import argparse

from analytics.comparison import compare_batches
from analytics.experiment_runner import run_mobility_comparison, run_preset_comparison
from analytics.exporter import (
    export_all_simulation_data,
    export_experiment_summary_csv,
    export_mobility_experiment_summary_csv,
)
from analytics.metrics import compute_system_metrics
from simulation.config import SimulationConfig
from simulation.model import ResourceSharingModel


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Run Decentralized Resource Sharing Simulation in headless mode."
    )
    parser.add_argument(
        "--mode",
        choices=["single", "batch", "mobility"],
        default="single",
        help="Run a single simulation, a 6-scenario strategy batch comparison, "
        "or the 6-scenario V1.2 Mobility comparison (A-F).",
    )
    parser.add_argument("--steps", type=int, default=500, help="Number of simulation steps.")
    parser.add_argument("--runs", type=int, default=10, help="Runs per scenario in batch mode.")
    parser.add_argument("--seed", type=int, default=42, help="Random seed.")
    args = parser.parse_args()

    cfg = SimulationConfig.load_default()
    cfg.simulation_steps = args.steps
    cfg.random_seed = args.seed

    if args.mode == "single":
        model = ResourceSharingModel(cfg)
        model.run()
        metrics = compute_system_metrics(model)
        paths = export_all_simulation_data(model)
        print(f"Completed {model.current_step} steps.")
        print(f"Resource conservation verified: {model.verify_resource_conservation()}")
        print(f"Final Cooperation Rate: {metrics['cooperation_rate']}")
        print(f"Final Gini Coefficient: {metrics['gini_coefficient']:.4f}")
        print(f"Exported files to: {paths['system_metrics'].parent}")
    elif args.mode == "mobility":
        batches = run_mobility_comparison(base_config=cfg, num_runs=args.runs)
        out = export_mobility_experiment_summary_csv(batches)
        for s in compare_batches(batches):
            print(
                f"{s['scenario_key']}: coop_mean={s['cooperation_rate']['mean']}, "
                f"gini_mean={s['gini_coefficient']['mean']:.4f}, "
                f"sufficiency_mean={s['resource_sufficiency_rate']['mean']}"
            )
        print(f"Exported mobility summary to: {out}")
    else:
        batches = run_preset_comparison(base_config=cfg, num_runs=args.runs)
        out = export_experiment_summary_csv(batches)
        for s in compare_batches(batches):
            print(
                f"{s['scenario_key']}: coop_mean={s['cooperation_rate']['mean']}, "
                f"gini_mean={s['gini_coefficient']['mean']:.4f}"
            )
        print(f"Exported batch summary to: {out}")


if __name__ == "__main__":
    main()
