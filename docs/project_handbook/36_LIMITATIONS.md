# Chương 36: Giả định và Hạn chế của Mô hình (Limitations)

1. **Hạn chế Khoa học**:
   - Tổng tài nguyên cố định (hệ thống đóng), không có sản xuất hay tiêu thụ tài nguyên.
   - Chiến lược cố định suốt phiên mô phỏng; không có học tăng cường hay tiến hóa chiến lược.
   - Điểm lợi ích (Payoff) tách biệt hoàn toàn với tài nguyên thực tế.
   - Không có chi phí tài nguyên khi di chuyển (`resource_movement_cost = 0.0`).
2. **Hạn chế Thuật toán**:
   - A* chỉ tối ưu trên bản đồ cục bộ đã biết tại thời điểm lập kế hoạch; không tối ưu toàn cục trong môi trường có vật cản động.
   - Tiếp cận được mục tiêu không bảo đảm được ghép cặp (vì ghép cặp 1-1 ngẫu nhiên) và không bảo đảm mục tiêu sẽ hợp tác.
   - Nếu tắt `Search Memory`, tác tử thiếu tài nguyên có thể đứng chờ vô thời hạn cạnh nguồn `Always Defect` (đã chứng minh trong Chương 29).
   - Công thức `Target Scoring` là heuristic riêng của dự án, không phải tối ưu toán học toàn cục.
3. **Hạn chế Kỹ thuật & Giao diện**:
   - Mô phỏng chạy trong một tiến trình Python đơn (`in-memory`); không hỗ trợ đa Uvicorn worker cho cùng phiên mô phỏng.
   - Chưa có kiểm thử Playwright E2E tự động trên trình duyệt thực tế (`Not Verified` ở mức pixel).
