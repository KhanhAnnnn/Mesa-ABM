# Chương 00: Tổng quan Dự án (Project Overview)

## 1. Giới thiệu (Level 1 – Beginner)
- **Tên dự án**: Decentralized Resource Sharing Simulation (*Mô phỏng chia sẻ tài nguyên phi tập trung*).
- **Tên đề tài nghiên cứu**: *Agent-Based Modeling and Game Theory for Cooperation and Competition in Decentralized Resource Sharing Systems*.
- **Vấn đề cốt lõi**: Trong một mạng lưới không có máy chủ trung tâm ra lệnh "ai phải chia sẻ cho ai", liệu các cá thể tự trị (*tác tử*) có thể tự hình thành tương tác hợp tác để cân bằng tài nguyên hay không, hay hành vi ích kỷ (*Free-Riding*) sẽ chi phối?
- **Giải pháp của hệ thống**: Mô phỏng một cộng đồng các tác tử trên lưới không gian 2D, nơi mỗi tác tử sở hữu tài nguyên khác nhau, có chiến lược hành động riêng theo Lý thuyết trò chơi, trao đổi tài nguyên ngang hàng (P2P), và ở phiên bản V1.2 có thể chủ động quan sát cục bộ và tìm đường bằng thuật toán **A*** để tiếp cận nguồn tài nguyên dư thừa.

## 2. Bài toán chia sẻ tài nguyên phi tập trung (Level 2 – Technical)
- **Tác tử (`ResourceAgent`)**: Thực thể phần mềm tự trị đặt trên lưới `SingleGrid`, chỉ sử dụng thông tin cục bộ của bản thân và các tác tử trong phạm vi quan sát/tương tác.
- **Tài nguyên (`resources`)**: Đại lượng số thực không âm thuộc hệ thống đóng (tổng tài nguyên bảo toàn). So với ngưỡng `resource_threshold` (mặc định `50.0`):
  - `DEFICIENT`: `resources < threshold` (thiếu tài nguyên).
  - `SUFFICIENT`: `resources == threshold` (vừa đủ).
  - `SURPLUS`: `resources > threshold` (dư thừa, có thể chia sẻ phần vượt ngưỡng).
- **Hợp tác (`COOPERATE`) vs Không hợp tác (`DEFECT`)**: Trong mỗi lượt tương tác cặp đôi, hai tác tử quyết định độc lập. Nếu bên chia sẻ chọn `COOPERATE`, có `surplus > 0` và đối tác có `deficit > 0`, một lượng `min(surplus, deficit, max_transfer_amount)` sẽ được chuyển giao.
- **Mâu thuẫn cá nhân – cộng đồng**: Trong Thế lưỡng nan của tù nhân (Prisoner's Dilemma), `DEFECT` mang lại điểm lợi ích cá nhân cao nhất trong ngắn hạn (`T = 5 > R = 3`), nhưng nếu tất cả cùng `DEFECT`, không ai chia sẻ tài nguyên và toàn cộng đồng đều thiệt (`P = 1`).

## 3. Lịch sử tiến hóa dự án (Project Evolution)

| Phiên bản | Trọng tâm | Thành phần chính | Tham chiếu mã nguồn |
|---|---|---|---|
| **V1.0** | Lõi ABM & Lý thuyết trò chơi | Mesa 3.x, `ResourceAgent`, IPD (`T=5,R=3,P=1,S=0`), 4 chiến lược, `ResourceExchangeProtocol`, `DataCollector`, `ExperimentRunner`, giao diện dự phòng Solara | `simulation/*.py`, `analytics/*.py`, `app.py`, `visualization/*.py` |
| **V1.1** | Tách Frontend hiện đại | FastAPI REST `/api/v1`, WebSocket `/ws/simulation`, React + TypeScript + Vite + Tailwind CSS + Recharts + Cytoscape.js + SVG Grid, 100% tiếng Việt, Dark/Light Mode | `backend/*.py`, `frontend/src/**` |
| **V1.2** | Tìm đường A* & Mạng P2P động | `ObservationSnapshot`, Multi-Goal A* (`heapq`), Target Scoring, Repeated A* (`EVENT_DRIVEN` / `EVERY_STEP`), Random Walk fallback, `SearchMemory`, Dynamic P2P `G(t)`, `/movements`, `PathfindingInspector` | `simulation/mobility/*.py`, `analytics/mobility_metrics.py`, `analytics/network_metrics.py`, `analytics/movement_journal.py` |

## 4. Giá trị nghiên cứu (Level 3 – Research)
Hệ thống cho phép thực nghiệm có kiểm soát (tái lập bằng `random_seed`) về:
1. Sự hình thành tương tác hợp tác và vai trò của trí nhớ đối tác (`Tit-for-Tat`).
2. Tác động của hành vi hưởng lợi không đóng góp (`Free-Riding`) lên phân phối tài nguyên (`Gini Coefficient`, `Resource Sufficiency Rate`).
3. Hiệu quả của tìm đường cục bộ `A*` so với `Random Walk` và mô hình tĩnh (`Static Mode`) trong mạng P2P động.
*(Lưu ý: Hệ thống chỉ phân tích dữ liệu mô phỏng thực tế từ các chiến lược cố định; không suy diễn chiến lược tự tiến hóa hay học máy.)*
