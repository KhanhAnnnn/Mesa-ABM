# Chương 17: Danh mục Kiểm kê Chức năng Hệ thống (Feature Inventory)

| ID | Trang / Khu vực | Chức năng | Đầu vào / Thao tác | Kết quả / API | Trạng thái |
|---|---|---|---|---|---|
| F01 | Header | Trạng thái kết nối WebSocket | Tự động | `Đã kết nối` / `Đang kết nối lại` | `VERIFIED` |
| F02 | Header | Chuyển đổi Dark / Light Mode | Click nút theme | Đổi class `dark` & lưu `localStorage` | `TESTED` |
| F03 | Header | Toàn màn hình | Click nút fullscreen | `document.documentElement.requestFullscreen` | `IMPLEMENTED` |
| F04 | Sidebar | Điều hướng 11 trang | Click link | React Router SPA không reload | `TESTED` |
| F05 | Mô phỏng | Khởi tạo / Bắt đầu / Tạm dừng / Tiếp tục / 1 Bước / Dừng / Đặt lại | Click nút | `POST /api/v1/simulation/*` | `VERIFIED` |
| F06 | Mô phỏng | Thanh trượt tốc độ | Kéo `20..1000 ms` | `POST /api/v1/simulation/speed` | `VERIFIED` |
| F07 | Cấu hình | Chỉnh tham số cơ bản, Chiến lược, Payoff Matrix, Mobility V1.2 | Input / Select / Checkbox | Phân biệt bản nháp vs đang chạy; `POST /initialize` | `VERIFIED` |
| F08 | Lưới SVG | Hiển thị theo Chiến lược / Trạng thái tài nguyên | Dropdown | Đổi màu node & chú thích | `TESTED` |
| F09 | Lưới SVG | Overlay đường đi A*, vùng quan sát, ô khảo sát, tất cả đường đi | 4 Checkboxes | Vẽ SVG polyline & highlight ô từ `/observation`, `/path` | `IMPLEMENTED` |
| F10 | Lưới SVG | Phóng to / Thu nhỏ / Đặt lại & Click chọn tác tử | Button / Click circle | Zoom `0.6x..2x`, cập nhật `selectedAgentId` | `TESTED` |
| F11 | Mạng P2P | Đồ thị Cytoscape.js, lọc chiến lược, zoom/fit, click node | Select / Tap node | Highlight lân cận & cạnh cam/xanh lá | `IMPLEMENTED` |
| F12 | Chi tiết tác tử | Tìm kiếm ID, lọc chiến lược/trạng thái, sắp xếp | Input / Select | Lọc danh sách & gọi `GET /agents/{id}*` | `VERIFIED` |
| F13 | Chi tiết tác tử | `PathfindingInspector` & `SearchMemory` | Tự động theo `activeId` | Bảng `g(n), h(n), f(n)` thực tế từ `GET /agents/{id}/path` | `VERIFIED` |
| F14 | Nhật ký (3 trang) | Lọc, phân trang, modal chi tiết, xuất CSV | Input / Select / Click | `GET /interactions`, `/transactions`, `/movements`, `/export/*` | `VERIFIED` |
| F15 | Phòng thí nghiệm | Chạy đơn, Batch, 6 kịch bản chiến lược, 6 kịch bản Di chuyển A–F | Button | `POST /experiments/*` (cô lập hoàn toàn) | `VERIFIED` |
| F16 | So sánh TN | Bảng Mean ± Std, Min/Max & Biểu đồ cột | Tự động | `GET /experiments` | `VERIFIED` |
| F17 | Cài đặt | Xuất 4 file CSV + 1 file Config JSON | Click link tải | `GET /api/v1/export/*` | `VERIFIED` |
