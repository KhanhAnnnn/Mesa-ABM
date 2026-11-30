# Chương 41: Từ điển Thuật ngữ (Glossary)

| Tiếng Anh | Tiếng Việt | Giải thích ngắn gọn |
|---|---|---|
| **Agent** | Tác tử | Thực thể phần mềm tự trị (`ResourceAgent`) tự quyết định hành động và di chuyển. |
| **Agent-Based Modeling (ABM)** | Mô hình hóa dựa trên tác tử | Phương pháp mô phỏng hành vi hệ thống từ tương tác cục bộ của nhiều tác tử. |
| **A* Search Algorithm** | Thuật toán tìm đường A* | Thuật toán tìm đường đi chi phí thấp nhất dùng `f(n) = g(n) + h(n)`. |
| **Admissible Heuristic** | Heuristic chấp nhận được | Hàm ước lượng không bao giờ vượt quá chi phí thực tế tới đích, bảo đảm A* tối ưu. |
| **Chebyshev Distance** | Khoảng cách Chebyshev | `max(|x1-x2|, |y1-y2|)`, phù hợp chuyển động 8 hướng (Moore). |
| **Cooperation / Defection** | Hợp tác / Không hợp tác | Hai hành động cơ bản trong Thế lưỡng nan của tù nhân. |
| **Dynamic P2P Network** | Mạng ngang hàng động | Đồ thị `G(t) = (V, E(t))` có cạnh thay đổi theo vị trí di chuyển của tác tử. |
| **Emergent Behavior** | Hành vi nổi lên | Đặc tính vĩ mô (Gini, cân bằng tài nguyên) hình thành từ tương tác vi mô. |
| **Free-Riding** | Hưởng lợi không đóng góp | Hành vi nhận tài nguyên từ tác tử hợp tác nhưng bản thân luôn chọn `DEFECT`. |
| **Gini Coefficient** | Hệ số Gini | Thước đo bất bình đẳng phân phối tài nguyên (`0`: đều tuyệt đối, `1`: bất bình đẳng cực đại). |
| **Manhattan Distance** | Khoảng cách Manhattan | `|x1-x2| + |y1-y2|`, phù hợp chuyển động 4 hướng (Von Neumann). |
| **Nash Equilibrium** | Cân bằng Nash | Trạng thái không người chơi nào có lợi hơn nếu đơn phương đổi chiến lược. |
| **Opponent Memory** | Bộ nhớ đối tác | Trí nhớ hành động gần nhất của từng đối tác dùng cho `Tit-for-Tat`. |
| **Payoff** | Điểm lợi ích | Điểm trừu tượng từ ma trận trò chơi, tách biệt hoàn toàn với tài nguyên thực tế. |
| **Random Walk** | Bước đi ngẫu nhiên | Di chuyển ngẫu nhiên sang ô trống kề cạnh để khám phá khi chưa có mục tiêu A*. |
| **Repeated A*** | A* lặp lại | Cơ chế lập lại đường đi A* khi bản đồ động thay đổi (`EVENT_DRIVEN` / `EVERY_STEP`). |
| **Resource Conservation** | Bảo toàn tài nguyên | Bất biến tổng tài nguyên toàn hệ thống luôn không đổi theo thời gian. |
| **Resource Search Memory** | Bộ nhớ tìm kiếm tài nguyên | Bộ nhớ tùy chọn ghi nhận từ chối để tạm tránh mục tiêu ích kỷ. |
| **Tit-for-Tat** | Chiến lược Có qua có lại | Hợp tác ở lần gặp đầu, các lần sau sao chép hành động gần nhất của đối tác. |
| **WebSocket** | Giao thức WebSocket | Kênh truyền thông hai chiều thời gian thực đẩy snapshot từ FastAPI tới React. |
