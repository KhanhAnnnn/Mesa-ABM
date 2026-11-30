# Chương 19: Từ điển Tham số Cấu hình (Configuration Dictionary)

Tham chiếu: `simulation/config.py`, `simulation/mobility/config.py`, `configs/default.json`.

## 1. Bảng Toàn bộ Tham số

| Tiếng Việt | Biến trong code | Kiểu | Mặc định | Ràng buộc hợp lệ | Tác động khi tăng |
|---|---|---|---|---|---|
| Số lượng tác tử | `num_agents` | `int` | `50` | `1 <= N <= grid_width * grid_height` | Tăng mật độ & tắc nghẽn; giảm tỉ lệ ô trống |
| Chiều rộng / cao lưới | `grid_width`, `grid_height` | `int` | `10`, `10` | `>= 1` | Giảm mật độ, mạng thưa hơn, A* chạy xa hơn |
| Tài nguyên tối thiểu / tối đa | `min_initial_resources`, `max_initial_resources` | `float` | `10.0`, `100.0` | `0 <= min <= max` | Thay đổi tổng tài nguyên khởi tạo |
| Ngưỡng tài nguyên | `resource_threshold` | `float` | `50.0` | `>= 0` | Ít tác tử dư thừa hơn, nhiều tác tử cần tìm kiếm hơn |
| Chia sẻ tối đa | `max_transfer_amount` | `float` | `5.0` | `> 0` | Cân bằng nhanh hơn mỗi giao dịch thành công |
| Số bước mô phỏng | `simulation_steps` | `int` | `500` | `>= 1` | Kéo dài thời gian hội tụ & tích lũy payoff |
| Kiểu vùng lân cận | `neighborhood_type` | `str` | `"moore"` | `"moore"` hoặc `"von_neumann"` | Moore (8 hướng) tạo nhiều cạnh P2P hơn Von Neumann (4 hướng) |
| Bán kính tương tác | `neighborhood_radius` | `int` | `1` | `>= 1` | Tăng số lân cận P2P & mở rộng tập đích A* |
| Hạt giống ngẫu nhiên | `random_seed` | `int` | `42` | Số nguyên | Tái lập chính xác vị trí, tài nguyên, thứ tự & quyết định |
| Tỷ lệ 4 chiến lược | `cooperator_ratio`, `defector_ratio`, `tit_for_tat_ratio`, `random_ratio` | `float` | `30, 30, 20, 20` | Tổng phải bằng `100.0` | Thay đổi tỷ lệ hợp tác toàn cục & mức độ Free-Riding |
| Xác suất hợp tác ngẫu nhiên | `random_cooperation_prob` | `float` | `0.5` | `[0.0, 1.0]` | Tăng mức độ hợp tác của nhóm `Random` |
| Ma trận lợi ích | `payoff_matrix.{T,R,P,S}` | `float` | `5, 3, 1, 0` | `T > R > P > S` và `2R > T + S` | Thay đổi điểm đánh giá chiến lược (không đổi tài nguyên) |
| Cho phép di chuyển | `mobility.mobility_enabled` | `bool` | `False` | `True` / `False` | Bật/tắt toàn bộ cơ chế quan sát, A*, mạng động |
| Thuật toán di chuyển | `mobility.movement_algorithm` | `enum` | `a_star` | `a_star` / `random_walk` | A* tìm đường có hướng; Random Walk đi ngẫu nhiên |
| Bán kính quan sát | `mobility.observation_radius` | `int` | `3` | `>= 1` | Mở rộng tầm nhìn tìm nguồn dư thừa, tăng chi phí A* |
| Tốc độ di chuyển | `mobility.movement_speed` | `int` | `1` | `>= 1` | Số ô tối đa đi được trong 1 bước |
| Chế độ lập lại kế hoạch | `mobility.replanning_mode` | `enum` | `event_driven` | `event_driven` / `every_step` | `every_step` tính lại A* mỗi bước, tốn CPU hơn |
| Khám phá ngẫu nhiên | `mobility.exploration_enabled` | `bool` | `True` | `True` / `False` | Khi tắt, tác tử đứng yên nếu không thấy mục tiêu |
| Bộ nhớ tìm kiếm | `mobility.resource_search_memory` | `bool` | `False` | `True` / `False` | Tránh mục tiêu từ chối liên tiếp `failed_request_limit` lần |
| Số lần từ chối / Cooldown | `failed_request_limit`, `target_cooldown_steps` | `int` | `3`, `10` | `>= 1` | Điều chỉnh độ nhạy và thời gian tránh đối tác ích kỷ |
| Chi phí tài nguyên di chuyển | `mobility.resource_movement_cost` | `float` | `0.0` | Luôn bằng `0.0` ở V1.2 | Bảo toàn tài nguyên tuyệt đối |

## 2. Phân biệt Các Khái niệm Dễ Nhầm lẫn
1. **Tốc độ hiển thị (`speed_ms`) vs Số bước mô phỏng (`simulation_steps`)**: `speed_ms` chỉ là độ trễ (ms) giữa 2 bước khi chạy tự động trên UI; `simulation_steps` là tổng số bước logic của mô phỏng.
2. **Bán kính quan sát (`observation_radius=3`) vs Bán kính tương tác (`neighborhood_radius=1`)**: Quan sát để tìm đường; tương tác để tạo cạnh P2P và trao đổi.
3. **Số lượt tương tác vs Số giao dịch tài nguyên**: Mọi cặp lân cận ghép đôi đều tạo 1 tương tác IPD, nhưng chỉ khi bên chia sẻ `COOPERATE` + có `surplus > 0` + bên nhận `deficit > 0` mới phát sinh giao dịch thành công.
4. **Chi phí tìm đường (`path_cost`) vs Chi phí tài nguyên (`resource_movement_cost`)**: `path_cost` là chi phí toán học trong A* (`1` mỗi bước), không trừ vào `agent.resources`.
5. **Tỷ lệ chiến lược vs Tỷ lệ hành động hợp tác (`cooperation_rate`)**: `Always Cooperate 30%` không có nghĩa `cooperation_rate = 30%` vì `Tit-for-Tat` và `Random` cũng có thể chọn `COOPERATE`.
6. **Tổng quãng đường đã đi (`total_distance_traveled`) vs Độ dài đường đi dự kiến (`path_length`)**: Một bên là quãng đường thực tế đã bước qua nhiều lượt; một bên là số bước còn lại/dự kiến của kế hoạch hiện tại.
