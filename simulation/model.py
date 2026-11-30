"""Mesa 3.x Model for Decentralized Resource Sharing Simulation."""

from __future__ import annotations

from typing import Any

import mesa
import numpy as np

from simulation.agent import ResourceAgent
from simulation.config import Action, SimulationConfig, SimulationStatus, StrategyType, TransactionStatus
from simulation.game_theory import GameTheoryEngine
from simulation.interaction import InteractionRecord, P2PInteractionEngine
from simulation.mobility.config import MovementStatus
from simulation.mobility.movement_controller import MovementRecord, execute_agent_mobility
from simulation.network import build_p2p_network, update_p2p_network
from simulation.resource_exchange import ResourceExchangeProtocol, TransactionRecord


class ResourceSharingModel(mesa.Model):
    """Decentralized P2P resource sharing ABM built on Mesa 3.x."""

    def __init__(
        self,
        config: SimulationConfig | None = None,
        initial_resources_override: list[float] | None = None,
        initial_positions_override: list[tuple[int, int]] | None = None,
    ) -> None:
        self.config: SimulationConfig = config or SimulationConfig()
        self.config.validate()

        super().__init__(rng=self.config.random_seed)

        # Independent reproducible RNG streams (V1.1 streams preserved identically)
        seed_seq = np.random.SeedSequence(self.config.random_seed)
        env_seed, strategy_seed, step_seed, decision_seed = seed_seq.spawn(4)
        self._env_rng = np.random.default_rng(env_seed)
        self._strategy_rng = np.random.default_rng(strategy_seed)
        self._step_rng = np.random.default_rng(step_seed)
        decision_children = decision_seed.spawn(self.config.num_agents)
        # Separate Mobility RNG stream so V1.1 streams are never perturbed
        self._mobility_rng = np.random.default_rng(
            np.random.SeedSequence([self.config.random_seed, 99999])
        )

        self.grid = mesa.space.SingleGrid(
            width=self.config.grid_width,
            height=self.config.grid_height,
            torus=False,
        )

        self.game_engine = GameTheoryEngine(self.config.payoff_matrix)
        self.exchange_protocol = ResourceExchangeProtocol(self.config.max_transfer_amount)
        self.interaction_engine = P2PInteractionEngine(self.game_engine, self.exchange_protocol)

        self.current_step: int = 0
        self.status: SimulationStatus = SimulationStatus.INITIALIZED

        self.interaction_logs: list[InteractionRecord] = []
        self.transaction_logs: list[TransactionRecord] = []
        self.last_step_interactions: list[InteractionRecord] = []
        self.last_step_transactions: list[TransactionRecord] = []

        # V1.2 Mobility & Dynamic Network state
        self.simulation_id: str = "sim"
        self.movement_logs: list[MovementRecord] = []
        self.last_step_movements: list[MovementRecord] = []
        self.network_history: list[dict[str, Any]] = []
        self.last_added_edges: int = 0
        self.last_removed_edges: int = 0
        self._next_movement_id: int = 1

        # Create agents with exact strategy counts
        strategy_pool = self._build_strategy_pool()
        positions = self._select_initial_positions(initial_positions_override)
        resources = self._generate_initial_resources(initial_resources_override)

        self.initial_resources_snapshot: list[float] = list(resources)
        self.initial_positions_snapshot: list[tuple[int, int]] = list(positions)

        self.resource_agents: list[ResourceAgent] = []
        for idx in range(self.config.num_agents):
            agent = ResourceAgent(
                model=self,
                initial_resources=resources[idx],
                resource_threshold=self.config.resource_threshold,
                strategy_type=strategy_pool[idx],
                random_cooperation_prob=self.config.random_cooperation_prob,
                decision_rng=np.random.default_rng(decision_children[idx]),
            )
            self.grid.place_agent(agent, positions[idx])
            agent.mobility.initial_position = positions[idx]
            if self.config.mobility.mobility_enabled:
                agent.mobility.movement_status = (
                    MovementStatus.RESOURCE_SUFFICIENT
                    if agent.resources >= agent.resource_threshold
                    else MovementStatus.STATIONARY
                )
            else:
                agent.mobility.movement_status = MovementStatus.DISABLED
            self.resource_agents.append(agent)

        self.initial_total_resources: float = float(sum(a.resources for a in self.resource_agents))
        self.p2p_graph = build_p2p_network(self)
        self._record_network_snapshot(added=0, removed=0)

        # Initialize Mesa DataCollector and record Step 0
        from analytics.data_collector import create_data_collector

        self.datacollector = create_data_collector()
        self.datacollector.collect(self)

    def _build_strategy_pool(self) -> list[StrategyType]:
        counts = self.config.allocate_strategy_counts()
        pool: list[StrategyType] = []
        for strategy_type, count in counts.items():
            pool.extend([strategy_type] * count)
        indices = self._strategy_rng.permutation(len(pool))
        return [pool[int(i)] for i in indices]

    def _select_initial_positions(
        self,
        override: list[tuple[int, int]] | None,
    ) -> list[tuple[int, int]]:
        if override is not None:
            if len(override) != self.config.num_agents:
                raise ValueError("initial_positions_override length must match num_agents")
            return list(override)

        all_cells = [
            (x, y)
            for x in range(self.config.grid_width)
            for y in range(self.config.grid_height)
        ]
        chosen_indices = self._env_rng.choice(
            len(all_cells),
            size=self.config.num_agents,
            replace=False,
        )
        return [all_cells[int(i)] for i in chosen_indices]

    def _generate_initial_resources(
        self,
        override: list[float] | None,
    ) -> list[float]:
        if override is not None:
            if len(override) != self.config.num_agents:
                raise ValueError("initial_resources_override length must match num_agents")
            return [float(x) for x in override]

        values = self._env_rng.uniform(
            low=self.config.min_initial_resources,
            high=self.config.max_initial_resources,
            size=self.config.num_agents,
        )
        return [round(float(v), 2) for v in values]

    def step(self) -> None:
        """Advance the simulation by one step."""
        if self.status in (SimulationStatus.COMPLETED, SimulationStatus.STOPPED):
            return
        if self.current_step >= self.config.simulation_steps:
            self.status = SimulationStatus.COMPLETED
            return

        if self.status in (SimulationStatus.INITIALIZED, SimulationStatus.PAUSED, SimulationStatus.IDLE):
            self.status = SimulationStatus.RUNNING

        self.current_step += 1
        self.last_step_interactions = []
        self.last_step_transactions = []
        self.last_step_movements = []
        self.last_added_edges = 0
        self.last_removed_edges = 0

        # V1.2 Phase 1 & 2: Movement Phase + Dynamic Network Update (only when enabled)
        if self.config.mobility.mobility_enabled:
            self._run_movement_phase()
            self.p2p_graph, self.last_added_edges, self.last_removed_edges = update_p2p_network(
                self, self.p2p_graph
            )
            self._record_network_snapshot(self.last_added_edges, self.last_removed_edges)

        # Snapshot pre-interaction resources for accurate Search Memory refusal attribution
        pre_res = (
            {a.unique_id: a.resources for a in self.resource_agents}
            if self.config.mobility.mobility_enabled and self.config.mobility.resource_search_memory
            else {}
        )

        # V1.1 Interaction Phase (preserved identically)
        order = self._step_rng.permutation(len(self.resource_agents))
        paired_ids: set[int] = set()

        for idx in order:
            agent = self.resource_agents[int(idx)]
            if agent.unique_id in paired_ids:
                continue

            partner = agent.select_partner(paired_ids, self._step_rng)
            if partner is None:
                continue

            paired_ids.add(agent.unique_id)
            paired_ids.add(partner.unique_id)

            interaction_rec, tx_recs = self.interaction_engine.interact(
                step=self.current_step,
                agent_a=agent,
                agent_b=partner,
            )
            self.interaction_logs.append(interaction_rec)
            self.last_step_interactions.append(interaction_rec)
            self.transaction_logs.extend(tx_recs)
            self.last_step_transactions.extend(tx_recs)

        if self.config.mobility.mobility_enabled:
            self._run_post_interaction_phase(pre_res)

        self.datacollector.collect(self)

        if self.current_step >= self.config.simulation_steps:
            self.status = SimulationStatus.COMPLETED

    def _allocate_movement_id(self) -> int:
        mid = self._next_movement_id
        self._next_movement_id += 1
        return mid

    def _record_network_snapshot(self, added: int, removed: int) -> None:
        edge_count = self.p2p_graph.number_of_edges()
        n = len(self.resource_agents)
        avg_deg = (2.0 * edge_count / n) if n > 0 else 0.0
        density = (2.0 * edge_count / (n * (n - 1))) if n > 1 else 0.0
        isolated = sum(1 for _, deg in self.p2p_graph.degree() if deg == 0)
        self.network_history.append(
            {
                "step": self.current_step,
                "edge_count": edge_count,
                "added_edges": added,
                "removed_edges": removed,
                "average_degree": avg_deg,
                "density": density,
                "isolated_count": isolated,
                "isolated_rate": (isolated / n * 100.0) if n > 0 else 0.0,
            }
        )

    def _run_movement_phase(self) -> None:
        order = self._mobility_rng.permutation(len(self.resource_agents))
        for idx in order:
            agent = self.resource_agents[int(idx)]
            rec = execute_agent_mobility(
                agent=agent,
                model=self,
                mobility_rng=self._mobility_rng,
                simulation_id=self.simulation_id,
                allocate_movement_id=self._allocate_movement_id,
            )
            if rec is not None:
                self.movement_logs.append(rec)
                self.last_step_movements.append(rec)

    def _run_post_interaction_phase(self, pre_res: dict[int, float]) -> None:
        mob_cfg = self.config.mobility
        if mob_cfg.resource_search_memory and pre_res:
            tx_pairs = {
                (tx.donor_id, tx.receiver_id)
                for tx in self.last_step_transactions
                if tx.status == TransactionStatus.SUCCESS
            }
            for rec in self.last_step_interactions:
                a = self.get_agent_by_id(rec.agent_a_id)
                b = self.get_agent_by_id(rec.agent_b_id)
                if a is None or b is None:
                    continue
                # Check if A was deficient and B had surplus before interaction
                if pre_res[a.unique_id] < a.resource_threshold and pre_res[b.unique_id] > b.resource_threshold:
                    if (b.unique_id, a.unique_id) in tx_pairs:
                        a.mobility.search_memory.record_success(b.unique_id, self.current_step)
                        if a.mobility.first_transfer_step is None:
                            a.mobility.first_transfer_step = self.current_step
                    elif rec.action_b == Action.DEFECT:
                        a.mobility.search_memory.record_refusal(
                            b.unique_id,
                            self.current_step,
                            mob_cfg.failed_request_limit,
                            mob_cfg.target_cooldown_steps,
                        )
                # Check if B was deficient and A had surplus before interaction
                if pre_res[b.unique_id] < b.resource_threshold and pre_res[a.unique_id] > a.resource_threshold:
                    if (a.unique_id, b.unique_id) in tx_pairs:
                        b.mobility.search_memory.record_success(a.unique_id, self.current_step)
                        if b.mobility.first_transfer_step is None:
                            b.mobility.first_transfer_step = self.current_step
                    elif rec.action_a == Action.DEFECT:
                        b.mobility.search_memory.record_refusal(
                            a.unique_id,
                            self.current_step,
                            mob_cfg.failed_request_limit,
                            mob_cfg.target_cooldown_steps,
                        )

        # Track first transfer even when search_memory is off
        for tx in self.last_step_transactions:
            if tx.status == TransactionStatus.SUCCESS:
                recv = self.get_agent_by_id(tx.receiver_id)
                if recv is not None and recv.mobility.first_transfer_step is None:
                    recv.mobility.first_transfer_step = self.current_step

        # Clear plans for agents that have reached sufficiency
        for agent in self.resource_agents:
            if agent.resources >= agent.resource_threshold:
                if agent.mobility.search_start_step is not None and agent.mobility.sufficiency_step is None:
                    agent.mobility.sufficiency_step = self.current_step
                    agent.mobility.completed_search_count += 1
                    agent.mobility.successful_search_count += 1
                agent.mobility.clear_plan()
                agent.mobility.movement_status = MovementStatus.RESOURCE_SUFFICIENT

    def run(self, steps: int | None = None) -> None:
        """Run the simulation for a given number of steps or until completion."""
        target_steps = steps if steps is not None else self.config.simulation_steps
        for _ in range(target_steps):
            if self.status in (SimulationStatus.COMPLETED, SimulationStatus.STOPPED):
                break
            self.step()

    def stop(self) -> None:
        """Stop the simulation manually."""
        self.status = SimulationStatus.STOPPED

    def verify_resource_conservation(self, tol: float = 1e-6) -> bool:
        """Verify that total system resources match initial total resources."""
        current_total = sum(a.resources for a in self.resource_agents)
        return abs(current_total - self.initial_total_resources) <= tol

    def get_agent_by_id(self, agent_id: int) -> ResourceAgent | None:
        """Look up a ResourceAgent by its unique_id."""
        for agent in self.resource_agents:
            if agent.unique_id == agent_id:
                return agent
        return None
