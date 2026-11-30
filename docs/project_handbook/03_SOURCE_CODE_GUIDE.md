# Chương 03: Bản đồ Mã nguồn & Tham chiếu Chi tiết (Source Code Guide)

## 1. Cấu trúc thư mục thực tế
- `simulation/`: Lõi Mesa ABM, cấu hình, lý thuyết trò chơi, chiến lược, trao đổi tài nguyên, mạng P2P và `mobility/`.
- `analytics/`: Thu thập dữ liệu (`DataCollector`), chỉ số nghiên cứu, chạy thí nghiệm hàng loạt, so sánh và xuất CSV/JSON.
- `backend/`: Máy chủ FastAPI, schemas Pydantic, `SimulationAdapter`, WebSocket manager và kiểm thử API.
- `frontend/`: Ứng dụng React + TypeScript + Vite + Tailwind CSS + Recharts + Cytoscape.js.
- `configs/`: Tham số mặc định (`default.json`) và 6 kịch bản mẫu (`scenarios.json`).
- `tests/`: Bộ kiểm thử Pytest cho lõi mô phỏng (13 file test).
- `visualization/` & `app.py`: Giao diện Solara V1.0 (giữ nguyên làm phương án dự phòng).
- `docs/`: Tài liệu kiến trúc, phương pháp và `docs/project_handbook/`.

## 2. Bảng Tham chiếu Mã nguồn (Source Code Reference)

| File Path | Mục đích | Class / Function chính | Được gọi bởi | Gọi tới |
|---|---|---|---|---|
| `simulation/config.py` | Cấu hình, enum & kiểm tra hợp lệ | `SimulationConfig`, `PayoffMatrixConfig`, `ConfigValidationError` | `model.py`, `adapter` | `mobility/config.py` |
| `simulation/agent.py` | Tác tử tự trị & bộ nhớ đối tác | `ResourceAgent`, `decide_action()`, `record_interaction()` | `model.py`, `interaction.py` | `strategies.py`, `mobility/state.py` |
| `simulation/game_theory.py` | Ma trận lợi ích IPD | `GameTheoryEngine.evaluate()`, `PayoffResult` | `interaction.py`, `model.py` | `config.py` |
| `simulation/strategies.py` | 4 chiến lược quyết định | `AlwaysCooperateStrategy`, `AlwaysDefectStrategy`, `TitForTatStrategy`, `RandomStrategy` | `agent.py` | `config.py` |
| `simulation/resource_exchange.py` | Giao thức chuyển tài nguyên P2P | `ResourceExchangeProtocol.execute_pair_exchange()`, `TransactionRecord` | `interaction.py`, `model.py` | `agent.py`, `config.py` |
| `simulation/interaction.py` | Điều phối tương tác cặp đôi đồng thời | `P2PInteractionEngine.interact()`, `InteractionRecord` | `model.py` | `game_theory.py`, `resource_exchange.py` |
| `simulation/network.py` | Xây dựng & cập nhật đồ thị P2P NetworkX | `build_p2p_network()`, `update_p2p_network()` | `model.py` | `networkx` |
| `simulation/model.py` | Vòng đời mô phỏng Mesa 4 pha | `ResourceSharingModel.step()`, `run()`, `verify_resource_conservation()` | `adapter`, `experiment_runner.py` | `agent.py`, `mobility/*`, `analytics` |
| `simulation/mobility/observation.py` | Quan sát cục bộ theo bán kính | `ObservationSnapshot`, `ObservedAgent`, `build_observation_snapshot()` | `movement_controller.py` | `heuristics.py` |
| `simulation/mobility/astar.py` | Tìm đường Multi-Goal A* | `run_multi_goal_astar()`, `compute_valid_goal_cells()`, `PathfindingResult` | `target_selection.py` | `heuristics.py`, `heapq` |
| `simulation/mobility/target_selection.py` | Chấm điểm & chọn mục tiêu dư thừa | `select_best_target()`, `TargetCandidateResult` | `movement_controller.py` | `astar.py`, `search_memory.py` |
| `simulation/mobility/replanning.py` | Kiểm tra 8 điều kiện lập lại kế hoạch | `check_replanning_needed()` | `movement_controller.py` | `heuristics.py`, `state.py` |
| `simulation/mobility/movement_controller.py` | Thực thi di chuyển tuần tự & ghi log | `execute_agent_mobility()`, `MovementRecord` | `model.py` | `observation.py`, `target_selection.py`, `replanning.py`, `exploration.py` |
| `analytics/metrics.py` | Chỉ số hệ thống, tác tử, chiến lược | `compute_gini_coefficient()`, `compute_system_metrics()`, `compute_strategy_metrics()` | `data_collector.py`, `adapter` | `numpy` |
| `analytics/mobility_metrics.py` | Chỉ số di chuyển & tìm kiếm | `compute_mobility_metrics()` | `data_collector.py`, `adapter` | `mobility/config.py` |
| `analytics/network_metrics.py` | Chỉ số mạng P2P động | `compute_dynamic_network_metrics()` | `data_collector.py`, `adapter` | `networkx` |
| `analytics/experiment_runner.py` | Chạy đơn & Batch Experiment | `run_single_experiment()`, `run_batch_experiment()`, `run_preset_comparison()` | `adapter`, `run_headless.py` | `model.py`, `metrics.py` |
| `backend/adapters/simulation_adapter.py` | Adapter đa luồng (`RLock`) cho API/WS | `SimulationAdapter`, `get_snapshot()`, `start()`, `run_mobility_comparison()` | `v1.py`, `main.py` | `simulation/*`, `analytics/*`, `ws_manager` |
| `backend/api/v1.py` | 35+ REST endpoints `/api/v1` | FastAPI `router` | `main.py` | `simulation_adapter.py`, `schemas` |
| `frontend/src/stores/simulationStore.tsx` | State React & WebSocket auto-reconnect | `SimulationProvider`, `useSimulation()` | `App.tsx`, all pages | `services/api.ts`, `/ws/simulation` |
