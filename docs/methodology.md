# Phương pháp nghiên cứu & Chỉ số đánh giá (Methodology & Metrics)

## 1. Công thức các chỉ số chính

- **Cooperation Rate**: `Number of Cooperate Actions / Total Actions × 100`
- **Defection Rate**: `Number of Defect Actions / Total Actions × 100`
- **Resource Sufficiency Rate**: `Number of Agents with Resources >= Threshold / Total Agents × 100`
- **Average Payoff**: `Total Cumulative Payoff / Total Agents`
- **Average Payoff per Interaction**: `Total Payoff / Total Agent Participations` (dùng để so sánh công bằng khi số lượt tương tác khác nhau giữa các chiến lược).
- **Resource Standard Deviation**: Độ lệch chuẩn tổng thể (`ddof=0`) của tài nguyên toàn bộ tác tử.
- **Gini Coefficient**: `G = sum(|xi - xj|) / (2 × n² × mean(x))`, nằm trong khoảng `[0, 1]`.

## 2. Phân biệt Step Metrics và Cumulative Metrics

- **Step Metrics**: Đo lường tỷ lệ hợp tác, số tương tác và lượng tài nguyên trao đổi trong **chính bước hiện tại**.
- **Cumulative Metrics**: Tích lũy từ Bước 1 đến bước hiện tại. Khi chưa có tương tác (Bước 0), các tỷ lệ dựa trên hành động trả về `None` (hiển thị là `Chưa có dữ liệu`).
