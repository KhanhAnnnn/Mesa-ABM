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
