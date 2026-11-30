# Chương 15: Tài liệu Backend & API (FastAPI + WebSocket)

Tham chiếu: `backend/main.py`, `backend/api/v1.py`, `backend/schemas/simulation.py`, `backend/adapters/simulation_adapter.py`, `backend/websocket/manager.py`.

## 1. Danh mục Endpoint REST `/api/v1`

| Nhóm | Method | Endpoint | Mục đích | Handler |
|---|---|---|---|---|
| **System** | `GET` | `/api/v1/health` | Kiểm tra trạng thái sống (`ok`, `1.1.0`, `mesa`) | `health_check` |
| **System** | `GET` | `/api/v1/system/info` | Thông tin phiên bản & trạng thái mô phỏng | `system_info` |
| **Simulation** | `GET` | `/api/v1/simulation/status` | `simulation_id`, `status`, `step`, `active_agents`, `resource_conserved` | `get_simulation_status` |
| **Simulation** | `GET` | `/api/v1/simulation/config` | Cấu hình đang chạy | `get_simulation_config` |
| **Simulation** | `GET` | `/api/v1/simulation/default-config` | Cấu hình mặc định từ `configs/default.json` | `get_default_config` |
| **Simulation** | `GET` | `/api/v1/simulation/state` | Snapshot đầy đủ hiện tại | `get_simulation_state` |
| **Simulation** | `POST` | `/api/v1/simulation/initialize` | Xác thực Pydantic + `SimulationConfig.validate()` & khởi tạo mới (`422` nếu lỗi) | `initialize_simulation` |
| **Simulation** | `POST` | `/api/v1/simulation/start` | Khởi chạy vòng lặp nền (idempotent) | `start_simulation` |
| **Simulation** | `POST` | `/api/v1/simulation/pause` | Tạm dừng vòng lặp nền | `pause_simulation` |
| **Simulation** | `POST` | `/api/v1/simulation/resume` | Tiếp tục từ trạng thái `paused` | `resume_simulation` |
| **Simulation** | `POST` | `/api/v1/simulation/step` | Chạy đúng 1 bước mô phỏng | `step_simulation` |
| **Simulation** | `POST` | `/api/v1/simulation/stop` | Dừng hẳn phiên mô phỏng | `stop_simulation` |
| **Simulation** | `POST` | `/api/v1/simulation/reset` | Đặt lại về Step 0 với cấu hình hiện tại | `reset_simulation` |
| **Simulation** | `POST` | `/api/v1/simulation/speed` | Cập nhật `speed_ms` (`20..2000`) | `update_simulation_speed` |
| **Agents** | `GET` | `/api/v1/agents` | Danh sách toàn bộ tác tử | `list_agents` |
| **Agents** | `GET` | `/api/v1/agents/{agent_id}` | Chi tiết tác tử, lân cận, bộ nhớ, lịch sử (`404` nếu không tồn tại) | `get_agent` |
| **Agents** | `GET` | `/api/v1/agents/{agent_id}/neighbors` | Danh sách lân cận hiện tại | `get_agent_neighbors` |
| **Agents** | `GET` | `/api/v1/agents/{agent_id}/history` | Lịch sử tương tác & giao dịch của tác tử | `get_agent_history` |
| **Mobility** | `GET` | `/api/v1/mobility/status` | Trạng thái cấu hình Mobility | `get_mobility_status` |
| **Mobility** | `GET` | `/api/v1/mobility/metrics` | Chỉ số di chuyển & tìm kiếm | `get_mobility_metrics` |
| **Mobility** | `GET` | `/api/v1/mobility/history` | Chuỗi thời gian metrics (bao gồm Mobility/Network) | `get_mobility_history` |
| **Mobility** | `GET` | `/api/v1/agents/{agent_id}/mobility` | Trạng thái `MobilityState` chi tiết | `get_agent_mobility` |
| **Mobility** | `GET` | `/api/v1/agents/{agent_id}/observation` | `ObservationSnapshot` gần nhất | `get_agent_observation` |
| **Mobility** | `GET` | `/api/v1/agents/{agent_id}/path` | Đường đi A* & trace `g/h/f` thực tế | `get_agent_path` |
| **Mobility** | `GET` | `/api/v1/agents/{agent_id}/movements` | Nhật ký di chuyển riêng của tác tử | `get_agent_movements` |
| **Mobility** | `GET` | `/api/v1/agents/{agent_id}/search-memory` | Bộ nhớ tìm kiếm tài nguyên | `get_agent_search_memory` |
| **Network** | `GET` | `/api/v1/network` | Đồ thị P2P `nodes` & `edges` hiện tại | `get_network` |
| **Network** | `GET` | `/api/v1/network/history` | Lịch sử `edge_count`, `added_edges`, `removed_edges`, `density` | `get_network_history` |
| **Game Theory** | `GET` | `/api/v1/game-theory/payoff-matrix` | Ma trận `T, R, P, S` | `get_payoff_matrix` |
| **Game Theory** | `GET` | `/api/v1/game-theory/strategies` | Tỷ lệ 4 chiến lược | `get_strategies` |
| **Game Theory** | `GET` | `/api/v1/game-theory/latest-interaction` | Tương tác gần nhất | `get_latest_interaction` |
| **Analytics** | `GET` | `/api/v1/metrics/current` | Chỉ số hệ thống hiện tại | `get_current_metrics` |
| **Analytics** | `GET` | `/api/v1/metrics/history` | Chuỗi thời gian chỉ số hệ thống | `get_metrics_history` |
| **Analytics** | `GET` | `/api/v1/metrics/strategies` | Tổng hợp theo 4 chiến lược | `get_strategy_metrics` |
| **Journals** | `GET` | `/api/v1/interactions` | Lọc & phân trang nhật ký tương tác | `get_interactions` |
| **Journals** | `GET` | `/api/v1/transactions` | Lọc & phân trang nhật ký trao đổi | `get_transactions` |
| **Journals** | `GET` | `/api/v1/movements` | Lọc & phân trang nhật ký di chuyển | `get_movements` |
| **Journals** | `GET` | `/api/v1/movements/{movement_id}` | Chi tiết một sự kiện di chuyển | `get_movement_detail` |
| **Experiments** | `GET` | `/api/v1/experiments` | Danh sách runs & batches | `list_experiments` |
| **Experiments** | `GET` | `/api/v1/experiments/presets` | 6 kịch bản mẫu | `get_experiment_presets` |
| **Experiments** | `POST` | `/api/v1/experiments/run` | Chạy 1 thí nghiệm độc lập | `run_experiment` |
| **Experiments** | `POST` | `/api/v1/experiments/batch` | Chạy nhiều seed | `run_batch` |
| **Experiments** | `POST` | `/api/v1/experiments/run-presets` | Chạy đối chứng 6 kịch bản chiến lược | `run_all_presets` |
| **Experiments** | `POST` | `/api/v1/experiments/run-mobility-comparison` | Chạy đối chứng 6 kịch bản Di chuyển A–F | `run_mobility_comparison_endpoint` |
| **Experiments** | `POST` | `/api/v1/experiments/compare` | Thống kê `mean, std, min, max` | `compare_experiments` |
| **Export** | `GET` | `/api/v1/export/{metrics\|agents\|interactions\|transactions\|movements\|config}` | Tải về CSV (`utf-8-sig`) hoặc JSON | `export_*` |

## 2. WebSocket `/ws/simulation`
- Khi kết nối/kết nối lại: server gửi ngay `{"type": "snapshot", "simulation_id": "...", "step": N, "data": ...}` mà **không** chạy thêm bước mô phỏng.
- Sau mỗi bước hoàn thành: `SimulationAdapter` phát `{"type": "step" | "completed", "simulation_id": ..., "step": ..., "data": ...}` với snapshot nhất quán.
