# CẨM NANG TOÀN DIỆN DỰ ÁN: MÔ PHỎNG CHIA SẺ TÀI NGUYÊN PHI TẬP TRUNG (V1.2)

> Tài liệu tổng hợp đầy đủ từ mã nguồn thực tế (commit 3acbaf4).

## Mục lục Tổng hợp

- [Chương 00: Tổng quan Dự án (Project Overview)](00_PROJECT_OVERVIEW.md)
- [Chương 01: Kiểm toán Phiên bản & Trạng thái Chức năng (Version & Feature Audit)](01_VERSION_AND_FEATURE_AUDIT.md)
- [Chương 02: Kiến trúc Hệ thống Toàn diện (System Architecture)](02_SYSTEM_ARCHITECTURE.md)
- [Chương 03: Bản đồ Mã nguồn & Tham chiếu Chi tiết (Source Code Guide)](03_SOURCE_CODE_GUIDE.md)
- [Chương 04: Phân tích Công nghệ Sử dụng (Technology Stack)](04_TECHNOLOGY_STACK.md)
- [Chương 05: Lý thuyết Mô hình Đa Tác tử (Agent-Based Modeling)](05_AGENT_BASED_MODELING.md)
- [Chương 06: Cấu trúc Tác tử & Môi trường Lưới (Agent & Environment)](06_AGENT_AND_ENVIRONMENT.md)
- [Chương 07: Lý thuyết Trò chơi & Động cơ Chiến lược (Game Theory & Strategies)](07_GAME_THEORY_AND_STRATEGIES.md)
- [Chương 08: Giao thức Trao đổi Tài nguyên P2P (Resource Exchange)](08_RESOURCE_EXCHANGE.md)
- [Chương 09: Quan sát Cục bộ (Local Observation – V1.2)](09_LOCAL_OBSERVATION.md)
- [Chương 10: Thuật toán Tìm đường A* Đa đích (Multi-Goal A* Pathfinding)](10_A_STAR_PATHFINDING.md)
- [Chương 11: Lựa chọn Mục tiêu Tài nguyên (Target Selection)](11_TARGET_SELECTION.md)
- [Chương 12: Repeated A*, Random Walk & Search Memory](12_REPEATED_A_STAR.md)
- [Chương 13: Mạng Tương tác Ngang hàng P2P Động (Dynamic P2P Network)](13_DYNAMIC_P2P_NETWORK.md)
- [Chương 14: Vòng đời Mô phỏng & Luồng Dữ liệu Đầu cuối (Simulation Workflow)](14_SIMULATION_WORKFLOW.md)
- [Chương 15: Tài liệu Backend & API (FastAPI + WebSocket)](15_BACKEND_AND_API.md)
- [Chương 16: Kiến trúc Frontend (React + TypeScript)](16_FRONTEND_ARCHITECTURE.md)
- [Chương 17: Danh mục Kiểm kê Chức năng Hệ thống (Feature Inventory)](17_COMPLETE_FEATURE_INVENTORY.md)
- [Chương 18: Hướng dẫn Chi tiết Giao diện Người dùng (UI Guide)](18_USER_INTERFACE_GUIDE.md)
- [Chương 19: Từ điển Tham số Cấu hình (Configuration Dictionary)](19_CONFIGURATION_DICTIONARY.md)
- [Chương 20: Tổng hợp Công thức Toán học (Mathematical Formulas)](20_MATHEMATICAL_FORMULAS.md)
- [Chương 21: Từ điển Chỉ số Nghiên cứu (Metrics Dictionary)](21_METRICS_DICTIONARY.md)
- [Chương 22: Hướng dẫn Đọc và Diễn giải Biểu đồ (Chart Interpretation)](22_CHART_INTERPRETATION.md)
- [Chương 23: Hướng dẫn Đọc Nhật ký & A* Trace (Journal Interpretation)](23_JOURNAL_INTERPRETATION.md)
- [Chương 24: Nghiên cứu Điển hình Tác tử (Agent Case Studies)](24_AGENT_CASE_STUDIES.md)
- [Chương 25: Ví dụ Mô phỏng Từng bước (Worked 8-Agent Example)](25_WORKED_SIMULATION_EXAMPLE.md)
- [Chương 26: Hướng dẫn Sử dụng Hệ thống (User Manual)](26_USER_MANUAL.md)
- [Chương 27: 10 Bộ Cấu hình Khuyến nghị (Configuration Presets)](27_CONFIGURATION_PRESETS.md)
- [Chương 28: Phương pháp Thiết kế Thí nghiệm Khoa học (Experiment Methodology)](28_EXPERIMENT_METHODOLOGY.md)
- [Chương 29: Kết quả Thực nghiệm Đối chứng Thực tế (Actual Benchmark Results)](29_ACTUAL_EXPERIMENT_RESULTS.md)
- [Chương 30: Hướng dẫn Diễn giải Kết quả Mô phỏng (Result Interpretation)](30_RESULT_INTERPRETATION.md)
- [Chương 31: Phân tích Hiệu năng & Độ phức tạp (Performance Analysis)](31_PERFORMANCE_ANALYSIS.md)
- [Chương 32: Kiểm thử Phần mềm & Kiểm chứng Khoa học (Testing & Validation)](32_TESTING_AND_VALIDATION.md)
- [Chương 33: Từ điển Dữ liệu Xuất (Data Dictionary & Exports)](33_DATA_DICTIONARY.md)
- [Chương 34: Hướng dẫn Xử lý Sự cố (Troubleshooting Guide)](34_TROUBLESHOOTING.md)
- [Chương 35: Phân tích Mức độ Phi tập trung (Decentralization Analysis)](35_DECENTRALIZATION_ANALYSIS.md)
- [Chương 36: Giả định và Hạn chế của Mô hình (Limitations)](36_LIMITATIONS.md)
- [Chương 37: Hướng Phát triển Tương lai (Future Development – Chưa triển khai)](37_FUTURE_DEVELOPMENT.md)
- [Chương 38: Ứng dụng Thực tế (Real-World Applications)](38_REAL_WORLD_APPLICATIONS.md)
- [Chương 39: Hỗ trợ Viết Báo cáo & Khóa luận (Thesis Support)](39_THESIS_SUPPORT.md)
- [Chương 40: 50 Câu hỏi & Trả lời Bảo vệ Đề tài (Project Defense Q&A)](40_PROJECT_DEFENSE_QA.md)
- [Chương 41: Từ điển Thuật ngữ (Glossary)](41_GLOSSARY.md)
- [Chương 42: Tài liệu Tham khảo Học thuật (Academic References)](42_REFERENCES.md)
- [Chương 43: Tài liệu Chuyển giao Ngữ cảnh Dự án (Project Context Transfer)](43_PROJECT_CONTEXT_TRANSFER.md)

---

# Chương 00: Tổng quan Dự án (Project Overview)

## 1. Giới thiệu (Level 1 – Beginner)
- **Tên dự án**: Decentralized Resource Sharing Simulation (*Mô phỏng chia sẻ tài nguyên phi tập trung*).
- **Tên đề tài nghiên cứu**: *Agent-Based Modeling and Game Theory for Cooperation and Competition in Decentralized Resource Sharing Systems*.
- **Vấn đề cốt lõi**: Trong một mạng lưới không có máy chủ trung tâm ra lệnh "ai phải chia sẻ cho ai", liệu các cá thể tự trị (*tác tử*) có thể tự hình thành tương tác hợp tác để cân bằng tài nguyên hay không, hay hành vi ích kỷ (*Free-Riding*) sẽ chi phối?
- **Giải pháp của hệ thống**: Mô phỏng một cộng đồng các tác tử trên lưới không gian 2D, nơi mỗi tác tử sở hữu tài nguyên khác nhau, có chiến lược hành động riêng theo Lý thuyết trò chơi, trao đổi tài nguyên ngang hàng (P2P), và ở phiên bản V1.2 có thể chủ động quan sát cục bộ và tìm đường bằng thuật toán **A*** để tiếp cận nguồn tài nguyên dư thừa.

## 2. Bài toán chia sẻ tài nguyên phi tập trung (Level 2 – Technical)
- **Tác tử (`ResourceAgent`)**: Thực thể phần mềm tự trị đặt trên lưới `SingleGrid`, chỉ sử dụng thông tin cục bộ của bản thân và các tác tử trong phạm vi quan sát/tương tác.
- **Tài nguyên (`resources`)**: Đại lượng số thực không âm thuộc hệ thống đóng (tổng tài nguyên bảo toàn). So với ngưỡng `resource_threshold` (mặc định `50.0`):
  - `DEFICIENT`: `resources < threshold` (thiếu tài nguyên).
  - `SUFFICIENT`: `resources == threshold` (vừa đủ).
  - `SURPLUS`: `resources > threshold` (dư thừa, có thể chia sẻ phần vượt ngưỡng).
- **Hợp tác (`COOPERATE`) vs Không hợp tác (`DEFECT`)**: Trong mỗi lượt tương tác cặp đôi, hai tác tử quyết định độc lập. Nếu bên chia sẻ chọn `COOPERATE`, có `surplus > 0` và đối tác có `deficit > 0`, một lượng `min(surplus, deficit, max_transfer_amount)` sẽ được chuyển giao.
- **Mâu thuẫn cá nhân – cộng đồng**: Trong Thế lưỡng nan của tù nhân (Prisoner's Dilemma), `DEFECT` mang lại điểm lợi ích cá nhân cao nhất trong ngắn hạn (`T = 5 > R = 3`), nhưng nếu tất cả cùng `DEFECT`, không ai chia sẻ tài nguyên và toàn cộng đồng đều thiệt (`P = 1`).

## 3. Lịch sử tiến hóa dự án (Project Evolution)

| Phiên bản | Trọng tâm | Thành phần chính | Tham chiếu mã nguồn |
|---|---|---|---|
| **V1.0** | Lõi ABM & Lý thuyết trò chơi | Mesa 3.x, `ResourceAgent`, IPD (`T=5,R=3,P=1,S=0`), 4 chiến lược, `ResourceExchangeProtocol`, `DataCollector`, `ExperimentRunner`, giao diện dự phòng Solara | `simulation/*.py`, `analytics/*.py`, `app.py`, `visualization/*.py` |
| **V1.1** | Tách Frontend hiện đại | FastAPI REST `/api/v1`, WebSocket `/ws/simulation`, React + TypeScript + Vite + Tailwind CSS + Recharts + Cytoscape.js + SVG Grid, 100% tiếng Việt, Dark/Light Mode | `backend/*.py`, `frontend/src/**` |
| **V1.2** | Tìm đường A* & Mạng P2P động | `ObservationSnapshot`, Multi-Goal A* (`heapq`), Target Scoring, Repeated A* (`EVENT_DRIVEN` / `EVERY_STEP`), Random Walk fallback, `SearchMemory`, Dynamic P2P `G(t)`, `/movements`, `PathfindingInspector` | `simulation/mobility/*.py`, `analytics/mobility_metrics.py`, `analytics/network_metrics.py`, `analytics/movement_journal.py` |

## 4. Giá trị nghiên cứu (Level 3 – Research)
Hệ thống cho phép thực nghiệm có kiểm soát (tái lập bằng `random_seed`) về:
1. Sự hình thành tương tác hợp tác và vai trò của trí nhớ đối tác (`Tit-for-Tat`).
2. Tác động của hành vi hưởng lợi không đóng góp (`Free-Riding`) lên phân phối tài nguyên (`Gini Coefficient`, `Resource Sufficiency Rate`).
3. Hiệu quả của tìm đường cục bộ `A*` so với `Random Walk` và mô hình tĩnh (`Static Mode`) trong mạng P2P động.
*(Lưu ý: Hệ thống chỉ phân tích dữ liệu mô phỏng thực tế từ các chiến lược cố định; không suy diễn chiến lược tự tiến hóa hay học máy.)*

---

# Chương 01: Kiểm toán Phiên bản & Trạng thái Chức năng (Version & Feature Audit)

## 1. Thông tin kiểm toán Repository
- **Phiên bản thực tế**: **V1.2.0** (bao gồm đầy đủ V1.0 Core + V1.1 FastAPI/React + V1.2 Mobility/A*/Dynamic P2P).
- **Git Branch**: `main`
- **Git Commit đã phân tích**: `3acbaf4` (`feat: Decentralized Resource Sharing Simulation V1.2 (Mesa ABM, Game Theory, A* Pathfinding, FastAPI, React)`).
- **Môi trường thực tế đã xác minh**:
  - Python `3.14.4` (`.venv`), Mesa `3.5.4`, FastAPI `0.165.0`, Pydantic `2.14.4`, Uvicorn `0.55.0`, NetworkX `3.7`, NumPy `2.5.5`, Pandas `3.1.1`, Pytest `9.2.0`.
  - Node.js `v24.15.0`, npm `11.12.1`, React `19.0.0`, TypeScript `5.7.3`, Vite `6.4.6`, Tailwind CSS `4.0.9`, Recharts `2.15.1`, Cytoscape `3.30.4`, TanStack Query `5.66.0`, Vitest `3.2.7`.

## 2. Bảng tổng hợp trạng thái toàn bộ chức năng

| Nhóm | Chức năng | Trạng thái | Bằng chứng tham chiếu |
|---|---|---|---|
| **Core ABM** | `ResourceSharingModel` & `SingleGrid` | `VERIFIED` | `simulation/model.py`, `tests/test_model.py` |
| **Core ABM** | `ResourceAgent` & `opponent_memory` | `VERIFIED` | `simulation/agent.py`, `tests/test_agent.py` |
| **Game Theory** | Iterated Prisoner's Dilemma (`T,R,P,S`) | `VERIFIED` | `simulation/game_theory.py`, `tests/test_game_theory.py` |
| **Strategies** | Always Cooperate, Always Defect, Tit-for-Tat, Random | `VERIFIED` | `simulation/strategies.py`, `tests/test_strategies.py` |
| **Resource** | `ResourceExchangeProtocol` & Bảo toàn tài nguyên | `VERIFIED` | `simulation/resource_exchange.py`, `tests/test_resource_exchange.py` |
| **Mobility V1.2** | `LocalObservation` & `LocalMap` (`EMPTY/OCCUPIED/SELF/UNKNOWN`) | `VERIFIED` | `simulation/mobility/observation.py`, `tests/test_observation.py` |
| **Mobility V1.2** | Multi-Goal A* (`heapq`, Manhattan/Chebyshev, `g/h/f` trace) | `VERIFIED` | `simulation/mobility/astar.py`, `tests/test_astar.py` |
| **Mobility V1.2** | Target Selection (`surplus / (path_length + 1)`) | `VERIFIED` | `simulation/mobility/target_selection.py`, `tests/test_target_selection.py` |
| **Mobility V1.2** | Repeated A* (`EVENT_DRIVEN`, `EVERY_STEP`) & Random Walk | `VERIFIED` | `simulation/mobility/replanning.py`, `movement_controller.py`, `tests/test_movement.py` |
| **Mobility V1.2** | Optional `SearchMemory` & Cooldown | `VERIFIED` | `simulation/mobility/search_memory.py`, `tests/test_dynamic_network.py` |
| **Network** | Dynamic P2P Graph `G(t)` & Memory Persistence | `VERIFIED` | `simulation/network.py`, `tests/test_dynamic_network.py` |
| **Analytics** | System, Agent, Strategy, Mobility & Network Metrics | `VERIFIED` | `analytics/*.py`, `tests/test_metrics.py` |
| **Experiments** | 6 Preset Scenarios, Batch Runner, 6 Mobility Scenarios (A–F) | `VERIFIED` | `analytics/experiment_runner.py`, `tests/test_experiments.py` |
| **Export** | CSV / JSON Export (Metrics, Agents, Interactions, Transactions, Movements, Config) | `VERIFIED` | `analytics/exporter.py`, `analytics/movement_journal.py`, `backend/api/v1.py` |
| **Backend** | FastAPI `/api/v1/*` (35+ endpoints) & WebSocket `/ws/simulation` | `VERIFIED` | `backend/main.py`, `backend/api/v1.py`, `backend/tests/test_api*.py` |
| **Frontend** | React + TS (10 routes, SVG Grid, Cytoscape P2P, Recharts, Dark/Light, Tiếng Việt) | `TESTED` | `frontend/src/**`, `tsc -b && vite build`, `vitest run` (4/4) |
| **Browser E2E** | Kiểm thử Playwright trực tiếp trên trình duyệt | `NOT_IMPLEMENTED` | Chưa cài đặt Playwright E2E; đã kiểm tra build + Vitest + live HTTP health |
| **PDF/DOCX** | Xuất `FULL_PROJECT_HANDBOOK.pdf` / `.docx` | `NOT_IMPLEMENTED` | Không cài công cụ Pandoc/LaTeX để giữ nguyên dependency dự án |

---

# Chương 02: Kiến trúc Hệ thống Toàn diện (System Architecture)

## 1. Kiến trúc phân tầng (Layered Architecture)
Hệ thống tuân thủ nguyên tắc **Separation of Concerns**:
1. **Presentation Layer (`frontend/src/`)**: React + TypeScript chỉ hiển thị trạng thái từ Backend, trực quan hóa SVG Grid, Cytoscape P2P, Recharts và gửi lệnh điều khiển. Không tính toán Payoff hay ABM tại Frontend.
2. **API & Real-time Layer (`backend/api/v1.py`, `backend/main.py`, `backend/websocket/manager.py`)**: FastAPI cung cấp REST `/api/v1/*`, Pydantic xác thực schema, WebSocket `/ws/simulation` đẩy snapshot nhất quán sau mỗi bước.
3. **Adapter / Service Layer (`backend/adapters/simulation_adapter.py`)**: Bọc `ResourceSharingModel` với `threading.RLock()` để ngăn race condition, quản lý vòng lặp chạy nền duy nhất và cô lập Experiment Lab khỏi phiên chính.
4. **Simulation Layer (`simulation/model.py`)**: Điều phối vòng đời 4 pha (`Movement` → `Network Update` → `Interaction` → `Post-Interaction`) và thu thập dữ liệu.
5. **Agent & Mobility Layer (`simulation/agent.py`, `simulation/mobility/*`)**: Tự trị quan sát cục bộ, chọn mục tiêu, lập đường A*, lập lại kế hoạch Repeated A* và khám phá Random Walk.
6. **Game Theory & Exchange Layer (`simulation/game_theory.py`, `strategies.py`, `resource_exchange.py`)**: Đánh giá hành động đồng thời và thực thi chuyển giao tài nguyên bảo toàn tuyệt đối.
7. **Analytics & Export Layer (`analytics/*.py`)**: `DataCollector`, tính chỉ số Gini, Sufficiency, Mobility, Network và xuất CSV/JSON.

## 2. Sơ đồ Kiến trúc Tổng thể (Overall System Architecture)

```mermaid
flowchart TD
    USER["Người dùng (Trình duyệt Web)"] --> FE["React + TypeScript Frontend (Vite :5175)"]
    FE -- "REST /api/v1/*" --> API["FastAPI Router & Pydantic (backend/api/v1.py)"]
    FE <-- "WebSocket /ws/simulation" --> WS["ConnectionManager (backend/websocket/manager.py)"]
    API --> ADAPTER["SimulationAdapter + RLock (backend/adapters/simulation_adapter.py)"]
    WS --> ADAPTER
    ADAPTER --> MODEL["Mesa ResourceSharingModel (simulation/model.py)"]
    MODEL --> MOB["Mobility Engine: Observation, A*, Repeated A*, Random Walk"]
    MODEL --> NET["Dynamic P2P NetworkX Graph G(t)"]
    MODEL --> AGENT["ResourceAgent & Strategies (C/D, Tit-for-Tat)"]
    MODEL --> GT["GameTheoryEngine (Iterated Prisoner's Dilemma)"]
    MODEL --> EX["ResourceExchangeProtocol (Closed Conservation)"]
    MODEL --> DC["Mesa DataCollector"]
    DC --> ANALYTICS["Analytics: Metrics, Mobility, Network, Experiments, Exporter"]
    ANALYTICS --> ADAPTER
```

*Giải thích*: Luồng dữ liệu đi một chiều cho tính toán khoa học: mọi trạng thái mô phỏng được tính tại Mesa Backend, đóng gói thành snapshot bất biến ở ranh giới bước mô phỏng và truyền ra Frontend qua REST/WebSocket.

## 3. Sơ đồ Phụ thuộc Module (Project Module Dependency)

```mermaid
flowchart LR
    MAIN["backend/main.py"] --> APIV1["backend/api/v1.py"]
    MAIN --> WSM["backend/websocket/manager.py"]
    APIV1 --> ADAPT["backend/adapters/simulation_adapter.py"]
    ADAPT --> MODEL["simulation/model.py"]
    ADAPT --> EXPRUN["analytics/experiment_runner.py"]
    ADAPT --> METRICS["analytics/metrics.py"]
    ADAPT --> MOBMET["analytics/mobility_metrics.py"]
    ADAPT --> NETMET["analytics/network_metrics.py"]
    MODEL --> AGENT["simulation/agent.py"]
    MODEL --> GT["simulation/game_theory.py"]
    MODEL --> INTER["simulation/interaction.py"]
    MODEL --> NET["simulation/network.py"]
    MODEL --> MOBCTRL["simulation/mobility/movement_controller.py"]
    MOBCTRL --> OBS["simulation/mobility/observation.py"]
    MOBCTRL --> TGT["simulation/mobility/target_selection.py"]
    MOBCTRL --> REPLAN["simulation/mobility/replanning.py"]
    MOBCTRL --> EXPL["simulation/mobility/exploration.py"]
    TGT --> ASTAR["simulation/mobility/astar.py"]
    ASTAR --> HEUR["simulation/mobility/heuristics.py"]
```

---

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

---

# Chương 04: Phân tích Công nghệ Sử dụng (Technology Stack)

## 1. Backend

| Công nghệ | Vai trò & Lý do sử dụng | Vị trí sử dụng | Ảnh hưởng nếu loại bỏ |
|---|---|---|---|
| **Python 3.14** | Ngôn ngữ triển khai toàn bộ ABM, phân tích và API | Toàn bộ `.py` | Không thể chạy lõi mô phỏng và server |
| **Mesa 3.5.4** | Framework ABM chuẩn học thuật (`Model`, `Agent`, `SingleGrid`, `DataCollector`) | `simulation/model.py`, `agent.py`, `analytics/data_collector.py` | Phải tự viết lại quản lý không gian lưới và thu thập dữ liệu |
| **FastAPI 0.165** | Web framework hiệu năng cao hỗ trợ OpenAPI & WebSocket | `backend/main.py`, `backend/api/v1.py` | Mất giao tiếp REST/WS với React Frontend |
| **Pydantic 2.14** | Xác thực dữ liệu đầu vào/ra bằng type schema | `backend/schemas/simulation.py` | Không tự động kiểm tra kiểu & ràng buộc request API |
| **Uvicorn 0.55** | ASGI server chạy FastAPI và WebSocket | `start.ps1`, `backend/main.py` | Không thể khởi chạy server HTTP/WS |
| **NetworkX 3.7** | Biểu diễn đồ thị mạng P2P `G(t)`, tính connected components & degree | `simulation/network.py`, `analytics/network_metrics.py` | Mất tính toán cấu trúc đồ thị và thành phần liên thông |
| **NumPy 2.5** | Bộ sinh số ngẫu nhiên độc lập (`SeedSequence`, `default_rng`) & tính toán ma trận Gini/Std | `simulation/model.py`, `analytics/metrics.py` | Không đảm bảo tách luồng RNG tái lập và tính Gini nhanh |
| **Pandas 3.1** | Xử lý bảng dữ liệu `DataCollector` và xuất CSV UTF-8-SIG | `analytics/exporter.py`, `backend/api/v1.py` | Phải tự serialize thủ công toàn bộ bảng CSV |

## 2. Frontend

| Công nghệ | Vai trò & Lý do sử dụng | Vị trí sử dụng | Ảnh hưởng nếu loại bỏ |
|---|---|---|---|
| **React 19 + TypeScript 5.7** | Xây dựng UI component hướng dữ liệu an toàn kiểu | `frontend/src/**` | Mất toàn bộ giao diện web V1.1/V1.2 |
| **Vite 6.4** | Build tool nhanh & proxy `/api`, `/ws` tới Backend | `frontend/vite.config.ts` | Không thể bundle hoặc dev-proxy sang FastAPI |
| **Tailwind CSS 4.0** | Utility-first styling, hỗ trợ Dark/Light Mode | `frontend/src/styles/index.css`, all pages | Mất toàn bộ bố cục responsive và theme |
| **React Router 7** | Điều hướng SPA qua 11 routes mà không reload trang | `frontend/src/App.tsx`, `MainLayout.tsx` | Không thể chuyển trang mà giữ nguyên kết nối WebSocket |
| **TanStack Query 5** | Quản lý cache & fetch dữ liệu chi tiết theo `simulation_id` và `step` | `SimulationPage`, `AgentInspectorPage`, Journals | Phải tự viết logic caching/loading/refetch thủ công |
| **Recharts 2.15** | Biểu đồ nghiên cứu trực quan đáp ứng (LineChart, BarChart) | `frontend/src/charts/SimulationCharts.tsx` | Không hiển thị được các biểu đồ chuỗi thời gian và so sánh |
| **Cytoscape.js 3.30** | Đồ thị mạng P2P tương tác, giữ cố định tọa độ, highlight cạnh động | `frontend/src/components/P2PNetworkGraph.tsx` | Mất trực quan hóa mạng P2P tương tác |
| **SVG** | Lưới không gian tác tử độ nét cao + overlay đường đi A* & vùng quan sát | `frontend/src/components/AgentGridSvg.tsx` | Mất bản đồ không gian và trực quan hóa thuật toán A* |
| **Lucide React** | Bộ icon nhất quán cho Sidebar và nút điều khiển | `MainLayout.tsx`, `SimulationPage.tsx` | Thiếu biểu tượng trực quan trên giao diện |

*(Lưu ý: `shadcn/ui` được đề cập trong prompt V1.1 nhưng mã nguồn thực tế sử dụng Tailwind CSS thuần kết hợp component tự xây dựng theo phong cách tối giản khoa học; không cài gói `@radix-ui`.)*

## 3. Testing
- **Pytest 9.2.0**: Kiểm thử đơn vị, tích hợp, hồi quy V1.1, bất biến bảo toàn tài nguyên, tối ưu A* (đối chứng BFS) và FastAPI/WebSocket (`tests/`, `backend/tests/`).
- **Vitest 3.2.7 + React Testing Library**: Kiểm thử localization tiếng Việt, SVG Grid và điều hướng Frontend (`frontend/src/test/App.test.tsx`).

---

# Chương 05: Lý thuyết Mô hình Đa Tác tử (Agent-Based Modeling)

## 1. Khái niệm nền tảng (Level 1 – Beginner)
- **Agent-Based Modeling (ABM)** là phương pháp mô phỏng từ dưới lên (*bottom-up*), trong đó hành vi toàn hệ thống không được lập trình sẵn bằng một phương trình tổng quát, mà **tự nổi lên (*Emergent Behavior*)** từ các tương tác cục bộ của nhiều cá thể độc lập (*tác tử*).
- **So sánh 3 mô hình**:
  - *Mô hình tập trung*: Có bộ điều phối trung tâm nắm toàn bộ thông tin và ra lệnh cho từng nút.
  - *Mô hình phi tập trung*: Không có bộ điều phối trung tâm; mỗi nút tự quyết định dựa trên thông tin cục bộ.
  - *Mô hình đa tác tử (ABM)*: Dùng để mô phỏng hệ thống phi tập trung bằng cách mô hình hóa từng thực thể tự trị (`ResourceAgent`), môi trường (`SingleGrid`), và quy tắc tương tác (`P2PInteractionEngine`).

## 2. Cách Mesa 3.5.4 quản lý mô phỏng (Level 2 – Technical)
Trong mã nguồn thực tế (`simulation/model.py`, `simulation/agent.py`):
- **`mesa.Model` (`ResourceSharingModel`)**: Quản lý vòng đời mô phỏng, `self.current_step`, `self.status`, 5 luồng `np.random.Generator` độc lập (`_env_rng`, `_strategy_rng`, `_step_rng`, `decision_children`, `_mobility_rng`), và `self.datacollector`.
- **`mesa.Agent` (`ResourceAgent`)**: Tự động gán `unique_id` tuần tự `1..N` và đăng ký vào `model.agents`.
- **`mesa.space.SingleGrid`**: Lưới 2D sức chứa tối đa 1 tác tử/ô (`torus=False`, không nối biên).
- **Kích hoạt ngẫu nhiên tái lập**: Thay vì scheduler cũ của Mesa 2.x (đã bị loại bỏ trong Mesa 3.x), `model.py` dùng `self._step_rng.permutation(len(self.resource_agents))` để xáo trộn thứ tự kích hoạt mỗi bước.
- **`mesa.DataCollector`**: Thu thập đồng thời chỉ số cấp mô hình (`model_reporters`) và cấp tác tử (`agent_reporters`) tại Step 0 và sau mỗi bước.

```mermaid
flowchart TD
    M["ResourceSharingModel (mesa.Model)"] --> G["SingleGrid (width x height, torus=False)"]
    M --> A["ResourceAgent (1..N)"]
    M --> DC["mesa.DataCollector"]
    A --> OBS["Quan sát cục bộ trên SingleGrid"]
    A --> DEC["Quyết định C/D & Di chuyển A*"]
    M -- "Kích hoạt ngẫu nhiên theo _step_rng" --> A
    DC -- "Thu thập Step 0..T" --> M
```

---

# Chương 06: Cấu trúc Tác tử & Môi trường Lưới (Agent & Environment)

## 1. Data Dictionary của `ResourceAgent` & `MobilityState`
Tham chiếu: `simulation/agent.py`, `simulation/mobility/state.py`.

| Thuộc tính | Kiểu dữ liệu | Mặc định | Đơn vị | Nhóm | Thời điểm cập nhật |
|---|---|---|---|---|---|
| `unique_id` | `int` | `1..N` | ID | Cố định | Khởi tạo (`super().__init__`) |
| `initial_resources` | `float` | `[10, 100]` | đơn vị | Cố định | Khởi tạo |
| `resources` | `float` | `= initial_resources` | đơn vị | Thay đổi | Khi nhận/gửi tài nguyên |
| `resource_threshold` | `float` | `50.0` | đơn vị | Cố định | Khởi tạo |
| `resource_status` | `ResourceStatus` | Tính toán | enum | Tính toán | Truy cập động (`DEFICIENT/SUFFICIENT/SURPLUS`) |
| `strategy_type` | `StrategyType` | Theo tỷ lệ | enum | Cố định | Khởi tạo |
| `cumulative_payoff` | `float` | `0.0` | điểm | Tích lũy | Sau mỗi tương tác |
| `cooperation_count` | `int` | `0` | lượt | Tích lũy | Khi chọn `COOPERATE` |
| `defection_count` | `int` | `0` | lượt | Tích lũy | Khi chọn `DEFECT` |
| `interaction_count` | `int` | `0` | lượt | Tích lũy | Sau mỗi tương tác |
| `resources_sent` | `float` | `0.0` | đơn vị | Tích lũy | Khi chuyển giao thành công |
| `resources_received` | `float` | `0.0` | đơn vị | Tích lũy | Khi nhận thành công |
| `opponent_memory` | `dict[int, Action]` | `{}` | map | Thay đổi | Sau mỗi tương tác (bảo toàn qua di chuyển) |
| `mobility.movement_status` | `MovementStatus` | `DISABLED` | enum | Thay đổi | Pha Di chuyển & Sau tương tác |
| `mobility.target_agent_id` | `int \| None` | `None` | ID | Thay đổi | Khi chọn mục tiêu / xóa kế hoạch |
| `mobility.remaining_path` | `list[Coord]` | `[]` | tọa độ | Thay đổi | Khi lập kế hoạch / mỗi bước đi |
| `mobility.search_memory` | `SearchMemory` | `{}` | map | Thay đổi | Pha Sau tương tác (nếu bật) |

## 2. Môi trường Lưới (`SingleGrid`)
- **Kích thước mặc định**: `10 × 10 = 100` ô, chứa `50` tác tử (mật độ `0,50` tác tử/ô).
- **Quy tắc chiếm dụng**: `SingleGrid` đảm bảo **Single Occupancy** (tối đa 1 tác tử/ô).
- **Quy tắc biên**: `torus=False` (biên cứng: các ô ở cạnh/góc không nối sang cạnh đối diện).
- **Hai kiểu vùng lân cận**:
  - **Moore (`"moore"`)**: Khoảng cách Chebyshev `max(|x1-x2|, |y1-y2|) <= R`. Với `R=1`, tối đa `8` lân cận.
  - **Von Neumann (`"von_neumann"`)**: Khoảng cách Manhattan `|x1-x2| + |y1-y2| <= R`. Với `R=1`, tối đa `4` lân cận.

```mermaid
flowchart LR
    INIT["Khởi tạo ResourceAgent"] --> CHECK{"resources < threshold?"}
    CHECK -- Có & Mobility=On --> OBS["Quan sát cục bộ & Tìm đường A*"]
    OBS --> MOVE["Di chuyển 1 ô/bước"]
    MOVE --> INTER["Ghép cặp & Tương tác IPD"]
    CHECK -- Không hoặc Mobility=Off --> INTER
    INTER --> UPDATE["Cập nhật Payoff, Resources, Memory"]
    UPDATE --> CHECK
```

---

# Chương 07: Lý thuyết Trò chơi & Động cơ Chiến lược (Game Theory & Strategies)

## 1. Thế lưỡng nan của Tù nhân Lặp lại (Iterated Prisoner's Dilemma)
Tham chiếu: `simulation/game_theory.py` (`GameTheoryEngine.evaluate`).
Hai tác tử quyết định **đồng thời và độc lập** (`COOPERATE` hoặc `DEFECT`) trước khi biết lựa chọn hiện tại của đối phương (`simulation/interaction.py::interact()`).

| Tác tử A \ Tác tử B | Hợp tác (`COOPERATE`) | Không hợp tác (`DEFECT`) |
|---|---|---|
| **Hợp tác (`COOPERATE`)** | `R = 3` / `R = 3` | `S = 0` / `T = 5` |
| **Không hợp tác (`DEFECT`)** | `T = 5` / `S = 0` | `P = 1` / `P = 1` |

- **Điều kiện toán học bắt buộc** (`PayoffMatrixConfig.validate()`):
  1. `T > R > P > S` (`5 > 3 > 1 > 0`): Luôn có động lực ích kỷ đơn phương (`T > R`) và sợ bị lợi dụng (`P > S`), nên trong trò chơi 1 lượt duy nhất, `(DEFECT, DEFECT)` là **Cân bằng Nash** (*chiến lược trội*).
  2. `2R > T + S` (`6 > 5`): Cùng hợp tác liên tục mang lại tổng phúc lợi xã hội (`6`) cao hơn luân phiên lừa dối (`5`). Khi lặp lại nhiều lượt, hợp tác có thể duy trì thông qua cơ chế đáp trả.
- **Lưu ý khoa học**: Trong V1.0–V1.2, các tác tử dùng **quy tắc chiến lược cố định**, không tự tối ưu hóa hay tiến hóa chiến lược.

## 2. Phân tích 4 Chiến lược (`simulation/strategies.py`)

| Chiến lược | Quy tắc quyết định | Dùng `opponent_memory`? | Ưu điểm | Hạn chế |
|---|---|---|---|---|
| **Always Cooperate** (`always_cooperate`) | Luôn trả về `COOPERATE` | Không | Thúc đẩy chia sẻ tài nguyên tối đa | Dễ bị `Always Defect` lợi dụng (*Free-Riding*, nhận `S=0`) |
| **Always Defect** (`always_defect`) | Luôn trả về `DEFECT` | Không | Đạt payoff cao khi gặp Cooperator (`T=5`), không mất tài nguyên | Khi gặp nhau chỉ nhận `P=1`; phá hủy hợp tác cộng đồng |
| **Tit-for-Tat** (`tit_for_tat`) | Lần đầu gặp `opponent_id`: `COOPERATE`. Các lần sau: sao chép `opponent_memory[opponent_id]` | **Có (riêng từng ID)** | Hợp tác với Cooperator, tự vệ trước Defector ngay từ lượt 2 | Nhạy cảm với hành động `DEFECT` ngẫu nhiên từ `Random` |
| **Random** (`random`) | Chọn `COOPERATE` với xác suất `p` (mặc định `0.5`) theo `_decision_rng` | Không | Tạo nhiễu kiểm chứng tính bền vững của hệ thống | Không nhất quán, có thể kích hoạt trả đũa từ `Tit-for-Tat` |

### Ví dụ 5 lượt giữa `Tit-for-Tat (A)` và `Always Defect (B)`:
- Lượt 1: A chưa có lịch sử B → A chọn `C`, B chọn `D` → Payoff A=0, B=5. A lưu `opponent_memory[B]=D`.
- Lượt 2..5: A đọc `opponent_memory[B]=D` → A chọn `D`, B chọn `D` → Payoff A=1, B=1. A chặn được việc bị lợi dụng dài hạn.
*(Nếu A và B mất kết nối P2P rồi gặp lại ở bước 50, `opponent_memory[B]=D` vẫn còn nguyên vẹn!)*

---

# Chương 08: Giao thức Trao đổi Tài nguyên P2P (Resource Exchange)

## 1. Công thức và Điều kiện Trao đổi
Tham chiếu: `simulation/resource_exchange.py` (`ResourceExchangeProtocol.execute_pair_exchange`, `_transfer`).

Một hướng chuyển giao `Donor → Receiver` chỉ xảy ra khi thỏa mãn đồng thời 4 điều kiện:
1. `Donor` lựa chọn `Action.COOPERATE`.
2. `Donor` có dư thừa: `Surplus = max(0, DonorResources - DonorThreshold) > 0`.
3. `Receiver` đang thiếu hụt: `Deficit = max(0, ReceiverThreshold - ReceiverResources) > 0`.
4. `TransferAmount = min(Surplus, Deficit, MaximumTransferAmount) > 0`.

## 2. Các trường hợp điển hình (Threshold = 50, MaxTransfer = 5)
1. **A(80, C) & B(30, C)**: `Surplus(A)=30`, `Deficit(B)=20` → A chuyển **5** cho B → `A=75, B=35`.
2. **A(80, C) & B(30, D) [Free-Riding]**: A vẫn chuyển **5** cho B vì protocol không bắt buộc bên nhận phải hợp tác (`A=75, B=35`).
3. **A(80, D) & B(30, C)**: A chọn `DEFECT` → không chuyển (`SKIPPED`, lý do `DONOR_DEFECTED`).
4. **A(20, C) & B(30, C)**: Cả hai đều thiếu → không chuyển (`SKIPPED`, `INSUFFICIENT_RESOURCES`).
5. **A(80, C) & B(60, C)**: Cả hai đều dư → không chuyển (`SKIPPED`, `RECEIVER_NOT_DEFICIENT`).
6. **A(52, C) & B(49, C)**: `Surplus(A)=2`, `Deficit(B)=1` → chuyển `min(2, 1, 5) = 1` → `A=51, B=50`.

## 3. Chứng minh Bảo toàn Tài nguyên & Tách biệt Payoff
- Trong `_transfer()`: `donor.resources = donor_before - amount` và `receiver.resources = receiver_before + amount`, tổng cộng luôn bằng `donor_before + receiver_before`.
- Hệ thống đóng: không sản sinh, không tiêu thụ, `resource_movement_cost = 0.0`, và `cumulative_payoff` **không bao giờ** được cộng vào `resources`.
- Kiểm chứng qua `model.verify_resource_conservation(tol=1e-6)`: luôn `True` ở mọi bước và mọi kịch bản.

---

# Chương 09: Quan sát Cục bộ (Local Observation – V1.2)

## 1. Nguyên tắc Bảo mật Thông tin Cục bộ
Tham chiếu: `simulation/mobility/observation.py` (`ObservationSnapshot`, `ObservedAgent`, `build_observation_snapshot`).

- **Tác tử được phép quan sát**: Vị trí & tài nguyên của bản thân; tọa độ trong bán kính `observation_radius` (mặc định `3`); trạng thái ô (`EMPTY`, `OCCUPIED`, `SELF`); `agent_id`, `position`, `resources`, `resource_threshold` của tác tử nằm trong vùng quan sát.
- **Tác tử KHÔNG được quan sát**: Mọi ô và tác tử ngoài `observation_radius` (được xem là `CellState.UNKNOWN`); `strategy_type` nội bộ; `opponent_memory`; hành động C/D chưa công bố; các chỉ số toàn cục (`Gini`, tổng tài nguyên).
- **Công thức khoảng cách** (`simulation/mobility/heuristics.py`):
  - Von Neumann: `|x1 - x2| + |y1 - y2| <= observation_radius`
  - Moore: `max(|x1 - x2|, |y1 - y2|) <= observation_radius`

```mermaid
flowchart TD
    O["ResourceAgent tại (ox, oy)"] --> LOOP["Duyệt các ô (x, y) trong hộp biên [ox-R, ox+R] x [oy-R, oy+R]"]
    LOOP --> DIST{"grid_distance <= R?"}
    DIST -- Không --> UNK["Ngoài phạm vi -> UNKNOWN"]
    DIST -- Có --> CELL{"Ô có tác tử?"}
    CELL -- Trống --> EMP["CellState.EMPTY"]
    CELL -- Chính mình --> SLF["CellState.SELF"]
    CELL -- Tác tử khác --> OCC["CellState.OCCUPIED + Ghi ObservedAgent (chỉ ID, pos, resources, threshold)"]
```

---

# Chương 10: Thuật toán Tìm đường A* Đa đích (Multi-Goal A* Pathfinding)

## 1. Cơ sở lý thuyết & Công thức (Level 1 & 2)
Tham chiếu: `simulation/mobility/astar.py` (`run_multi_goal_astar`, `compute_valid_goal_cells`), `simulation/mobility/heuristics.py`.
- **Hàm đánh giá**: `f(n) = g(n) + h(n)`
  - `g(n)`: Chi phí di chuyển thực tế từ ô xuất phát đến node `n` (`orthogonal_cost=1.0`, `diagonal_cost=1.0`).
  - `h(n)`: Hàm ước lượng (*heuristic*) từ `n` tới tập các ô đích hợp lệ `valid_goals`:
    `h(n) = min(grid_distance(n, goal) for goal in valid_goals)`
- **Tính chấp nhận được (Admissibility)**:
  - Với lưới 4 hướng (`von_neumann`): dùng **Manhattan Distance** (`|dx| + |dy|`).
  - Với lưới 8 hướng (`moore`) có chi phí ngang/dọc/chéo đều bằng `1`: dùng **Chebyshev Distance** (`max(|dx|, |dy|)`). Nếu dùng Manhattan cho lưới 8 hướng, `h(n)` sẽ lớn hơn chi phí thực tế (không admissible), làm A* mất tính tối ưu!

## 2. Multi-Goal A*
Tác tử **không** đi vào ô của mục tiêu (vì bị chiếm dụng bởi `SingleGrid`). Thay vào đó, `compute_valid_goal_cells()` tạo tập các ô đích `valid_goals` thỏa mãn:
1. Nằm trong `observation.observed_cells` (đã quan sát, trong biên lưới).
2. Trống (hoặc là ô xuất phát hiện tại của tác tử tìm đường).
3. Khác vị trí của tác tử mục tiêu và `grid_distance(cell, target.position) <= interaction_radius`.

## 3. Ví dụ Trace A* Thực tế (`benchmark_results/worked_astar_trace.json`)
- **Cấu hình**: Lưới `6×6`, `Moore`, Start `(0, 1)`, Target `(4, 4)`, Vật cản `[(2,0), (2,1), (2,2), (4,4)]`.
- **Tập ô đích hợp lệ (`valid_goals`)**: `[(3,3), (3,4), (3,5), (4,3), (4,5), (5,3), (5,4), (5,5)]`.
- **Các node đã mở rộng theo thứ tự thực tế**: `(0,1)` → `(1,1)` → `(1,2)` → `(2,3)` → `(3,3)`.
- **Đường đi tối ưu tìm được**: `(0,1) → (1,2) → (2,3) → (3,3)` (`path_length = 3`, `path_cost = 3.0`).

```mermaid
flowchart TD
    S["Khởi tạo heap với (h(start), start), g[start]=0"] --> POP{"Heap rỗng?"}
    POP -- Có --> FAIL["Trả về success=False (no_path_found)"]
    POP -- Không --> CUR["Lấy current có f nhỏ nhất"]
    CUR --> GOAL{"current thuộc valid_goals?"}
    GOAL -- Có --> REC["Khôi phục đường đi qua parent[] -> Trả về PathfindingResult"]
    GOAL -- Không --> EXP["Duyệt lân cận đã quan sát & trống"]
    EXP --> RELAX["Nếu g_new < g[nxt]: cập nhật g, parent, đẩy vào heapq"]
    RELAX --> POP
```

## 4. Kiểm chứng Tối ưu & Độ phức tạp (Level 3 – Research)
- Đã kiểm chứng đối chiếu trực tiếp với thuật toán **BFS** trong `tests/test_astar.py::test_astar_optimality_with_obstacles_moore_and_von_neumann` trên cả hai chế độ `Moore` và `Von Neumann`: độ dài đường đi A* trùng khớp tuyệt đối với BFS.
- **Độ phức tạp**: Với bán kính quan sát `R`, số ô tối đa trong bản đồ cục bộ là `(2R + 1)^2` (ví dụ `R=3` → tối đa `49` ô), nên độ phức tạp thời gian mỗi lần chạy A* là `O(V log V)` với `V <= 49`, rất nhanh trong thực tế (~`0.05 ms`).
- **Giới hạn**: A* chỉ tối ưu trên bản đồ cục bộ tại thời điểm lập kế hoạch, không biết vật cản ngoài `R` hoặc di chuyển tương lai của tác tử khác.

---

# Chương 11: Lựa chọn Mục tiêu Tài nguyên (Target Selection)

## 1. Phân biệt Lựa chọn Mục tiêu & Tìm đường
Tham chiếu: `simulation/mobility/target_selection.py` (`select_best_target`).
- **Target Selection** trả lời câu hỏi: *"Trong các tác tử dư thừa đang quan sát được, nên tiếp cận tác tử nào?"*
- **A* Pathfinding** trả lời câu hỏi: *"Làm thế nào đi đến vùng tương tác của tác tử đó với chi phí nhỏ nhất?"*

## 2. Công thức Chấm điểm & Quy tắc Hòa
1. **Lọc ứng viên**: Nằm trong `ObservationSnapshot`, có `surplus = max(0, resources - threshold) > 0`, không nằm trong danh sách tạm tránh `search_memory` (nếu bật), và A* tìm được đường đi hợp lệ.
2. **Công thức Heuristic của dự án**:
   $$\text{score}_{ij} = \frac{\text{surplus}_j}{\text{path\_length}_{ij} + 1}$$
   *(Cộng `1` ở mẫu số để tránh chia cho `0` khi tác tử đã nằm trong vùng tương tác `path_length = 0`.)*
3. **Quy tắc xử lý hòa tái lập**: Sắp xếp theo `(-score, path_length, target.agent_id)`.

## 3. Ví dụ Tính toán Thủ công (Threshold = 50)
- **Mục tiêu B**: `resources = 90` (`surplus = 40`), `path_length = 8` → `score = 40 / (8 + 1) = 4,44`.
- **Mục tiêu C**: `resources = 80` (`surplus = 30`), `path_length = 3` → `score = 30 / (3 + 1) = 7,50`.
- **Mục tiêu D**: `resources = 65` (`surplus = 15`), `path_length = 2` → `score = 15 / (2 + 1) = 5,00`.
→ Tác tử chọn **C** vì có tỷ số lợi ích tiềm năng trên khoảng cách di chuyển cao nhất (`7,50`), dù B nhiều tài nguyên hơn và D gần hơn.

## 4. Target Commitment
Khi đã chọn mục tiêu hợp lệ, tác tử **cam kết** theo đuổi mục tiêu và đường đi đã lập, chỉ chọn lại khi một trong các điều kiện lập lại kế hoạch (Repeated A*) bị kích hoạt.

---

# Chương 12: Repeated A*, Random Walk & Search Memory

## 1. Repeated A* (`simulation/mobility/replanning.py`)
Hỗ trợ 2 chế độ (`ReplanningMode`):
- `EVENT_DRIVEN` (mặc định): Chỉ chạy lại A* khi `check_replanning_needed()` phát hiện một trong 8 điều kiện:
  1. `no_target` (chưa có mục tiêu)
  2. `target_avoided` (mục tiêu bị đưa vào danh sách tạm tránh)
  3. `target_out_of_observation` (mục tiêu ra ngoài bán kính quan sát)
  4. `target_no_surplus` (mục tiêu hết dư thừa tài nguyên)
  5. `every_step_mode` (khi bật `EVERY_STEP`)
  6. `empty_remaining_path` (đường đi còn lại rỗng nhưng chưa tới vùng tương tác)
  7. `next_cell_blocked` (ô kế tiếp trên đường đi đã bị tác tử khác chiếm)
  8. `goal_invalidated` / `goal_occupied` (ô đích tương tác không còn hợp lệ hoặc bị chiếm)

*(Lưu ý: Repeated A* là thuật toán lập kế hoạch lại mang tính tất định trên bản đồ động, không phải Machine Learning hay D* Lite.)*

## 2. Random Walk Fallback (`simulation/mobility/exploration.py`)
Khi tác tử thiếu tài nguyên không tìm thấy mục tiêu dư thừa hoặc không có đường đi A* (`exploration_enabled=True`), `choose_random_walk_step()` chọn ngẫu nhiên một ô trống lân cận trong `observation.empty_cells` bằng luồng `_mobility_rng` độc lập. Nếu mọi ô xung quanh đều bị chiếm, tác tử đứng yên.

| Tiêu chí | Random Walk | Multi-Goal A* |
|---|---|---|
| Mục tiêu | Khám phá ngẫu nhiên | Tiếp cận nguồn dư thừa điểm cao nhất |
| Thông tin cần | Ô trống kề cạnh | `ObservationSnapshot` trong bán kính `R` |
| Chi phí tính toán | `O(1)` | `O(V log V)` với `V <= (2R+1)^2` |
| Khả năng tránh bẫy/vật cản | Thấp (dễ đi lùi/lặp) | Cao trên bản đồ đã quan sát |

## 3. Bộ nhớ Tìm kiếm Tài nguyên (`simulation/mobility/search_memory.py`)
Tính năng tùy chọn (`resource_search_memory=False` mặc định), **độc lập hoàn toàn** với `opponent_memory` của Tit-for-Tat:
- Chỉ ghi nhận từ chối (`record_refusal`) ở Pha Sau tương tác khi tác tử **thực sự được ghép cặp** với một đối tác có `surplus > 0` trước tương tác nhưng đối tác chọn `DEFECT`.
- Không tính là từ chối khi không được ghép cặp hoặc đối tác không đủ dư thừa.
- Khi `consecutive_refusals >= failed_request_limit` (mặc định `3`), tạm tránh đối tác đó trong `target_cooldown_steps` (mặc định `10` bước).
- Nếu tính năng này tắt, tác tử có thể tiếp tục tìm đến hoặc chờ nguồn tài nguyên ích kỷ.

---

# Chương 13: Mạng Tương tác Ngang hàng P2P Động (Dynamic P2P Network)

## 1. Biểu diễn Toán học & Cập nhật Mạng
Tham chiếu: `simulation/network.py` (`build_p2p_network`, `update_p2p_network`).
- Tại mỗi bước $t$, mạng được biểu diễn bởi đồ thị vô hướng đơn $G(t) = (V, E(t))$:
  - $V$: Tập hợp `N` tác tử (`ResourceAgent`).
  - $E(t)$: Cạnh $(i, j)$ tồn tại khi $i \neq j$ và `grid_distance(pos_i(t), pos_j(t)) <= neighborhood_radius`.
- **Phân biệt 3 khái niệm**:
  1. **Vùng quan sát (`observation_radius=3`)**: Dùng để tìm đường A*, **không** tạo cạnh P2P.
  2. **Cạnh lân cận (`neighborhood_radius=1`)**: Cặp tác tử có thể được ghép đôi tương tác.
  3. **Cặp tương tác & Giao dịch**: Mỗi bước, mỗi tác tử chỉ ghép cặp tối đa 1 lần; một lượt tương tác chỉ tạo giao dịch tài nguyên nếu thỏa mãn `ResourceExchangeProtocol`.

## 2. Bảo toàn Bộ nhớ Đối tác khi Mạng thay đổi
Trong `ResourceAgent`: `opponent_memory` dùng `opponent_id` làm khóa (`dict[int, Action]`), **không** dùng tọa độ và **không** bị xóa khi cạnh P2P bị ngắt do di chuyển. Nếu A gặp B (B `DEFECT`) ở bước 10, tách nhau ở bước 11 và gặp lại ở bước 50, chiến lược `Tit-for-Tat` của A vẫn nhớ B đã `DEFECT` (đã kiểm chứng trong `tests/test_dynamic_network.py`).

```mermaid
flowchart LR
    MOV["Kết thúc Movement Phase"] --> REBUILD["update_p2p_network(): Xây dựng lại G(t) từ vị trí mới"]
    REBUILD --> CHURN["Tính added_edges, removed_edges & network_history"]
    CHURN --> INTER["Interaction Phase chỉ dùng lân cận trong G(t) mới"]
    INTER --> MEM["opponent_memory[id] giữ nguyên kể cả khi cạnh bị xóa"]
```

---

# Chương 14: Vòng đời Mô phỏng & Luồng Dữ liệu Đầu cuối (Simulation Workflow)

## 1. Vòng đời một Bước Mô phỏng (`simulation/model.py::step()`)
1. Kiểm tra trạng thái (`COMPLETED`/`STOPPED` → thoát). Tăng `current_step`.
2. **Pha 1 – Movement Phase** *(chỉ chạy khi `mobility_enabled=True`)*: Xáo trộn thứ tự theo `_mobility_rng`, gọi `execute_agent_mobility()` tuần tự cho từng tác tử thiếu tài nguyên (`SingleGrid` chống va chạm).
3. **Pha 2 – Network Update Phase** *(khi `mobility_enabled=True`)*: Gọi `update_p2p_network()` cập nhật `G(t)` và ghi `network_history`.
4. **Pha 3 – Interaction Phase** *(giống hệt V1.0/V1.1)*: Xáo trộn thứ tự theo `_step_rng`. Mỗi tác tử chưa ghép cặp chọn ngẫu nhiên 1 lân cận chưa ghép cặp (`select_partner`), quyết định C/D đồng thời, tính payoff, trao đổi tài nguyên, cập nhật `opponent_memory` và ghi `interaction_logs`, `transaction_logs`.
5. **Pha 4 – Post-Interaction Phase** *(khi `mobility_enabled=True`)*: Cập nhật `search_memory` (nếu bật), đánh dấu `first_transfer_step` / `sufficiency_step`, xóa kế hoạch di chuyển của tác tử đã đạt ngưỡng.
6. **Thu thập dữ liệu**: `self.datacollector.collect(self)`. Nếu `current_step >= simulation_steps` → đặt `SimulationStatus.COMPLETED`.

## 2. Sequence Diagram: Frontend ↔ FastAPI ↔ Mesa

```mermaid
sequenceDiagram
    participant U as Người dùng (React)
    participant API as FastAPI + SimulationAdapter
    participant M as Mesa ResourceSharingModel
    participant WS as WebSocket /ws/simulation

    U->>API: POST /api/v1/simulation/start
    API->>API: Kiểm tra _thread (chống chạy trùng vòng lặp)
    loop Mỗi bước (delay = speed_ms)
        API->>M: Acquire _lock -> model.step()
        M-->>API: Hoàn tất 4 pha + DataCollector
        API->>API: Tạo Snapshot nhất quán (sim_id, step) -> Release _lock
        API-->>WS: broadcast_threadsafe(snapshot)
        WS-->>U: Cập nhật Grid SVG, Cytoscape P2P, KPIs, Recharts
    end
```

## 3. Cơ chế Chống Lỗi Đồng bộ
- **Chống chạy nhiều vòng lặp**: `SimulationAdapter.start()` kiểm tra `self._thread.is_alive()` dưới `self._lock`.
- **Chống Race Condition**: Mọi thao tác đọc/ghi `model` trong `SimulationAdapter` đều dùng `threading.RLock()`.
- **Chống Stale State khi WebSocket reconnect**: Mỗi gói tin mang `(simulation_id, step)`; `simulationStore.tsx` bỏ qua gói tin có `step < prev.step` trong cùng `simulation_id`, và backend gửi ngay snapshot hiện tại khi reconnect mà không chạy lại bước mô phỏng.

---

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

---

# Chương 16: Kiến trúc Frontend (React + TypeScript)

Tham chiếu: `frontend/src/App.tsx`, `stores/simulationStore.tsx`, `layouts/MainLayout.tsx`, `localization/vi.ts`, `services/api.ts`.

## 1. Component Hierarchy

```mermaid
flowchart TD
    APP["App (QueryClientProvider + SimulationProvider + BrowserRouter)"] --> LAYOUT["MainLayout (Sidebar cố định thu gọn + Header + Toast + Outlet)"]
    LAYOUT --> P1["OverviewPage (/)"]
    LAYOUT --> P2["SimulationPage (/simulation)"]
    LAYOUT --> P3["AgentInspectorPage (/agents)"]
    LAYOUT --> P4["GameTheoryPage (/game-theory)"]
    LAYOUT --> P5["InteractionJournalPage (/interactions)"]
    LAYOUT --> P6["TransactionJournalPage (/transactions)"]
    LAYOUT --> P7["MovementJournalPage (/movements)"]
    LAYOUT --> P8["ExperimentLabPage (/experiments)"]
    LAYOUT --> P9["ExperimentComparePage (/experiments/compare)"]
    LAYOUT --> P10["SettingsPage (/settings)"]
    LAYOUT --> P11["HelpPage (/help)"]
    P2 --> GRID["AgentGridSvg (SVG + A* Path + Observation Overlay)"]
    P2 --> NET["P2PNetworkGraph (Cytoscape.js preset layout)"]
    P2 --> CFG["SimulationConfigPanel"]
    P3 --> ASTARINS["PathfindingInspector (g, h, f table)"]
```

## 2. Quản lý Trạng thái, Localization & Theme
- **State (`simulationStore.tsx`)**: Duy trì `snapshot` toàn cục qua WebSocket `/ws/simulation` (tự động reconnect sau `1.5s` nếu mất kết nối) và REST fallback. Chuyển trang qua React Router **không** làm mất trạng thái hoặc ngắt WebSocket.
- **Refresh trình duyệt**: Tải lại snapshot hiện tại từ `GET /api/v1/simulation/state` của Backend (vì trạng thái chuẩn nằm ở Backend).
- **Localization (`localization/vi.ts`)**: Tập trung toàn bộ chuỗi tiếng Việt và dùng `Intl.NumberFormat('vi-VN')` cho hiển thị số (`1.234,50`) và phần trăm (`75,25%`).
- **Theme**: Dark Mode (`#0F172A` / `#1E293B`) mặc định, chuyển đổi Dark/Light lưu trong `localStorage` (`abm-theme`).

---

# Chương 17: Danh mục Kiểm kê Chức năng Hệ thống (Feature Inventory)

| ID | Trang / Khu vực | Chức năng | Đầu vào / Thao tác | Kết quả / API | Trạng thái |
|---|---|---|---|---|---|
| F01 | Header | Trạng thái kết nối WebSocket | Tự động | `Đã kết nối` / `Đang kết nối lại` | `VERIFIED` |
| F02 | Header | Chuyển đổi Dark / Light Mode | Click nút theme | Đổi class `dark` & lưu `localStorage` | `TESTED` |
| F03 | Header | Toàn màn hình | Click nút fullscreen | `document.documentElement.requestFullscreen` | `IMPLEMENTED` |
| F04 | Sidebar | Điều hướng 11 trang | Click link | React Router SPA không reload | `TESTED` |
| F05 | Mô phỏng | Khởi tạo / Bắt đầu / Tạm dừng / Tiếp tục / 1 Bước / Dừng / Đặt lại | Click nút | `POST /api/v1/simulation/*` | `VERIFIED` |
| F06 | Mô phỏng | Thanh trượt tốc độ | Kéo `20..1000 ms` | `POST /api/v1/simulation/speed` | `VERIFIED` |
| F07 | Cấu hình | Chỉnh tham số cơ bản, Chiến lược, Payoff Matrix, Mobility V1.2 | Input / Select / Checkbox | Phân biệt bản nháp vs đang chạy; `POST /initialize` | `VERIFIED` |
| F08 | Lưới SVG | Hiển thị theo Chiến lược / Trạng thái tài nguyên | Dropdown | Đổi màu node & chú thích | `TESTED` |
| F09 | Lưới SVG | Overlay đường đi A*, vùng quan sát, ô khảo sát, tất cả đường đi | 4 Checkboxes | Vẽ SVG polyline & highlight ô từ `/observation`, `/path` | `IMPLEMENTED` |
| F10 | Lưới SVG | Phóng to / Thu nhỏ / Đặt lại & Click chọn tác tử | Button / Click circle | Zoom `0.6x..2x`, cập nhật `selectedAgentId` | `TESTED` |
| F11 | Mạng P2P | Đồ thị Cytoscape.js, lọc chiến lược, zoom/fit, click node | Select / Tap node | Highlight lân cận & cạnh cam/xanh lá | `IMPLEMENTED` |
| F12 | Chi tiết tác tử | Tìm kiếm ID, lọc chiến lược/trạng thái, sắp xếp | Input / Select | Lọc danh sách & gọi `GET /agents/{id}*` | `VERIFIED` |
| F13 | Chi tiết tác tử | `PathfindingInspector` & `SearchMemory` | Tự động theo `activeId` | Bảng `g(n), h(n), f(n)` thực tế từ `GET /agents/{id}/path` | `VERIFIED` |
| F14 | Nhật ký (3 trang) | Lọc, phân trang, modal chi tiết, xuất CSV | Input / Select / Click | `GET /interactions`, `/transactions`, `/movements`, `/export/*` | `VERIFIED` |
| F15 | Phòng thí nghiệm | Chạy đơn, Batch, 6 kịch bản chiến lược, 6 kịch bản Di chuyển A–F | Button | `POST /experiments/*` (cô lập hoàn toàn) | `VERIFIED` |
| F16 | So sánh TN | Bảng Mean ± Std, Min/Max & Biểu đồ cột | Tự động | `GET /experiments` | `VERIFIED` |
| F17 | Cài đặt | Xuất 4 file CSV + 1 file Config JSON | Click link tải | `GET /api/v1/export/*` | `VERIFIED` |

---

# Chương 18: Hướng dẫn Chi tiết Giao diện Người dùng (UI Guide)

## 1. Trang Tổng quan (`/`, `OverviewPage.tsx`)
- Hiển thị 10 thẻ KPI: Tổng số tác tử, Bước mô phỏng, Tổng tài nguyên (kèm trạng thái Bảo toàn tài nguyên), Tỷ lệ hợp tác, Tỷ lệ không hợp tác, Tỷ lệ đủ tài nguyên, Hệ số Gini, Điểm lợi ích trung bình, Số lượt tương tác, Số lượt trao đổi.
- Hiển thị 10 biểu đồ Recharts thời gian thực (Tỷ lệ hợp tác, Gini, Tỷ lệ đủ tài nguyên, Phân bố chiến lược, Phân bố tài nguyên, Điểm lợi ích theo chiến lược, Số lượt di chuyển tích lũy, Số tác tử đang tìm kiếm, Số kết nối P2P, Mật độ mạng P2P) và khung Tương tác gần nhất.

## 2. Trang Mô phỏng (`/simulation`, `SimulationPage.tsx`)
- **Phía trên**: Thanh điều khiển vòng đời (`Bắt đầu`, `Tạm dừng`, `Tiếp tục`, `Chạy một bước`, `Dừng mô phỏng`, `Đặt lại`), thanh trượt tốc độ và thanh tiến trình `%`.
- **Trung tâm trái**: `AgentGridSvg` hiển thị vị trí thật của tác tử trên lưới, hỗ trợ chuyển chế độ màu, zoom và 4 lớp phủ V1.2 (Đường đi A*, Vùng quan sát, Ô đã khảo sát, Tất cả đường đi).
- **Trung tâm phải**: `P2PNetworkGraph` (Cytoscape.js) giữ nguyên tọa độ ổn định, cho phép lọc chiến lược và xem cạnh cam (tương tác) / xanh lá (chuyển giao thành công).
- **Cột phải**: `SimulationConfigPanel` có thể thu gọn, tự khóa khi đang chạy và cảnh báo nếu bản nháp khác với phiên đang chạy.

## 3. Trang Chi tiết Tác tử (`/agents`, `AgentInspectorPage.tsx`)
- Cột trái: Tìm kiếm theo mã, lọc theo chiến lược/trạng thái tài nguyên, sắp xếp theo ID/tài nguyên/lợi ích.
- Cột phải: Thông tin tài nguyên & lợi ích, biểu đồ tài nguyên qua các lượt tương tác, khu vực **Thông tin tìm kiếm và di chuyển**, **Kiểm tra chi tiết thuật toán A*** (`PathfindingInspector`), **Bộ nhớ đối tác** (Tit-for-Tat), **Bộ nhớ tìm kiếm tài nguyên** (nếu bật), lịch sử giao dịch và lịch sử di chuyển.

## 4. Trang Lý thuyết Trò chơi (`/game-theory`, `GameTheoryPage.tsx`)
- Hiển thị Ma trận lợi ích `T, R, P, S` từ Backend, giải thích sự tách biệt Payoff vs Resources, mô tả 4 chiến lược và chi tiết tương tác gần nhất kèm lý do tiếng Việt.

## 5. Ba trang Nhật ký (`/interactions`, `/transactions`, `/movements`)
- Đều hỗ trợ lọc đa điều kiện, phân trang (`25` dòng/trang), modal xem chi tiết nguyên nhân và nút **Xuất CSV**.

## 6. Phòng thí nghiệm (`/experiments`) & So sánh (`/experiments/compare`)
- Cho phép chạy 1 thí nghiệm, chạy Batch (`N` lần với seed tăng dần), chạy bộ 6 kịch bản chiến lược, chạy bộ **Đối chứng 6 kịch bản Di chuyển (A–F)**, và xem bảng thống kê `Mean ± Std`, `Min / Max` cùng biểu đồ cột so sánh.

## 7. Cài đặt (`/settings`) & Hướng dẫn (`/help`)
- Cài đặt: Chuyển Dark/Light Mode, tải về toàn bộ CSV/JSON và chỉnh cấu hình.
- Hướng dẫn: Tóm tắt quy trình vận hành và các giới hạn khoa học V1.0–V1.2.

---

# Chương 19: Từ điển Tham số Cấu hình (Configuration Dictionary)

Tham chiếu: `simulation/config.py`, `simulation/mobility/config.py`, `configs/default.json`.

## 1. Bảng Toàn bộ Tham số

| Tiếng Việt | Biến trong code | Kiểu | Mặc định | Ràng buộc hợp lệ | Tác động khi tăng |
|---|---|---|---|---|---|
| Số lượng tác tử | `num_agents` | `int` | `50` | `1 <= N <= grid_width * grid_height` | Tăng mật độ & tắc nghẽn; giảm tỉ lệ ô trống |
| Chiều rộng / cao lưới | `grid_width`, `grid_height` | `int` | `10`, `10` | `>= 1` | Giảm mật độ, mạng thưa hơn, A* chạy xa hơn |
| Tài nguyên tối thiểu / tối đa | `min_initial_resources`, `max_initial_resources` | `float` | `10.0`, `100.0` | `0 <= min <= max` | Thay đổi tổng tài nguyên khởi tạo |
| Ngưỡng tài nguyên | `resource_threshold` | `float` | `50.0` | `>= 0` | Ít tác tử dư thừa hơn, nhiều tác tử cần tìm kiếm hơn |
| Chia sẻ tối đa | `max_transfer_amount` | `float` | `5.0` | `> 0` | Cân bằng nhanh hơn mỗi giao dịch thành công |
| Số bước mô phỏng | `simulation_steps` | `int` | `500` | `>= 1` | Kéo dài thời gian hội tụ & tích lũy payoff |
| Kiểu vùng lân cận | `neighborhood_type` | `str` | `"moore"` | `"moore"` hoặc `"von_neumann"` | Moore (8 hướng) tạo nhiều cạnh P2P hơn Von Neumann (4 hướng) |
| Bán kính tương tác | `neighborhood_radius` | `int` | `1` | `>= 1` | Tăng số lân cận P2P & mở rộng tập đích A* |
| Hạt giống ngẫu nhiên | `random_seed` | `int` | `42` | Số nguyên | Tái lập chính xác vị trí, tài nguyên, thứ tự & quyết định |
| Tỷ lệ 4 chiến lược | `cooperator_ratio`, `defector_ratio`, `tit_for_tat_ratio`, `random_ratio` | `float` | `30, 30, 20, 20` | Tổng phải bằng `100.0` | Thay đổi tỷ lệ hợp tác toàn cục & mức độ Free-Riding |
| Xác suất hợp tác ngẫu nhiên | `random_cooperation_prob` | `float` | `0.5` | `[0.0, 1.0]` | Tăng mức độ hợp tác của nhóm `Random` |
| Ma trận lợi ích | `payoff_matrix.{T,R,P,S}` | `float` | `5, 3, 1, 0` | `T > R > P > S` và `2R > T + S` | Thay đổi điểm đánh giá chiến lược (không đổi tài nguyên) |
| Cho phép di chuyển | `mobility.mobility_enabled` | `bool` | `False` | `True` / `False` | Bật/tắt toàn bộ cơ chế quan sát, A*, mạng động |
| Thuật toán di chuyển | `mobility.movement_algorithm` | `enum` | `a_star` | `a_star` / `random_walk` | A* tìm đường có hướng; Random Walk đi ngẫu nhiên |
| Bán kính quan sát | `mobility.observation_radius` | `int` | `3` | `>= 1` | Mở rộng tầm nhìn tìm nguồn dư thừa, tăng chi phí A* |
| Tốc độ di chuyển | `mobility.movement_speed` | `int` | `1` | `>= 1` | Số ô tối đa đi được trong 1 bước |
| Chế độ lập lại kế hoạch | `mobility.replanning_mode` | `enum` | `event_driven` | `event_driven` / `every_step` | `every_step` tính lại A* mỗi bước, tốn CPU hơn |
| Khám phá ngẫu nhiên | `mobility.exploration_enabled` | `bool` | `True` | `True` / `False` | Khi tắt, tác tử đứng yên nếu không thấy mục tiêu |
| Bộ nhớ tìm kiếm | `mobility.resource_search_memory` | `bool` | `False` | `True` / `False` | Tránh mục tiêu từ chối liên tiếp `failed_request_limit` lần |
| Số lần từ chối / Cooldown | `failed_request_limit`, `target_cooldown_steps` | `int` | `3`, `10` | `>= 1` | Điều chỉnh độ nhạy và thời gian tránh đối tác ích kỷ |
| Chi phí tài nguyên di chuyển | `mobility.resource_movement_cost` | `float` | `0.0` | Luôn bằng `0.0` ở V1.2 | Bảo toàn tài nguyên tuyệt đối |

## 2. Phân biệt Các Khái niệm Dễ Nhầm lẫn
1. **Tốc độ hiển thị (`speed_ms`) vs Số bước mô phỏng (`simulation_steps`)**: `speed_ms` chỉ là độ trễ (ms) giữa 2 bước khi chạy tự động trên UI; `simulation_steps` là tổng số bước logic của mô phỏng.
2. **Bán kính quan sát (`observation_radius=3`) vs Bán kính tương tác (`neighborhood_radius=1`)**: Quan sát để tìm đường; tương tác để tạo cạnh P2P và trao đổi.
3. **Số lượt tương tác vs Số giao dịch tài nguyên**: Mọi cặp lân cận ghép đôi đều tạo 1 tương tác IPD, nhưng chỉ khi bên chia sẻ `COOPERATE` + có `surplus > 0` + bên nhận `deficit > 0` mới phát sinh giao dịch thành công.
4. **Chi phí tìm đường (`path_cost`) vs Chi phí tài nguyên (`resource_movement_cost`)**: `path_cost` là chi phí toán học trong A* (`1` mỗi bước), không trừ vào `agent.resources`.
5. **Tỷ lệ chiến lược vs Tỷ lệ hành động hợp tác (`cooperation_rate`)**: `Always Cooperate 30%` không có nghĩa `cooperation_rate = 30%` vì `Tit-for-Tat` và `Random` cũng có thể chọn `COOPERATE`.
6. **Tổng quãng đường đã đi (`total_distance_traveled`) vs Độ dài đường đi dự kiến (`path_length`)**: Một bên là quãng đường thực tế đã bước qua nhiều lượt; một bên là số bước còn lại/dự kiến của kế hoạch hiện tại.

---

# Chương 20: Tổng hợp Công thức Toán học (Mathematical Formulas)

Tất cả công thức dưới đây đều được đối chiếu trực tiếp với mã nguồn thực tế.

## 1. Lý thuyết Trò chơi (`simulation/game_theory.py`, `analytics/metrics.py`)
- **Payoff Matrix**: $(C,C)\to(R,R)$, $(C,D)\to(S,T)$, $(D,C)\to(T,S)$, $(D,D)\to(P,P)$ với điều kiện $T > R > P > S$ và $2R > T + S$.
- **Điểm lợi ích tích lũy**: $\Pi_i(T) = \sum_{k=1}^{I_i(T)} \pi_i(k)$ (`ResourceAgent.cumulative_payoff`).
- **Điểm lợi ích trung bình**: $\bar{\Pi} = \frac{1}{N}\sum_{i=1}^{N} \Pi_i$ (`compute_system_metrics`).
- **Điểm lợi ích TB / lượt tương tác**: $\bar{\Pi}_{\text{int}}(S) = \frac{\sum_{i \in S} \Pi_i}{\sum_{i \in S} I_i}$ (`compute_strategy_metrics`).

## 2. Trao đổi Tài nguyên (`simulation/resource_exchange.py`)
- $\text{Surplus}_d = \max(0, R_d - \theta_d)$ (`get_surplus`)
- $\text{Deficit}_r = \max(0, \theta_r - R_r)$ (`get_deficit`)
- $\text{Transfer} = \min(\text{Surplus}_d, \text{Deficit}_r, M_{\max})$ (`_transfer`)
- **Bảo toàn tài nguyên**: $\sum_{i=1}^{N} R_i(t) = \sum_{i=1}^{N} R_i(0)$ (`verify_resource_conservation`).

## 3. Không gian & Tìm đường A* (`simulation/mobility/heuristics.py`, `astar.py`, `target_selection.py`)
- **Manhattan**: $d_1(a, b) = |x_1 - x_2| + |y_1 - y_2|$ (`manhattan_distance`).
- **Chebyshev**: $d_\infty(a, b) = \max(|x_1 - x_2|, |y_1 - y_2|)$ (`chebyshev_distance`).
- **Hàm đánh giá A***: $f(n) = g(n) + h(n)$ với $h(n) = \min_{g \in G_{\text{valid}}} d(n, g)$ (`multi_goal_heuristic`).
- **Điểm mục tiêu (Heuristic của dự án)**: $\text{score}_{ij} = \frac{\text{Surplus}_j}{\text{PathLength}_{ij} + 1}$ (`select_best_target`).

## 4. Thống kê & Bất bình đẳng (`analytics/metrics.py`)
- **Hệ số Gini**:
  $$G = \frac{\sum_{i=1}^{N}\sum_{j=1}^{N} |R_i - R_j|}{2 N^2 \bar{R}} \in [0, 1]$$
  (`compute_gini_coefficient`; trả về `0.0` nếu $N=0$ hoặc $\bar{R} \le 0$).
- **Độ lệch chuẩn tổng thể**: $\sigma = \sqrt{\frac{1}{N}\sum_{i=1}^{N}(R_i - \bar{R})^2}$ (`np.std(arr, ddof=0)`).
- **Tỷ lệ hợp tác / không hợp tác**: $\text{CoopRate} = \frac{N_C}{N_C + N_D} \times 100\%$ (`None` khi $N_C + N_D = 0$).
- **Tỷ lệ đủ tài nguyên**: $\text{SuffRate} = \frac{|\{i : R_i \ge \theta_i\}|}{N} \times 100\%$.

## 5. Đồ thị Mạng P2P Động (`analytics/network_metrics.py`)
- **Bậc trung bình**: $\bar{k} = \frac{2|E(t)|}{N}$.
- **Mật độ mạng**: $D(t) = \frac{2|E(t)|}{N(N-1)}$ (với $N > 1$).
- **Tỷ lệ tác tử cô lập**: $\text{IsoRate}(t) = \frac{|\{v \in V : \deg(v) = 0\}|}{N} \times 100\%$.

---

# Chương 21: Từ điển Chỉ số Nghiên cứu (Metrics Dictionary)

Tham chiếu: `analytics/metrics.py`, `analytics/mobility_metrics.py`, `analytics/network_metrics.py`.

| Metric Key | Tên tiếng Việt | Đơn vị | Loại | Ý nghĩa & Lưu ý diễn giải |
|---|---|---|---|---|
| `gini_coefficient` | Hệ số Gini | `[0, 1]` | Trạng thái bước | `0`: bình đẳng tuyệt đối; `1`: bất bình đẳng cực đại. **Lưu ý**: Gini thấp không đồng nghĩa mọi tác tử đều đủ ngưỡng nếu tổng tài nguyên hệ thống thấp. |
| `cooperation_rate` | Tỷ lệ hợp tác (tích lũy) | `%` | Tích lũy | `N_C / (N_C + N_D) * 100`. Hiển thị `Chưa có dữ liệu` ở bước 0. Khác với tỷ lệ chiến lược `Always Cooperate`. |
| `step_cooperation_rate` | Tỷ lệ hợp tác (bước) | `%` | Theo bước | Phản ánh hành vi tại đúng bước $t$, nhạy với thay đổi trạng thái Tit-for-Tat. |
| `resource_sufficiency_rate` | Tỷ lệ đủ tài nguyên | `%` | Trạng thái bước | Tỷ lệ tác tử có `resources >= threshold`. Bị giới hạn bởi tổng tài nguyên đóng của hệ thống. |
| `average_payoff` | Điểm lợi ích trung bình | điểm | Tích lũy | Dùng `average_payoff_per_interaction` khi so sánh chiến lược để tránh sai lệch do khác số lượt tương tác. |
| `successful_transaction_count` | Số lượt trao đổi thành công | lượt | Tích lũy | Chỉ đếm các giao dịch thực sự chuyển `amount > 0`. |
| `total_movements` | Tổng lượt di chuyển | lượt | Tích lũy | Tổng số bước dịch chuyển vị trí thực tế (không tính các bước đứng yên). |
| `pathfinding_count` | Số lần chạy A* | lần | Tích lũy | Số lần gọi `run_multi_goal_astar`; tăng mạnh ở chế độ `EVERY_STEP`. |
| `replanning_count` | Số lần lập lại kế hoạch | lần | Tích lũy | Số lần kích hoạt Repeated A* khi đã có mục tiêu trước đó. |
| `network_density` | Mật độ mạng P2P | `[0, 1]` | Trạng thái bước | Tỷ lệ cạnh thực tế trên tổng cạnh tối đa của đồ thị vô hướng. |
| `isolated_agent_count` | Số tác tử cô lập | tác tử | Trạng thái bước | Số node có `degree == 0` (không có lân cận để ghép cặp). |

---

# Chương 22: Hướng dẫn Đọc và Diễn giải Biểu đồ (Chart Interpretation)

Tham chiếu: `frontend/src/charts/SimulationCharts.tsx`, `OverviewPage.tsx`, `SimulationPage.tsx`, `ExperimentComparePage.tsx`.

1. **Tỷ lệ hợp tác theo thời gian (`cooperation_rate`)**:
   - Trục X: Bước mô phỏng; Trục Y: `%` (`0–100`).
   - *Xu hướng giảm dần rồi đi ngang*: Nhóm `Tit-for-Tat` ban đầu hợp tác (`C`), sau khi gặp `Always Defect` chuyển sang trả đũa (`D`) và ổn định ở mức cân bằng.
2. **Hệ số Gini theo thời gian (`gini_coefficient`)**:
   - Trục X: Bước mô phỏng; Trục Y: `[0, 1]`.
   - *Xu hướng giảm*: Tài nguyên đang chảy từ tác tử dư thừa sang tác tử thiếu hụt. *Đi ngang*: Không còn cặp lân cận thỏa mãn điều kiện chia sẻ (hết dư thừa hoặc bị chặn bởi `Always Defect`).
3. **Tỷ lệ tác tử đủ tài nguyên theo thời gian (`resource_sufficiency_rate`)**:
   - *Tăng*: Nhiều tác tử vượt ngưỡng `50.0`. *Đi ngang ở <100%*: Có thể do tổng tài nguyên không đủ hoặc tác tử thiếu bị cô lập/gặp Defector.
4. **Phân bố chiến lược & Điểm lợi ích trung bình theo chiến lược**:
   - Biểu đồ cột màu chuẩn (`Xanh lá`: Always Cooperate, `Đỏ`: Always Defect, `Xanh dương`: Tit-for-Tat, `Vàng`: Random).
   - *Diễn giải*: Nếu cột `Always Defect` cao nhất về Payoff nhưng cột tài nguyên không cao hơn nhiều, điều đó phản ánh Payoff chỉ là điểm trò chơi, không đồng nghĩa với hiệu quả phân phối.
5. **Phân bố tài nguyên giữa các tác tử (Histogram)**:
   - Trục X: Khoảng tài nguyên (`0-10`, `10-20`, ..., `90-100`); Trục Y: Số tác tử.
   - *Diễn giải*: Khi chia sẻ hiệu quả, phân phối thu hẹp và tập trung quanh ngưỡng `50`.
6. **Số lượt di chuyển tích lũy & Số tác tử đang tìm kiếm**:
   - *Số lượt di chuyển tăng chậm rồi dừng*: Tác tử đã tìm được nguồn và đạt ngưỡng. *Tăng tuyến tính mãi*: Có thể đang chạy `Random Walk` hoặc kẹt bởi `Always Defect` khi tắt `Search Memory`.
7. **Số kết nối P2P & Mật độ mạng P2P theo thời gian**:
   - Cho biết tác tử di chuyển có xu hướng tụ cụm lại quanh nguồn tài nguyên (mật độ tăng) hay phân tán.
8. **Biểu đồ So sánh thí nghiệm (`ExperimentComparePage.tsx`)**:
   - So sánh đồng thời `Tỷ lệ hợp tác (%)`, `Tỷ lệ đủ tài nguyên (%)` và `Hệ số Gini (×100)` giữa các kịch bản Batch.

---

# Chương 23: Hướng dẫn Đọc Nhật ký & A* Trace (Journal Interpretation)

## 1. Nhật ký Tương tác (`InteractionJournalPage.tsx`)
Mỗi dòng ghi lại một cặp ghép đôi `(agent_a_id, agent_b_id)` tại `step`:
- `action_a`, `action_b`: Quyết định đồng thời.
- `reason_a`, `reason_b`: Mã lý do được Việt hóa (ví dụ: `OPPONENT_LAST_DEFECT` → *"Đối phương đã không hợp tác trong lần tương tác trước."*).
- `transferred_resources`: Tổng lượng tài nguyên chuyển giao (có thể bằng `0` dù cả hai đều `COOPERATE` nếu không có bên nào vừa dư thừa vừa thiếu hụt).

## 2. Nhật ký Trao đổi Tài nguyên (`TransactionJournalPage.tsx`)
- Chỉ ghi nhận chuyển giao tài nguyên P2P: `donor_id`, `receiver_id`, `resources_before`, `transfer_amount`, `resources_after`, `status` (`Thành công` / `Đã bỏ qua`), `reason`.
- Kiểm chứng nhanh bảo toàn: `(donor_after + receiver_after) == (donor_before + receiver_before)`.

## 3. Nhật ký Di chuyển (`MovementJournalPage.tsx`)
- Ghi lại mọi bước dịch chuyển vị trí thực tế: `previous_position` → `new_position`, `target_agent_id`, `movement_algorithm` (`Tìm đường A*` / `Ngẫu nhiên`), `path_length_after`, `movement_status`, `replanning_trigger`, `expanded_nodes_count`, `pathfinding_execution_time`.
- Không tạo bản ghi khi tác tử đứng yên (`path_blocked`, `resource_sufficient`, `waiting_for_interaction`).

## 4. A* Algorithm Trace (`PathfindingInspector.tsx`)
- Hiển thị bảng giá trị thực tế `g(n)` (chi phí từ Start), `h(n)` (ước lượng tới tập đích hợp lệ), `f(n) = g(n) + h(n)` và `Node cha` của các ô đã được A* đưa vào hàng đợi ưu tiên `heapq`.

---

# Chương 24: Nghiên cứu Điển hình Tác tử (Agent Case Studies)

Dữ liệu trích xuất trực tiếp từ phiên chạy thực tế `50` tác tử, `500` bước, `seed=42`, `mobility_enabled=True, observation_radius=3` (`benchmark_results/agent_case_studies.json`):

| Mã Tác tử | Chiến lược | Vị trí đầu → cuối | Tài nguyên đầu → cuối | Điểm lợi ích | Lượt tương tác | Lượt di chuyển | Chạy A* / Replan | Trạng thái cuối |
|---|---|---|---|---|---|---|---|---|
| **#2** | Luôn hợp tác (`always_cooperate`) | `(1,4) → (3,3)` | `30,36 → 37,44` | `306,0` | `382` | `2` | `10 / 0` | `Đang chờ tương tác` |
| **#18** | Luôn ích kỷ (`always_defect`) | `(4,9) → (2,7)` | `17,05 → 50,00` | `1.091,0` | `467` | `2` | `18 / 1` | `Đứng yên (đã đủ tài nguyên)` |
| **#14** | Có qua có lại (`tit_for_tat`) | `(6,0) → (6,0)` | `46,78 → 46,78` | `201,0` | `202` | `0` | `7 / 0` | `Đang chờ tương tác` |
| **#43** | Ngẫu nhiên (`random`) | `(0,6) → (1,5)` | `17,05 → 50,00` | `1.085,0` | `396` | `1` | `11 / 1` | `Đứng yên (đã đủ tài nguyên)` |

### Phân tích thực tế:
- **Tác tử #18 (Luôn ích kỷ)**: Khởi đầu chỉ có `17,05` đơn vị (thiếu), chạy A* di chuyển 2 bước tới `(2,7)`, hưởng lợi (*Free-Riding*) từ tác tử hợp tác lân cận cho đến khi đạt `50,00` đơn vị rồi dừng di chuyển (`resource_sufficient`), đồng thời tích lũy điểm lợi ích cao nhất (`1.091,0`).
- **Tác tử #2 (Luôn hợp tác)**: Di chuyển 2 bước tới `(3,3)`, nhận được `7,08` đơn vị (`30,36 → 37,44`), nhưng vẫn thiếu so với ngưỡng `50` và đang chờ tương tác với mục tiêu (do `Search Memory` tắt).
- **Tác tử #14 (Có qua có lại)**: Khởi đầu `46,78`, giữ nguyên vị trí `(6,0)` vì đã ở trong phạm vi tương tác của đối tác lân cận (`waiting_for_interaction`).

---

# Chương 25: Ví dụ Mô phỏng Từng bước (Worked 8-Agent Example)

Dữ liệu thật từ `benchmark_results/worked_8agent_example.json` (`8` tác tử, lưới `5×5`, `seed=42`, `mobility_enabled=True, observation_radius=3`, `threshold=50`, `max_transfer=5`):

## 1. Trạng thái Khởi tạo (Step 0)
- **Tổng tài nguyên**: `359,74` đơn vị | **Số cạnh P2P ban đầu**: `6` | **Gini**: `0,2512` | **Đủ tài nguyên**: `37,50%` (`3/8` tác tử).
- Tác tử dư thừa: **#3** (`61,34`, `(2,1)`), **#6** (`89,23`, `(4,0)`), **#7** (`51,04`, `(4,3)`).
- Tác tử thiếu tài nguyên: **#1** (`27,03`, `(1,2)`), **#2** (`45,67`, `(3,2)`), **#4** (`29,04`, `(3,4)`), **#5** (`34,95`, `(1,3)`), **#8** (`21,44`, `(0,4)`).

## 2. Diễn biến Bước 1 (`Step 1`)
- **Pha Di chuyển (Movement)**:
  - **#2** (`45,67`) đi từ `(3,2)` → `(3,1)` để tiếp cận mục tiêu **#6** (`89,23`).
  - **#4** (`29,04`) đi từ `(3,4)` → `(3,3)` tiếp cận mục tiêu **#7** (`51,04`).
  - **#5** (`34,95`) đi từ `(1,3)` → `(1,2)`? *(Không, `(1,2)` bị #1 chiếm!)* → Thực tế #5 khám phá/tiến sang ô trống kề cận.
  - **#8** (`21,44`) đi từ `(0,4)` → `(1,4)`.
- **Pha Cập nhật Mạng P2P**: Số cạnh tăng từ `6` lên `8` cạnh!
- **Pha Tương tác & Trao đổi**:
  - **#1** (`always_cooperate`) gặp **#3** (`tit_for_tat`, dư `11,34`): cả hai chọn `COOPERATE` → #3 chuyển **5,00** đơn vị cho #1 (`#1: 27,03 → 32,03`, `#3: 61,34 → 56,34`).
  - Tổng tài nguyên sau Step 1 vẫn chính xác bằng **`359,74`**!

## 3. Diễn biến Bước 2 & Bước 3
- Qua Step 2 và Step 3, các tác tử tiếp tục di chuyển A*, tái cấu trúc mạng P2P (`8` cạnh), tương tác IPD và bảo toàn tổng tài nguyên tuyệt đối ở mức `359,74` đơn vị.
*(Toàn bộ JSON chi tiết từng tác tử ở Step 0..3 được lưu tại `docs/project_handbook/benchmark_results/worked_8agent_example.json`.)*

---

# Chương 26: Hướng dẫn Sử dụng Hệ thống (User Manual)

## 1. Yêu cầu Hệ thống & Cài đặt (Windows PowerShell)
- **Python**: 3.11+ (đã kiểm thử trên 3.14.4).
- **Node.js**: 18+ (đã kiểm thử trên v24.15.0).
```powershell
cd "d:\BTL BLOCK C\decentralized_resource_simulation"
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
cd frontend
npm install
```

## 2. Khởi chạy Hệ thống
- **Cách 1 (Khuyên dùng)**: Chạy `.\start.ps1` ở thư mục gốc.
  - **Backend FastAPI**: `http://127.0.0.1:8010` (Swagger Docs: `http://127.0.0.1:8010/docs`)
  - **Frontend React**: `http://localhost:5175`
- **Cách 2 (Thủ công)**:
  ```powershell
  # Terminal 1
  .\.venv\Scripts\python.exe -m uvicorn backend.main:app --host 127.0.0.1 --port 8010
  # Terminal 2
  cd frontend; npm run dev
  ```
- **Chế độ không giao diện (Headless)**: `.\.venv\Scripts\python.exe run_headless.py --mode single --steps 500 --seed 42`

## 3. Chạy Phiên Mô phỏng Đầu tiên & Mô phỏng A*
1. Mở `http://localhost:5175`, chọn **Mô phỏng** trên Sidebar.
2. Để chạy chế độ V1.2: bật **Cho phép tác tử di chuyển**, chọn **Tìm đường A***, đặt `Bán kính quan sát = 3`, `Tốc độ = 1`, nhấn **Khởi tạo**.
3. Nhấn **Bắt đầu** hoặc **Chạy một bước**. Click lên một tác tử thiếu tài nguyên trên lưới SVG để xem vùng quan sát (xanh nhạt), đường đi A* (nét đứt xanh), và mở **Chi tiết tác tử** để xem bảng `g(n), h(n), f(n)` tại `PathfindingInspector`.
4. Vào **Cài đặt** hoặc các trang **Nhật ký** để tải về file CSV/JSON (`utf-8-sig`, mở trực tiếp trên Excel không lỗi font tiếng Việt).

---

# Chương 27: 10 Bộ Cấu hình Khuyến nghị (Configuration Presets)

| Preset | Mục tiêu | Cấu hình chính (khác mặc định) | Chỉ số cần quan sát & Kỳ vọng lý thuyết |
|---|---|---|---|
| **1. Basic Demo** | Làm quen hệ thống | Mặc định (`50` tác tử, `10×10`, `seed=42`, `mobility=False`) | Gini giảm nhẹ, Bảo toàn = `True` |
| **2. Full Cooperation** | Cộng đồng hợp tác 100% | `cooperator_ratio=100%` | `cooperation_rate = 100%`, Gini giảm nhanh nhất |
| **3. Full Defection** | Đối chứng ích kỷ 100% | `defector_ratio=100%` | `cooperation_rate = 0%`, `transactions = 0`, Gini không đổi |
| **4. Mixed Strategies** | Quan sát 4 chiến lược | `30% C / 30% D / 20% TFT / 20% R` | So sánh `avg_payoff_per_interaction` & `Free-Riding` |
| **5. Tit-for-Tat Dominant** | Nghiên cứu bộ nhớ đối tác | `10% C / 10% D / 80% TFT` | TFT duy trì hợp tác cao và cô lập hành vi ích kỷ |
| **6. A* Resource Seeking** | Tác tử tìm đường A* | `mobility_enabled=True`, `a_star`, `R=3`, `search_memory=False` | Tăng `sufficiency_rate` & giảm Gini so với Static |
| **7. Dynamic Obstacles** | Quan sát Repeated A* | `50` tác tử, `8×8`, `mobility=True`, `EVENT_DRIVEN` | `replanning_count` tăng khi đường bị chiếm dụng |
| **8. Random Walk vs A*** | So sánh thuật toán di chuyển | Chạy `B_RandomWalk` vs `C_AStar_R3` cùng seed | So sánh `total_movements` và `sufficiency_rate` |
| **9. Search Memory** | Tránh mục tiêu ích kỷ | `mobility=True`, `resource_search_memory=True`, `limit=3`, `cooldown=10` | Tránh kẹt tại Defector; `sufficiency_rate` tăng cao |
| **10. High Density** | Tác động mật độ cao | `85` tác tử trên `10×10`, `mobility=True` | `network_density` cao, nhiều `path_blocked` |

---

# Chương 28: Phương pháp Thiết kế Thí nghiệm Khoa học (Experiment Methodology)

Tham chiếu: `analytics/experiment_runner.py`, `analytics/comparison.py`, `backend/adapters/simulation_adapter.py::run_mobility_comparison`.

1. **Nguyên tắc Kiểm soát Biến (Controlled Experiment)**:
   - Khi so sánh 6 kịch bản chiến lược hoặc 6 kịch bản Di chuyển (A–F), hàm `generate_shared_initial_conditions()` tạo cùng danh sách `initial_resources` và `initial_positions` cho từng seed tương ứng (`seed + i`).
   - **Biến độc lập**: Tỷ lệ chiến lược hoặc cấu hình Mobility (`algorithm`, `observation_radius`, `replanning_mode`, `resource_search_memory`).
   - **Biến phụ thuộc**: `cooperation_rate`, `resource_sufficiency_rate`, `gini_coefficient`, `average_payoff`, `successful_transaction_count`, `total_movements`, `pathfinding_count`, `replanning_count`, `network_density`.
2. **Batch Experiment & Đa Seed**:
   - Mặc định chạy `10` lần lặp với các hạt giống độc lập, thống kê `Mean`, `Standard Deviation`, `Min`, `Max`.
   - **Không kết luận từ 1 seed duy nhất**: Một kết quả trên `seed=42` có thể chịu ảnh hưởng ngẫu nhiên từ vị trí khởi tạo ban đầu.
3. **Cô lập Phiên chính**:
   - Mọi thí nghiệm trong Phòng thí nghiệm khởi tạo `ResourceSharingModel` mới hoàn toàn, không làm thay đổi trạng thái phiên mô phỏng chính trên Dashboard.

---

# Chương 29: Kết quả Thực nghiệm Đối chứng Thực tế (Actual Benchmark Results)

Tất cả số liệu dưới đây được chạy trực tiếp bởi mô hình thực tế (`docs/project_handbook/benchmark_results/benchmark_a_to_f_seed42.json`) với cấu hình: `50` tác tử, lưới `10×10`, tài nguyên `[10, 100]`, ngưỡng `50`, chia sẻ tối đa `5`, `500` bước, `seed=42`, `30% C / 30% D / 20% TFT / 20% R`.

| Nhóm thí nghiệm | Thời gian (s) | Tỷ lệ hợp tác (%) | Tỷ lệ đủ TN (%) | Hệ số Gini | Lợi ích TB | Tổng tương tác | Giao dịch thành công | Tổng TN chuyển | Lượt di chuyển | Số lần A* | Replan | Mật độ mạng |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **A – Static Mode** | 15,968 | 51,58% | 76,00% | 0,1875 | 941,40 | 10.787 | 51 | 208,74 | 0 | 0 | 0 | 0,0718 |
| **B – Random Walk (R=3)** | 18,857 | 51,95% | 94,00% | 0,0681 | 960,00 | 10.744 | 102 | 428,76 | 2.823 | 0 | 0 | 0,0824 |
| **C – A* Local (R=3, Event)** | 19,498 | 50,11% | 86,00% | 0,1233 | 948,74 | 10.892 | 76 | 330,97 | 13 | 229 | 4 | 0,0849 |
| **D – A* Wide (R=5, Event)** | 17,866 | 50,08% | 84,00% | 0,1272 | 952,82 | 10.961 | 74 | 322,73 | 16 | 438 | 4 | 0,0849 |
| **E – A* + Search Memory** | 20,265 | 51,40% | **98,00%** | 0,0841 | 967,50 | 11.101 | 98 | 403,24 | 229 | 799 | 122 | 0,0873 |
| **F – A* Every-Step (R=3)** | 20,013 | 50,08% | 80,00% | 0,1428 | 948,98 | 10.903 | 69 | 295,11 | 21 | 38.767 | 5.112 | 0,0824 |

### Nhận xét Khoa học từ Số liệu Thực tế
1. **Bảo toàn tài nguyên**: Tổng tài nguyên ở tất cả 6 nhóm luôn giữ nguyên tuyệt đối `2.695,14` đơn vị; `isolated_agent_count = 0` ở cả 6 nhóm.
2. **Tại sao `E – A* + Search Memory` đạt hiệu quả cao nhất (`98,00%` đủ tài nguyên)?**: Khi tắt `Search Memory` (`C`, `D`, `F`), tác tử thiếu tài nguyên tìm được nguồn dư thừa nhưng nếu nguồn đó là `Always Defect`, tác tử sẽ đứng chờ vô thời hạn (`movements` chỉ `13–21`). Khi bật `Search Memory` (`E`), sau 3 lần bị từ chối tác tử né tránh Defector và tìm nguồn hợp tác khác (`229` bước di chuyển, `122` lần replan), đạt **98,00% đủ tài nguyên** với số bước di chuyển **ít hơn 12 lần** so với `Random Walk` (`2.823` bước).
3. **Chi phí `EVERY_STEP` (`F`)**: Số lần chạy A* tăng vọt lên `38.767` lần (gấp `169×` so với `C`) nhưng không cải thiện kết quả phân phối (`80,00%`), chứng minh giá trị của kiến trúc `EVENT_DRIVEN`.

---

# Chương 30: Hướng dẫn Diễn giải Kết quả Mô phỏng (Result Interpretation)

| Trường hợp | Dấu hiệu nhận biết | Nguyên nhân có thể | Cách kiểm tra & Kết luận đúng |
|---|---|---|---|
| **1. Hợp tác cao nhưng giao dịch thấp** | `cooperation_rate > 70%`, `tx` thấp | Các cặp hợp tác đều dư thừa hoặc đều thiếu, hoặc không có cặp `(Surplus, Deficit)` kề nhau | Kiểm tra `TransactionJournal` lý do `INSUFFICIENT_RESOURCES` / `RECEIVER_NOT_DEFICIENT` |
| **2. Ích kỷ có Payoff cao hơn Hợp tác** | `Always Defect` đứng đầu `avg_payoff` | Hưởng `T=5` khi gặp `Always Cooperate` hoặc lần đầu gặp `Tit-for-Tat` | Không đồng nhất Payoff cao với hiệu quả phân phối tài nguyên |
| **3. Gini giảm nhưng Sufficiency không tăng** | Gini giảm, `sufficiency_rate` đi ngang | Tài nguyên chuyển cho người nghèo nhưng chưa đủ giúp họ vượt ngưỡng `50` | Xem Histogram tài nguyên quanh mốc `40–49` |
| **4. Gini đi ngang sau nhiều bước** | Đường Gini phẳng | Hệ thống đạt trạng thái dừng cục bộ (hết cặp có thể chia sẻ hoặc bị chặn bởi Defector) | Kiểm tra `step_successful_transaction_count == 0` |
| **5. Tổng tài nguyên không đổi** | `total_resources` là đường thẳng ngang | Hệ thống đóng bảo toàn tài nguyên | Khẳng định giao thức P2P không sinh/mất tài nguyên |
| **6. A* tìm đường OK nhưng không nhận TN** | `pathfinding_success_rate` cao, `tx` thấp | Tiếp cận phải `Always Defect` hoặc đối tác hết dư thừa trước khi ghép cặp | Bật `Search Memory` hoặc kiểm tra `InteractionJournal` |
| **7. Di chuyển nhiều nhưng vẫn thiếu TN** | `total_movements` cao, `sufficiency_rate` thấp | Đang dùng `Random Walk` hoặc mục tiêu hợp tác quá ít | So sánh `A* + Search Memory` vs `Random Walk` |
| **8. A* kém hơn Random Walk (khi tắt Search Memory)** | Như B (`94%`) vs C (`86%`) | A* tối ưu ngắn hạn dẫn tới kẹt cạnh nguồn `Always Defect` gần nhất | Đã quan sát thực tế ở Chương 29! Bật `Search Memory` để khắc phục |
| **9. Repeated A* kích hoạt nhiều** | `replanning_count` tăng nhanh | Mật độ cao (ô bị chặn liên tục) hoặc đang bật `EVERY_STEP` | Kiểm tra `replanning_trigger` trong `MovementJournal` |
| **10. Mạng P2P đông nhưng hợp tác thấp** | `edge_count` cao, `cooperation_rate` thấp | Tỷ lệ `Always Defect` cao hoặc `Tit-for-Tat` đã chuyển sang trả đũa | Kiểm tra phân bố chiến lược |
| **11. Tác tử thiếu nhưng đứng yên** | `movement_status = stationary / no_valid_path / waiting` | Bị bao vây kín, không thấy nguồn dư trong `R`, hoặc đang đứng cạnh mục tiêu | Kiểm tra `PathfindingInspector` & `Observation` |
| **12. Search Memory đổi đối tác** | `replan_count` tăng, `avoid_until_step` có giá trị | Đối tác từ chối liên tiếp `>= failed_request_limit` lần | Xem `GET /agents/{id}/search-memory` |
| **13. Tới cạnh mục tiêu nhưng chưa ghép cặp** | `waiting_for_interaction` | Mục tiêu đã ghép cặp với lân cận khác trong bước đó | Đúng quy tắc ghép cặp 1-1 mỗi bước của V1.1 |
| **14. Không thể đạt 100% đủ ngưỡng** | `total_resources < N * threshold` | Tổng tài nguyên ban đầu nhỏ hơn tổng ngưỡng cần thiết | Giới hạn vật lý của hệ thống đóng |

---

# Chương 31: Phân tích Hiệu năng & Độ phức tạp (Performance Analysis)

## 1. Độ phức tạp Thuật toán (Mỗi bước mô phỏng, $N$ tác tử, $W \times H$ ô, bán kính quan sát $R$)
- **Local Observation**: $O(N \cdot (2R+1)^2)$ (chỉ kiểm tra ô trong hộp biên quanh các tác tử thiếu tài nguyên).
- **A* Pathfinding**: Mỗi lần gọi `run_multi_goal_astar` duyệt tối đa $V \le (2R+1)^2$ ô với `heapq` → $O(V \log V)$. Với $R=3$, $V \le 49$, cực nhanh. Ở chế độ `EVERY_STEP`, nếu nhiều tác tử chưa đủ ngưỡng, số lần gọi A* tăng lên rất cao (`38.767` lần trong 500 bước ở nhóm F so với `229` lần ở nhóm C).
- **Dynamic P2P Network Update**: `build_p2p_network` gọi `get_neighbors` cho $N$ tác tử → $O(N \cdot (2r_{\text{int}}+1)^2)$ với $r_{\text{int}}=1$ (tối đa 8 ô/tác tử).
- **Interaction Phase**: $O(N)$ ghép cặp & tính Payoff.
- **DataCollector & Gini**: `compute_gini_coefficient` dùng ma trận NumPy `O(N^2)` vector hóa (`diff_matrix = np.abs(arr[:, None] - arr[None, :])`). Với $N=50$, $N^2 = 2.500$ phần tử (~microsecond); nhưng nếu tăng lên $N=1.000$ ($N^2 = 10^6$), cần cân nhắc công thức Gini `O(N log N)` dựa trên sắp xếp nếu mở rộng quy mô lớn.

## 2. Thời gian Thực thi Đo được Thực tế (`50` tác tử, `10×10`, `500` bước, `seed=42`)
- **Static Mode (A)**: `15,968 s`
- **Random Walk (B)**: `18,857 s`
- **A* Event-Driven R=3 (C)**: `19,498 s`
- **A* + Search Memory (E)**: `20,265 s`
- **A* Every-Step (F)**: `20,013 s`
*(Đo trên Python 3.14.4 Windows, bao gồm đầy đủ `DataCollector` 501 bước và ghi toàn bộ nhật ký.)*

---

# Chương 32: Kiểm thử Phần mềm & Kiểm chứng Khoa học (Testing & Validation)

## 1. Tổng hợp Bộ Kiểm thử Thực tế
- **Pytest Backend & Core (`tests/` + `backend/tests/`)**: **49/49 PASSED** (`50,95s`).
  - `test_game_theory.py` (5 tests): Kiểm tra T/R/P/S & từ chối ma trận không hợp lệ.
  - `test_strategies.py` (4 tests): Kiểm tra 4 chiến lược & cách ly quyết định đồng thời.
  - `test_resource_exchange.py` (4 tests): Bảo toàn tài nguyên, Free-Riding, giới hạn thặng dư/thiếu hụt, tách biệt Payoff.
  - `test_agent.py` (2 tests): Chỉ tương tác lân cận, không tự tương tác, không ghép trùng trong 1 bước.
  - `test_model.py` (8 tests): Tích hợp 50 tác tử × 500 bước & tất cả 6 kịch bản mẫu.
  - `test_metrics.py` (3 tests): Gini=0 khi đồng đều, xử lý mẫu số 0, phân biệt Step vs Cumulative.
  - `test_reproducibility.py` (2 tests): Tái lập cùng seed & cô lập thí nghiệm.
  - `test_experiments.py` (2 tests): Batch experiment & điều kiện khởi tạo dùng chung.
  - `test_observation.py` (2 tests): Bán kính quan sát, ô `UNKNOWN`, loại trừ bản thân.
  - `test_astar.py` (2 tests): Đối chứng tối ưu A* bằng BFS trên Moore & Von Neumann, không đi vào `OCCUPIED`.
  - `test_target_selection.py` (1 test): Chấm điểm `surplus/(path_length+1)` & hòa tái lập.
  - `test_movement.py` (6 tests): 6 kịch bản xác minh Section 33 + Determinism + Static Regression đối chiếu `baseline_v1_0.json`.
  - `test_dynamic_network.py` (2 tests): Cạnh động `G(t)`, bảo toàn `opponent_memory` TFT, `SearchMemory` cooldown.
  - `backend/tests/test_api.py` & `test_api_v12.py` (6 tests): Toàn bộ REST endpoints V1.1/V1.2 & WebSocket `/ws/simulation`.
- **Vitest Frontend (`frontend/src/test/App.test.tsx`)**: **4/4 PASSED**, `tsc -b && vite build` thành công.

---

# Chương 33: Từ điển Dữ liệu Xuất (Data Dictionary & Exports)

Tất cả các file CSV xuất bằng mã hóa `utf-8-sig` (tương thích Excel Windows), giữ nguyên giá trị số thô phục vụ phân tích khoa học (`pandas`, `R`, `Python`).

1. **`configuration.json`** (`/api/v1/export/config`): Toàn bộ `SimulationConfig` bao gồm `payoff_matrix` và `mobility`.
2. **`system_metrics.csv`** (`/api/v1/export/metrics`): Chuỗi thời gian từ Step 0..T gồm `step`, `total_agents`, `total_resources`, `average_resources`, `resource_std`, `min_resources`, `max_resources`, `gini_coefficient`, `resource_sufficiency_rate`, `cooperation_rate`, `defection_rate`, `total_payoff`, `average_payoff`, `interaction_count`, `successful_transaction_count`, `total_transferred_resources`, `total_movements`, `searching_agents_count`, `pathfinding_count`, `replanning_count`, `edge_count`, `network_density`, `isolated_agent_count`.
3. **`agent_metrics.csv`** (`/api/v1/export/agents`): Trạng thái cuối của từng tác tử (`agent_id`, `strategy`, `position`, `initial_resources`, `current_resources`, `resource_status`, `cumulative_payoff`, `cooperation_count`, `defection_count`, `interaction_count`, `resources_sent`, `resources_received`, `successful_transactions`, `last_action`).
4. **`interaction_journal.csv`** (`/api/v1/export/interactions`): `interaction_id`, `step`, `agent_a_id`, `agent_b_id`, `strategy_a`, `strategy_b`, `action_a`, `action_b`, `payoff_a`, `payoff_b`, `reason_a`, `reason_b`, `transferred_resources`, `transaction_status`.
5. **`transaction_journal.csv`** (`/api/v1/export/transactions`): `transaction_id`, `step`, `donor_id`, `receiver_id`, `donor_strategy`, `receiver_strategy`, `donor_resources_before`, `receiver_resources_before`, `transfer_amount`, `donor_resources_after`, `receiver_resources_after`, `status`, `reason`.
6. **`movement_journal.csv`** (`/api/v1/export/movements`): `movement_id`, `simulation_id`, `step`, `agent_id`, `strategy`, `resources_before`, `previous_position`, `new_position`, `movement_algorithm`, `movement_type`, `target_agent_id`, `target_resources`, `path_length_before`, `path_length_after`, `movement_status`, `movement_reason`, `replanning_trigger`, `pathfinding_execution_time`, `expanded_nodes_count`.

---

# Chương 34: Hướng dẫn Xử lý Sự cố (Troubleshooting Guide)

| Triệu chứng | Nguyên nhân có thể | Cách kiểm tra & Xử lý |
|---|---|---|
| Backend/Frontend không khởi động do trùng cổng | Port `8000`/`5173` bị tiến trình khác chiếm | Dùng cổng `8010` (Backend) và `5175` (Frontend) qua `.\start.ps1` |
| Header báo `Mất kết nối máy chủ` | Backend Uvicorn chưa chạy hoặc sai port proxy | Kiểm tra `http://127.0.0.1:8010/api/v1/health` và `frontend/vite.config.ts` |
| Sửa `Số lượng tác tử` nhưng lưới không đổi | Mới sửa bản nháp, chưa nhấn `Khởi tạo` | Nhấn nút **Khởi tạo** ở cuối bảng cấu hình |
| Nút `Khởi tạo` bị vô hiệu hóa | Mô phỏng đang ở trạng thái `Đang mô phỏng` | Nhấn **Tạm dừng** hoặc **Dừng mô phỏng** trước khi cấu hình lại |
| Tác tử thiếu tài nguyên không di chuyển | `Cho phép tác tử di chuyển` đang tắt (mặc định `False`) | Bật checkbox **Cho phép tác tử di chuyển** rồi nhấn **Khởi tạo** |
| Tác tử di chuyển nhưng `Nhật ký di chuyển` trống ở Bước 0 | Chưa chạy bước nào | Nhấn **Chạy một bước** hoặc **Bắt đầu** |
| Tác tử đứng yên dù bật Mobility | Bị bao vây kín, không thấy nguồn dư trong `R`, hoặc đang chờ cạnh mục tiêu | Xem `Trạng thái di chuyển` và `PathfindingInspector` ở `/agents` |
| `Hệ số Gini` không giảm thêm | Không còn cặp `(Surplus, Deficit)` hợp tác kề nhau | Bật `Search Memory` nếu tác tử đang kẹt cạnh `Always Defect` |
| Lỗi `422` khi nhấn `Khởi tạo` | Tổng tỷ lệ 4 chiến lược ≠ `100%`, `N > W×H`, hoặc Payoff vi phạm `T>R>P>S` / `2R>T+S` | Đọc thông báo Toast đỏ và điều chỉnh lại thông số hợp lệ |

---

# Chương 35: Phân tích Mức độ Phi tập trung (Decentralization Analysis)

1. **Hạ tầng ứng dụng (Tập trung)**: Toàn bộ mô phỏng chạy trong một tiến trình Python (Mesa + FastAPI) và một Frontend React. Đây là **mô phỏng** hệ thống phi tập trung, không phải mạng phân tán đa máy chủ vật lý.
2. **Quản lý vòng đời & Không gian (Mesa Model / SingleGrid)**: Mesa điều phối đồng hồ bước thời gian (`step()`), xáo trộn thứ tự kích hoạt tuần tự (để tránh xung đột ô lưới), xác thực ô trống trên `SingleGrid` và thu thập thống kê toàn cục (`DataCollector`).
3. **Ra quyết định của Tác tử (Phi tập trung 100%)**:
   - Quyết định `COOPERATE / DEFECT` chỉ dùng chiến lược cá nhân và `opponent_memory` cục bộ.
   - Quyết định tìm đường A* chỉ nhận `ObservationSnapshot` trong bán kính `observation_radius`; tuyệt đối không truy cập `Gini`, tổng tài nguyên hay chiến lược đối phương.
   - Không có thuật toán tối ưu toàn cục (như phân bổ tập trung hay MAPF) ép tác tử phải đi đâu hoặc chia sẻ cho ai.

---

# Chương 36: Giả định và Hạn chế của Mô hình (Limitations)

1. **Hạn chế Khoa học**:
   - Tổng tài nguyên cố định (hệ thống đóng), không có sản xuất hay tiêu thụ tài nguyên.
   - Chiến lược cố định suốt phiên mô phỏng; không có học tăng cường hay tiến hóa chiến lược.
   - Điểm lợi ích (Payoff) tách biệt hoàn toàn với tài nguyên thực tế.
   - Không có chi phí tài nguyên khi di chuyển (`resource_movement_cost = 0.0`).
2. **Hạn chế Thuật toán**:
   - A* chỉ tối ưu trên bản đồ cục bộ đã biết tại thời điểm lập kế hoạch; không tối ưu toàn cục trong môi trường có vật cản động.
   - Tiếp cận được mục tiêu không bảo đảm được ghép cặp (vì ghép cặp 1-1 ngẫu nhiên) và không bảo đảm mục tiêu sẽ hợp tác.
   - Nếu tắt `Search Memory`, tác tử thiếu tài nguyên có thể đứng chờ vô thời hạn cạnh nguồn `Always Defect` (đã chứng minh trong Chương 29).
   - Công thức `Target Scoring` là heuristic riêng của dự án, không phải tối ưu toán học toàn cục.
3. **Hạn chế Kỹ thuật & Giao diện**:
   - Mô phỏng chạy trong một tiến trình Python đơn (`in-memory`); không hỗ trợ đa Uvicorn worker cho cùng phiên mô phỏng.
   - Chưa có kiểm thử Playwright E2E tự động trên trình duyệt thực tế (`Not Verified` ở mức pixel).

---

# Chương 37: Hướng Phát triển Tương lai (Future Development – Chưa triển khai)

*Lưu ý: Toàn bộ nội dung dưới đây là đề xuất nghiên cứu mở rộng, chưa tồn tại trong mã nguồn V1.2.*

1. **Sản xuất, Tiêu thụ & Chi phí Di chuyển Tài nguyên**: Mở hệ thống tài nguyên (mỗi bước tiêu hao `c_move` khi di chuyển, hoặc tác tử tự sản sinh `p_i`), nghiên cứu sự sinh tồn dài hạn.
2. **Tiến hóa Chiến lược & Học tăng cường (Evolutionary GT / RL)**: Cho phép tác tử cập nhật chiến lược qua Fermi Update Rule hoặc Q-Learning dựa trên điểm lợi ích tích lũy.
3. **Cơ chế Khuyến khích & Blockchain / Tokenomics (Proposed Architecture)**:
   - Ghi nhận giao dịch chia sẻ trên sổ cái phân tán (Smart Contract) để thưởng Token cho tác tử hợp tác và chống Free-Riding thông qua chi phí truy cập tài nguyên.
4. **D* Lite & Hệ thống Danh tiếng Phi tập trung**: Thay Repeated A* bằng D* Lite khi bản đồ lớn; mở rộng `SearchMemory` cục bộ thành trao đổi danh tiếng ngang hàng (Gossip Reputation).

---

# Chương 38: Ứng dụng Thực tế (Real-World Applications)

| Lĩnh vực | Tác tử | Tài nguyên | Hợp tác / Không hợp tác | Vai trò A* & P2P |
|---|---|---|---|---|
| **P2P Energy Sharing (Microgrid)** | Hộ gia đình / Pin lưu trữ | Điện năng (kWh) | Chia sẻ điện dư / Giữ riêng | Định tuyến & kết nối lưới cục bộ |
| **Edge / GPU Computing** | Nút tính toán biên | Chu kỳ CPU/GPU trống | Nhận xử lý tác vụ hộ / Từ chối | Tìm nút rảnh gần nhất trong mạng |
| **Disaster Relief Logistics** | Đội cứu trợ / Trạm tiếp tế | Nước, lương thực, thuốc | Chia sẻ vật tư / Tích trữ | A* tìm đường tránh vùng tắc nghẽn |
| **IoT / Swarm Robotics** | Robot tự hành | Pin / Năng lượng | Sạc chia sẻ năng lượng / Từ chối | Di chuyển tới trạm/robot dư pin |

*(Để ứng dụng vào sản xuất thực tế cần bổ sung giao thức truyền thông phân tán thật, xác thực danh tính, chi phí truyền tải vật lý và cơ chế thanh toán/khuyến khích.)*

---

# Chương 39: Hỗ trợ Viết Báo cáo & Khóa luận (Thesis Support)

## 1. Câu hỏi Nghiên cứu Có thể Trả lời Ngay bằng V1.2
- **RQ1**: Sự hợp tác có thể duy trì trong mạng P2P phi tập trung khi có tác tử ích kỷ không? (Dùng `experiments/run-presets`).
- **RQ2**: Di chuyển A* có cải thiện `Resource Sufficiency Rate` và `Gini Coefficient` so với Static Mode và Random Walk không? (Dùng dữ liệu Chương 29).
- **RQ3**: `Resource Search Memory` giải quyết hiện tượng kẹt tại tác tử ích kỷ như thế nào? (So sánh Nhóm C `86%` vs Nhóm E `98%`).

## 2. Gợi ý Cấu trúc Khóa luận 7 Chương
- **Chương 1 (Tổng quan)**: Dùng `00_PROJECT_OVERVIEW.md` & `38_REAL_WORLD_APPLICATIONS.md`.
- **Chương 2 (Cơ sở lý thuyết)**: Dùng `05_AGENT_BASED_MODELING.md`, `07_GAME_THEORY_AND_STRATEGIES.md`, `10_A_STAR_PATHFINDING.md`.
- **Chương 3 (Phương pháp nghiên cứu)**: Dùng `20_MATHEMATICAL_FORMULAS.md`, `21_METRICS_DICTIONARY.md`, `28_EXPERIMENT_METHODOLOGY.md`.
- **Chương 4 (Thiết kế hệ thống)**: Dùng `02_SYSTEM_ARCHITECTURE.md`, `14_SIMULATION_WORKFLOW.md`, `15_BACKEND_AND_API.md`, `16_FRONTEND_ARCHITECTURE.md`.
- **Chương 5 (Thuật toán & Triển khai)**: Dùng `03_SOURCE_CODE_GUIDE.md`, `08_RESOURCE_EXCHANGE.md`, `09_LOCAL_OBSERVATION.md`, `12_REPEATED_A_STAR.md`, `13_DYNAMIC_P2P_NETWORK.md`.
- **Chương 6 (Thực nghiệm & Đánh giá)**: Dùng `24_AGENT_CASE_STUDIES.md`, `29_ACTUAL_EXPERIMENT_RESULTS.md`, `30_RESULT_INTERPRETATION.md`, `32_TESTING_AND_VALIDATION.md`.
- **Chương 7 (Kết luận & Hướng phát triển)**: Dùng `36_LIMITATIONS.md`, `37_FUTURE_DEVELOPMENT.md`.

---

# Chương 40: 50 Câu hỏi & Trả lời Bảo vệ Đề tài (Project Defense Q&A)

## Nhóm A: Tổng quan & ABM (Câu 1–10)
1. **Project giải quyết vấn đề gì?** Mô phỏng hành vi hợp tác, cạnh tranh (Free-Riding), tìm đường A* và phân phối tài nguyên trong hệ thống phi tập trung không có bộ điều phối trung tâm.
2. **Tại sao dùng ABM?** Vì hành vi toàn hệ thống (Gini, tỷ lệ đủ tài nguyên) là kết quả nổi lên (*emergent behavior*) từ tương tác cục bộ không đồng nhất, khó mô tả bằng phương trình vi phân vĩ mô.
3. **Tại sao chọn Mesa 3.5.4?** Mesa là framework ABM chuẩn Python, cung cấp sẵn `Model`, `Agent`, `SingleGrid`, `DataCollector` giúp tập trung vào mô hình nghiên cứu.
4. **Hệ thống có thực sự phi tập trung không?** Về hạ tầng chạy trên 1 tiến trình Python, nhưng về **quyết định tác tử** thì phi tập trung 100%: mỗi tác tử chỉ nhận `ObservationSnapshot` cục bộ và `opponent_memory` cá nhân, không dùng dữ liệu toàn cục.
5. **Mesa Model có can thiệp vào quyết định của tác tử không?** Không. `ResourceSharingModel` chỉ quản lý đồng hồ bước, xác thực ô trống trên `SingleGrid` (chống va chạm) và thu thập thống kê.
6. **Tại sao sử dụng `SingleGrid` (`torus=False`)?** Để phản ánh giới hạn không gian vật lý (mỗi ô tối đa 1 tác tử, có biên giới rõ ràng).
7. **Khác biệt giữa V1.0, V1.1 và V1.2 là gì?** V1.0 là lõi ABM + Solara; V1.1 tách React + FastAPI + WebSocket tiếng Việt; V1.2 bổ sung Local Observation, Multi-Goal A*, Repeated A* và Dynamic P2P Network.
8. **Làm sao đảm bảo nâng cấp V1.2 không làm hỏng logic V1.1?** Bảo vệ byte-for-byte 6 file cốt lõi (SHA-256), tách riêng `_mobility_rng`, và khi `mobility_enabled=False` kết quả trùng khớp 100% với baseline V1.0/V1.1.
9. **Tại sao tác tử đủ tài nguyên không di chuyển?** Theo `MovementEligibility.DEFICIENT_ONLY`, chỉ tác tử thiếu tài nguyên (`resources < threshold`) mới có động lực tìm kiếm, giảm tắc nghẽn không cần thiết.
10. **Tác tử đứng yên có tiếp tục tương tác không?** Có. Dừng di chuyển không đồng nghĩa ngừng tương tác; tác tử đủ/dư thừa vẫn ghép cặp và chia sẻ tài nguyên.

## Nhóm B: Lý thuyết Trò chơi & Trao đổi Tài nguyên (Câu 11–22)
11. **Tại sao chọn Prisoner's Dilemma?** Vì nó mô hình hóa chính xác mâu thuẫn giữa lợi ích cá nhân ngắn hạn (giữ tài nguyên/hưởng lợi) và phúc lợi cộng đồng (chia sẻ).
12. **Ý nghĩa điều kiện `T > R > P > S` và `2R > T + S`?** `T > R > P > S` tạo thế lưỡng nan; `2R > T + S` đảm bảo hợp tác bền vững mang lại tổng lợi ích lớn hơn luân phiên phản bội.
13. **Cân bằng Nash trong trò chơi 1 lượt là gì?** `(DEFECT, DEFECT)` vì `DEFECT` là chiến lược trội.
14. **Tại sao cần Iterated Prisoner's Dilemma?** Để cho phép chiến lược có trí nhớ như `Tit-for-Tat` trừng phạt kẻ ích kỷ và duy trì hợp tác ở các lượt sau.
15. **Tại sao Payoff tách biệt khỏi Resources?** Payoff là điểm trừu tượng đo hiệu quả chiến lược trò chơi; Resources là tài nguyên vật lý phải được bảo toàn. Không thể "in thêm tài nguyên" từ điểm Payoff.
16. **Tác tử ích kỷ (`Always Defect`) có nhận được tài nguyên không?** Có. Cơ chế Free-Riding cho phép tác tử nhận tài nguyên từ Cooperator đang dư thừa mà không cần đáp lại.
17. **Tại sao tổng tài nguyên không đổi?** V1.0–V1.2 dùng hệ thống tài nguyên đóng (`Closed Resource System`) để cô lập hiệu quả phân phối khỏi yếu tố sản xuất/tiêu thụ.
18. **Điều kiện để một giao dịch tài nguyên thành công?** Bên gửi chọn `COOPERATE`, có `surplus > 0`, bên nhận có `deficit > 0`, và lượng chuyển `min(surplus, deficit, max_transfer) > 0`.
19. **Tại sao một lượt tương tác `C/C` vẫn có thể không chuyển tài nguyên?** Khi cả hai đều thiếu hoặc cả hai đều đủ/dư thừa tài nguyên.
20. **Tại sao dùng `Average Payoff per Interaction` thay vì chỉ `Cumulative Payoff`?** Vì các tác tử ở vị trí khác nhau có số lượt tương tác khác nhau; chia cho số lượt tương tác giúp so sánh công bằng.
21. **Chiến lược của tác tử có tự tiến hóa hay học máy không?** Không. Tất cả 4 chiến lược là cố định trong V1.0–V1.2.
22. **Cơ chế ghép cặp hoạt động thế nào?** Mỗi bước, danh sách tác tử được xáo trộn bằng `_step_rng`, mỗi tác tử chưa ghép cặp chọn ngẫu nhiên 1 lân cận chưa ghép cặp; mỗi tác tử tương tác tối đa 1 lần/bước.

## Nhóm C: Quan sát Cục bộ, A*, Repeated A* & Mạng P2P Động (Câu 23–38)
23. **Tại sao tác tử chỉ quan sát trong `observation_radius`?** Để tuân thủ nguyên tắc phi tập trung và thông tin cục bộ; mọi ô ngoài bán kính là `UNKNOWN`.
24. **Tác tử có biết chiến lược của mục tiêu trước khi lại gần không?** Không. `ObservedAgent` chỉ chứa `id, position, resources, threshold`.
25. **Tại sao dùng A* thay vì Random Walk?** A* sử dụng thông tin bản đồ cục bộ để đi thẳng tới nguồn dư thừa với số bước ít hơn đáng kể (ví dụ `229` bước vs `2.823` bước khi bật Search Memory).
26. **Tại sao dùng Chebyshev cho Moore và Manhattan cho Von Neumann?** Vì với chi phí mọi hướng bằng `1`, Chebyshev là heuristic *admissible* cho 8 hướng, còn Manhattan sẽ ước lượng quá mức (*overestimate*) đường chéo.
27. **Tại sao dùng Multi-Goal A* thay vì đi vào ô của mục tiêu?** Vì `SingleGrid` cấm 2 tác tử đứng cùng ô; tác tử chỉ cần đi đến bất kỳ ô trống nào trong vùng tương tác (`neighborhood_radius`) của mục tiêu.
28. **Công thức `score = surplus / (path_length + 1)` có ý nghĩa gì?** Cân bằng giữa độ giàu của nguồn và chi phí đường đi; `+1` tránh chia cho 0 khi đã đứng cạnh mục tiêu.
29. **Repeated A* có phải Machine Learning không?** Không. Đây là cơ chế lập lại kế hoạch theo sự kiện (`EVENT_DRIVEN`) hoặc mỗi bước (`EVERY_STEP`) khi bản đồ động thay đổi.
30. **Tại sao chọn `EVENT_DRIVEN` làm mặc định thay vì `EVERY_STEP`?** Thực nghiệm Chương 29 cho thấy `EVERY_STEP` tốn `38.767` lần gọi A* (gấp `169×` so với `229` lần của `EVENT_DRIVEN`) mà hiệu quả phân phối không tăng.
31. **A* có đảm bảo đường đi tối ưu toàn cục không?** Không. A* chỉ tối ưu trên bản đồ cục bộ đã biết tại thời điểm lập kế hoạch; trong môi trường có tác tử khác di chuyển, đường đi có thể bị chặn ở bước sau.
32. **Khi nào Random Walk Fallback được kích hoạt?** Khi không thấy mục tiêu dư thừa nào trong vùng quan sát hoặc mọi đường đi A* đều bị chặn (`exploration_enabled=True`).
33. **Tại sao cần `Resource Search Memory` độc lập với `opponent_memory`?** Thực nghiệm cho thấy nếu tắt `Search Memory`, tác tử A* dễ bị kẹt chờ cạnh nguồn `Always Defect`. `Search Memory` giúp tạm tránh kẻ từ chối liên tiếp mà không phá vỡ logic `Tit-for-Tat`.
34. **Mạng P2P động `G(t)` thay đổi khi nào?** Sau Pha Di chuyển của mỗi bước, `update_p2p_network()` tính lại cạnh dựa trên vị trí mới.
35. **Khi hai tác tử đi xa nhau và mất cạnh P2P, `Tit-for-Tat` có quên đối phương không?** Không. `opponent_memory` dùng `agent_id` làm khóa nên được bảo toàn vĩnh viễn qua các lần ngắt/kết nối lại.
36. **Tiếp cận mục tiêu thành công có bảo đảm nhận được tài nguyên không?** Không. Còn phụ thuộc việc hai tác tử có được ghép cặp ở bước đó không và mục tiêu có chọn `COOPERATE` hay không.
37. **Chạy A* có làm thay đổi luồng ngẫu nhiên của Game Theory không?** Không. Mobility dùng `_mobility_rng` tách biệt hoàn toàn khỏi `_step_rng` và `_decision_rng`.
38. **Làm sao kiểm chứng A* tìm đúng đường ngắn nhất?** Đã đối chiếu với thuật toán BFS trong `tests/test_astar.py` trên cả lưới Moore và Von Neumann có vật cản.

## Nhóm D: Thống kê, Thực nghiệm & Đánh giá Khoa học (Câu 39–50)
39. **Hệ số Gini được tính thế nào và `G=0` nghĩa là gì?** `G = sum(|xi - xj|) / (2 * n^2 * mean(x))`. `G=0` nghĩa là mọi tác tử có tài nguyên bằng nhau tuyệt đối.
40. **Tại sao Gini thấp chưa chắc tất cả tác tử đủ tài nguyên?** Nếu tổng tài nguyên toàn hệ thống `< N * threshold`, ngay cả khi chia đều (`G=0`) mọi tác tử vẫn thiếu tài nguyên.
41. **Tại sao phải chạy nhiều `random_seed` (Batch Experiment)?** Để loại trừ may rủi của một phân bổ ngẫu nhiên ban đầu và tính được `Mean ± Std`, `Min`, `Max`.
42. **Làm sao đảm bảo so sánh công bằng giữa Static, Random Walk và A*?** Dùng `generate_shared_initial_conditions()` để ép cùng vị trí, tài nguyên và chiến lược ban đầu cho từng seed tương ứng.
43. **Kết quả thực tế ấn tượng nhất trong nghiên cứu V1.2 là gì?** `A* + Search Memory` đạt `98,00%` đủ tài nguyên (so với `76,00%` của Static và `86,00%` của A* không có Search Memory) với chỉ `229` lượt di chuyển (so với `2.823` lượt của Random Walk).
44. **Làm sao tránh race condition giữa WebSocket, REST API và vòng lặp mô phỏng?** `SimulationAdapter` bảo vệ mọi truy cập `model` bằng `threading.RLock()` và phát snapshot có `(simulation_id, step)` ở ranh giới bước.
45. **Tại sao Frontend không tự tính toán Payoff hay A*?** Để đảm bảo Backend Mesa là nguồn chân lý duy nhất (*Single Source of Truth*), tránh sai lệch số liệu nghiên cứu.
46. **Nếu tổng tài nguyên ban đầu nhỏ hơn tổng ngưỡng, mô hình phản ứng thế nào?** `resource_sufficiency_rate` sẽ bị giới hạn về mặt vật lý và không thể đạt `100%`.
47. **Số liệu `49/49 Pytest` có chứng minh mô hình đúng trong mọi tình huống thực tế không?** Không. Unit/Integration tests chứng minh các bất biến toán học và hành vi cài đặt đúng đặc tả; tính khái quát khoa học còn phụ thuộc các giả định của mô hình.
48. **Những hạn chế lớn nhất của mô hình hiện tại là gì?** Tài nguyên đóng (không sản xuất/tiêu thụ), chiến lược cố định, không có chi phí di chuyển và không gian lưới 2D đơn giản hóa.
49. **Nếu tích hợp Blockchain trong tương lai, nó giải quyết vấn đề gì?** Lưu vết giao dịch bất biến, cung cấp cơ chế khuyến khích bằng Token hoặc Reputation phi tập trung để giảm hành vi `Free-Riding`.
50. **Có thể ứng dụng mô hình này vào bài toán thực tế nào?** Chia sẻ điện năng P2P (Microgrid), chia sẻ tài nguyên tính toán Edge/GPU, điều phối đội robot tự hành hoặc hậu cần cứu trợ thiên tai.

---

# Chương 41: Từ điển Thuật ngữ (Glossary)

| Tiếng Anh | Tiếng Việt | Giải thích ngắn gọn |
|---|---|---|
| **Agent** | Tác tử | Thực thể phần mềm tự trị (`ResourceAgent`) tự quyết định hành động và di chuyển. |
| **Agent-Based Modeling (ABM)** | Mô hình hóa dựa trên tác tử | Phương pháp mô phỏng hành vi hệ thống từ tương tác cục bộ của nhiều tác tử. |
| **A* Search Algorithm** | Thuật toán tìm đường A* | Thuật toán tìm đường đi chi phí thấp nhất dùng `f(n) = g(n) + h(n)`. |
| **Admissible Heuristic** | Heuristic chấp nhận được | Hàm ước lượng không bao giờ vượt quá chi phí thực tế tới đích, bảo đảm A* tối ưu. |
| **Chebyshev Distance** | Khoảng cách Chebyshev | `max(|x1-x2|, |y1-y2|)`, phù hợp chuyển động 8 hướng (Moore). |
| **Cooperation / Defection** | Hợp tác / Không hợp tác | Hai hành động cơ bản trong Thế lưỡng nan của tù nhân. |
| **Dynamic P2P Network** | Mạng ngang hàng động | Đồ thị `G(t) = (V, E(t))` có cạnh thay đổi theo vị trí di chuyển của tác tử. |
| **Emergent Behavior** | Hành vi nổi lên | Đặc tính vĩ mô (Gini, cân bằng tài nguyên) hình thành từ tương tác vi mô. |
| **Free-Riding** | Hưởng lợi không đóng góp | Hành vi nhận tài nguyên từ tác tử hợp tác nhưng bản thân luôn chọn `DEFECT`. |
| **Gini Coefficient** | Hệ số Gini | Thước đo bất bình đẳng phân phối tài nguyên (`0`: đều tuyệt đối, `1`: bất bình đẳng cực đại). |
| **Manhattan Distance** | Khoảng cách Manhattan | `|x1-x2| + |y1-y2|`, phù hợp chuyển động 4 hướng (Von Neumann). |
| **Nash Equilibrium** | Cân bằng Nash | Trạng thái không người chơi nào có lợi hơn nếu đơn phương đổi chiến lược. |
| **Opponent Memory** | Bộ nhớ đối tác | Trí nhớ hành động gần nhất của từng đối tác dùng cho `Tit-for-Tat`. |
| **Payoff** | Điểm lợi ích | Điểm trừu tượng từ ma trận trò chơi, tách biệt hoàn toàn với tài nguyên thực tế. |
| **Random Walk** | Bước đi ngẫu nhiên | Di chuyển ngẫu nhiên sang ô trống kề cạnh để khám phá khi chưa có mục tiêu A*. |
| **Repeated A*** | A* lặp lại | Cơ chế lập lại đường đi A* khi bản đồ động thay đổi (`EVENT_DRIVEN` / `EVERY_STEP`). |
| **Resource Conservation** | Bảo toàn tài nguyên | Bất biến tổng tài nguyên toàn hệ thống luôn không đổi theo thời gian. |
| **Resource Search Memory** | Bộ nhớ tìm kiếm tài nguyên | Bộ nhớ tùy chọn ghi nhận từ chối để tạm tránh mục tiêu ích kỷ. |
| **Tit-for-Tat** | Chiến lược Có qua có lại | Hợp tác ở lần gặp đầu, các lần sau sao chép hành động gần nhất của đối tác. |
| **WebSocket** | Giao thức WebSocket | Kênh truyền thông hai chiều thời gian thực đẩy snapshot từ FastAPI tới React. |

---

# Chương 42: Tài liệu Tham khảo Học thuật (Academic References)

*(Lưu ý: Môi trường phân tích hiện tại không tra cứu Internet bên ngoài; các nguồn dưới đây là tài liệu kinh điển nền tảng tương ứng với các thuật toán thực sự sử dụng trong dự án.)*

## 1. Tài liệu Nền tảng đã Áp dụng Trực tiếp
1. **Mesa Framework**: Kazil, J., Masad, D., & Crooks, A. (2020). *Utilizing Python for Agent-Based Modeling: The Mesa Framework*. Springer (tài liệu nền tảng của thư viện `mesa 3.5.4` đang dùng).
2. **Iterated Prisoner's Dilemma & Tit-for-Tat**: Axelrod, R. (1984). *The Evolution of Cooperation*. Basic Books.
3. **A* Search Algorithm**: Hart, P. E., Nilsson, N. J., & Raphael, B. (1968). *A Formal Basis for the Heuristic Determination of Minimum Cost Paths*. IEEE Transactions on Systems Science and Cybernetics.
4. **Gini Coefficient**: Gini, C. (1912). *Variabilità e mutabilità* (đo lường bất bình đẳng phân phối thu nhập/tài nguyên).

## 2. Công thức Thiết kế Riêng của Dự án (Không lấy từ bài báo ngoài)
- **Target Scoring Function**: $\text{score}_{ij} = \frac{\text{surplus}_j}{\text{path\_length}_{ij} + 1}$ (`simulation/mobility/target_selection.py`).
- **P2P Resource Exchange Protocol**: $\text{Transfer} = \min(\text{Surplus}_d, \text{Deficit}_r, M_{\max})$ (`simulation/resource_exchange.py`).

## 3. Hướng Đọc Mở rộng Đề xuất
- *Dynamic Path Planning / D* Lite*: Koenig, S., & Likhachev, M. (2002).
- *Evolutionary Game Theory on Graphs*: Nowak, M. A. (2006). *Evolutionary Dynamics*.

---

# Chương 43: Tài liệu Chuyển giao Ngữ cảnh Dự án (Project Context Transfer)

Sử dụng nội dung dưới đây để chuyển toàn bộ ngữ cảnh chính xác của dự án sang một phiên làm việc hoặc mô hình AI mới:

---

### Ngữ cảnh Dự án: Decentralized Resource Sharing Simulation (V1.2.0)
- **Repository**: `https://github.com/KhanhAnnnn/Mesa-ABM.git` (Branch `main`, commit `3acbaf4`).
- **Mục tiêu**: Mô phỏng hành vi hợp tác, cạnh tranh (Free-Riding), trao đổi tài nguyên P2P và tìm đường động A* trong hệ thống phi tập trung dựa trên Mesa ABM và Lý thuyết trò chơi.
- **Tech Stack thực tế**:
  - **Backend**: Python 3.14.4, Mesa 3.5.4, FastAPI 0.165.0 (`http://127.0.0.1:8010`), Pydantic 2.14.4, Uvicorn, WebSocket `/ws/simulation`, NetworkX 3.7, NumPy 2.5.5, Pandas 3.1.1, Pytest 9.2.0.
  - **Frontend**: React 19, TypeScript 5.7, Vite 6.4 (`http://localhost:5175`), Tailwind CSS 4.0, React Router 7, TanStack Query 5, Recharts, Cytoscape.js, SVG Grid, Vitest 3.2.7. Giao diện 100% tiếng Việt, mặc định Dark Mode.
  - **Legacy Fallback**: Solara (`app.py`, `visualization/`).
- **Lõi V1.0/V1.1 (Được bảo vệ nguyên vẹn)**:
  - `ResourceAgent` trên `SingleGrid(10x10, torus=False)`, 50 tác tử, `threshold=50`, `max_transfer=5`, `steps=500`, `seed=42`.
  - IPD `T=5 > R=3 > P=1 > S=0` (`2R > T+S`); 4 chiến lược cố định (`Always Cooperate 30%`, `Always Defect 30%`, `Tit-for-Tat 20%`, `Random 20%`).
  - Payoff tách biệt hoàn toàn với Resources; hệ thống đóng bảo toàn tài nguyên; Free-Riding được phép.
- **Mở rộng V1.2 (`simulation/mobility/*`)**:
  - `mobility_enabled=False` mặc định (tái lập 100% V1.1 khi tắt).
  - Khi bật: Pha Di chuyển (chỉ tác tử thiếu tài nguyên `resources < threshold`, tối đa 1 ô/bước, `resource_movement_cost=0`) → Cập nhật mạng P2P động `G(t)` (giữ nguyên `opponent_memory`) → Pha Tương tác V1.1 → Pha Sau tương tác (`SearchMemory` tùy chọn).
  - `ObservationSnapshot` (`EMPTY`, `OCCUPIED`, `SELF`, `UNKNOWN`), Multi-Goal A* (`heapq`, Manhattan/Chebyshev), `score = surplus / (path_length + 1)`, Repeated A* (`EVENT_DRIVEN` / `EVERY_STEP`), Random Walk fallback.
- **Trạng thái kiểm thử & Thực nghiệm đã xác minh**:
  - `49/49 Pytest` PASSED, `4/4 Vitest` PASSED, `tsc -b && vite build` OK, SHA-256 6 file cốt lõi OK.
  - Đối chứng 500 bước (`seed=42`): Static (`76%` đủ TN, Gini `0,1875`, `0` di chuyển) vs A* R=3 (`86%` đủ TN, Gini `0,1233`, `13` di chuyển) vs A* + Search Memory (`98%` đủ TN, Gini `0,0841`, `229` di chuyển) vs Random Walk (`94%` đủ TN, Gini `0,0681`, `2.823` di chuyển).
- **Hạn chế hiện tại**: Tài nguyên đóng (chưa có sản xuất/tiêu thụ), chiến lược cố định (chưa có Evolutionary GT/RL), chưa có Blockchain/Tokenomics, chưa có Playwright E2E.
