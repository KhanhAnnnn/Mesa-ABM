# Chương 27: 10 Bộ Cấu hình Khuyến nghị (Configuration Presets)

| Preset | Mục tiêu | Cấu hình chính (khác mặc định) | Chỉ số cần quan sát & Kỳ vọng lý thuyết |
|---|---|---|---|
| **1. Basic Demo** | Làm quen hệ thống | Mặc định (`50` tác tử, `10×10`, `seed=42`, `mobility=False`) | Gini giảm nhẹ, Bảo toàn = `True` |
| **2. Full Cooperation** | Cộng đồng hợp tác 100% | `cooperator_ratio=100%` | `cooperation_rate = 100%`, Gini giảm nhanh nhất |
| **3. Full Defection** | Đối chứng ích kỷ 100% | `defector_ratio=100%` | `cooperation_rate = 0%`, `transactions = 0`, Gini không đổi |
| **4. Mixed Strategies** | Quan sát 4 chiến lược | `30% C / 30% D / 20% TFT / 20% R` | So sánh `avg_payoff_per_interaction` & `Free-Riding` |
| **5. Tit-for-Tat Dominant** | Nghiên cứu bộ nhớ đối tác | `10% C / 10% D / 80% TFT` | TFT duy trì hợp tác cao và cô lập hành vi ích kỷ |
| **6. A* Resource Seeking** | Tác tử tìm đường A* | `mobility_enabled=True`, `a_star`, `R=3`, `search_memory=False` | Tăng `sufficiency_rate` & giảm Gini so với Static |
| **7. Dynamic Obstacles** | Quan sát Repeated A* | `50` tác tử, `8×8`, `mobility=True`, `EVENT_DRIVEN` | `replanning_count` tăng khi đường bị chiếm dụng |
| **8. Random Walk vs A*** | So sánh thuật toán di chuyển | Chạy `B_RandomWalk` vs `C_AStar_R3` cùng seed | So sánh `total_movements` và `sufficiency_rate` |
| **9. Search Memory** | Tránh mục tiêu ích kỷ | `mobility=True`, `resource_search_memory=True`, `limit=3`, `cooldown=10` | Tránh kẹt tại Defector; `sufficiency_rate` tăng cao |
| **10. High Density** | Tác động mật độ cao | `85` tác tử trên `10×10`, `mobility=True` | `network_density` cao, nhiều `path_blocked` |
