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
