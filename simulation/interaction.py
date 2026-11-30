"""P2P Interaction Engine coordinating simultaneous game decisions and resource exchange."""

from __future__ import annotations

from dataclasses import dataclass

from simulation.agent import ResourceAgent
from simulation.config import Action, DecisionReason, TransactionStatus
from simulation.game_theory import GameTheoryEngine
from simulation.resource_exchange import ResourceExchangeProtocol, TransactionRecord


@dataclass(frozen=True)
class InteractionRecord:
    """Immutable log entry for a single pairwise agent interaction."""

    interaction_id: int
    step: int
    agent_a_id: int
    agent_b_id: int
    strategy_a: str
    strategy_b: str
    action_a: Action
    action_b: Action
    payoff_a: float
    payoff_b: float
    reason_a: DecisionReason
    reason_b: DecisionReason
    transferred_resources: float
    transaction_status: TransactionStatus


class P2PInteractionEngine:
    """Executes one pairwise P2P interaction with simultaneous decisions."""

    def __init__(
        self,
        game_engine: GameTheoryEngine,
        exchange_protocol: ResourceExchangeProtocol,
    ) -> None:
        self.game_engine = game_engine
        self.exchange_protocol = exchange_protocol
        self._next_interaction_id = 1

    def interact(
        self,
        step: int,
        agent_a: ResourceAgent,
        agent_b: ResourceAgent,
    ) -> tuple[InteractionRecord, list[TransactionRecord]]:
        """Execute simultaneous decision, payoff evaluation, resource transfer, and memory update."""
        if agent_a.unique_id == agent_b.unique_id:
            raise ValueError("Agent cannot interact with itself.")

        # 1. Simultaneous independent decisions (no memory update yet!)
        decision_a = agent_a.decide_action(agent_b.unique_id)
        decision_b = agent_b.decide_action(agent_a.unique_id)

        # 2. Payoff evaluation after both decisions are complete
        payoff_result = self.game_engine.evaluate(decision_a.action, decision_b.action)

        # 3. Resource exchange protocol
        tx_records = self.exchange_protocol.execute_pair_exchange(
            step=step,
            agent_a=agent_a,
            agent_b=agent_b,
            action_a=decision_a.action,
            action_b=decision_b.action,
        )

        # 4. Update both agents' payoffs, states, and opponent memories
        agent_a.record_interaction(
            step=step,
            opponent_id=agent_b.unique_id,
            own_action=decision_a.action,
            opponent_action=decision_b.action,
            payoff=payoff_result.payoff_a,
            reason=decision_a.reason,
        )
        agent_b.record_interaction(
            step=step,
            opponent_id=agent_a.unique_id,
            own_action=decision_b.action,
            opponent_action=decision_a.action,
            payoff=payoff_result.payoff_b,
            reason=decision_b.reason,
        )

        total_transferred = sum(tx.transfer_amount for tx in tx_records)
        if any(tx.status == TransactionStatus.SUCCESS for tx in tx_records):
            agg_status = TransactionStatus.SUCCESS
        else:
            agg_status = TransactionStatus.SKIPPED

        interaction_id = self._next_interaction_id
        self._next_interaction_id += 1

        record = InteractionRecord(
            interaction_id=interaction_id,
            step=step,
            agent_a_id=agent_a.unique_id,
            agent_b_id=agent_b.unique_id,
            strategy_a=agent_a.strategy_type.value,
            strategy_b=agent_b.strategy_type.value,
            action_a=decision_a.action,
            action_b=decision_b.action,
            payoff_a=payoff_result.payoff_a,
            payoff_b=payoff_result.payoff_b,
            reason_a=decision_a.reason,
            reason_b=decision_b.reason,
            transferred_resources=total_transferred,
            transaction_status=agg_status,
        )
        return record, tx_records
