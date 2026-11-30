"""Simulation engine package for Decentralized Resource Sharing."""

from simulation.agent import ResourceAgent
from simulation.config import (
    Action,
    ConfigValidationError,
    DecisionReason,
    PayoffMatrixConfig,
    ResourceStatus,
    SimulationConfig,
    SimulationStatus,
    StrategyType,
    TransactionStatus,
    load_preset_scenarios,
)
from simulation.game_theory import GameTheoryEngine, PayoffResult
from simulation.interaction import InteractionRecord, P2PInteractionEngine
from simulation.model import ResourceSharingModel
from simulation.network import build_p2p_network
from simulation.resource_exchange import ResourceExchangeProtocol, TransactionRecord

__all__ = [
    "Action",
    "ConfigValidationError",
    "DecisionReason",
    "GameTheoryEngine",
    "InteractionRecord",
    "P2PInteractionEngine",
    "PayoffMatrixConfig",
    "PayoffResult",
    "ResourceAgent",
    "ResourceExchangeProtocol",
    "ResourceSharingModel",
    "ResourceStatus",
    "SimulationConfig",
    "SimulationStatus",
    "StrategyType",
    "TransactionRecord",
    "TransactionStatus",
    "build_p2p_network",
    "load_preset_scenarios",
]
