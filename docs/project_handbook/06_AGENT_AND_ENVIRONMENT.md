# Chương 06: Cấu trúc Tác tử & Môi trường Lưới (Agent & Environment)

## 1. Data Dictionary của `ResourceAgent` & `MobilityState`
Tham chiếu: `simulation/agent.py`, `simulation/mobility/state.py`.

| Thuộc tính | Kiểu dữ liệu | Mặc định | Đơn vị | Nhóm | Thời điểm cập nhật |
|---|---|---|---|---|---|
| `unique_id` | `int` | `1..N` | ID | Cố định | Khởi tạo (`super().__init__`) |
| `initial_resources` | `float` | `[10, 100]` | đơn vị | Cố định | Khởi tạo |
| `resources` | `float` | `= initial_resources` | đơn vị | Thay đổi | Khi nhận/gửi tài nguyên |
| `resource_threshold` | `float` | `50.0` | đơn vị | Cố định | Khởi tạo |
| `resource_status` | `ResourceStatus` | Tính toán | enum | Tính toán | Truy cập động (`DEFICIENT/SUFFICIENT/SURPLUS`) |
| `strategy_type` | `StrategyType` | Theo tỷ lệ | enum | Cố định | Khởi tạo |
| `cumulative_payoff` | `float` | `0.0` | điểm | Tích lũy | Sau mỗi tương tác |
| `cooperation_count` | `int` | `0` | lượt | Tích lũy | Khi chọn `COOPERATE` |
| `defection_count` | `int` | `0` | lượt | Tích lũy | Khi chọn `DEFECT` |
| `interaction_count` | `int` | `0` | lượt | Tích lũy | Sau mỗi tương tác |
| `resources_sent` | `float` | `0.0` | đơn vị | Tích lũy | Khi chuyển giao thành công |
| `resources_received` | `float` | `0.0` | đơn vị | Tích lũy | Khi nhận thành công |
| `opponent_memory` | `dict[int, Action]` | `{}` | map | Thay đổi | Sau mỗi tương tác (bảo toàn qua di chuyển) |
| `mobility.movement_status` | `MovementStatus` | `DISABLED` | enum | Thay đổi | Pha Di chuyển & Sau tương tác |
| `mobility.target_agent_id` | `int \| None` | `None` | ID | Thay đổi | Khi chọn mục tiêu / xóa kế hoạch |
| `mobility.remaining_path` | `list[Coord]` | `[]` | tọa độ | Thay đổi | Khi lập kế hoạch / mỗi bước đi |
| `mobility.search_memory` | `SearchMemory` | `{}` | map | Thay đổi | Pha Sau tương tác (nếu bật) |

## 2. Môi trường Lưới (`SingleGrid`)
- **Kích thước mặc định**: `10 × 10 = 100` ô, chứa `50` tác tử (mật độ `0,50` tác tử/ô).
- **Quy tắc chiếm dụng**: `SingleGrid` đảm bảo **Single Occupancy** (tối đa 1 tác tử/ô).
- **Quy tắc biên**: `torus=False` (biên cứng: các ô ở cạnh/góc không nối sang cạnh đối diện).
- **Hai kiểu vùng lân cận**:
  - **Moore (`"moore"`)**: Khoảng cách Chebyshev `max(|x1-x2|, |y1-y2|) <= R`. Với `R=1`, tối đa `8` lân cận.
  - **Von Neumann (`"von_neumann"`)**: Khoảng cách Manhattan `|x1-x2| + |y1-y2| <= R`. Với `R=1`, tối đa `4` lân cận.

```mermaid
flowchart LR
    INIT["Khởi tạo ResourceAgent"] --> CHECK{"resources < threshold?"}
    CHECK -- Có & Mobility=On --> OBS["Quan sát cục bộ & Tìm đường A*"]
    OBS --> MOVE["Di chuyển 1 ô/bước"]
    MOVE --> INTER["Ghép cặp & Tương tác IPD"]
    CHECK -- Không hoặc Mobility=Off --> INTER
    INTER --> UPDATE["Cập nhật Payoff, Resources, Memory"]
    UPDATE --> CHECK
```
