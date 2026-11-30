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
