# Chương 18: Hướng dẫn Chi tiết Giao diện Người dùng (UI Guide)

## 1. Trang Tổng quan (`/`, `OverviewPage.tsx`)
- Hiển thị 10 thẻ KPI: Tổng số tác tử, Bước mô phỏng, Tổng tài nguyên (kèm trạng thái Bảo toàn tài nguyên), Tỷ lệ hợp tác, Tỷ lệ không hợp tác, Tỷ lệ đủ tài nguyên, Hệ số Gini, Điểm lợi ích trung bình, Số lượt tương tác, Số lượt trao đổi.
- Hiển thị 10 biểu đồ Recharts thời gian thực (Tỷ lệ hợp tác, Gini, Tỷ lệ đủ tài nguyên, Phân bố chiến lược, Phân bố tài nguyên, Điểm lợi ích theo chiến lược, Số lượt di chuyển tích lũy, Số tác tử đang tìm kiếm, Số kết nối P2P, Mật độ mạng P2P) và khung Tương tác gần nhất.

## 2. Trang Mô phỏng (`/simulation`, `SimulationPage.tsx`)
- **Phía trên**: Thanh điều khiển vòng đời (`Bắt đầu`, `Tạm dừng`, `Tiếp tục`, `Chạy một bước`, `Dừng mô phỏng`, `Đặt lại`), thanh trượt tốc độ và thanh tiến trình `%`.
- **Trung tâm trái**: `AgentGridSvg` hiển thị vị trí thật của tác tử trên lưới, hỗ trợ chuyển chế độ màu, zoom và 4 lớp phủ V1.2 (Đường đi A*, Vùng quan sát, Ô đã khảo sát, Tất cả đường đi).
- **Trung tâm phải**: `P2PNetworkGraph` (Cytoscape.js) giữ nguyên tọa độ ổn định, cho phép lọc chiến lược và xem cạnh cam (tương tác) / xanh lá (chuyển giao thành công).
- **Cột phải**: `SimulationConfigPanel` có thể thu gọn, tự khóa khi đang chạy và cảnh báo nếu bản nháp khác với phiên đang chạy.

## 3. Trang Chi tiết Tác tử (`/agents`, `AgentInspectorPage.tsx`)
- Cột trái: Tìm kiếm theo mã, lọc theo chiến lược/trạng thái tài nguyên, sắp xếp theo ID/tài nguyên/lợi ích.
- Cột phải: Thông tin tài nguyên & lợi ích, biểu đồ tài nguyên qua các lượt tương tác, khu vực **Thông tin tìm kiếm và di chuyển**, **Kiểm tra chi tiết thuật toán A*** (`PathfindingInspector`), **Bộ nhớ đối tác** (Tit-for-Tat), **Bộ nhớ tìm kiếm tài nguyên** (nếu bật), lịch sử giao dịch và lịch sử di chuyển.

## 4. Trang Lý thuyết Trò chơi (`/game-theory`, `GameTheoryPage.tsx`)
- Hiển thị Ma trận lợi ích `T, R, P, S` từ Backend, giải thích sự tách biệt Payoff vs Resources, mô tả 4 chiến lược và chi tiết tương tác gần nhất kèm lý do tiếng Việt.

## 5. Ba trang Nhật ký (`/interactions`, `/transactions`, `/movements`)
- Đều hỗ trợ lọc đa điều kiện, phân trang (`25` dòng/trang), modal xem chi tiết nguyên nhân và nút **Xuất CSV**.

## 6. Phòng thí nghiệm (`/experiments`) & So sánh (`/experiments/compare`)
- Cho phép chạy 1 thí nghiệm, chạy Batch (`N` lần với seed tăng dần), chạy bộ 6 kịch bản chiến lược, chạy bộ **Đối chứng 6 kịch bản Di chuyển (A–F)**, và xem bảng thống kê `Mean ± Std`, `Min / Max` cùng biểu đồ cột so sánh.

## 7. Cài đặt (`/settings`) & Hướng dẫn (`/help`)
- Cài đặt: Chuyển Dark/Light Mode, tải về toàn bộ CSV/JSON và chỉnh cấu hình.
- Hướng dẫn: Tóm tắt quy trình vận hành và các giới hạn khoa học V1.0–V1.2.
