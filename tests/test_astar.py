"""Unit and optimality tests for V1.2 Multi-Goal A* Pathfinding."""

from collections import deque

from simulation.mobility.astar import compute_valid_goal_cells, run_multi_goal_astar
from simulation.mobility.config import CellState
from simulation.mobility.observation import ObservationSnapshot, ObservedAgent


def _make_obs(
    start: tuple[int, int],
    width: int,
    height: int,
    occupied: set[tuple[int, int]],
    target_pos: tuple[int, int],
    neighborhood: str = "moore",
    obs_radius: int = 10,
) -> tuple[ObservationSnapshot, ObservedAgent]:
    all_cells = {(x, y) for x in range(width) for y in range(height)}
    empty = all_cells - occupied - {start}
    local_map = {}
    for c in all_cells:
        if c == start:
            local_map[c] = CellState.SELF
        elif c in occupied:
            local_map[c] = CellState.OCCUPIED
        else:
            local_map[c] = CellState.EMPTY

    target = ObservedAgent(agent_id=99, position=target_pos, resources=90.0, resource_threshold=50.0)
    obs = ObservationSnapshot(
        observer_id=1,
        observer_position=start,
        observation_radius=obs_radius,
        grid_width=width,
        grid_height=height,
        neighborhood_type=neighborhood,
        observed_cells=frozenset(all_cells),
        observed_agents=(target,),
        occupied_cells=frozenset(occupied),
        empty_cells=frozenset(empty),
        local_map=local_map,
        observation_step=1,
    )
    return obs, target


def _bfs_shortest_length(
    start: tuple[int, int],
    goals: set[tuple[int, int]],
    empty: set[tuple[int, int]],
    moore: bool,
) -> int | None:
    if start in goals:
        return 0
    q = deque([(start, 0)])
    seen = {start}
    deltas = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    if moore:
        deltas.extend([(1, 1), (1, -1), (-1, 1), (-1, -1)])
    while q:
        pos, dist = q.popleft()
        for dx, dy in deltas:
            nxt = (pos[0] + dx, pos[1] + dy)
            if nxt in seen or nxt not in empty:
                continue
            if nxt in goals:
                return dist + 1
            seen.add(nxt)
            q.append((nxt, dist + 1))
    return None


def test_astar_optimality_with_obstacles_moore_and_von_neumann() -> None:
    occupied = {(2, 0), (2, 1), (2, 2), (2, 3), (4, 4)}
    for nb in ("moore", "von_neumann"):
        obs, target = _make_obs((0, 0), 6, 6, occupied, (4, 4), neighborhood=nb)
        goals = compute_valid_goal_cells(obs, target, interaction_radius=1, interaction_neighborhood=nb)
        res = run_multi_goal_astar(obs, goals, movement_neighborhood=nb)
        bfs_len = _bfs_shortest_length((0, 0), set(goals), set(obs.empty_cells), moore=(nb == "moore"))

        assert res.success is True
        assert bfs_len is not None
        assert res.path_length == bfs_len
        assert res.path[0] == (0, 0)
        assert res.path[-1] in goals
        for c in res.path[1:]:
            assert c not in occupied
            assert c != (4, 4)


def test_astar_start_already_in_goal_and_unreachable_target() -> None:
    # Start adjacent to target -> path_length 0
    obs, target = _make_obs((3, 3), 6, 6, {(4, 4)}, (4, 4), neighborhood="moore")
    goals = compute_valid_goal_cells(obs, target, 1, "moore")
    res = run_multi_goal_astar(obs, goals, movement_neighborhood="moore")
    assert res.success is True
    assert res.path_length == 0
    assert res.path == [(3, 3)]

    # Target completely walled off
    wall = {(3, 3), (3, 4), (3, 5), (4, 3), (4, 5), (5, 3), (5, 4), (5, 5), (4, 4)}
    obs2, target2 = _make_obs((0, 0), 6, 6, wall, (4, 4), neighborhood="moore")
    goals2 = compute_valid_goal_cells(obs2, target2, 1, "moore")
    res2 = run_multi_goal_astar(obs2, goals2, movement_neighborhood="moore")
    assert res2.success is False
    assert res2.path == []
