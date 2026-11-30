# Chương 30: Hướng dẫn Diễn giải Kết quả Mô phỏng (Result Interpretation)

| Trường hợp | Dấu hiệu nhận biết | Nguyên nhân có thể | Cách kiểm tra & Kết luận đúng |
|---|---|---|---|
| **1. Hợp tác cao nhưng giao dịch thấp** | `cooperation_rate > 70%`, `tx` thấp | Các cặp hợp tác đều dư thừa hoặc đều thiếu, hoặc không có cặp `(Surplus, Deficit)` kề nhau | Kiểm tra `TransactionJournal` lý do `INSUFFICIENT_RESOURCES` / `RECEIVER_NOT_DEFICIENT` |
| **2. Ích kỷ có Payoff cao hơn Hợp tác** | `Always Defect` đứng đầu `avg_payoff` | Hưởng `T=5` khi gặp `Always Cooperate` hoặc lần đầu gặp `Tit-for-Tat` | Không đồng nhất Payoff cao với hiệu quả phân phối tài nguyên |
| **3. Gini giảm nhưng Sufficiency không tăng** | Gini giảm, `sufficiency_rate` đi ngang | Tài nguyên chuyển cho người nghèo nhưng chưa đủ giúp họ vượt ngưỡng `50` | Xem Histogram tài nguyên quanh mốc `40–49` |
| **4. Gini đi ngang sau nhiều bước** | Đường Gini phẳng | Hệ thống đạt trạng thái dừng cục bộ (hết cặp có thể chia sẻ hoặc bị chặn bởi Defector) | Kiểm tra `step_successful_transaction_count == 0` |
| **5. Tổng tài nguyên không đổi** | `total_resources` là đường thẳng ngang | Hệ thống đóng bảo toàn tài nguyên | Khẳng định giao thức P2P không sinh/mất tài nguyên |
| **6. A* tìm đường OK nhưng không nhận TN** | `pathfinding_success_rate` cao, `tx` thấp | Tiếp cận phải `Always Defect` hoặc đối tác hết dư thừa trước khi ghép cặp | Bật `Search Memory` hoặc kiểm tra `InteractionJournal` |
| **7. Di chuyển nhiều nhưng vẫn thiếu TN** | `total_movements` cao, `sufficiency_rate` thấp | Đang dùng `Random Walk` hoặc mục tiêu hợp tác quá ít | So sánh `A* + Search Memory` vs `Random Walk` |
| **8. A* kém hơn Random Walk (khi tắt Search Memory)** | Như B (`94%`) vs C (`86%`) | A* tối ưu ngắn hạn dẫn tới kẹt cạnh nguồn `Always Defect` gần nhất | Đã quan sát thực tế ở Chương 29! Bật `Search Memory` để khắc phục |
| **9. Repeated A* kích hoạt nhiều** | `replanning_count` tăng nhanh | Mật độ cao (ô bị chặn liên tục) hoặc đang bật `EVERY_STEP` | Kiểm tra `replanning_trigger` trong `MovementJournal` |
| **10. Mạng P2P đông nhưng hợp tác thấp** | `edge_count` cao, `cooperation_rate` thấp | Tỷ lệ `Always Defect` cao hoặc `Tit-for-Tat` đã chuyển sang trả đũa | Kiểm tra phân bố chiến lược |
| **11. Tác tử thiếu nhưng đứng yên** | `movement_status = stationary / no_valid_path / waiting` | Bị bao vây kín, không thấy nguồn dư trong `R`, hoặc đang đứng cạnh mục tiêu | Kiểm tra `PathfindingInspector` & `Observation` |
| **12. Search Memory đổi đối tác** | `replan_count` tăng, `avoid_until_step` có giá trị | Đối tác từ chối liên tiếp `>= failed_request_limit` lần | Xem `GET /agents/{id}/search-memory` |
| **13. Tới cạnh mục tiêu nhưng chưa ghép cặp** | `waiting_for_interaction` | Mục tiêu đã ghép cặp với lân cận khác trong bước đó | Đúng quy tắc ghép cặp 1-1 mỗi bước của V1.1 |
| **14. Không thể đạt 100% đủ ngưỡng** | `total_resources < N * threshold` | Tổng tài nguyên ban đầu nhỏ hơn tổng ngưỡng cần thiết | Giới hạn vật lý của hệ thống đóng |
