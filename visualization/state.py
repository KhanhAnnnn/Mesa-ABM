"""Reactive application state for the Solara Dashboard."""

from __future__ import annotations

import math
import threading
import time

import solara

from analytics.experiment_runner import BatchExperimentResult, ExperimentRunResult
from simulation.config import ConfigValidationError, SimulationConfig, SimulationStatus
from simulation.model import ResourceSharingModel


def fmt_num(value: float | int | None, decimals: int = 2) -> str:
    """Format a number in standard English notation."""
    if value is None:
        return "N/A"
    if isinstance(value, float) and (math.isnan(value) or math.isinf(value)):
        return "N/A"
    return f"{float(value):,.{decimals}f}"


def fmt_int(value: int | float | None) -> str:
    """Format an integer with comma thousands separator."""
    if value is None:
        return "N/A"
    if isinstance(value, float) and (math.isnan(value) or math.isinf(value)):
        return "N/A"
    return f"{int(round(value)):,}"


def fmt_pct(value: float | None, decimals: int = 2) -> str:
    """Format a percentage or N/A if undefined."""
    if value is None:
        return "N/A"
    if isinstance(value, float) and (math.isnan(value) or math.isinf(value)):
        return "N/A"
    return f"{float(value):.{decimals}f}%"


def label_enum(value: object) -> str:
    """Convert an Enum or snake_case identifier into Title Case."""
    if value is None:
        return "N/A"
    raw = value.value if hasattr(value, "value") else str(value)
    return str(raw).replace("_", " ").title()


class SimulationController:
    """Thread-safe controller managing the active ResourceSharingModel and UI state."""

    def __init__(self) -> None:
        self._lock = threading.Lock()
        self._stop_event = threading.Event()
        self._thread: threading.Thread | None = None

        self.config: SimulationConfig = SimulationConfig.load_default()
        self.model: ResourceSharingModel = ResourceSharingModel(self.config)

        # Reactive signals for Solara
        self.tick = solara.reactive(0)
        self.status = solara.reactive(self.model.status)
        self.selected_agent_id = solara.reactive(
            self.model.resource_agents[0].unique_id if self.model.resource_agents else 1
        )
        self.viz_mode = solara.reactive("strategy")  # "strategy" | "resource_status"
        self.speed_ms = solara.reactive(150)
        self.active_tab = solara.reactive(0)
        self.notification = solara.reactive(("", "info"))

        # Experiment Lab state
        self.experiment_history: list[ExperimentRunResult] = []
        self.batch_results: list[BatchExperimentResult] = []
        self.exp_tick = solara.reactive(0)

    def notify(self, message: str, level: str = "info") -> None:
        self.notification.set((message, level))

    def _bump(self) -> None:
        self.status.set(self.model.status)
        self.tick.set(self.tick.value + 1)

    def initialize(self, new_config: SimulationConfig) -> bool:
        """Validate and initialize a fresh model."""
        self.pause()
        try:
            new_config.validate()
        except ConfigValidationError as exc:
            self.notify(str(exc), "error")
            return False

        with self._lock:
            self.config = new_config
            self.model = ResourceSharingModel(self.config)
            if self.model.resource_agents:
                self.selected_agent_id.set(self.model.resource_agents[0].unique_id)
            self._bump()

        self.notify(
            f"Initialized simulation with {len(self.model.resource_agents)} agents.",
            "success",
        )
        return True

    def step_once(self) -> None:
        """Execute a single simulation step."""
        with self._lock:
            if self.model.status in (SimulationStatus.COMPLETED, SimulationStatus.STOPPED):
                return
            self.model.step()
            if self.model.status == SimulationStatus.COMPLETED:
                self.notify(
                    f"Simulation completed at step {self.model.current_step}.",
                    "success",
                )
            self._bump()

    def start(self) -> None:
        """Start continuous simulation in a background thread."""
        if self._thread is not None and self._thread.is_alive():
            return
        if self.model.status in (SimulationStatus.COMPLETED, SimulationStatus.STOPPED):
            return

        self._stop_event.clear()
        with self._lock:
            self.model.status = SimulationStatus.RUNNING
            self._bump()
        self.notify("Simulation is running.", "info")

        def _loop() -> None:
            while not self._stop_event.is_set():
                with self._lock:
                    if self.model.status in (
                        SimulationStatus.COMPLETED,
                        SimulationStatus.STOPPED,
                        SimulationStatus.PAUSED,
                    ):
                        break
                    self.model.step()
                    completed = self.model.status == SimulationStatus.COMPLETED
                    step_num = self.model.current_step
                    self._bump()
                if completed:
                    self.notify(f"Simulation completed at step {step_num}.", "success")
                    break
                time.sleep(max(0.02, self.speed_ms.value / 1000.0))

        self._thread = threading.Thread(target=_loop, daemon=True)
        self._thread.start()

    def pause(self) -> None:
        """Pause the running simulation."""
        self._stop_event.set()
        if self._thread is not None and self._thread.is_alive():
            self._thread.join(timeout=1.0)
        with self._lock:
            if self.model.status == SimulationStatus.RUNNING:
                self.model.status = SimulationStatus.PAUSED
                self.notify(f"Simulation paused at step {self.model.current_step}.", "info")
            self._bump()

    def resume(self) -> None:
        """Resume a paused simulation."""
        if self.model.status == SimulationStatus.PAUSED:
            self.notify("Simulation resumed.", "info")
            self.start()

    def stop(self) -> None:
        """Stop the simulation."""
        self._stop_event.set()
        if self._thread is not None and self._thread.is_alive():
            self._thread.join(timeout=1.0)
        with self._lock:
            self.model.stop()
            self._bump()
        self.notify(f"Simulation stopped at step {self.model.current_step}.", "warning")

    def reset(self) -> None:
        """Reset simulation back to step 0 with current configuration."""
        self.pause()
        with self._lock:
            self.model = ResourceSharingModel(self.config)
            if self.model.resource_agents:
                self.selected_agent_id.set(self.model.resource_agents[0].unique_id)
            self._bump()
        self.notify("Simulation reset to step 0.", "info")

    def reset_defaults(self) -> SimulationConfig:
        """Restore default parameters and re-initialize."""
        default_cfg = SimulationConfig.load_default()
        self.initialize(default_cfg)
        self.notify("Default parameters restored.", "info")
        return default_cfg


controller = SimulationController()
