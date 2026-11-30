"""Thread-safe Adapter wrapping V1.0 Mesa ResourceSharingModel and Analytics."""

from __future__ import annotations

import math
import threading
import time
import uuid
from typing import Any

from analytics.comparison import compare_batches, summarize_batch_result
from analytics.experiment_runner import (
    BatchExperimentResult,
    ExperimentRunResult,
    run_batch_experiment,
    run_preset_comparison,
    run_single_experiment,
)
from analytics.metrics import (
    compute_agent_metrics,
    compute_strategy_metrics,
    compute_system_metrics,
)
from analytics.mobility_metrics import compute_mobility_metrics
from analytics.movement_journal import query_movement_journal, serialize_movement_record
from analytics.network_metrics import compute_dynamic_network_metrics
from backend.websocket.manager import ws_manager
from simulation.config import (
    SimulationConfig,
    SimulationStatus,
    load_preset_scenarios,
)
from simulation.interaction import InteractionRecord
from simulation.model import ResourceSharingModel
from simulation.resource_exchange import TransactionRecord


def _clean_float(val: Any) -> Any:
    if isinstance(val, float) and (math.isnan(val) or math.isinf(val)):
        return None
    return val


def _clean_dict(d: dict[str, Any]) -> dict[str, Any]:
    return {k: _clean_float(v) for k, v in d.items()}


def _serialize_interaction(r: InteractionRecord) -> dict[str, Any]:
    return {
        "interaction_id": r.interaction_id,
        "step": r.step,
        "agent_a_id": r.agent_a_id,
        "agent_b_id": r.agent_b_id,
        "strategy_a": r.strategy_a,
        "strategy_b": r.strategy_b,
        "action_a": r.action_a.value,
        "action_b": r.action_b.value,
        "payoff_a": r.payoff_a,
        "payoff_b": r.payoff_b,
        "reason_a": r.reason_a.value,
        "reason_b": r.reason_b.value,
        "transferred_resources": r.transferred_resources,
        "transaction_status": r.transaction_status.value,
    }


def _serialize_transaction(t: TransactionRecord) -> dict[str, Any]:
    return {
        "transaction_id": t.transaction_id,
        "step": t.step,
        "donor_id": t.donor_id,
        "receiver_id": t.receiver_id,
        "donor_strategy": t.donor_strategy,
        "receiver_strategy": t.receiver_strategy,
        "donor_resources_before": t.donor_resources_before,
        "receiver_resources_before": t.receiver_resources_before,
        "transfer_amount": t.transfer_amount,
        "donor_resources_after": t.donor_resources_after,
        "receiver_resources_after": t.receiver_resources_after,
        "status": t.status.value,
        "reason": t.reason.value,
    }


class SimulationAdapter:
    """Coordinates thread-safe access to V1.0 Mesa simulation and experiment runners."""

    def __init__(self) -> None:
        self._lock = threading.RLock()
        self._stop_event = threading.Event()
        self._thread: threading.Thread | None = None

        self.config: SimulationConfig = SimulationConfig.load_default()
        self.model: ResourceSharingModel = ResourceSharingModel(self.config)
        self.simulation_id: str = str(uuid.uuid4())[:8]
        self.model.simulation_id = self.simulation_id
        self.speed_ms: int = 150

        # Isolated Experiment Lab storage
        self.experiment_runs: dict[str, ExperimentRunResult] = {}
        self.experiment_order: list[str] = []
        self.batch_results: dict[str, BatchExperimentResult] = {}
        self.batch_order: list[str] = []

    def _broadcast_snapshot(self, event_type: str = "snapshot") -> None:
        payload = {
            "type": event_type,
            "simulation_id": self.simulation_id,
            "step": self.model.current_step,
            "data": self.get_snapshot(),
        }
        ws_manager.broadcast_threadsafe(payload)

    def get_status_info(self) -> dict[str, Any]:
        with self._lock:
            return {
                "simulation_id": self.simulation_id,
                "status": self.model.status.value,
                "step": self.model.current_step,
                "max_steps": self.config.simulation_steps,
                "active_agents": len(self.model.resource_agents),
                "configured_agents": self.config.num_agents,
                "speed_ms": self.speed_ms,
                "resource_conserved": self.model.verify_resource_conservation(),
            }

    def get_snapshot(self) -> dict[str, Any]:
        with self._lock:
            agents = compute_agent_metrics(self.model)
            for a in agents:
                if isinstance(a.get("position"), tuple):
                    a["position"] = list(a["position"])
                agent_obj = self.model.get_agent_by_id(a["agent_id"])
                if agent_obj is not None:
                    ms = agent_obj.mobility
                    a["movement_status"] = ms.movement_status.value
                    a["target_agent_id"] = ms.target_agent_id
                    a["target_position"] = list(ms.target_position) if ms.target_position else None
                    a["remaining_path"] = [list(c) for c in ms.remaining_path]
                    a["movement_count"] = ms.movement_count
                    a["total_distance_traveled"] = ms.total_distance_traveled

            sys_metrics = _clean_dict(compute_system_metrics(self.model))
            mob_metrics = _clean_dict(compute_mobility_metrics(self.model))
            net_metrics = _clean_dict(compute_dynamic_network_metrics(self.model))
            strat_metrics = [_clean_dict(r) for r in compute_strategy_metrics(self.model)]
            latest_int = (
                _serialize_interaction(self.model.interaction_logs[-1])
                if self.model.interaction_logs
                else None
            )
            latest_mov = (
                serialize_movement_record(self.model.movement_logs[-1])
                if self.model.movement_logs
                else None
            )
            active_pairs = [
                {
                    "agent_a_id": r.agent_a_id,
                    "agent_b_id": r.agent_b_id,
                    "transaction_status": r.transaction_status.value,
                    "transferred_resources": r.transferred_resources,
                }
                for r in self.model.last_step_interactions
            ]
            return {
                "simulation_id": self.simulation_id,
                "status": self.model.status.value,
                "step": self.model.current_step,
                "max_steps": self.config.simulation_steps,
                "speed_ms": self.speed_ms,
                "initial_total_resources": self.model.initial_total_resources,
                "resource_conserved": self.model.verify_resource_conservation(),
                "config": self.config.to_dict(),
                "metrics": sys_metrics,
                "mobility_metrics": mob_metrics,
                "network_metrics": net_metrics,
                "strategy_metrics": strat_metrics,
                "agents": agents,
                "latest_interaction": latest_int,
                "latest_movement": latest_mov,
                "active_pairs": active_pairs,
                "metrics_history": self.get_metrics_history(),
            }

    def get_metrics_history(self) -> list[dict[str, Any]]:
        with self._lock:
            df = self.model.datacollector.get_model_vars_dataframe()
            if df.empty:
                return []
            records = df.to_dict("records")
            return [_clean_dict(r) for r in records]

    def get_network_data(self) -> dict[str, Any]:
        with self._lock:
            graph = self.model.p2p_graph
            active_pair_map = {
                tuple(sorted((r.agent_a_id, r.agent_b_id))): r.transaction_status.value
                for r in self.model.last_step_interactions
            }
            nodes = []
            for a in sorted(self.model.resource_agents, key=lambda x: x.unique_id):
                nodes.append(
                    {
                        "id": a.unique_id,
                        "strategy": a.strategy_type.value,
                        "resources": a.resources,
                        "resource_status": a.resource_status.value,
                        "position": list(a.position) if a.position else [0, 0],
                        "cumulative_payoff": a.cumulative_payoff,
                    }
                )
            edges = []
            for u, v in graph.edges():
                key = tuple(sorted((u, v)))
                edges.append(
                    {
                        "source": u,
                        "target": v,
                        "active_status": active_pair_map.get(key),
                    }
                )
            return {
                "simulation_id": self.simulation_id,
                "step": self.model.current_step,
                "nodes": nodes,
                "edges": edges,
            }

    def get_agent_detail(self, agent_id: int) -> dict[str, Any] | None:
        with self._lock:
            agent = self.model.get_agent_by_id(agent_id)
            if agent is None:
                return None
            neighbors = [
                {
                    "agent_id": n.unique_id,
                    "strategy": n.strategy_type.value,
                    "resources": n.resources,
                    "resource_status": n.resource_status.value,
                    "position": list(n.position) if n.position else None,
                }
                for n in sorted(agent.get_neighbor_agents(), key=lambda x: x.unique_id)
            ]
            txs = [
                _serialize_transaction(t)
                for t in self.model.transaction_logs
                if t.donor_id == agent_id or t.receiver_id == agent_id
            ]
            return {
                "agent_id": agent.unique_id,
                "strategy": agent.strategy_type.value,
                "position": list(agent.position) if agent.position else None,
                "initial_resources": agent.initial_resources,
                "current_resources": agent.resources,
                "resource_threshold": agent.resource_threshold,
                "resource_status": agent.resource_status.value,
                "cumulative_payoff": agent.cumulative_payoff,
                "cooperation_count": agent.cooperation_count,
                "defection_count": agent.defection_count,
                "interaction_count": agent.interaction_count,
                "resources_sent": agent.resources_sent,
                "resources_received": agent.resources_received,
                "successful_transactions": agent.successful_transactions,
                "last_action": agent.last_action.value if agent.last_action else None,
                "last_interaction_step": agent.last_interaction_step,
                "neighbors": neighbors,
                "opponent_memory": {str(k): v.value for k, v in sorted(agent.opponent_memory.items())},
                "interaction_history": list(agent.interaction_history),
                "transaction_history": txs,
            }

    def initialize(self, config_dict: dict[str, Any]) -> dict[str, Any]:
        self.pause()
        new_cfg = SimulationConfig.from_dict(config_dict)
        new_cfg.validate()
        with self._lock:
            self.config = new_cfg
            self.model = ResourceSharingModel(self.config)
            self.simulation_id = str(uuid.uuid4())[:8]
            self.model.simulation_id = self.simulation_id
            snap = self.get_snapshot()
        self._broadcast_snapshot("initialized")
        return snap

    def step_once(self) -> dict[str, Any]:
        with self._lock:
            if self.model.status not in (SimulationStatus.COMPLETED, SimulationStatus.STOPPED):
                self.model.step()
            snap = self.get_snapshot()
        self._broadcast_snapshot("step")
        return snap

    def start(self) -> dict[str, Any]:
        with self._lock:
            if self._thread is not None and self._thread.is_alive():
                return self.get_status_info()
            if self.model.status in (SimulationStatus.COMPLETED, SimulationStatus.STOPPED):
                return self.get_status_info()

            self._stop_event.clear()
            self.model.status = SimulationStatus.RUNNING
            sim_id = self.simulation_id
            info = self.get_status_info()

        self._broadcast_snapshot("started")

        def _loop() -> None:
            while not self._stop_event.is_set():
                with self._lock:
                    if self.simulation_id != sim_id:
                        break
                    if self.model.status in (
                        SimulationStatus.COMPLETED,
                        SimulationStatus.STOPPED,
                        SimulationStatus.PAUSED,
                    ):
                        break
                    self.model.step()
                    completed = self.model.status == SimulationStatus.COMPLETED
                    snap = self.get_snapshot()
                    delay = max(0.02, self.speed_ms / 1000.0)

                ws_manager.broadcast_threadsafe(
                    {
                        "type": "completed" if completed else "step",
                        "simulation_id": sim_id,
                        "step": snap["step"],
                        "data": snap,
                    }
                )
                if completed:
                    break
                time.sleep(delay)

        self._thread = threading.Thread(target=_loop, daemon=True)
        self._thread.start()
        return info

    def pause(self) -> dict[str, Any]:
        self._stop_event.set()
        if self._thread is not None and self._thread.is_alive():
            self._thread.join(timeout=1.5)
        with self._lock:
            if self.model.status == SimulationStatus.RUNNING:
                self.model.status = SimulationStatus.PAUSED
            info = self.get_status_info()
        self._broadcast_snapshot("paused")
        return info

    def resume(self) -> dict[str, Any]:
        with self._lock:
            if self.model.status != SimulationStatus.PAUSED:
                return self.get_status_info()
        return self.start()

    def stop(self) -> dict[str, Any]:
        self._stop_event.set()
        if self._thread is not None and self._thread.is_alive():
            self._thread.join(timeout=1.5)
        with self._lock:
            self.model.stop()
            info = self.get_status_info()
        self._broadcast_snapshot("stopped")
        return info

    def reset(self) -> dict[str, Any]:
        self.pause()
        with self._lock:
            self.model = ResourceSharingModel(self.config)
            self.simulation_id = str(uuid.uuid4())[:8]
            self.model.simulation_id = self.simulation_id
            snap = self.get_snapshot()
        self._broadcast_snapshot("reset")
        return snap

    def set_speed(self, speed_ms: int) -> dict[str, Any]:
        with self._lock:
            self.speed_ms = max(20, min(2000, int(speed_ms)))
            return self.get_status_info()

    def get_interactions(
        self,
        agent_id: int | None = None,
        strategy: str | None = None,
        action: str | None = None,
        step: int | None = None,
        limit: int = 100,
        offset: int = 0,
    ) -> dict[str, Any]:
        with self._lock:
            filtered = []
            for r in self.model.interaction_logs:
                if agent_id is not None and r.agent_a_id != agent_id and r.agent_b_id != agent_id:
                    continue
                if strategy and r.strategy_a != strategy and r.strategy_b != strategy:
                    continue
                if action and r.action_a.value != action and r.action_b.value != action:
                    continue
                if step is not None and r.step != step:
                    continue
                filtered.append(r)

            total = len(filtered)
            rev = list(reversed(filtered))
            page = [_serialize_interaction(r) for r in rev[offset : offset + limit]]
            return {"total": total, "limit": limit, "offset": offset, "items": page}

    def get_transactions(
        self,
        agent_id: int | None = None,
        status: str | None = None,
        step: int | None = None,
        limit: int = 100,
        offset: int = 0,
    ) -> dict[str, Any]:
        with self._lock:
            filtered = []
            for t in self.model.transaction_logs:
                if agent_id is not None and t.donor_id != agent_id and t.receiver_id != agent_id:
                    continue
                if status and t.status.value != status:
                    continue
                if step is not None and t.step != step:
                    continue
                filtered.append(t)

            total = len(filtered)
            rev = list(reversed(filtered))
            page = [_serialize_transaction(t) for t in rev[offset : offset + limit]]
            return {"total": total, "limit": limit, "offset": offset, "items": page}

    # --- Experiment Lab (Isolated from main simulation) ---

    def run_experiment(
        self,
        config_dict: dict[str, Any] | None,
        experiment_name: str,
        scenario_key: str,
    ) -> dict[str, Any]:
        cfg = SimulationConfig.from_dict(config_dict) if config_dict else SimulationConfig.from_dict(self.config.to_dict())
        cfg.validate()
        res = run_single_experiment(
            config=cfg,
            experiment_name=experiment_name,
            scenario_key=scenario_key,
            keep_history=True,
        )
        self.experiment_runs[res.experiment_id] = res
        self.experiment_order.append(res.experiment_id)
        return self._serialize_experiment_run(res)

    def run_batch(
        self,
        config_dict: dict[str, Any] | None,
        num_runs: int,
        experiment_name: str,
        scenario_key: str,
    ) -> dict[str, Any]:
        cfg = SimulationConfig.from_dict(config_dict) if config_dict else SimulationConfig.from_dict(self.config.to_dict())
        cfg.validate()
        batch = run_batch_experiment(
            base_config=cfg,
            num_runs=num_runs,
            experiment_name=experiment_name,
            scenario_key=scenario_key,
        )
        self.batch_results[batch.batch_id] = batch
        self.batch_order.append(batch.batch_id)
        for r in batch.runs:
            self.experiment_runs[r.experiment_id] = r
            self.experiment_order.append(r.experiment_id)
        return self._serialize_batch_summary(batch)

    def run_presets(
        self,
        base_config_dict: dict[str, Any] | None,
        scenario_keys: list[str] | None,
        num_runs: int,
    ) -> list[dict[str, Any]]:
        cfg = SimulationConfig.from_dict(base_config_dict) if base_config_dict else SimulationConfig.from_dict(self.config.to_dict())
        cfg.validate()
        batches = run_preset_comparison(
            base_config=cfg,
            scenario_keys=scenario_keys,
            num_runs=num_runs,
        )
        out = []
        for batch in batches:
            self.batch_results[batch.batch_id] = batch
            self.batch_order.append(batch.batch_id)
            for r in batch.runs:
                self.experiment_runs[r.experiment_id] = r
                self.experiment_order.append(r.experiment_id)
            out.append(self._serialize_batch_summary(batch))
        return out

    def list_experiments(self) -> dict[str, Any]:
        runs = [self._serialize_experiment_run(self.experiment_runs[eid]) for eid in reversed(self.experiment_order)]
        batches = [self._serialize_batch_summary(self.batch_results[bid]) for bid in reversed(self.batch_order)]
        return {"runs": runs, "batches": batches}

    def compare_batches_by_ids(self, batch_ids: list[str]) -> list[dict[str, Any]]:
        selected = [self.batch_results[bid] for bid in batch_ids if bid in self.batch_results]
        if not selected:
            selected = [self.batch_results[bid] for bid in self.batch_order]
        return compare_batches(selected)

    @staticmethod
    def _serialize_experiment_run(r: ExperimentRunResult) -> dict[str, Any]:
        return {
            "experiment_id": r.experiment_id,
            "experiment_name": r.experiment_name,
            "scenario_key": r.scenario_key,
            "random_seed": r.random_seed,
            "steps_executed": r.steps_executed,
            "execution_status": r.execution_status.value,
            "duration_seconds": r.duration_seconds,
            "final_metrics": _clean_dict(r.final_metrics),
            "strategy_metrics": [_clean_dict(s) for s in r.strategy_metrics],
            "config": r.config.to_dict(),
        }

    @staticmethod
    def _serialize_batch_summary(b: BatchExperimentResult) -> dict[str, Any]:
        return summarize_batch_result(b)

    # --- V1.2 Mobility, Observation, A* Path, Movement Journal & Comparison ---

    def get_mobility_status(self) -> dict[str, Any]:
        with self._lock:
            mob = self.config.mobility
            return {
                "simulation_id": self.simulation_id,
                "step": self.model.current_step,
                "mobility_enabled": mob.mobility_enabled,
                "movement_algorithm": mob.movement_algorithm.value,
                "replanning_mode": mob.replanning_mode.value,
                "observation_radius": mob.observation_radius,
                "resource_search_memory": mob.resource_search_memory,
            }

    def get_mobility_metrics(self) -> dict[str, Any]:
        with self._lock:
            return _clean_dict(compute_mobility_metrics(self.model))

    def get_network_history(self) -> list[dict[str, Any]]:
        with self._lock:
            return list(self.model.network_history)

    def get_agent_mobility(self, agent_id: int) -> dict[str, Any] | None:
        with self._lock:
            agent = self.model.get_agent_by_id(agent_id)
            if agent is None:
                return None
            ms = agent.mobility
            return {
                "agent_id": agent.unique_id,
                "movement_status": ms.movement_status.value,
                "current_position": list(agent.position) if agent.position else None,
                "initial_position": list(ms.initial_position) if ms.initial_position else None,
                "movement_count": ms.movement_count,
                "total_distance_traveled": ms.total_distance_traveled,
                "target_agent_id": ms.target_agent_id,
                "target_position": list(ms.target_position) if ms.target_position else None,
                "target_resources_at_plan": ms.target_resources_at_plan,
                "observation_radius": ms.observation_radius,
                "observed_agents_count": len(ms.local_observation.observed_agents) if ms.local_observation else 0,
                "planned_path_length": ms.path_length,
                "remaining_path_length": len(ms.remaining_path),
                "path_cost": ms.path_cost,
                "pathfinding_count": ms.pathfinding_count,
                "replan_count": ms.replan_count,
                "expanded_nodes_count": ms.expanded_nodes_count,
                "last_pathfinding_duration": ms.last_pathfinding_duration,
                "last_replan_reason": ms.last_replan_reason,
                "encountered_agents_count": len(ms.encountered_agents),
            }

    def get_agent_observation(self, agent_id: int) -> dict[str, Any] | None:
        with self._lock:
            agent = self.model.get_agent_by_id(agent_id)
            if agent is None:
                return None
            obs = agent.mobility.local_observation
            if obs is None:
                return {
                    "agent_id": agent_id,
                    "observation_radius": agent.mobility.observation_radius,
                    "observed_cells": [],
                    "occupied_cells": [],
                    "empty_cells": [],
                    "observed_agents": [],
                    "observation_step": self.model.current_step,
                }
            return {
                "agent_id": obs.observer_id,
                "observer_position": list(obs.observer_position),
                "observation_radius": obs.observation_radius,
                "observed_cells": [list(c) for c in sorted(obs.observed_cells)],
                "occupied_cells": [list(c) for c in sorted(obs.occupied_cells)],
                "empty_cells": [list(c) for c in sorted(obs.empty_cells)],
                "observed_agents": [
                    {
                        "agent_id": oa.agent_id,
                        "position": list(oa.position),
                        "resources": oa.resources,
                        "resource_threshold": oa.resource_threshold,
                        "surplus": oa.surplus,
                    }
                    for oa in obs.observed_agents
                ],
                "observation_step": obs.observation_step,
            }

    def get_agent_path(self, agent_id: int) -> dict[str, Any] | None:
        with self._lock:
            agent = self.model.get_agent_by_id(agent_id)
            if agent is None:
                return None
            ms = agent.mobility
            res = ms.last_astar_result
            obs = ms.local_observation
            return {
                "agent_id": agent_id,
                "target_agent_id": ms.target_agent_id,
                "target_position": list(ms.target_position) if ms.target_position else None,
                "planned_path": [list(c) for c in ms.planned_path],
                "remaining_path": [list(c) for c in ms.remaining_path],
                "path_cost": ms.path_cost,
                "path_length": ms.path_length,
                "astar": (
                    {
                        "success": res.success,
                        "start_position": list(res.start_position),
                        "goal_position": list(res.goal_position) if res.goal_position else None,
                        "valid_goals": [list(c) for c in res.valid_goals],
                        "expanded_nodes": [list(c) for c in res.expanded_nodes],
                        "expanded_nodes_count": res.expanded_nodes_count,
                        "execution_time": res.execution_time,
                        "failure_reason": res.failure_reason,
                        "heuristic": "manhattan" if self.config.neighborhood_type == "von_neumann" else "chebyshev",
                        "node_traces": [
                            {
                                "position": list(t.position),
                                "g": t.g,
                                "h": t.h,
                                "f": t.f,
                                "parent": list(t.parent) if t.parent else None,
                            }
                            for t in res.node_traces.values()
                        ],
                    }
                    if res is not None
                    else None
                ),
                "occupied_cells": [list(c) for c in sorted(obs.occupied_cells)] if obs else [],
                "observed_cells": [list(c) for c in sorted(obs.observed_cells)] if obs else [],
            }

    def get_agent_movements(self, agent_id: int) -> dict[str, Any] | None:
        with self._lock:
            agent = self.model.get_agent_by_id(agent_id)
            if agent is None:
                return None
            return {
                "agent_id": agent_id,
                "movements": query_movement_journal(self.model, agent_id=agent_id, limit=200)["items"],
            }

    def get_agent_search_memory(self, agent_id: int) -> dict[str, Any] | None:
        with self._lock:
            agent = self.model.get_agent_by_id(agent_id)
            if agent is None:
                return None
            return {
                "agent_id": agent_id,
                "enabled": self.config.mobility.resource_search_memory,
                "entries": agent.mobility.search_memory.to_dict(),
            }

    def get_movements(
        self,
        agent_id: int | None = None,
        step: int | None = None,
        algorithm: str | None = None,
        status: str | None = None,
        reason: str | None = None,
        limit: int = 100,
        offset: int = 0,
    ) -> dict[str, Any]:
        with self._lock:
            return query_movement_journal(
                self.model,
                agent_id=agent_id,
                step=step,
                algorithm=algorithm,
                status=status,
                reason=reason,
                limit=limit,
                offset=offset,
            )

    def get_movement_by_id(self, movement_id: int) -> dict[str, Any] | None:
        with self._lock:
            for rec in self.model.movement_logs:
                if rec.movement_id == movement_id:
                    return serialize_movement_record(rec)
            return None

    def run_mobility_comparison(
        self,
        base_config_dict: dict[str, Any] | None,
        num_runs: int,
    ) -> list[dict[str, Any]]:
        """Run the 6 Mobility comparison scenarios (A-F) with identical seeds & initial conditions."""
        from analytics.experiment_runner import generate_shared_initial_conditions

        base_cfg = (
            SimulationConfig.from_dict(base_config_dict)
            if base_config_dict
            else SimulationConfig.from_dict(self.config.to_dict())
        )
        base_cfg.validate()
        shared = generate_shared_initial_conditions(base_cfg, num_runs=num_runs)

        scenarios = [
            ("mobility_a_static", {"mobility_enabled": False}),
            ("mobility_b_random_walk", {"mobility_enabled": True, "movement_algorithm": "random_walk", "observation_radius": 3, "resource_search_memory": False}),
            ("mobility_c_astar_local", {"mobility_enabled": True, "movement_algorithm": "a_star", "observation_radius": 3, "replanning_mode": "event_driven", "resource_search_memory": False}),
            ("mobility_d_astar_wide", {"mobility_enabled": True, "movement_algorithm": "a_star", "observation_radius": 5, "replanning_mode": "event_driven", "resource_search_memory": False}),
            ("mobility_e_astar_memory", {"mobility_enabled": True, "movement_algorithm": "a_star", "observation_radius": 3, "replanning_mode": "event_driven", "resource_search_memory": True}),
            ("mobility_f_astar_every_step", {"mobility_enabled": True, "movement_algorithm": "a_star", "observation_radius": 3, "replanning_mode": "every_step", "resource_search_memory": False}),
        ]

        results = []
        for key, mob_overrides in scenarios:
            cfg_dict = base_cfg.to_dict()
            cfg_dict["mobility"] = {**cfg_dict.get("mobility", {}), **mob_overrides}
            sc_cfg = SimulationConfig.from_dict(cfg_dict)
            batch = run_batch_experiment(
                base_config=sc_cfg,
                num_runs=num_runs,
                experiment_name=key,
                scenario_key=key,
                shared_initial_conditions=shared,
            )
            self.batch_results[batch.batch_id] = batch
            self.batch_order.append(batch.batch_id)
            for r in batch.runs:
                self.experiment_runs[r.experiment_id] = r
                self.experiment_order.append(r.experiment_id)
            results.append(self._serialize_batch_summary(batch))
        return results


adapter = SimulationAdapter()
