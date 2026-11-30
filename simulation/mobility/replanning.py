"""Module 3: Repeated A* Event-Driven & Every-Step Replanning Validation."""

from __future__ import annotations

from simulation.mobility.config import CellState, ReplanningMode
from simulation.mobility.heuristics import grid_distance
from simulation.mobility.observation import ObservationSnapshot, ObservedAgent
from simulation.mobility.state import MobilityState


def check_replanning_needed(
    state: MobilityState,
    observation: ObservationSnapshot,
    replanning_mode: ReplanningMode,
    interaction_radius: int,
    interaction_neighborhood: str,
    current_step: int,
    use_search_memory: bool,
) -> tuple[bool, str | None, ObservedAgent | None]:
    """Determine if the agent must replan its target or A* path.

    Returns:
        (needs_replan, trigger_reason, current_observed_target)
    """
    if state.target_agent_id is None:
        return True, "no_target", None

    if use_search_memory and state.search_memory.is_avoided(state.target_agent_id, current_step):
        return True, "target_avoided", None

    observed_map = {a.agent_id: a for a in observation.observed_agents}
    target = observed_map.get(state.target_agent_id)
    if target is None:
        return True, "target_out_of_observation", None

    if target.surplus <= 0.0:
        return True, "target_no_surplus", target

    if replanning_mode == ReplanningMode.EVERY_STEP:
        return True, "every_step_mode", target

    # Already in interaction range of target
    if (
        grid_distance(observation.observer_position, target.position, interaction_neighborhood)
        <= interaction_radius
    ):
        return False, None, target

    if not state.remaining_path:
        return True, "empty_remaining_path", target

    next_cell = state.remaining_path[0]
    if observation.get_cell_state(next_cell) != CellState.EMPTY:
        return True, "next_cell_blocked", target

    goal_cell = state.remaining_path[-1]
    if (
        grid_distance(goal_cell, target.position, interaction_neighborhood) > interaction_radius
        or goal_cell == target.position
    ):
        return True, "goal_invalidated", target

    if goal_cell != observation.observer_position and observation.get_cell_state(goal_cell) != CellState.EMPTY:
        return True, "goal_occupied", target

    return False, None, target
