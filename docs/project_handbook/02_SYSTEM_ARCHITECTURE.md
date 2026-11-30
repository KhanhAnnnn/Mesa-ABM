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
