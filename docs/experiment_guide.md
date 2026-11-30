# Hướng dẫn chạy thí nghiệm (Experiment Guide)

## 1. Sáu kịch bản mẫu (Preset Scenarios)

| Kịch bản | Luôn hợp tác | Luôn ích kỷ | Có qua có lại | Ngẫu nhiên |
|---|---:|---:|---:|---:|
| Hợp tác hoàn toàn | 100% | 0% | 0% | 0% |
| Ích kỷ hoàn toàn | 0% | 100% | 0% | 0% |
| Hợp tác và ích kỷ | 50% | 50% | 0% | 0% |
| Hợp tác dựa trên lịch sử tương tác | 30% | 30% | 40% | 0% |
| Chiến lược hỗn hợp | 30% | 30% | 20% | 20% |
| Ưu thế chiến lược có qua có lại | 10% | 10% | 80% | 0% |

## 2. Chạy Batch Experiment & So sánh công bằng

Khi chạy so sánh các kịch bản (`run_preset_comparison`), hệ thống sử dụng cùng bộ `random_seed`, cùng phân bổ tài nguyên ban đầu và cùng vị trí đặt tác tử cho mỗi cặp seed tương ứng nhằm loại bỏ sai lệch ngẫu nhiên khởi tạo.
Mỗi Batch Experiment mặc định chạy **10 lần** và thống kê **Mean, Standard Deviation, Minimum, Maximum**.
