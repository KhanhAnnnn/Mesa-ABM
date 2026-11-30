# Báo cáo thí nghiệm V1.2 — So sánh 6 kịch bản Mobility (A–F)

**Ngày chạy:** 2026-11-30 · **Mã nguồn:** bản sửa tại `~/workspace/mesa-abm-fix` (preset tại `configs/mobility_scenarios.json`, hàm chạy `analytics.experiment_runner.run_mobility_comparison`)

## 1. Thiết kế thí nghiệm

- 6 kịch bản × **10 seed** (seed 42–51 theo quy ước của runner), **500 bước** mỗi lần chạy, tổng 60 lần chạy.
- Mọi kịch bản dùng **cùng điều kiện ban đầu cho từng seed** (cơ chế `generate_shared_initial_conditions` dùng chung với preset chiến lược): cùng vị trí và tài nguyên ban đầu, chỉ khác cấu hình mobility.
- Cấu hình mẫu giữ nguyên ở mọi kịch bản: 50 tác tử, lưới 10×10, ngưỡng θ = 50, chia sẻ tối đa 5, tỉ lệ chiến lược 30/30/20/20, payoff T=5, R=3, P=1, S=0.
- Cách chạy: 6 process Python độc lập song song (mỗi process một kịch bản), mỗi batch mất ~874–1.116 giây giờ tường trong môi trường CPU dùng chung bị giới hạn — thời gian này phản ánh tải song song, không phải chi phí thuật toán.
- Số liệu trình bày dạng **mean ± SD mẫu (ddof=1) (min–max)**, n = 10. Không thực hiện kiểm định ý nghĩa thống kê; mọi nhận xét chỉ trong phạm vi số liệu này.
- Dữ liệu đầy đủ: `outputs/mobility_experiment_summary.csv`.

| Kịch bản | Cấu hình mobility |
|---|---|
| A_static | Tắt (baseline tĩnh V1.1) |
| B_random_walk | Bật, Random Walk, bán kính quan sát 3, Search Memory tắt |
| C_astar_r3 | Bật, A*, bán kính 3, Event-Driven, Search Memory tắt |
| D_astar_r5 | Bật, A*, bán kính 5, Event-Driven, Search Memory tắt |
| E_astar_memory | Bật, A*, bán kính 3, Event-Driven, Search Memory **bật** |
| F_astar_every_step | Bật, A*, bán kính 3, Every-Step, Search Memory tắt |

## 2. Kết quả — chỉ số hệ thống

| Kịch bản | Hợp tác % | Gini | Đủ tài nguyên % | Payoff TB | Giao dịch thành công | Tương tác |
|---|---|---|---|---|---|---|
| A_static | 51.68 ± 2.76 (47.56–55.31) | 0.1928 ± 0.0335 (0.1473–0.2508) | 74.0 ± 7.3 (66.0–88.0) | 946.1 ± 32.3 (907.4–991.8) | 45.3 ± 9.1 (26.0–57.0) | 10659 ± 178 (10322–10948) |
| B_random_walk | 53.79 ± 2.29 (50.90–57.62) | 0.1219 ± 0.0249 (0.0957–0.1645) | 85.4 ± 10.0 (70.0–100.0) | 961.0 ± 21.8 (928.4–993.9) | 81.4 ± 7.3 (65.0–88.0) | 10610 ± 199 (10172–10908) |
| C_astar_r3 | 51.11 ± 2.32 (47.93–54.55) | 0.1643 ± 0.0367 (0.1290–0.2311) | 78.2 ± 9.5 (64.0–94.0) | 949.2 ± 35.8 (895.5–1001.0) | 60.4 ± 9.1 (41.0–70.0) | 10744 ± 204 (10367–11029) |
| D_astar_r5 | 51.39 ± 2.34 (47.93–54.51) | 0.1628 ± 0.0384 (0.1096–0.2311) | 78.6 ± 9.7 (64.0–94.0) | 955.4 ± 31.3 (905.6–1007.7) | 61.5 ± 10.8 (41.0–80.0) | 10792 ± 180 (10534–11029) |
| E_astar_memory | 53.32 ± 1.45 (51.61–55.40) | 0.1246 ± 0.0310 (0.0851–0.1842) | 86.6 ± 11.0 (66.0–100.0) | 971.3 ± 16.0 (945.9–995.9) | 80.4 ± 12.2 (56.0–94.0) | 10803 ± 165 (10474–11007) |
| F_astar_every_step | 51.67 ± 2.23 (47.94–54.53) | 0.1631 ± 0.0419 (0.1089–0.2313) | 78.6 ± 9.1 (64.0–94.0) | 955.4 ± 31.1 (905.7–996.9) | 60.1 ± 11.0 (41.0–79.0) | 10762 ± 194 (10490–10999) |

## 3. Kết quả — chỉ số di chuyển và tìm kiếm

| Kịch bản | Lượt di chuyển | Quãng đường | Số lần chạy A* | Số lần replan | A* thành công % | Tiếp cận mục tiêu % | Nhận được tài nguyên % |
|---|---|---|---|---|---|---|---|
| A_static | 0.0 ± 0.0 (0.0–0.0) | 0.0 ± 0.0 (0.0–0.0) | 0.0 ± 0.0 (0.0–0.0) | 0.0 ± 0.0 (0.0–0.0) | — | — | — |
| B_random_walk | 4267.5 ± 2418.0 (317.0–7785.0) | 4267.5 ± 2418.0 (317.0–7785.0) | 0.0 ± 0.0 (0.0–0.0) | 0.0 ± 0.0 (0.0–0.0) | — | 0.0 ± 0.0 (0.0–0.0) | 98.3 ± 2.9 (91.7–100.0) |
| C_astar_r3 | 18.9 ± 11.0 (7.0–38.0) | 18.9 ± 11.0 (7.0–38.0) | 246.7 ± 39.5 (205.0–320.0) | 6.4 ± 5.3 (1.0–19.0) | 80.6 ± 8.7 (65.2–91.1) | 100.0 ± 0.0 (100.0–100.0) | 85.6 ± 10.4 (65.2–100.0) |
| D_astar_r5 | 18.5 ± 10.3 (8.0–40.0) | 18.5 ± 10.3 (8.0–40.0) | 662.9 ± 592.8 (404.0–2339.0) | 6.3 ± 4.2 (1.0–16.0) | 71.9 ± 21.5 (15.9–90.1) | 100.0 ± 0.0 (100.0–100.0) | 85.6 ± 10.4 (65.2–100.0) |
| E_astar_memory | 1215.5 ± 1044.4 (12.0–3539.0) | 1215.5 ± 1044.4 (12.0–3539.0) | 2310.0 ± 1135.1 (491.0–4073.0) | 492.4 ± 361.2 (36.0–1065.0) | 46.7 ± 19.6 (10.5–82.1) | 100.0 ± 0.0 (100.0–100.0) | 95.8 ± 5.7 (82.6–100.0) |
| F_astar_every_step | 34.8 ± 52.0 (9.0–181.0) | 34.8 ± 52.0 (9.0–181.0) | 32660.8 ± 12848.8 (16683.0–50886.0) | 5488.1 ± 2250.7 (1621.0–9042.0) | 76.6 ± 8.1 (64.4–91.6) | 100.0 ± 0.0 (100.0–100.0) | 84.4 ± 10.7 (65.2–100.0) |

## 4. Nhận xét theo giả thuyết (chỉ trong phạm vi n = 10 seed)

**H1 — Di chuyển giúp tác tử thiếu tài nguyên tiếp cận nguồn và cải thiện phân phối: được ủng hộ.**
Mọi kịch bản có di chuyển đều tốt hơn A_static ở cả ba chỉ số phân phối: tỉ lệ đủ tài nguyên tăng từ 74,0% lên 78,2–86,6%, Gini giảm từ 0,1928 xuống 0,1219–0,1643, giao dịch thành công tăng từ 45,3 lên 60,1–81,4. Tỉ lệ hợp tác và payoff trung bình gần như không đổi (51,1–53,8% và 946–971), tức cải thiện đến từ việc tiếp cận đối tác mới chứ không phải thay đổi hành vi hợp tác.

**H2 — A* hiệu quả hơn Random Walk: KHÔNG được ủng hộ ở cấu hình này.**
B_random_walk vượt C_astar_r3 ở mọi chỉ số phân phối: đủ tài nguyên 85,4% so với 78,2%, Gini 0,1219 so với 0,1643, giao dịch 81,4 so với 60,4. Điểm khác biệt lớn nằm ở số lượt di chuyển: Random Walk di chuyển trung bình 4.267,5 lượt/chạy trong khi các kịch bản A* không có Search Memory chỉ di chuyển 18,5–34,8 lượt/chạy dù chạy A* hàng trăm đến hàng chục nghìn lần. Nói cách khác, ở cấu hình hiện tại A* chủ yếu *lập kế hoạch* nhưng rất ít *di chuyển thực tế*, còn Random Walk khám phá liên tục nên tạo nhiều cơ hội tương tác mới. Đây là phát hiện quan trọng nhất của đợt thí nghiệm và cần điều tra cơ chế ở bước tiếp theo (vì sao tác tử A* ít bước đi: không quan sát thấy mục tiêu dư thừa, không có đường hợp lệ, hay đã ở trong vùng tương tác) trước khi kết luận về thuật toán.

**H3 — Bán kính quan sát lớn hơn tăng cơ hội phát hiện nhưng tăng chi phí tìm đường: chỉ phần chi phí được ủng hộ.**
D_astar_r5 gần như trùng C_astar_r3 ở mọi kết quả (đủ tài nguyên 78,6% so với 78,2%; Gini 0,1628 so với 0,1643; giao dịch 61,5 so với 60,4) nhưng số lần chạy A* tăng ~2,7 lần (662,9 so với 246,7) với độ biến động rất lớn. Mở rộng quan sát từ 3 lên 5 không mang lại lợi ích đo được trong cấu hình lưới 10×10 này.

**H4 — Search Memory giúp tránh nguồn thường xuyên từ chối: được ủng hộ (so sánh E với C).**
E_astar_memory là kịch bản A* tốt nhất: đủ tài nguyên 86,6% (so với 78,2% của C), Gini 0,1246 (so với 0,1643), giao dịch 80,4 (so với 60,4), tỉ lệ nhận được tài nguyên khi tìm kiếm 95,8% (so với 85,6%) — ngang bằng Random Walk ở các chỉ số phân phối. Đổi lại, E di chuyển và lập lại kế hoạch nhiều hơn hẳn (1.215,5 lượt di chuyển; 492,4 lần replan), phù hợp với cơ chế tạm tránh mục tiêu sau 3 lần bị từ chối rồi đi tìm nguồn khác.

**H5 / F — Event-Driven giảm chi phí tính toán so với Every-Step: được ủng hộ mạnh.**
F_astar_every_step cho kết quả phân phối gần như y hệt C_astar_r3 (đủ tài nguyên 78,6% so với 78,2%; Gini 0,1631 so với 0,1643; giao dịch 60,1 so với 60,4) nhưng tốn 32.660,8 lần chạy A* so với 246,7 lần — gấp ~132 lần — và 5.488,1 lần replan so với 6,4 lần. Lập lại kế hoạch mỗi bước không cải thiện kết quả nào trong cấu hình này.

## 5. Hạn chế của đợt thí nghiệm

- n = 10 seed/kịch bản, chưa kiểm định ý nghĩa thống kê; một số khoảng SD chồng lấn nhau (ví dụ payoff giữa các kịch bản), không nên kết luận những chênh lệch nhỏ.
- Kết quả gắn với một cấu hình duy nhất (50 tác tử, lưới 10×10, mật độ 0,5 tác tử/ô); chưa kiểm chứng độ nhạy theo quy mô/mật độ.
- Hiện tượng A* ít di chuyển thực tế (H2) mới là quan sát từ chỉ số tổng hợp, chưa truy vết đến nhật ký di chuyển theo từng tác tử.
