# Chương 40: 50 Câu hỏi & Trả lời Bảo vệ Đề tài (Project Defense Q&A)

## Nhóm A: Tổng quan & ABM (Câu 1–10)
1. **Project giải quyết vấn đề gì?** Mô phỏng hành vi hợp tác, cạnh tranh (Free-Riding), tìm đường A* và phân phối tài nguyên trong hệ thống phi tập trung không có bộ điều phối trung tâm.
2. **Tại sao dùng ABM?** Vì hành vi toàn hệ thống (Gini, tỷ lệ đủ tài nguyên) là kết quả nổi lên (*emergent behavior*) từ tương tác cục bộ không đồng nhất, khó mô tả bằng phương trình vi phân vĩ mô.
3. **Tại sao chọn Mesa 3.5.4?** Mesa là framework ABM chuẩn Python, cung cấp sẵn `Model`, `Agent`, `SingleGrid`, `DataCollector` giúp tập trung vào mô hình nghiên cứu.
4. **Hệ thống có thực sự phi tập trung không?** Về hạ tầng chạy trên 1 tiến trình Python, nhưng về **quyết định tác tử** thì phi tập trung 100%: mỗi tác tử chỉ nhận `ObservationSnapshot` cục bộ và `opponent_memory` cá nhân, không dùng dữ liệu toàn cục.
5. **Mesa Model có can thiệp vào quyết định của tác tử không?** Không. `ResourceSharingModel` chỉ quản lý đồng hồ bước, xác thực ô trống trên `SingleGrid` (chống va chạm) và thu thập thống kê.
6. **Tại sao sử dụng `SingleGrid` (`torus=False`)?** Để phản ánh giới hạn không gian vật lý (mỗi ô tối đa 1 tác tử, có biên giới rõ ràng).
7. **Khác biệt giữa V1.0, V1.1 và V1.2 là gì?** V1.0 là lõi ABM + Solara; V1.1 tách React + FastAPI + WebSocket tiếng Việt; V1.2 bổ sung Local Observation, Multi-Goal A*, Repeated A* và Dynamic P2P Network.
8. **Làm sao đảm bảo nâng cấp V1.2 không làm hỏng logic V1.1?** Bảo vệ byte-for-byte 6 file cốt lõi (SHA-256), tách riêng `_mobility_rng`, và khi `mobility_enabled=False` kết quả trùng khớp 100% với baseline V1.0/V1.1.
9. **Tại sao tác tử đủ tài nguyên không di chuyển?** Theo `MovementEligibility.DEFICIENT_ONLY`, chỉ tác tử thiếu tài nguyên (`resources < threshold`) mới có động lực tìm kiếm, giảm tắc nghẽn không cần thiết.
10. **Tác tử đứng yên có tiếp tục tương tác không?** Có. Dừng di chuyển không đồng nghĩa ngừng tương tác; tác tử đủ/dư thừa vẫn ghép cặp và chia sẻ tài nguyên.

## Nhóm B: Lý thuyết Trò chơi & Trao đổi Tài nguyên (Câu 11–22)
11. **Tại sao chọn Prisoner's Dilemma?** Vì nó mô hình hóa chính xác mâu thuẫn giữa lợi ích cá nhân ngắn hạn (giữ tài nguyên/hưởng lợi) và phúc lợi cộng đồng (chia sẻ).
12. **Ý nghĩa điều kiện `T > R > P > S` và `2R > T + S`?** `T > R > P > S` tạo thế lưỡng nan; `2R > T + S` đảm bảo hợp tác bền vững mang lại tổng lợi ích lớn hơn luân phiên phản bội.
13. **Cân bằng Nash trong trò chơi 1 lượt là gì?** `(DEFECT, DEFECT)` vì `DEFECT` là chiến lược trội.
14. **Tại sao cần Iterated Prisoner's Dilemma?** Để cho phép chiến lược có trí nhớ như `Tit-for-Tat` trừng phạt kẻ ích kỷ và duy trì hợp tác ở các lượt sau.
15. **Tại sao Payoff tách biệt khỏi Resources?** Payoff là điểm trừu tượng đo hiệu quả chiến lược trò chơi; Resources là tài nguyên vật lý phải được bảo toàn. Không thể "in thêm tài nguyên" từ điểm Payoff.
16. **Tác tử ích kỷ (`Always Defect`) có nhận được tài nguyên không?** Có. Cơ chế Free-Riding cho phép tác tử nhận tài nguyên từ Cooperator đang dư thừa mà không cần đáp lại.
17. **Tại sao tổng tài nguyên không đổi?** V1.0–V1.2 dùng hệ thống tài nguyên đóng (`Closed Resource System`) để cô lập hiệu quả phân phối khỏi yếu tố sản xuất/tiêu thụ.
18. **Điều kiện để một giao dịch tài nguyên thành công?** Bên gửi chọn `COOPERATE`, có `surplus > 0`, bên nhận có `deficit > 0`, và lượng chuyển `min(surplus, deficit, max_transfer) > 0`.
19. **Tại sao một lượt tương tác `C/C` vẫn có thể không chuyển tài nguyên?** Khi cả hai đều thiếu hoặc cả hai đều đủ/dư thừa tài nguyên.
20. **Tại sao dùng `Average Payoff per Interaction` thay vì chỉ `Cumulative Payoff`?** Vì các tác tử ở vị trí khác nhau có số lượt tương tác khác nhau; chia cho số lượt tương tác giúp so sánh công bằng.
21. **Chiến lược của tác tử có tự tiến hóa hay học máy không?** Không. Tất cả 4 chiến lược là cố định trong V1.0–V1.2.
22. **Cơ chế ghép cặp hoạt động thế nào?** Mỗi bước, danh sách tác tử được xáo trộn bằng `_step_rng`, mỗi tác tử chưa ghép cặp chọn ngẫu nhiên 1 lân cận chưa ghép cặp; mỗi tác tử tương tác tối đa 1 lần/bước.

## Nhóm C: Quan sát Cục bộ, A*, Repeated A* & Mạng P2P Động (Câu 23–38)
23. **Tại sao tác tử chỉ quan sát trong `observation_radius`?** Để tuân thủ nguyên tắc phi tập trung và thông tin cục bộ; mọi ô ngoài bán kính là `UNKNOWN`.
24. **Tác tử có biết chiến lược của mục tiêu trước khi lại gần không?** Không. `ObservedAgent` chỉ chứa `id, position, resources, threshold`.
25. **Tại sao dùng A* thay vì Random Walk?** A* sử dụng thông tin bản đồ cục bộ để đi thẳng tới nguồn dư thừa với số bước ít hơn đáng kể (ví dụ `229` bước vs `2.823` bước khi bật Search Memory).
26. **Tại sao dùng Chebyshev cho Moore và Manhattan cho Von Neumann?** Vì với chi phí mọi hướng bằng `1`, Chebyshev là heuristic *admissible* cho 8 hướng, còn Manhattan sẽ ước lượng quá mức (*overestimate*) đường chéo.
27. **Tại sao dùng Multi-Goal A* thay vì đi vào ô của mục tiêu?** Vì `SingleGrid` cấm 2 tác tử đứng cùng ô; tác tử chỉ cần đi đến bất kỳ ô trống nào trong vùng tương tác (`neighborhood_radius`) của mục tiêu.
28. **Công thức `score = surplus / (path_length + 1)` có ý nghĩa gì?** Cân bằng giữa độ giàu của nguồn và chi phí đường đi; `+1` tránh chia cho 0 khi đã đứng cạnh mục tiêu.
29. **Repeated A* có phải Machine Learning không?** Không. Đây là cơ chế lập lại kế hoạch theo sự kiện (`EVENT_DRIVEN`) hoặc mỗi bước (`EVERY_STEP`) khi bản đồ động thay đổi.
30. **Tại sao chọn `EVENT_DRIVEN` làm mặc định thay vì `EVERY_STEP`?** Thực nghiệm Chương 29 cho thấy `EVERY_STEP` tốn `38.767` lần gọi A* (gấp `169×` so với `229` lần của `EVENT_DRIVEN`) mà hiệu quả phân phối không tăng.
31. **A* có đảm bảo đường đi tối ưu toàn cục không?** Không. A* chỉ tối ưu trên bản đồ cục bộ đã biết tại thời điểm lập kế hoạch; trong môi trường có tác tử khác di chuyển, đường đi có thể bị chặn ở bước sau.
32. **Khi nào Random Walk Fallback được kích hoạt?** Khi không thấy mục tiêu dư thừa nào trong vùng quan sát hoặc mọi đường đi A* đều bị chặn (`exploration_enabled=True`).
33. **Tại sao cần `Resource Search Memory` độc lập với `opponent_memory`?** Thực nghiệm cho thấy nếu tắt `Search Memory`, tác tử A* dễ bị kẹt chờ cạnh nguồn `Always Defect`. `Search Memory` giúp tạm tránh kẻ từ chối liên tiếp mà không phá vỡ logic `Tit-for-Tat`.
34. **Mạng P2P động `G(t)` thay đổi khi nào?** Sau Pha Di chuyển của mỗi bước, `update_p2p_network()` tính lại cạnh dựa trên vị trí mới.
35. **Khi hai tác tử đi xa nhau và mất cạnh P2P, `Tit-for-Tat` có quên đối phương không?** Không. `opponent_memory` dùng `agent_id` làm khóa nên được bảo toàn vĩnh viễn qua các lần ngắt/kết nối lại.
36. **Tiếp cận mục tiêu thành công có bảo đảm nhận được tài nguyên không?** Không. Còn phụ thuộc việc hai tác tử có được ghép cặp ở bước đó không và mục tiêu có chọn `COOPERATE` hay không.
37. **Chạy A* có làm thay đổi luồng ngẫu nhiên của Game Theory không?** Không. Mobility dùng `_mobility_rng` tách biệt hoàn toàn khỏi `_step_rng` và `_decision_rng`.
38. **Làm sao kiểm chứng A* tìm đúng đường ngắn nhất?** Đã đối chiếu với thuật toán BFS trong `tests/test_astar.py` trên cả lưới Moore và Von Neumann có vật cản.

## Nhóm D: Thống kê, Thực nghiệm & Đánh giá Khoa học (Câu 39–50)
39. **Hệ số Gini được tính thế nào và `G=0` nghĩa là gì?** `G = sum(|xi - xj|) / (2 * n^2 * mean(x))`. `G=0` nghĩa là mọi tác tử có tài nguyên bằng nhau tuyệt đối.
40. **Tại sao Gini thấp chưa chắc tất cả tác tử đủ tài nguyên?** Nếu tổng tài nguyên toàn hệ thống `< N * threshold`, ngay cả khi chia đều (`G=0`) mọi tác tử vẫn thiếu tài nguyên.
41. **Tại sao phải chạy nhiều `random_seed` (Batch Experiment)?** Để loại trừ may rủi của một phân bổ ngẫu nhiên ban đầu và tính được `Mean ± Std`, `Min`, `Max`.
42. **Làm sao đảm bảo so sánh công bằng giữa Static, Random Walk và A*?** Dùng `generate_shared_initial_conditions()` để ép cùng vị trí, tài nguyên và chiến lược ban đầu cho từng seed tương ứng.
43. **Kết quả thực tế ấn tượng nhất trong nghiên cứu V1.2 là gì?** `A* + Search Memory` đạt `98,00%` đủ tài nguyên (so với `76,00%` của Static và `86,00%` của A* không có Search Memory) với chỉ `229` lượt di chuyển (so với `2.823` lượt của Random Walk).
44. **Làm sao tránh race condition giữa WebSocket, REST API và vòng lặp mô phỏng?** `SimulationAdapter` bảo vệ mọi truy cập `model` bằng `threading.RLock()` và phát snapshot có `(simulation_id, step)` ở ranh giới bước.
45. **Tại sao Frontend không tự tính toán Payoff hay A*?** Để đảm bảo Backend Mesa là nguồn chân lý duy nhất (*Single Source of Truth*), tránh sai lệch số liệu nghiên cứu.
46. **Nếu tổng tài nguyên ban đầu nhỏ hơn tổng ngưỡng, mô hình phản ứng thế nào?** `resource_sufficiency_rate` sẽ bị giới hạn về mặt vật lý và không thể đạt `100%`.
47. **Số liệu `49/49 Pytest` có chứng minh mô hình đúng trong mọi tình huống thực tế không?** Không. Unit/Integration tests chứng minh các bất biến toán học và hành vi cài đặt đúng đặc tả; tính khái quát khoa học còn phụ thuộc các giả định của mô hình.
48. **Những hạn chế lớn nhất của mô hình hiện tại là gì?** Tài nguyên đóng (không sản xuất/tiêu thụ), chiến lược cố định, không có chi phí di chuyển và không gian lưới 2D đơn giản hóa.
49. **Nếu tích hợp Blockchain trong tương lai, nó giải quyết vấn đề gì?** Lưu vết giao dịch bất biến, cung cấp cơ chế khuyến khích bằng Token hoặc Reputation phi tập trung để giảm hành vi `Free-Riding`.
50. **Có thể ứng dụng mô hình này vào bài toán thực tế nào?** Chia sẻ điện năng P2P (Microgrid), chia sẻ tài nguyên tính toán Edge/GPU, điều phối đội robot tự hành hoặc hậu cần cứu trợ thiên tai.
