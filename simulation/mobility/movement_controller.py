"""Movement Controller orchestrating Observation, A*, Repeated A*, and Random Walk."""

from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING

import numpy as np

from simulation.mobility.config import MovementAlgorithm, MovementStatus
from simulation.mobility.exploration import choose_random_walk_step
from simulation.mobility.heuristics import Coord, grid_distance
from simulation.mobility.observation import build_observation_snapshot
from simulation.mobility.replanning import check_replanning_needed
from simulation.mobility.target_selection import select_best_target

if TYPE_CHECKING:
    from simulation.agent import ResourceAgent
    from simulation.model import ResourceSharingModel


@dataclass(frozen=True)
class MovementRecord:
    """Immutable log record for a movement or mobility decision event."""

    movement_id: int
    simulation_id: str
    step: int
    agent_id: int
    strategy: str
    resources_before: float
    previous_position: Coord
    new_position: Coord
    movement_algorithm: str
    movement_type: str
    target_agent_id: int | None
    target_resources: float | None
    path_length_before: int
    path_length_after: int
    movement_status: MovementStatus
    movement_reason: str
    replanning_trigger: str | None
    pathfinding_execution_time: float
    expanded_nodes_count: int


def execute_agent_mobility(
    agent: ResourceAgent,
    model: ResourceSharingModel,
    mobility_rng: np.random.Generator,
    simulation_id: str,
    allocate_movement_id: callable,
) -> MovementRecord | None:
    """Execute one step of local observation, planning, and movement for a single agent."""
    mob_cfg = model.config.mobility
    if not mob_cfg.mobility_enabled or agent.position is None:
        return None

    mstate = agent.mobility
    prev_pos = agent.position
    interaction_nb = model.config.neighborhood_type
    movement_nb = (
        interaction_nb
        if mob_cfg.movement_neighborhood == "same_as_interaction"
        else mob_cfg.movement_neighborhood
    )

    # 1. Check eligibility: only DEFICIENT agents move
    if agent.resources >= agent.resource_threshold:
        mstate.clear_plan()
        mstate.movement_status = MovementStatus.RESOURCE_SUFFICIENT
        return None

    # Mark search start if not active
    if mstate.search_start_step is None:
        mstate.search_start_step = model.current_step

    # 2. Local Observation
    obs = build_observation_snapshot(
        observer=agent,
        grid=model.grid,
        neighborhood_type=interaction_nb,
        observation_radius=mob_cfg.observation_radius,
        step=model.current_step,
    )
    mstate.local_observation = obs
    for oa in obs.observed_agents:
        mstate.encountered_agents.add(oa.agent_id)

    # 3. Pure RANDOM_WALK mode (for comparison experiments)
    if mob_cfg.movement_algorithm == MovementAlgorithm.RANDOM_WALK:
        next_pos = choose_random_walk_step(obs, movement_nb, mobility_rng)
        if next_pos is not None and model.grid.is_cell_empty(next_pos):
            model.grid.move_agent(agent, next_pos)
            dist = grid_distance(prev_pos, next_pos, movement_nb)
            mstate.movement_count += 1
            mstate.total_distance_traveled += dist
            mstate.last_movement_step = model.current_step
            mstate.movement_status = MovementStatus.EXPLORING
            rec = MovementRecord(
                movement_id=allocate_movement_id(),
                simulation_id=simulation_id,
                step=model.current_step,
                agent_id=agent.unique_id,
                strategy=agent.strategy_type.value,
                resources_before=agent.resources,
                previous_position=prev_pos,
                new_position=next_pos,
                movement_algorithm=mob_cfg.movement_algorithm.value,
                movement_type="exploration",
                target_agent_id=None,
                target_resources=None,
                path_length_before=0,
                path_length_after=0,
                movement_status=MovementStatus.EXPLORING,
                movement_reason="random_walk_mode",
                replanning_trigger=None,
                pathfinding_execution_time=0.0,
                expanded_nodes_count=0,
            )
            mstate.movement_history.append(rec.__dict__)
            return rec
        mstate.movement_status = MovementStatus.PATH_BLOCKED
        return None

    # 4. A* + Repeated A* Mode
    needs_replan, trigger, observed_target = check_replanning_needed(
        state=mstate,
        observation=obs,
        replanning_mode=mob_cfg.replanning_mode,
        interaction_radius=model.config.neighborhood_radius,
        interaction_neighborhood=interaction_nb,
        current_step=model.current_step,
        use_search_memory=mob_cfg.resource_search_memory,
    )

    path_len_before = len(mstate.remaining_path)
    exec_time = 0.0
    expanded_count = 0

    if needs_replan:
        had_previous_target = mstate.target_agent_id is not None
        best, astar_runs, total_exp, total_dur, failed_runs = select_best_target(
            observation=obs,
            interaction_radius=model.config.neighborhood_radius,
            interaction_neighborhood=interaction_nb,
            movement_neighborhood=movement_nb,
            orthogonal_cost=mob_cfg.orthogonal_movement_cost,
            diagonal_cost=mob_cfg.diagonal_movement_cost,
            current_step=model.current_step,
            search_memory=mstate.search_memory,
            use_search_memory=mob_cfg.resource_search_memory,
            record_trace=mob_cfg.record_astar_trace,
        )
        mstate.pathfinding_count += astar_runs
        mstate.failed_pathfinding_count += failed_runs
        mstate.successful_pathfinding_count += max(0, astar_runs - failed_runs)
        mstate.total_expanded_nodes += total_exp
        mstate.expanded_nodes_count = total_exp
        mstate.total_pathfinding_duration += total_dur
        mstate.last_pathfinding_duration = total_dur
        exec_time = total_dur
        expanded_count = total_exp

        if had_previous_target and trigger != "no_target":
            mstate.replan_count += 1
            mstate.last_replan_reason = trigger

        if best is not None:
            res = best.path_result
            mstate.target_agent_id = best.target.agent_id
            mstate.target_position = best.target.position
            mstate.target_resources_at_plan = best.target.resources
            mstate.planned_path = list(res.path)
            mstate.remaining_path = list(res.path[1:])  # exclude start
            mstate.path_cost = res.path_cost
            mstate.path_length = res.path_length
            mstate.last_planning_step = model.current_step
            mstate.last_astar_result = res
            observed_target = best.target
            mstate.movement_status = MovementStatus.PATH_PLANNED
        else:
            mstate.clear_plan()
            mstate.movement_status = (
                MovementStatus.NO_VALID_PATH if astar_runs > 0 else MovementStatus.NO_VALID_TARGET
            )
    else:
        if observed_target is not None:
            mstate.target_position = observed_target.position
            mstate.target_resources_at_plan = observed_target.resources

    # 5. Check if already in interaction range of target
    if (
        observed_target is not None
        and grid_distance(prev_pos, observed_target.position, interaction_nb)
        <= model.config.neighborhood_radius
    ):
        mstate.movement_status = MovementStatus.WAITING_FOR_INTERACTION
        mstate.target_reached_count += 1
        return None

    # 6. Execute up to movement_speed steps along remaining_path
    if mstate.remaining_path:
        steps_taken = 0
        curr_pos = prev_pos
        while steps_taken < mob_cfg.movement_speed and mstate.remaining_path:
            next_pos = mstate.remaining_path[0]
            if not model.grid.is_cell_empty(next_pos):
                mstate.movement_status = MovementStatus.PATH_BLOCKED
                break
            model.grid.move_agent(agent, next_pos)
            mstate.remaining_path.pop(0)
            curr_pos = next_pos
            steps_taken += 1

        if curr_pos != prev_pos:
            dist = grid_distance(prev_pos, curr_pos, movement_nb)
            mstate.movement_count += 1
            mstate.total_distance_traveled += dist
            mstate.last_movement_step = model.current_step

            reached_now = (
                observed_target is not None
                and grid_distance(curr_pos, observed_target.position, interaction_nb)
                <= model.config.neighborhood_radius
            )
            if reached_now:
                mstate.movement_status = MovementStatus.IN_INTERACTION_RANGE
                mstate.target_reached_count += 1
            else:
                mstate.movement_status = MovementStatus.MOVING_TO_TARGET

            rec = MovementRecord(
                movement_id=allocate_movement_id(),
                simulation_id=simulation_id,
                step=model.current_step,
                agent_id=agent.unique_id,
                strategy=agent.strategy_type.value,
                resources_before=agent.resources,
                previous_position=prev_pos,
                new_position=curr_pos,
                movement_algorithm=mob_cfg.movement_algorithm.value,
                movement_type="target_seeking",
                target_agent_id=mstate.target_agent_id,
                target_resources=mstate.target_resources_at_plan,
                path_length_before=path_len_before,
                path_length_after=len(mstate.remaining_path),
                movement_status=mstate.movement_status,
                movement_reason="astar_step",
                replanning_trigger=trigger if needs_replan else None,
                pathfinding_execution_time=exec_time,
                expanded_nodes_count=expanded_count,
            )
            mstate.movement_history.append(rec.__dict__)
            return rec
        return None

    # 7. Fallback: Random Walk Exploration when no target/path
    if mob_cfg.exploration_enabled:
        next_pos = choose_random_walk_step(obs, movement_nb, mobility_rng)
        if next_pos is not None and model.grid.is_cell_empty(next_pos):
            model.grid.move_agent(agent, next_pos)
            dist = grid_distance(prev_pos, next_pos, movement_nb)
            mstate.movement_count += 1
            mstate.total_distance_traveled += dist
            mstate.last_movement_step = model.current_step
            mstate.movement_status = MovementStatus.EXPLORING
            rec = MovementRecord(
                movement_id=allocate_movement_id(),
                simulation_id=simulation_id,
                step=model.current_step,
                agent_id=agent.unique_id,
                strategy=agent.strategy_type.value,
                resources_before=agent.resources,
                previous_position=prev_pos,
                new_position=next_pos,
                movement_algorithm=mob_cfg.movement_algorithm.value,
                movement_type="exploration",
                target_agent_id=None,
                target_resources=None,
                path_length_before=path_len_before,
                path_length_after=0,
                movement_status=MovementStatus.EXPLORING,
                movement_reason="exploration_fallback",
                replanning_trigger=trigger if needs_replan else None,
                pathfinding_execution_time=exec_time,
                expanded_nodes_count=expanded_count,
            )
            mstate.movement_history.append(rec.__dict__)
            return rec

    mstate.movement_status = MovementStatus.STATIONARY
    return None
