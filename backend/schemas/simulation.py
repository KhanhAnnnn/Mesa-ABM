"""Pydantic schemas for FastAPI REST API and WebSocket payloads."""

from __future__ import annotations

from typing import Any

from pydantic import BaseModel, Field


class PayoffMatrixSchema(BaseModel):
    T: float = 5.0
    R: float = 3.0
    P: float = 1.0
    S: float = 0.0


class MobilityConfigSchema(BaseModel):
    mobility_enabled: bool = False
    movement_algorithm: str = "a_star"
    movement_eligibility: str = "deficient_only"
    observation_radius: int = Field(default=3, ge=1)
    movement_speed: int = Field(default=1, ge=1)
    movement_neighborhood: str = "same_as_interaction"
    orthogonal_movement_cost: float = Field(default=1.0, gt=0.0)
    diagonal_movement_cost: float = Field(default=1.0, gt=0.0)
    replanning_mode: str = "event_driven"
    exploration_enabled: bool = True
    exploration_algorithm: str = "random_walk"
    resource_search_memory: bool = False
    failed_request_limit: int = Field(default=3, ge=1)
    target_cooldown_steps: int = Field(default=10, ge=1)
    resource_movement_cost: float = 0.0
    record_astar_trace: bool = True


class SimulationConfigSchema(BaseModel):
    num_agents: int = Field(default=50, ge=1)
    grid_width: int = Field(default=10, ge=1)
    grid_height: int = Field(default=10, ge=1)
    min_initial_resources: float = Field(default=10.0, ge=0.0)
    max_initial_resources: float = Field(default=100.0, ge=0.0)
    resource_threshold: float = Field(default=50.0, ge=0.0)
    max_transfer_amount: float = Field(default=5.0, gt=0.0)
    simulation_steps: int = Field(default=500, ge=1)
    neighborhood_type: str = "moore"
    neighborhood_radius: int = Field(default=1, ge=1)
    agent_movement: bool = False
    random_seed: int = 42
    network_topology: str = "grid_p2p"
    cooperator_ratio: float = Field(default=30.0, ge=0.0, le=100.0)
    defector_ratio: float = Field(default=30.0, ge=0.0, le=100.0)
    tit_for_tat_ratio: float = Field(default=20.0, ge=0.0, le=100.0)
    random_ratio: float = Field(default=20.0, ge=0.0, le=100.0)
    random_cooperation_prob: float = Field(default=0.5, ge=0.0, le=1.0)
    payoff_matrix: PayoffMatrixSchema = Field(default_factory=PayoffMatrixSchema)
    mobility: MobilityConfigSchema = Field(default_factory=MobilityConfigSchema)


class SpeedUpdateSchema(BaseModel):
    speed_ms: int = Field(default=150, ge=20, le=2000)


class ExperimentRunRequest(BaseModel):
    experiment_name: str = "Custom Scenario"
    scenario_key: str = "custom_scenario"
    config: SimulationConfigSchema | None = None


class BatchExperimentRequest(BaseModel):
    experiment_name: str = "Batch Experiment"
    scenario_key: str = "custom_scenario"
    num_runs: int = Field(default=10, ge=1, le=100)
    config: SimulationConfigSchema | None = None


class PresetComparisonRequest(BaseModel):
    scenario_keys: list[str] | None = None
    num_runs: int = Field(default=10, ge=1, le=100)
    base_config: SimulationConfigSchema | None = None


class MobilityComparisonRequest(BaseModel):
    num_runs: int = Field(default=5, ge=1, le=50)
    base_config: SimulationConfigSchema | None = None


class ExperimentCompareRequest(BaseModel):
    batch_ids: list[str]


class ApiMessageResponse(BaseModel):
    ok: bool = True
    message: str
    simulation_id: str
    status: str
    step: int
    data: dict[str, Any] | None = None
