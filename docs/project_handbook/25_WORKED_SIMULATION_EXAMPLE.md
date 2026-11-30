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
