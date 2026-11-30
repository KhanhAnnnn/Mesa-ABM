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
