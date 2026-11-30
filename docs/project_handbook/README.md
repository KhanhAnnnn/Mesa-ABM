# Cẩm nang Toàn diện Dự án: Mô phỏng Chia sẻ Tài nguyên Phi tập trung (V1.2)

Bộ tài liệu kỹ thuật, hướng dẫn sử dụng và phương pháp nghiên cứu khoa học chính thức cho dự án **Decentralized Resource Sharing Simulation** (dựa trên mã nguồn thực tế tại commit `3acbaf4`).

- **Tài liệu hợp nhất đầy đủ**: [FULL_PROJECT_HANDBOOK.md](FULL_PROJECT_HANDBOOK.md)
- **Tài liệu chuyển giao ngữ cảnh**: [43_PROJECT_CONTEXT_TRANSFER.md](43_PROJECT_CONTEXT_TRANSFER.md)
- **Kết quả thực nghiệm đối chứng thực tế**: `benchmark_results/`

## Danh mục chương

| STT | File | Nội dung chính |
|---|---|---|
| 00 | [00_PROJECT_OVERVIEW.md](00_PROJECT_OVERVIEW.md) | Tổng quan đề tài, bài toán, lịch sử V1.0 → V1.1 → V1.2 |
| 01 | [01_VERSION_AND_FEATURE_AUDIT.md](01_VERSION_AND_FEATURE_AUDIT.md) | Kiểm toán phiên bản, trạng thái tính năng (IMPLEMENTED/TESTED/VERIFIED) |
| 02 | [02_SYSTEM_ARCHITECTURE.md](02_SYSTEM_ARCHITECTURE.md) | Kiến trúc phân tầng, phụ thuộc module & sơ đồ Mermaid |
| 03 | [03_SOURCE_CODE_GUIDE.md](03_SOURCE_CODE_GUIDE.md) | Bản đồ mã nguồn & bảng tham chiếu từng file/class/function |
| 04 | [04_TECHNOLOGY_STACK.md](04_TECHNOLOGY_STACK.md) | Phân tích chi tiết từng công nghệ Backend, Frontend, Testing |
| 05 | [05_AGENT_BASED_MODELING.md](05_AGENT_BASED_MODELING.md) | Lý thuyết ABM & cách Mesa 3.5.4 vận hành |
| 06 | [06_AGENT_AND_ENVIRONMENT.md](06_AGENT_AND_ENVIRONMENT.md) | Cấu trúc `ResourceAgent`, Data Dictionary & Grid Moore/Von Neumann |
| 07 | [07_GAME_THEORY_AND_STRATEGIES.md](07_GAME_THEORY_AND_STRATEGIES.md) | Lý thuyết trò chơi IPD, Payoff Matrix & 4 chiến lược |
| 08 | [08_RESOURCE_EXCHANGE.md](08_RESOURCE_EXCHANGE.md) | Giao thức trao đổi P2P, Free-Riding & bảo toàn tài nguyên |
| 09 | [09_LOCAL_OBSERVATION.md](09_LOCAL_OBSERVATION.md) | Quan sát cục bộ, Local Map & giới hạn thông tin |
| 10 | [10_A_STAR_PATHFINDING.md](10_A_STAR_PATHFINDING.md) | Thuật toán Multi-Goal A*, Heuristics & Trace thực tế |
| 11 | [11_TARGET_SELECTION.md](11_TARGET_SELECTION.md) | Chấm điểm mục tiêu, xử lý hòa & Target Commitment |
| 12 | [12_REPEATED_A_STAR.md](12_REPEATED_A_STAR.md) | Repeated A*, Replanning, Random Walk & Search Memory |
| 13 | [13_DYNAMIC_P2P_NETWORK.md](13_DYNAMIC_P2P_NETWORK.md) | Mạng P2P động G(t), bảo toàn Opponent Memory |
| 14 | [14_SIMULATION_WORKFLOW.md](14_SIMULATION_WORKFLOW.md) | Vòng đời mô phỏng, `step()`, ghép cặp & luồng dữ liệu đầu cuối |
| 15 | [15_BACKEND_AND_API.md](15_BACKEND_AND_API.md) | Tài liệu FastAPI REST `/api/v1` & WebSocket `/ws/simulation` |
| 16 | [16_FRONTEND_ARCHITECTURE.md](16_FRONTEND_ARCHITECTURE.md) | Kiến trúc React, Store, Routing, Theme & Localization |
| 17 | [17_COMPLETE_FEATURE_INVENTORY.md](17_COMPLETE_FEATURE_INVENTORY.md) | Danh mục kiểm kê toàn bộ chức năng trên hệ thống |
| 18 | [18_USER_INTERFACE_GUIDE.md](18_USER_INTERFACE_GUIDE.md) | Hướng dẫn chi tiết từng trang giao diện |
| 19 | [19_CONFIGURATION_DICTIONARY.md](19_CONFIGURATION_DICTIONARY.md) | Từ điển toàn bộ tham số cấu hình & phân biệt khái niệm |
| 20 | [20_MATHEMATICAL_FORMULAS.md](20_MATHEMATICAL_FORMULAS.md) | Tổng hợp toàn bộ công thức toán học đối chiếu mã nguồn |
| 21 | [21_METRICS_DICTIONARY.md](21_METRICS_DICTIONARY.md) | Từ điển toàn bộ chỉ số nghiên cứu (Gini, Sufficiency, Mobility, Network) |
| 22 | [22_CHART_INTERPRETATION.md](22_CHART_INTERPRETATION.md) | Hướng dẫn đọc và diễn giải từng biểu đồ |
| 23 | [23_JOURNAL_INTERPRETATION.md](23_JOURNAL_INTERPRETATION.md) | Hướng dẫn đọc Nhật ký tương tác, Giao dịch, Di chuyển & A* Trace |
| 24 | [24_AGENT_CASE_STUDIES.md](24_AGENT_CASE_STUDIES.md) | Nghiên cứu điển hình 4 tác tử thực tế từ phiên chạy 500 bước |
| 25 | [25_WORKED_SIMULATION_EXAMPLE.md](25_WORKED_SIMULATION_EXAMPLE.md) | Ví dụ mô phỏng 8 tác tử qua 3 bước với số liệu thật |
| 26 | [26_USER_MANUAL.md](26_USER_MANUAL.md) | Hướng dẫn cài đặt, khởi chạy & vận hành từng bước |
| 27 | [27_CONFIGURATION_PRESETS.md](27_CONFIGURATION_PRESETS.md) | 10 bộ cấu hình khuyến nghị cho học tập & nghiên cứu |
| 28 | [28_EXPERIMENT_METHODOLOGY.md](28_EXPERIMENT_METHODOLOGY.md) | Phương pháp thiết kế thí nghiệm khoa học |
| 29 | [29_ACTUAL_EXPERIMENT_RESULTS.md](29_ACTUAL_EXPERIMENT_RESULTS.md) | Kết quả thực nghiệm đối chứng A–F thực tế (50 tác tử × 500 bước) |
| 30 | [30_RESULT_INTERPRETATION.md](30_RESULT_INTERPRETATION.md) | Hướng dẫn diễn giải 14 tình huống kết quả mô phỏng |
| 31 | [31_PERFORMANCE_ANALYSIS.md](31_PERFORMANCE_ANALYSIS.md) | Phân tích hiệu năng, độ phức tạp thuật toán & mở rộng quy mô |
| 32 | [32_TESTING_AND_VALIDATION.md](32_TESTING_AND_VALIDATION.md) | Kiểm thử phần mềm (49 Pytest + 4 Vitest) & bất biến khoa học |
| 33 | [33_DATA_DICTIONARY.md](33_DATA_DICTIONARY.md) | Từ điển dữ liệu xuất CSV & JSON |
| 34 | [34_TROUBLESHOOTING.md](34_TROUBLESHOOTING.md) | Hướng dẫn xử lý 17 sự cố phổ biến |
| 35 | [35_DECENTRALIZATION_ANALYSIS.md](35_DECENTRALIZATION_ANALYSIS.md) | Đánh giá mức độ phi tập trung thực sự của hệ thống |
| 36 | [36_LIMITATIONS.md](36_LIMITATIONS.md) | Các giả định và hạn chế khoa học, kỹ thuật, thuật toán |
| 37 | [37_FUTURE_DEVELOPMENT.md](37_FUTURE_DEVELOPMENT.md) | Hướng phát triển tương lai (Evolutionary GT, RL, Blockchain) |
| 38 | [38_REAL_WORLD_APPLICATIONS.md](38_REAL_WORLD_APPLICATIONS.md) | Ứng dụng thực tế (P2P Energy, Edge/GPU, Logistics...) |
| 39 | [39_THESIS_SUPPORT.md](39_THESIS_SUPPORT.md) | Câu hỏi nghiên cứu & cấu trúc khóa luận/báo cáo |
| 40 | [40_PROJECT_DEFENSE_QA.md](40_PROJECT_DEFENSE_QA.md) | 50+ câu hỏi & trả lời bảo vệ đề tài |
| 41 | [41_GLOSSARY.md](41_GLOSSARY.md) | Từ điển thuật ngữ Anh – Việt |
| 42 | [42_REFERENCES.md](42_REFERENCES.md) | Tài liệu tham khảo học thuật |
| 43 | [43_PROJECT_CONTEXT_TRANSFER.md](43_PROJECT_CONTEXT_TRANSFER.md) | Bản tóm tắt chuyển giao ngữ cảnh sang phiên làm việc khác |
