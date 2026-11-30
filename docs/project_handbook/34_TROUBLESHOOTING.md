# Chương 34: Hướng dẫn Xử lý Sự cố (Troubleshooting Guide)

| Triệu chứng | Nguyên nhân có thể | Cách kiểm tra & Xử lý |
|---|---|---|
| Backend/Frontend không khởi động do trùng cổng | Port `8000`/`5173` bị tiến trình khác chiếm | Dùng cổng `8010` (Backend) và `5175` (Frontend) qua `.\start.ps1` |
| Header báo `Mất kết nối máy chủ` | Backend Uvicorn chưa chạy hoặc sai port proxy | Kiểm tra `http://127.0.0.1:8010/api/v1/health` và `frontend/vite.config.ts` |
| Sửa `Số lượng tác tử` nhưng lưới không đổi | Mới sửa bản nháp, chưa nhấn `Khởi tạo` | Nhấn nút **Khởi tạo** ở cuối bảng cấu hình |
| Nút `Khởi tạo` bị vô hiệu hóa | Mô phỏng đang ở trạng thái `Đang mô phỏng` | Nhấn **Tạm dừng** hoặc **Dừng mô phỏng** trước khi cấu hình lại |
| Tác tử thiếu tài nguyên không di chuyển | `Cho phép tác tử di chuyển` đang tắt (mặc định `False`) | Bật checkbox **Cho phép tác tử di chuyển** rồi nhấn **Khởi tạo** |
| Tác tử di chuyển nhưng `Nhật ký di chuyển` trống ở Bước 0 | Chưa chạy bước nào | Nhấn **Chạy một bước** hoặc **Bắt đầu** |
| Tác tử đứng yên dù bật Mobility | Bị bao vây kín, không thấy nguồn dư trong `R`, hoặc đang chờ cạnh mục tiêu | Xem `Trạng thái di chuyển` và `PathfindingInspector` ở `/agents` |
| `Hệ số Gini` không giảm thêm | Không còn cặp `(Surplus, Deficit)` hợp tác kề nhau | Bật `Search Memory` nếu tác tử đang kẹt cạnh `Always Defect` |
| Lỗi `422` khi nhấn `Khởi tạo` | Tổng tỷ lệ 4 chiến lược ≠ `100%`, `N > W×H`, hoặc Payoff vi phạm `T>R>P>S` / `2R>T+S` | Đọc thông báo Toast đỏ và điều chỉnh lại thông số hợp lệ |
