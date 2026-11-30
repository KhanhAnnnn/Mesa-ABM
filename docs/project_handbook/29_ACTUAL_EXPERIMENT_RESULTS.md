# Chương 29: Kết quả Thực nghiệm Đối chứng Thực tế (Actual Benchmark Results)

Tất cả số liệu dưới đây được chạy trực tiếp bởi mô hình thực tế (`docs/project_handbook/benchmark_results/benchmark_a_to_f_seed42.json`) với cấu hình: `50` tác tử, lưới `10×10`, tài nguyên `[10, 100]`, ngưỡng `50`, chia sẻ tối đa `5`, `500` bước, `seed=42`, `30% C / 30% D / 20% TFT / 20% R`.

| Nhóm thí nghiệm | Thời gian (s) | Tỷ lệ hợp tác (%) | Tỷ lệ đủ TN (%) | Hệ số Gini | Lợi ích TB | Tổng tương tác | Giao dịch thành công | Tổng TN chuyển | Lượt di chuyển | Số lần A* | Replan | Mật độ mạng |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **A – Static Mode** | 15,968 | 51,58% | 76,00% | 0,1875 | 941,40 | 10.787 | 51 | 208,74 | 0 | 0 | 0 | 0,0718 |
| **B – Random Walk (R=3)** | 18,857 | 51,95% | 94,00% | 0,0681 | 960,00 | 10.744 | 102 | 428,76 | 2.823 | 0 | 0 | 0,0824 |
| **C – A* Local (R=3, Event)** | 19,498 | 50,11% | 86,00% | 0,1233 | 948,74 | 10.892 | 76 | 330,97 | 13 | 229 | 4 | 0,0849 |
| **D – A* Wide (R=5, Event)** | 17,866 | 50,08% | 84,00% | 0,1272 | 952,82 | 10.961 | 74 | 322,73 | 16 | 438 | 4 | 0,0849 |
| **E – A* + Search Memory** | 20,265 | 51,40% | **98,00%** | 0,0841 | 967,50 | 11.101 | 98 | 403,24 | 229 | 799 | 122 | 0,0873 |
| **F – A* Every-Step (R=3)** | 20,013 | 50,08% | 80,00% | 0,1428 | 948,98 | 10.903 | 69 | 295,11 | 21 | 38.767 | 5.112 | 0,0824 |

### Nhận xét Khoa học từ Số liệu Thực tế
1. **Bảo toàn tài nguyên**: Tổng tài nguyên ở tất cả 6 nhóm luôn giữ nguyên tuyệt đối `2.695,14` đơn vị; `isolated_agent_count = 0` ở cả 6 nhóm.
2. **Tại sao `E – A* + Search Memory` đạt hiệu quả cao nhất (`98,00%` đủ tài nguyên)?**: Khi tắt `Search Memory` (`C`, `D`, `F`), tác tử thiếu tài nguyên tìm được nguồn dư thừa nhưng nếu nguồn đó là `Always Defect`, tác tử sẽ đứng chờ vô thời hạn (`movements` chỉ `13–21`). Khi bật `Search Memory` (`E`), sau 3 lần bị từ chối tác tử né tránh Defector và tìm nguồn hợp tác khác (`229` bước di chuyển, `122` lần replan), đạt **98,00% đủ tài nguyên** với số bước di chuyển **ít hơn 12 lần** so với `Random Walk` (`2.823` bước).
3. **Chi phí `EVERY_STEP` (`F`)**: Số lần chạy A* tăng vọt lên `38.767` lần (gấp `169×` so với `C`) nhưng không cải thiện kết quả phân phối (`80,00%`), chứng minh giá trị của kiến trúc `EVENT_DRIVEN`.
