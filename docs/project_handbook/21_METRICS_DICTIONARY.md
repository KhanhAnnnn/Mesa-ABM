# Chương 21: Từ điển Chỉ số Nghiên cứu (Metrics Dictionary)

Tham chiếu: `analytics/metrics.py`, `analytics/mobility_metrics.py`, `analytics/network_metrics.py`.

| Metric Key | Tên tiếng Việt | Đơn vị | Loại | Ý nghĩa & Lưu ý diễn giải |
|---|---|---|---|---|
| `gini_coefficient` | Hệ số Gini | `[0, 1]` | Trạng thái bước | `0`: bình đẳng tuyệt đối; `1`: bất bình đẳng cực đại. **Lưu ý**: Gini thấp không đồng nghĩa mọi tác tử đều đủ ngưỡng nếu tổng tài nguyên hệ thống thấp. |
| `cooperation_rate` | Tỷ lệ hợp tác (tích lũy) | `%` | Tích lũy | `N_C / (N_C + N_D) * 100`. Hiển thị `Chưa có dữ liệu` ở bước 0. Khác với tỷ lệ chiến lược `Always Cooperate`. |
| `step_cooperation_rate` | Tỷ lệ hợp tác (bước) | `%` | Theo bước | Phản ánh hành vi tại đúng bước $t$, nhạy với thay đổi trạng thái Tit-for-Tat. |
| `resource_sufficiency_rate` | Tỷ lệ đủ tài nguyên | `%` | Trạng thái bước | Tỷ lệ tác tử có `resources >= threshold`. Bị giới hạn bởi tổng tài nguyên đóng của hệ thống. |
| `average_payoff` | Điểm lợi ích trung bình | điểm | Tích lũy | Dùng `average_payoff_per_interaction` khi so sánh chiến lược để tránh sai lệch do khác số lượt tương tác. |
| `successful_transaction_count` | Số lượt trao đổi thành công | lượt | Tích lũy | Chỉ đếm các giao dịch thực sự chuyển `amount > 0`. |
| `total_movements` | Tổng lượt di chuyển | lượt | Tích lũy | Tổng số bước dịch chuyển vị trí thực tế (không tính các bước đứng yên). |
| `pathfinding_count` | Số lần chạy A* | lần | Tích lũy | Số lần gọi `run_multi_goal_astar`; tăng mạnh ở chế độ `EVERY_STEP`. |
| `replanning_count` | Số lần lập lại kế hoạch | lần | Tích lũy | Số lần kích hoạt Repeated A* khi đã có mục tiêu trước đó. |
| `network_density` | Mật độ mạng P2P | `[0, 1]` | Trạng thái bước | Tỷ lệ cạnh thực tế trên tổng cạnh tối đa của đồ thị vô hướng. |
| `isolated_agent_count` | Số tác tử cô lập | tác tử | Trạng thái bước | Số node có `degree == 0` (không có lân cận để ghép cặp). |
