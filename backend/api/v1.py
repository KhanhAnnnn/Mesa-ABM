"""REST API v1 router exposing V1.0 Mesa Simulation, Analytics, and Experiments."""

from __future__ import annotations

import io
import json
from typing import Any

import pandas as pd
from fastapi import APIRouter, HTTPException, Query
from fastapi.responses import Response

from analytics.metrics import compute_agent_metrics, compute_strategy_metrics, compute_system_metrics
from backend.adapters.simulation_adapter import adapter
from backend.schemas.simulation import (
    BatchExperimentRequest,
    ExperimentCompareRequest,
    ExperimentRunRequest,
    MobilityComparisonRequest,
    PresetComparisonRequest,
    SimulationConfigSchema,
    SpeedUpdateSchema,
)
from simulation.config import (
    ConfigValidationError,
    SimulationConfig,
    StrategyType,
    load_mobility_scenarios,
    load_preset_scenarios,
)

router = APIRouter(prefix="/api/v1", tags=["v1"])


# --- System ---

@router.get("/health")
def health_check() -> dict[str, Any]:
    return {"status": "ok", "version": "1.1.0", "engine": "mesa"}


@router.get("/system/info")
def system_info() -> dict[str, Any]:
    return {
        "project": "Decentralized Resource Sharing Simulation",
        "version": "1.1.0",
        "core_engine": "Mesa 3.x",
        "simulation": adapter.get_status_info(),
    }


# --- Simulation ---

@router.get("/simulation/status")
def get_simulation_status() -> dict[str, Any]:
    return adapter.get_status_info()


@router.get("/simulation/config")
def get_simulation_config() -> dict[str, Any]:
    return adapter.config.to_dict()


@router.get("/simulation/default-config")
def get_default_config() -> dict[str, Any]:
    return SimulationConfig.load_default().to_dict()


@router.get("/simulation/state")
def get_simulation_state() -> dict[str, Any]:
    return adapter.get_snapshot()


@router.post("/simulation/initialize")
def initialize_simulation(payload: SimulationConfigSchema) -> dict[str, Any]:
    try:
        return adapter.initialize(payload.model_dump())
    except ConfigValidationError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc


@router.post("/simulation/start")
def start_simulation() -> dict[str, Any]:
    return adapter.start()


@router.post("/simulation/pause")
def pause_simulation() -> dict[str, Any]:
    return adapter.pause()


@router.post("/simulation/resume")
def resume_simulation() -> dict[str, Any]:
    return adapter.resume()


@router.post("/simulation/step")
def step_simulation() -> dict[str, Any]:
    return adapter.step_once()


@router.post("/simulation/stop")
def stop_simulation() -> dict[str, Any]:
    return adapter.stop()


@router.post("/simulation/reset")
def reset_simulation() -> dict[str, Any]:
    return adapter.reset()


@router.post("/simulation/speed")
def update_simulation_speed(payload: SpeedUpdateSchema) -> dict[str, Any]:
    return adapter.set_speed(payload.speed_ms)


# --- Agents ---

@router.get("/agents")
def list_agents() -> dict[str, Any]:
    snap = adapter.get_snapshot()
    return {
        "simulation_id": snap["simulation_id"],
        "step": snap["step"],
        "agents": snap["agents"],
    }


@router.get("/agents/{agent_id}")
def get_agent(agent_id: int) -> dict[str, Any]:
    detail = adapter.get_agent_detail(agent_id)
    if detail is None:
        raise HTTPException(status_code=404, detail=f"Agent {agent_id} not found.")
    return detail


@router.get("/agents/{agent_id}/neighbors")
def get_agent_neighbors(agent_id: int) -> dict[str, Any]:
    detail = adapter.get_agent_detail(agent_id)
    if detail is None:
        raise HTTPException(status_code=404, detail=f"Agent {agent_id} not found.")
    return {"agent_id": agent_id, "neighbors": detail["neighbors"]}


@router.get("/agents/{agent_id}/history")
def get_agent_history(agent_id: int) -> dict[str, Any]:
    detail = adapter.get_agent_detail(agent_id)
    if detail is None:
        raise HTTPException(status_code=404, detail=f"Agent {agent_id} not found.")
    return {
        "agent_id": agent_id,
        "interaction_history": detail["interaction_history"],
        "transaction_history": detail["transaction_history"],
    }


# --- Network ---

@router.get("/network")
def get_network() -> dict[str, Any]:
    return adapter.get_network_data()


# --- Game Theory ---

@router.get("/game-theory/payoff-matrix")
def get_payoff_matrix() -> dict[str, Any]:
    pm = adapter.config.payoff_matrix
    return {"T": pm.T, "R": pm.R, "P": pm.P, "S": pm.S}


@router.get("/game-theory/strategies")
def get_strategies() -> list[dict[str, Any]]:
    return [
        {"key": StrategyType.ALWAYS_COOPERATE.value, "ratio": adapter.config.cooperator_ratio},
        {"key": StrategyType.ALWAYS_DEFECT.value, "ratio": adapter.config.defector_ratio},
        {"key": StrategyType.TIT_FOR_TAT.value, "ratio": adapter.config.tit_for_tat_ratio},
        {
            "key": StrategyType.RANDOM.value,
            "ratio": adapter.config.random_ratio,
            "cooperation_probability": adapter.config.random_cooperation_prob,
        },
    ]


@router.get("/game-theory/latest-interaction")
def get_latest_interaction() -> dict[str, Any]:
    snap = adapter.get_snapshot()
    return {"latest_interaction": snap["latest_interaction"]}


# --- Analytics ---

@router.get("/metrics/current")
def get_current_metrics() -> dict[str, Any]:
    with adapter._lock:
        return compute_system_metrics(adapter.model)


@router.get("/metrics/history")
def get_metrics_history() -> dict[str, Any]:
    return {"history": adapter.get_metrics_history()}


@router.get("/metrics/strategies")
def get_strategy_metrics() -> dict[str, Any]:
    with adapter._lock:
        return {"strategies": compute_strategy_metrics(adapter.model)}


# --- Journals ---

@router.get("/interactions")
def get_interactions(
    agent_id: int | None = Query(default=None),
    strategy: str | None = Query(default=None),
    action: str | None = Query(default=None),
    step: int | None = Query(default=None),
    limit: int = Query(default=100, ge=1, le=1000),
    offset: int = Query(default=0, ge=0),
) -> dict[str, Any]:
    return adapter.get_interactions(
        agent_id=agent_id,
        strategy=strategy,
        action=action,
        step=step,
        limit=limit,
        offset=offset,
    )


@router.get("/transactions")
def get_transactions(
    agent_id: int | None = Query(default=None),
    status: str | None = Query(default=None),
    step: int | None = Query(default=None),
    limit: int = Query(default=100, ge=1, le=1000),
    offset: int = Query(default=0, ge=0),
) -> dict[str, Any]:
    return adapter.get_transactions(
        agent_id=agent_id,
        status=status,
        step=step,
        limit=limit,
        offset=offset,
    )


# --- Experiments ---

@router.get("/experiments")
def list_experiments() -> dict[str, Any]:
    return adapter.list_experiments()


@router.get("/experiments/presets")
def get_experiment_presets() -> dict[str, Any]:
    return {"presets": load_preset_scenarios()}


@router.get("/experiments/mobility-presets")
def get_mobility_presets() -> dict[str, Any]:
    return {"presets": load_mobility_scenarios()}


@router.post("/experiments/run")
def run_experiment(payload: ExperimentRunRequest) -> dict[str, Any]:
    try:
        cfg_dict = payload.config.model_dump() if payload.config else None
        return adapter.run_experiment(
            config_dict=cfg_dict,
            experiment_name=payload.experiment_name,
            scenario_key=payload.scenario_key,
        )
    except ConfigValidationError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc


@router.post("/experiments/batch")
def run_batch(payload: BatchExperimentRequest) -> dict[str, Any]:
    try:
        cfg_dict = payload.config.model_dump() if payload.config else None
        return adapter.run_batch(
            config_dict=cfg_dict,
            num_runs=payload.num_runs,
            experiment_name=payload.experiment_name,
            scenario_key=payload.scenario_key,
        )
    except ConfigValidationError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc


@router.post("/experiments/run-presets")
def run_all_presets(payload: PresetComparisonRequest) -> dict[str, Any]:
    try:
        cfg_dict = payload.base_config.model_dump() if payload.base_config else None
        batches = adapter.run_presets(
            base_config_dict=cfg_dict,
            scenario_keys=payload.scenario_keys,
            num_runs=payload.num_runs,
        )
        return {"batches": batches}
    except ConfigValidationError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc


@router.get("/experiments/{experiment_id}")
def get_experiment(experiment_id: str) -> dict[str, Any]:
    if experiment_id not in adapter.experiment_runs:
        raise HTTPException(status_code=404, detail=f"Experiment {experiment_id} not found.")
    return adapter._serialize_experiment_run(adapter.experiment_runs[experiment_id])


@router.post("/experiments/compare")
def compare_experiments(payload: ExperimentCompareRequest) -> dict[str, Any]:
    return {"comparisons": adapter.compare_batches_by_ids(payload.batch_ids)}


# --- Export ---

def _csv_response(df: pd.DataFrame, filename: str) -> Response:
    buf = io.StringIO()
    df.to_csv(buf, index=False, encoding="utf-8-sig")
    return Response(
        content=buf.getvalue().encode("utf-8-sig"),
        media_type="text/csv; charset=utf-8",
        headers={"Content-Disposition": f'attachment; filename="{filename}"'},
    )


@router.get("/export/metrics")
def export_metrics_csv() -> Response:
    with adapter._lock:
        df = adapter.model.datacollector.get_model_vars_dataframe()
    return _csv_response(df, "system_metrics.csv")


@router.get("/export/agents")
def export_agents_csv() -> Response:
    with adapter._lock:
        df = pd.DataFrame(compute_agent_metrics(adapter.model))
    return _csv_response(df, "agent_metrics.csv")


@router.get("/export/interactions")
def export_interactions_csv() -> Response:
    data = adapter.get_interactions(limit=100000, offset=0)["items"]
    return _csv_response(pd.DataFrame(data), "interaction_journal.csv")


@router.get("/export/transactions")
def export_transactions_csv() -> Response:
    data = adapter.get_transactions(limit=100000, offset=0)["items"]
    return _csv_response(pd.DataFrame(data), "transaction_journal.csv")


@router.get("/export/config")
def export_config_json() -> Response:
    content = json.dumps(adapter.config.to_dict(), indent=2, ensure_ascii=False)
    return Response(
        content=content.encode("utf-8"),
        media_type="application/json",
        headers={"Content-Disposition": 'attachment; filename="configuration.json"'},
    )


# --- V1.2 Mobility, Observation, A* Path, Movement Journal & Comparison ---

@router.get("/mobility/status")
def get_mobility_status() -> dict[str, Any]:
    return adapter.get_mobility_status()


@router.get("/mobility/metrics")
def get_mobility_metrics() -> dict[str, Any]:
    return adapter.get_mobility_metrics()


@router.get("/mobility/history")
def get_mobility_history() -> dict[str, Any]:
    return {"history": adapter.get_metrics_history()}


@router.get("/agents/{agent_id}/mobility")
def get_agent_mobility(agent_id: int) -> dict[str, Any]:
    res = adapter.get_agent_mobility(agent_id)
    if res is None:
        raise HTTPException(status_code=404, detail=f"Agent {agent_id} not found.")
    return res


@router.get("/agents/{agent_id}/observation")
def get_agent_observation(agent_id: int) -> dict[str, Any]:
    res = adapter.get_agent_observation(agent_id)
    if res is None:
        raise HTTPException(status_code=404, detail=f"Agent {agent_id} not found.")
    return res


@router.get("/agents/{agent_id}/path")
def get_agent_path(agent_id: int) -> dict[str, Any]:
    res = adapter.get_agent_path(agent_id)
    if res is None:
        raise HTTPException(status_code=404, detail=f"Agent {agent_id} not found.")
    return res


@router.get("/agents/{agent_id}/movements")
def get_agent_movements(agent_id: int) -> dict[str, Any]:
    res = adapter.get_agent_movements(agent_id)
    if res is None:
        raise HTTPException(status_code=404, detail=f"Agent {agent_id} not found.")
    return res


@router.get("/agents/{agent_id}/search-memory")
def get_agent_search_memory(agent_id: int) -> dict[str, Any]:
    res = adapter.get_agent_search_memory(agent_id)
    if res is None:
        raise HTTPException(status_code=404, detail=f"Agent {agent_id} not found.")
    return res


@router.get("/network/history")
def get_network_history() -> dict[str, Any]:
    return {"history": adapter.get_network_history()}


@router.get("/movements")
def get_movements(
    agent_id: int | None = Query(default=None),
    step: int | None = Query(default=None),
    algorithm: str | None = Query(default=None),
    status: str | None = Query(default=None),
    reason: str | None = Query(default=None),
    limit: int = Query(default=100, ge=1, le=1000),
    offset: int = Query(default=0, ge=0),
) -> dict[str, Any]:
    return adapter.get_movements(
        agent_id=agent_id,
        step=step,
        algorithm=algorithm,
        status=status,
        reason=reason,
        limit=limit,
        offset=offset,
    )


@router.get("/movements/{movement_id}")
def get_movement_detail(movement_id: int) -> dict[str, Any]:
    rec = adapter.get_movement_by_id(movement_id)
    if rec is None:
        raise HTTPException(status_code=404, detail=f"Movement {movement_id} not found.")
    return rec


@router.get("/export/movements")
def export_movements_csv() -> Response:
    data = adapter.get_movements(limit=100000, offset=0)["items"]
    return _csv_response(pd.DataFrame(data), "movement_journal.csv")


@router.post("/experiments/run-mobility-comparison")
def run_mobility_comparison_endpoint(payload: MobilityComparisonRequest) -> dict[str, Any]:
    try:
        cfg_dict = payload.base_config.model_dump() if payload.base_config else None
        batches = adapter.run_mobility_comparison(
            base_config_dict=cfg_dict,
            num_runs=payload.num_runs,
        )
        return {"batches": batches}
    except ConfigValidationError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
