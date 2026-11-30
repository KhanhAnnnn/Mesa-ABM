# Chương 24: Nghiên cứu Điển hình Tác tử (Agent Case Studies)

Dữ liệu trích xuất trực tiếp từ phiên chạy thực tế `50` tác tử, `500` bước, `seed=42`, `mobility_enabled=True, observation_radius=3` (`benchmark_results/agent_case_studies.json`):

| Mã Tác tử | Chiến lược | Vị trí đầu → cuối | Tài nguyên đầu → cuối | Điểm lợi ích | Lượt tương tác | Lượt di chuyển | Chạy A* / Replan | Trạng thái cuối |
|---|---|---|---|---|---|---|---|---|
| **#2** | Luôn hợp tác (`always_cooperate`) | `(1,4) → (3,3)` | `30,36 → 37,44` | `306,0` | `382` | `2` | `10 / 0` | `Đang chờ tương tác` |
| **#18** | Luôn ích kỷ (`always_defect`) | `(4,9) → (2,7)` | `17,05 → 50,00` | `1.091,0` | `467` | `2` | `18 / 1` | `Đứng yên (đã đủ tài nguyên)` |
| **#14** | Có qua có lại (`tit_for_tat`) | `(6,0) → (6,0)` | `46,78 → 46,78` | `201,0` | `202` | `0` | `7 / 0` | `Đang chờ tương tác` |
| **#43** | Ngẫu nhiên (`random`) | `(0,6) → (1,5)` | `17,05 → 50,00` | `1.085,0` | `396` | `1` | `11 / 1` | `Đứng yên (đã đủ tài nguyên)` |

### Phân tích thực tế:
- **Tác tử #18 (Luôn ích kỷ)**: Khởi đầu chỉ có `17,05` đơn vị (thiếu), chạy A* di chuyển 2 bước tới `(2,7)`, hưởng lợi (*Free-Riding*) từ tác tử hợp tác lân cận cho đến khi đạt `50,00` đơn vị rồi dừng di chuyển (`resource_sufficient`), đồng thời tích lũy điểm lợi ích cao nhất (`1.091,0`).
- **Tác tử #2 (Luôn hợp tác)**: Di chuyển 2 bước tới `(3,3)`, nhận được `7,08` đơn vị (`30,36 → 37,44`), nhưng vẫn thiếu so với ngưỡng `50` và đang chờ tương tác với mục tiêu (do `Search Memory` tắt).
- **Tác tử #14 (Có qua có lại)**: Khởi đầu `46,78`, giữ nguyên vị trí `(6,0)` vì đã ở trong phạm vi tương tác của đối tác lân cận (`waiting_for_interaction`).
