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
