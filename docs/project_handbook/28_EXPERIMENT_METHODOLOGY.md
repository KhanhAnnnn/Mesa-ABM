# Chương 28: Phương pháp Thiết kế Thí nghiệm Khoa học (Experiment Methodology)

Tham chiếu: `analytics/experiment_runner.py`, `analytics/comparison.py`, `backend/adapters/simulation_adapter.py::run_mobility_comparison`.

1. **Nguyên tắc Kiểm soát Biến (Controlled Experiment)**:
   - Khi so sánh 6 kịch bản chiến lược hoặc 6 kịch bản Di chuyển (A–F), hàm `generate_shared_initial_conditions()` tạo cùng danh sách `initial_resources` và `initial_positions` cho từng seed tương ứng (`seed + i`).
   - **Biến độc lập**: Tỷ lệ chiến lược hoặc cấu hình Mobility (`algorithm`, `observation_radius`, `replanning_mode`, `resource_search_memory`).
   - **Biến phụ thuộc**: `cooperation_rate`, `resource_sufficiency_rate`, `gini_coefficient`, `average_payoff`, `successful_transaction_count`, `total_movements`, `pathfinding_count`, `replanning_count`, `network_density`.
2. **Batch Experiment & Đa Seed**:
   - Mặc định chạy `10` lần lặp với các hạt giống độc lập, thống kê `Mean`, `Standard Deviation`, `Min`, `Max`.
   - **Không kết luận từ 1 seed duy nhất**: Một kết quả trên `seed=42` có thể chịu ảnh hưởng ngẫu nhiên từ vị trí khởi tạo ban đầu.
3. **Cô lập Phiên chính**:
   - Mọi thí nghiệm trong Phòng thí nghiệm khởi tạo `ResourceSharingModel` mới hoàn toàn, không làm thay đổi trạng thái phiên mô phỏng chính trên Dashboard.
