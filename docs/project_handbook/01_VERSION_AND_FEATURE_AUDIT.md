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
