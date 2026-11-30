# Chương 09: Quan sát Cục bộ (Local Observation – V1.2)

## 1. Nguyên tắc Bảo mật Thông tin Cục bộ
Tham chiếu: `simulation/mobility/observation.py` (`ObservationSnapshot`, `ObservedAgent`, `build_observation_snapshot`).

- **Tác tử được phép quan sát**: Vị trí & tài nguyên của bản thân; tọa độ trong bán kính `observation_radius` (mặc định `3`); trạng thái ô (`EMPTY`, `OCCUPIED`, `SELF`); `agent_id`, `position`, `resources`, `resource_threshold` của tác tử nằm trong vùng quan sát.
- **Tác tử KHÔNG được quan sát**: Mọi ô và tác tử ngoài `observation_radius` (được xem là `CellState.UNKNOWN`); `strategy_type` nội bộ; `opponent_memory`; hành động C/D chưa công bố; các chỉ số toàn cục (`Gini`, tổng tài nguyên).
- **Công thức khoảng cách** (`simulation/mobility/heuristics.py`):
  - Von Neumann: `|x1 - x2| + |y1 - y2| <= observation_radius`
  - Moore: `max(|x1 - x2|, |y1 - y2|) <= observation_radius`

```mermaid
flowchart TD
    O["ResourceAgent tại (ox, oy)"] --> LOOP["Duyệt các ô (x, y) trong hộp biên [ox-R, ox+R] x [oy-R, oy+R]"]
    LOOP --> DIST{"grid_distance <= R?"}
    DIST -- Không --> UNK["Ngoài phạm vi -> UNKNOWN"]
    DIST -- Có --> CELL{"Ô có tác tử?"}
    CELL -- Trống --> EMP["CellState.EMPTY"]
    CELL -- Chính mình --> SLF["CellState.SELF"]
    CELL -- Tác tử khác --> OCC["CellState.OCCUPIED + Ghi ObservedAgent (chỉ ID, pos, resources, threshold)"]
```
