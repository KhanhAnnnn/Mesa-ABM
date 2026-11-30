"""Simulation Control Panel component (English V1.0)."""

from __future__ import annotations

import solara

from simulation.config import PayoffMatrixConfig, SimulationConfig, SimulationStatus
from visualization.state import controller


@solara.component
def SimulationControls() -> None:
    """Sidebar panel for configuring parameters and controlling simulation lifecycle."""
    _ = controller.tick.value
    status = controller.status.value
    is_running = status == SimulationStatus.RUNNING

    cfg = controller.config
    num_agents, set_num_agents = solara.use_state(cfg.num_agents)
    grid_width, set_grid_width = solara.use_state(cfg.grid_width)
    grid_height, set_grid_height = solara.use_state(cfg.grid_height)
    min_res, set_min_res = solara.use_state(cfg.min_initial_resources)
    max_res, set_max_res = solara.use_state(cfg.max_initial_resources)
    threshold, set_threshold = solara.use_state(cfg.resource_threshold)
    max_transfer, set_max_transfer = solara.use_state(cfg.max_transfer_amount)
    sim_steps, set_sim_steps = solara.use_state(cfg.simulation_steps)
    radius, set_radius = solara.use_state(cfg.neighborhood_radius)
    nb_type, set_nb_type = solara.use_state(cfg.neighborhood_type)
    seed, set_seed = solara.use_state(cfg.random_seed)

    coop_ratio, set_coop_ratio = solara.use_state(cfg.cooperator_ratio)
    defect_ratio, set_defect_ratio = solara.use_state(cfg.defector_ratio)
    tft_ratio, set_tft_ratio = solara.use_state(cfg.tit_for_tat_ratio)
    rand_ratio, set_rand_ratio = solara.use_state(cfg.random_ratio)
    rand_prob, set_rand_prob = solara.use_state(cfg.random_cooperation_prob)

    payoff_t, set_payoff_t = solara.use_state(cfg.payoff_matrix.T)
    payoff_r, set_payoff_r = solara.use_state(cfg.payoff_matrix.R)
    payoff_p, set_payoff_p = solara.use_state(cfg.payoff_matrix.P)
    payoff_s, set_payoff_s = solara.use_state(cfg.payoff_matrix.S)

    def _build_config() -> SimulationConfig:
        return SimulationConfig(
            num_agents=int(num_agents),
            grid_width=int(grid_width),
            grid_height=int(grid_height),
            min_initial_resources=float(min_res),
            max_initial_resources=float(max_res),
            resource_threshold=float(threshold),
            max_transfer_amount=float(max_transfer),
            simulation_steps=int(sim_steps),
            neighborhood_type=str(nb_type),
            neighborhood_radius=int(radius),
            agent_movement=False,
            random_seed=int(seed),
            network_topology="grid_p2p",
            cooperator_ratio=float(coop_ratio),
            defector_ratio=float(defect_ratio),
            tit_for_tat_ratio=float(tft_ratio),
            random_ratio=float(rand_ratio),
            random_cooperation_prob=float(rand_prob),
            payoff_matrix=PayoffMatrixConfig(
                T=float(payoff_t),
                R=float(payoff_r),
                P=float(payoff_p),
                S=float(payoff_s),
            ),
        )

    def _on_initialize() -> None:
        controller.initialize(_build_config())

    def _on_reset_defaults() -> None:
        d = controller.reset_defaults()
        set_num_agents(d.num_agents)
        set_grid_width(d.grid_width)
        set_grid_height(d.grid_height)
        set_min_res(d.min_initial_resources)
        set_max_res(d.max_initial_resources)
        set_threshold(d.resource_threshold)
        set_max_transfer(d.max_transfer_amount)
        set_sim_steps(d.simulation_steps)
        set_radius(d.neighborhood_radius)
        set_nb_type(d.neighborhood_type)
        set_seed(d.random_seed)
        set_coop_ratio(d.cooperator_ratio)
        set_defect_ratio(d.defector_ratio)
        set_tft_ratio(d.tit_for_tat_ratio)
        set_rand_ratio(d.random_ratio)
        set_rand_prob(d.random_cooperation_prob)
        set_payoff_t(d.payoff_matrix.T)
        set_payoff_r(d.payoff_matrix.R)
        set_payoff_p(d.payoff_matrix.P)
        set_payoff_s(d.payoff_matrix.S)

    active_agents = len(controller.model.resource_agents)
    has_pending_agent_change = int(num_agents) != active_agents

    with solara.Column(gap="8px"):
        solara.Markdown("### Simulation Control Panel")

        with solara.Row(gap="6px", style={"flex-wrap": "wrap"}):
            solara.Button("Initialize", on_click=_on_initialize, color="primary", disabled=is_running)
            if status in (SimulationStatus.INITIALIZED, SimulationStatus.IDLE):
                solara.Button("Start", on_click=controller.start, color="success")
            elif status == SimulationStatus.RUNNING:
                solara.Button("Pause", on_click=controller.pause, color="warning")
            elif status == SimulationStatus.PAUSED:
                solara.Button("Resume", on_click=controller.resume, color="success")

            solara.Button(
                "Step",
                on_click=controller.step_once,
                disabled=is_running or status in (SimulationStatus.COMPLETED, SimulationStatus.STOPPED),
            )
            solara.Button(
                "Stop",
                on_click=controller.stop,
                color="error",
                disabled=status in (SimulationStatus.COMPLETED, SimulationStatus.STOPPED, SimulationStatus.INITIALIZED),
            )
            solara.Button("Reset", on_click=controller.reset, disabled=is_running)
            solara.Button("Reset to Default Parameters", on_click=_on_reset_defaults, disabled=is_running)

        if is_running:
            solara.Info("Structural parameters are locked while simulation is running.")
        elif has_pending_agent_change:
            solara.Warning(
                f"Configured Number of Agents ({num_agents}) differs from active model ({active_agents}). "
                "Click 'Initialize' to apply."
            )

        solara.SliderInt(
            label="Simulation Speed (ms/step)",
            value=controller.speed_ms,
            min=20,
            max=1000,
        )

        with solara.Details(summary="Simulation Parameters", expand=True):
            solara.InputInt("Number of Agents", value=num_agents, on_value=set_num_agents, continuous_update=True, disabled=is_running)
            with solara.Row():
                solara.InputInt("Grid Width", value=grid_width, on_value=set_grid_width, continuous_update=True, disabled=is_running)
                solara.InputInt("Grid Height", value=grid_height, on_value=set_grid_height, continuous_update=True, disabled=is_running)
            with solara.Row():
                solara.InputFloat("Min Initial Resources", value=min_res, on_value=set_min_res, continuous_update=True, disabled=is_running)
                solara.InputFloat("Max Initial Resources", value=max_res, on_value=set_max_res, continuous_update=True, disabled=is_running)
            solara.InputFloat("Resource Threshold", value=threshold, on_value=set_threshold, continuous_update=True, disabled=is_running)
            solara.InputFloat("Max Transfer Amount", value=max_transfer, on_value=set_max_transfer, continuous_update=True, disabled=is_running)
            solara.InputInt("Simulation Steps", value=sim_steps, on_value=set_sim_steps, continuous_update=True, disabled=is_running)
            solara.InputInt("Neighborhood Radius", value=radius, on_value=set_radius, continuous_update=True, disabled=is_running)
            solara.Select(
                label="Neighborhood Type",
                value="Moore" if nb_type == "moore" else "Von Neumann",
                values=["Moore", "Von Neumann"],
                on_value=lambda v: set_nb_type("moore" if v == "Moore" else "von_neumann"),
                disabled=is_running,
            )
            solara.InputInt("Random Seed", value=seed, on_value=set_seed, continuous_update=True, disabled=is_running)

        with solara.Details(summary="Strategy Distribution (%)", expand=True):
            solara.InputFloat("Always Cooperate (%)", value=coop_ratio, on_value=set_coop_ratio, continuous_update=True, disabled=is_running)
            solara.InputFloat("Always Defect (%)", value=defect_ratio, on_value=set_defect_ratio, continuous_update=True, disabled=is_running)
            solara.InputFloat("Tit-for-Tat (%)", value=tft_ratio, on_value=set_tft_ratio, continuous_update=True, disabled=is_running)
            solara.InputFloat("Random (%)", value=rand_ratio, on_value=set_rand_ratio, continuous_update=True, disabled=is_running)
            solara.InputFloat("Random Cooperation Prob", value=rand_prob, on_value=set_rand_prob, continuous_update=True, disabled=is_running)

        with solara.Details(summary="Payoff Matrix (Advanced)", expand=False):
            solara.InputFloat("Temptation (T)", value=payoff_t, on_value=set_payoff_t, continuous_update=True, disabled=is_running)
            solara.InputFloat("Reward (R)", value=payoff_r, on_value=set_payoff_r, continuous_update=True, disabled=is_running)
            solara.InputFloat("Punishment (P)", value=payoff_p, on_value=set_payoff_p, continuous_update=True, disabled=is_running)
            solara.InputFloat("Sucker's Payoff (S)", value=payoff_s, on_value=set_payoff_s, continuous_update=True, disabled=is_running)
