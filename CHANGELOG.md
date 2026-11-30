# Changelog

## V1.2.0 – A* Pathfinding & Dynamic Resource Seeking
- **Local Observation**: Added `ObservationSnapshot` and `LocalMap` (`EMPTY`, `OCCUPIED`, `SELF`, `UNKNOWN`) restricted strictly to `observation_radius` (`Manhattan` / `Chebyshev`).
- **Multi-Goal A* Pathfinding**: Implemented `run_multi_goal_astar` using `heapq` priority queue, `g(n) + h(n)` evaluation, admissible heuristics, and real `g/h/f` trace inspection.
- **Target Selection & Repeated A***: Added surplus-over-distance scoring `surplus / (path_length + 1)`, target commitment, `EVENT_DRIVEN` / `EVERY_STEP` replanning, `RANDOM_WALK` fallback, and optional independent `SearchMemory`.
- **Dynamic P2P Network**: Updated `update_p2p_network` to rebuild `G(t) = (V, E(t))` after each movement phase while preserving `Tit-for-Tat` `opponent_memory`.
- **Mobility & Network Analytics**: Added `analytics/mobility_metrics.py`, `analytics/network_metrics.py`, `analytics/movement_journal.py`, and 13 new `/api/v1` endpoints.
- **React Frontend V1.2**: Added Mobility Config panel, SVG A* Path & Observation overlays, `PathfindingInspector`, `/movements` journal page, Mobility/Network charts, and 6-scenario Mobility comparison (A–F).
- **Mobility Comparison Presets (A–F)**: Canonical preset definitions now live in `configs/mobility_scenarios.json` (`A_static`, `B_random_walk`, `C_astar_r3`, `D_astar_r5`, `E_astar_memory`, `F_astar_every_step`), loaded via `simulation.config.load_mobility_scenarios`. Added `analytics.experiment_runner.run_mobility_comparison` (same shared-seed / shared-initial-conditions fairness mechanism as the strategy presets), a `run_headless.py --mode mobility` CLI mode exporting `outputs/mobility_experiment_summary.csv`, and a `GET /api/v1/experiments/mobility-presets` endpoint. The backend adapter's mobility comparison now reads the same JSON presets (keeping its historical `mobility_*` scenario keys via each preset's `api_key`).
- **Static Mode Compatibility**: `mobility_enabled=False` by default, reproducing V1.1 100% identically.

## V1.1.0 – Frontend Migration & Vietnamese UI Redesign
- Migrated UI to React + TypeScript + Vite + Tailwind CSS + Recharts + Cytoscape.js + FastAPI + WebSocket.

## V1.0.0 – Initial Release
- Implemented Mesa 3.x ABM Engine, Iterated Prisoner's Dilemma, 4 strategies, P2P Resource Exchange, Analytics, and Solara dashboard.
