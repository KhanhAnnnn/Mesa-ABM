"""Tests for P2P Resource Exchange Protocol and conservation."""

from simulation.config import Action, SimulationConfig, StrategyType, TransactionStatus
from simulation.model import ResourceSharingModel
from simulation.resource_exchange import ResourceExchangeProtocol


def _two_agent_model(res_a: float, res_b: float, strat_a: StrategyType, strat_b: StrategyType) -> ResourceSharingModel:
    cfg = SimulationConfig(
        num_agents=2,
        grid_width=2,
        grid_height=2,
        resource_threshold=50.0,
        max_transfer_amount=5.0,
        cooperator_ratio=100.0,
        defector_ratio=0.0,
        tit_for_tat_ratio=0.0,
        random_ratio=0.0,
    )
    model = ResourceSharingModel(
        cfg,
        initial_resources_override=[res_a, res_b],
        initial_positions_override=[(0, 0), (0, 1)],
    )
    model.resource_agents[0].strategy_type = strat_a
    model.resource_agents[1].strategy_type = strat_b
    return model


def test_cooperator_surplus_shares_up_to_limit() -> None:
    model = _two_agent_model(80.0, 30.0, StrategyType.ALWAYS_COOPERATE, StrategyType.ALWAYS_COOPERATE)
    a, b = model.resource_agents
    protocol = ResourceExchangeProtocol(max_transfer_amount=5.0)

    records = protocol.execute_pair_exchange(1, a, b, Action.COOPERATE, Action.COOPERATE)
    assert len(records) == 1
    assert records[0].status == TransactionStatus.SUCCESS
    assert records[0].transfer_amount == 5.0
    assert a.resources == 75.0
    assert b.resources == 35.0
    assert model.verify_resource_conservation()


def test_defector_does_not_share_and_can_free_ride() -> None:
    model = _two_agent_model(80.0, 30.0, StrategyType.ALWAYS_COOPERATE, StrategyType.ALWAYS_DEFECT)
    a, b = model.resource_agents
    protocol = ResourceExchangeProtocol(max_transfer_amount=5.0)

    records = protocol.execute_pair_exchange(1, a, b, Action.COOPERATE, Action.DEFECT)
    assert records[0].status == TransactionStatus.SUCCESS
    assert a.resources == 75.0
    assert b.resources == 35.0

    # Defector with surplus does not share with deficient Cooperator
    model2 = _two_agent_model(80.0, 30.0, StrategyType.ALWAYS_DEFECT, StrategyType.ALWAYS_COOPERATE)
    d, c = model2.resource_agents
    records2 = protocol.execute_pair_exchange(1, d, c, Action.DEFECT, Action.COOPERATE)
    assert records2[0].status == TransactionStatus.SKIPPED
    assert d.resources == 80.0
    assert c.resources == 30.0


def test_deficient_agent_cannot_share_and_receiver_capped_at_deficit() -> None:
    # Donor has 52 (surplus 2), receiver has 49 (deficit 1) -> transfer min(2, 1, 5) = 1
    model = _two_agent_model(52.0, 49.0, StrategyType.ALWAYS_COOPERATE, StrategyType.ALWAYS_COOPERATE)
    a, b = model.resource_agents
    protocol = ResourceExchangeProtocol(max_transfer_amount=5.0)
    records = protocol.execute_pair_exchange(1, a, b, Action.COOPERATE, Action.COOPERATE)
    assert records[0].transfer_amount == 1.0
    assert a.resources == 51.0
    assert b.resources == 50.0

    # Both deficient -> no transfer
    model3 = _two_agent_model(20.0, 30.0, StrategyType.ALWAYS_COOPERATE, StrategyType.ALWAYS_COOPERATE)
    x, y = model3.resource_agents
    records3 = protocol.execute_pair_exchange(1, x, y, Action.COOPERATE, Action.COOPERATE)
    assert records3[0].status == TransactionStatus.SKIPPED
    assert x.resources == 20.0
    assert y.resources == 30.0


def test_payoff_does_not_alter_resources() -> None:
    cfg = SimulationConfig(
        num_agents=2,
        grid_width=2,
        grid_height=2,
        cooperator_ratio=0.0,
        defector_ratio=100.0,
        tit_for_tat_ratio=0.0,
        random_ratio=0.0,
    )
    model = ResourceSharingModel(
        cfg,
        initial_resources_override=[40.0, 40.0],
        initial_positions_override=[(0, 0), (0, 1)],
    )
    model.run(5)
    for agent in model.resource_agents:
        assert agent.cumulative_payoff > 0.0
        assert agent.resources == 40.0
