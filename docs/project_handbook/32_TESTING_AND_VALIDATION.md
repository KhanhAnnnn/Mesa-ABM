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
