# Chương 11: Lựa chọn Mục tiêu Tài nguyên (Target Selection)

## 1. Phân biệt Lựa chọn Mục tiêu & Tìm đường
Tham chiếu: `simulation/mobility/target_selection.py` (`select_best_target`).
- **Target Selection** trả lời câu hỏi: *"Trong các tác tử dư thừa đang quan sát được, nên tiếp cận tác tử nào?"*
- **A* Pathfinding** trả lời câu hỏi: *"Làm thế nào đi đến vùng tương tác của tác tử đó với chi phí nhỏ nhất?"*

## 2. Công thức Chấm điểm & Quy tắc Hòa
1. **Lọc ứng viên**: Nằm trong `ObservationSnapshot`, có `surplus = max(0, resources - threshold) > 0`, không nằm trong danh sách tạm tránh `search_memory` (nếu bật), và A* tìm được đường đi hợp lệ.
2. **Công thức Heuristic của dự án**:
   $$\text{score}_{ij} = \frac{\text{surplus}_j}{\text{path\_length}_{ij} + 1}$$
   *(Cộng `1` ở mẫu số để tránh chia cho `0` khi tác tử đã nằm trong vùng tương tác `path_length = 0`.)*
3. **Quy tắc xử lý hòa tái lập**: Sắp xếp theo `(-score, path_length, target.agent_id)`.

## 3. Ví dụ Tính toán Thủ công (Threshold = 50)
- **Mục tiêu B**: `resources = 90` (`surplus = 40`), `path_length = 8` → `score = 40 / (8 + 1) = 4,44`.
- **Mục tiêu C**: `resources = 80` (`surplus = 30`), `path_length = 3` → `score = 30 / (3 + 1) = 7,50`.
- **Mục tiêu D**: `resources = 65` (`surplus = 15`), `path_length = 2` → `score = 15 / (2 + 1) = 5,00`.
→ Tác tử chọn **C** vì có tỷ số lợi ích tiềm năng trên khoảng cách di chuyển cao nhất (`7,50`), dù B nhiều tài nguyên hơn và D gần hơn.

## 4. Target Commitment
Khi đã chọn mục tiêu hợp lệ, tác tử **cam kết** theo đuổi mục tiêu và đường đi đã lập, chỉ chọn lại khi một trong các điều kiện lập lại kế hoạch (Repeated A*) bị kích hoạt.
