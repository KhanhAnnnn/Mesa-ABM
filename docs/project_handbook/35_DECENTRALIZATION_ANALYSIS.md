# Chương 35: Phân tích Mức độ Phi tập trung (Decentralization Analysis)

1. **Hạ tầng ứng dụng (Tập trung)**: Toàn bộ mô phỏng chạy trong một tiến trình Python (Mesa + FastAPI) và một Frontend React. Đây là **mô phỏng** hệ thống phi tập trung, không phải mạng phân tán đa máy chủ vật lý.
2. **Quản lý vòng đời & Không gian (Mesa Model / SingleGrid)**: Mesa điều phối đồng hồ bước thời gian (`step()`), xáo trộn thứ tự kích hoạt tuần tự (để tránh xung đột ô lưới), xác thực ô trống trên `SingleGrid` và thu thập thống kê toàn cục (`DataCollector`).
3. **Ra quyết định của Tác tử (Phi tập trung 100%)**:
   - Quyết định `COOPERATE / DEFECT` chỉ dùng chiến lược cá nhân và `opponent_memory` cục bộ.
   - Quyết định tìm đường A* chỉ nhận `ObservationSnapshot` trong bán kính `observation_radius`; tuyệt đối không truy cập `Gini`, tổng tài nguyên hay chiến lược đối phương.
   - Không có thuật toán tối ưu toàn cục (như phân bổ tập trung hay MAPF) ép tác tử phải đi đâu hoặc chia sẻ cho ai.
