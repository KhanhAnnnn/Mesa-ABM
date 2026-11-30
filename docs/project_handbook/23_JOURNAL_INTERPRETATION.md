# Chương 23: Hướng dẫn Đọc Nhật ký & A* Trace (Journal Interpretation)

## 1. Nhật ký Tương tác (`InteractionJournalPage.tsx`)
Mỗi dòng ghi lại một cặp ghép đôi `(agent_a_id, agent_b_id)` tại `step`:
- `action_a`, `action_b`: Quyết định đồng thời.
- `reason_a`, `reason_b`: Mã lý do được Việt hóa (ví dụ: `OPPONENT_LAST_DEFECT` → *"Đối phương đã không hợp tác trong lần tương tác trước."*).
- `transferred_resources`: Tổng lượng tài nguyên chuyển giao (có thể bằng `0` dù cả hai đều `COOPERATE` nếu không có bên nào vừa dư thừa vừa thiếu hụt).

## 2. Nhật ký Trao đổi Tài nguyên (`TransactionJournalPage.tsx`)
- Chỉ ghi nhận chuyển giao tài nguyên P2P: `donor_id`, `receiver_id`, `resources_before`, `transfer_amount`, `resources_after`, `status` (`Thành công` / `Đã bỏ qua`), `reason`.
- Kiểm chứng nhanh bảo toàn: `(donor_after + receiver_after) == (donor_before + receiver_before)`.

## 3. Nhật ký Di chuyển (`MovementJournalPage.tsx`)
- Ghi lại mọi bước dịch chuyển vị trí thực tế: `previous_position` → `new_position`, `target_agent_id`, `movement_algorithm` (`Tìm đường A*` / `Ngẫu nhiên`), `path_length_after`, `movement_status`, `replanning_trigger`, `expanded_nodes_count`, `pathfinding_execution_time`.
- Không tạo bản ghi khi tác tử đứng yên (`path_blocked`, `resource_sufficient`, `waiting_for_interaction`).

## 4. A* Algorithm Trace (`PathfindingInspector.tsx`)
- Hiển thị bảng giá trị thực tế `g(n)` (chi phí từ Start), `h(n)` (ước lượng tới tập đích hợp lệ), `f(n) = g(n) + h(n)` và `Node cha` của các ô đã được A* đưa vào hàng đợi ưu tiên `heapq`.
