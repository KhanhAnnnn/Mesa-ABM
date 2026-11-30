# Chương 12: Repeated A*, Random Walk & Search Memory

## 1. Repeated A* (`simulation/mobility/replanning.py`)
Hỗ trợ 2 chế độ (`ReplanningMode`):
- `EVENT_DRIVEN` (mặc định): Chỉ chạy lại A* khi `check_replanning_needed()` phát hiện một trong 8 điều kiện:
  1. `no_target` (chưa có mục tiêu)
  2. `target_avoided` (mục tiêu bị đưa vào danh sách tạm tránh)
  3. `target_out_of_observation` (mục tiêu ra ngoài bán kính quan sát)
  4. `target_no_surplus` (mục tiêu hết dư thừa tài nguyên)
  5. `every_step_mode` (khi bật `EVERY_STEP`)
  6. `empty_remaining_path` (đường đi còn lại rỗng nhưng chưa tới vùng tương tác)
  7. `next_cell_blocked` (ô kế tiếp trên đường đi đã bị tác tử khác chiếm)
  8. `goal_invalidated` / `goal_occupied` (ô đích tương tác không còn hợp lệ hoặc bị chiếm)

*(Lưu ý: Repeated A* là thuật toán lập kế hoạch lại mang tính tất định trên bản đồ động, không phải Machine Learning hay D* Lite.)*

## 2. Random Walk Fallback (`simulation/mobility/exploration.py`)
Khi tác tử thiếu tài nguyên không tìm thấy mục tiêu dư thừa hoặc không có đường đi A* (`exploration_enabled=True`), `choose_random_walk_step()` chọn ngẫu nhiên một ô trống lân cận trong `observation.empty_cells` bằng luồng `_mobility_rng` độc lập. Nếu mọi ô xung quanh đều bị chiếm, tác tử đứng yên.

| Tiêu chí | Random Walk | Multi-Goal A* |
|---|---|---|
| Mục tiêu | Khám phá ngẫu nhiên | Tiếp cận nguồn dư thừa điểm cao nhất |
| Thông tin cần | Ô trống kề cạnh | `ObservationSnapshot` trong bán kính `R` |
| Chi phí tính toán | `O(1)` | `O(V log V)` với `V <= (2R+1)^2` |
| Khả năng tránh bẫy/vật cản | Thấp (dễ đi lùi/lặp) | Cao trên bản đồ đã quan sát |

## 3. Bộ nhớ Tìm kiếm Tài nguyên (`simulation/mobility/search_memory.py`)
Tính năng tùy chọn (`resource_search_memory=False` mặc định), **độc lập hoàn toàn** với `opponent_memory` của Tit-for-Tat:
- Chỉ ghi nhận từ chối (`record_refusal`) ở Pha Sau tương tác khi tác tử **thực sự được ghép cặp** với một đối tác có `surplus > 0` trước tương tác nhưng đối tác chọn `DEFECT`.
- Không tính là từ chối khi không được ghép cặp hoặc đối tác không đủ dư thừa.
- Khi `consecutive_refusals >= failed_request_limit` (mặc định `3`), tạm tránh đối tác đó trong `target_cooldown_steps` (mặc định `10` bước).
- Nếu tính năng này tắt, tác tử có thể tiếp tục tìm đến hoặc chờ nguồn tài nguyên ích kỷ.
