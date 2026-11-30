"""Peer-to-Peer Resource Exchange Protocol with strict conservation."""

from __future__ import annotations

from dataclasses import dataclass

from simulation.agent import ResourceAgent
from simulation.config import Action, DecisionReason, TransactionStatus


@dataclass(frozen=True)
class TransactionRecord:
    """Immutable record of a resource transfer attempt between two agents."""

    transaction_id: int
    step: int
    donor_id: int
    receiver_id: int
    donor_strategy: str
    receiver_strategy: str
    donor_resources_before: float
    receiver_resources_before: float
    transfer_amount: float
    donor_resources_after: float
    receiver_resources_after: float
    status: TransactionStatus
    reason: DecisionReason


class ResourceExchangeProtocol:
    """Validates and executes voluntary P2P resource transfers."""

    def __init__(self, max_transfer_amount: float) -> None:
        if max_transfer_amount <= 0:
            raise ValueError("max_transfer_amount must be positive")
        self.max_transfer_amount = float(max_transfer_amount)
        self._next_tx_id = 1

    def _allocate_id(self) -> int:
        tx_id = self._next_tx_id
        self._next_tx_id += 1
        return tx_id

    def execute_pair_exchange(
        self,
        step: int,
        agent_a: ResourceAgent,
        agent_b: ResourceAgent,
        action_a: Action,
        action_b: Action,
    ) -> list[TransactionRecord]:
        """Evaluate and execute eligible directional transfers between two interacting agents.

        Directions are evaluated in deterministic order (A -> B, then B -> A) if eligible.
        Note: an agent that cooperated can transfer surplus to a deficient partner even if
        the partner defected (free-riding).
        """
        if agent_a.unique_id == agent_b.unique_id:
            raise ValueError("An agent cannot transact with itself.")

        records: list[TransactionRecord] = []

        # If neither cooperated, no transfer can happen
        if action_a == Action.DEFECT and action_b == Action.DEFECT:
            records.append(
                self._skipped_record(
                    step=step,
                    donor=agent_a,
                    receiver=agent_b,
                    reason=DecisionReason.MUTUAL_DEFECTION,
                )
            )
            return records

        transferred_any = False

        # Direction A -> B
        if action_a == Action.COOPERATE and agent_a.get_surplus() > 0 and agent_b.get_deficit() > 0:
            records.append(self._transfer(step=step, donor=agent_a, receiver=agent_b))
            transferred_any = True

        # Direction B -> A
        if action_b == Action.COOPERATE and agent_b.get_surplus() > 0 and agent_a.get_deficit() > 0:
            records.append(self._transfer(step=step, donor=agent_b, receiver=agent_a))
            transferred_any = True

        if not transferred_any:
            reason = self._diagnose_skip_reason(agent_a, agent_b, action_a, action_b)
            donor, receiver = (
                (agent_a, agent_b) if action_a == Action.COOPERATE else (agent_b, agent_a)
            )
            records.append(
                self._skipped_record(
                    step=step,
                    donor=donor,
                    receiver=receiver,
                    reason=reason,
                )
            )

        return records

    def _transfer(
        self,
        step: int,
        donor: ResourceAgent,
        receiver: ResourceAgent,
    ) -> TransactionRecord:
        surplus = donor.get_surplus()
        deficit = receiver.get_deficit()
        amount = min(surplus, deficit, self.max_transfer_amount)
        amount = max(0.0, amount)

        donor_before = donor.resources
        receiver_before = receiver.resources

        if amount <= 0.0:
            return self._skipped_record(
                step=step,
                donor=donor,
                receiver=receiver,
                reason=DecisionReason.INSUFFICIENT_RESOURCES,
            )

        # Enforce non-negative resources and exact conservation
        donor.resources = donor_before - amount
        receiver.resources = receiver_before + amount
        donor.resources_sent += amount
        receiver.resources_received += amount
        donor.successful_transactions += 1
        receiver.successful_transactions += 1

        return TransactionRecord(
            transaction_id=self._allocate_id(),
            step=step,
            donor_id=donor.unique_id,
            receiver_id=receiver.unique_id,
            donor_strategy=donor.strategy_type.value,
            receiver_strategy=receiver.strategy_type.value,
            donor_resources_before=donor_before,
            receiver_resources_before=receiver_before,
            transfer_amount=amount,
            donor_resources_after=donor.resources,
            receiver_resources_after=receiver.resources,
            status=TransactionStatus.SUCCESS,
            reason=DecisionReason.TRANSFER_SUCCESS,
        )

    def _skipped_record(
        self,
        step: int,
        donor: ResourceAgent,
        receiver: ResourceAgent,
        reason: DecisionReason,
    ) -> TransactionRecord:
        return TransactionRecord(
            transaction_id=self._allocate_id(),
            step=step,
            donor_id=donor.unique_id,
            receiver_id=receiver.unique_id,
            donor_strategy=donor.strategy_type.value,
            receiver_strategy=receiver.strategy_type.value,
            donor_resources_before=donor.resources,
            receiver_resources_before=receiver.resources,
            transfer_amount=0.0,
            donor_resources_after=donor.resources,
            receiver_resources_after=receiver.resources,
            status=TransactionStatus.SKIPPED,
            reason=reason,
        )

    @staticmethod
    def _diagnose_skip_reason(
        agent_a: ResourceAgent,
        agent_b: ResourceAgent,
        action_a: Action,
        action_b: Action,
    ) -> DecisionReason:
        if agent_a.get_deficit() == 0 and agent_b.get_deficit() == 0:
            return DecisionReason.RECEIVER_NOT_DEFICIENT
        if action_a == Action.COOPERATE and agent_a.get_surplus() <= 0 and agent_b.get_deficit() > 0:
            return DecisionReason.INSUFFICIENT_RESOURCES
        if action_b == Action.COOPERATE and agent_b.get_surplus() <= 0 and agent_a.get_deficit() > 0:
            return DecisionReason.INSUFFICIENT_RESOURCES
        if (action_a == Action.DEFECT and agent_a.get_surplus() > 0 and agent_b.get_deficit() > 0) or (
            action_b == Action.DEFECT and agent_b.get_surplus() > 0 and agent_a.get_deficit() > 0
        ):
            return DecisionReason.DONOR_DEFECTED
        return DecisionReason.BOTH_SURPLUS_OR_SUFFICIENT
