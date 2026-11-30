# Chương 13: Mạng Tương tác Ngang hàng P2P Động (Dynamic P2P Network)

## 1. Biểu diễn Toán học & Cập nhật Mạng
Tham chiếu: `simulation/network.py` (`build_p2p_network`, `update_p2p_network`).
- Tại mỗi bước $t$, mạng được biểu diễn bởi đồ thị vô hướng đơn $G(t) = (V, E(t))$:
  - $V$: Tập hợp `N` tác tử (`ResourceAgent`).
  - $E(t)$: Cạnh $(i, j)$ tồn tại khi $i \neq j$ và `grid_distance(pos_i(t), pos_j(t)) <= neighborhood_radius`.
- **Phân biệt 3 khái niệm**:
  1. **Vùng quan sát (`observation_radius=3`)**: Dùng để tìm đường A*, **không** tạo cạnh P2P.
  2. **Cạnh lân cận (`neighborhood_radius=1`)**: Cặp tác tử có thể được ghép đôi tương tác.
  3. **Cặp tương tác & Giao dịch**: Mỗi bước, mỗi tác tử chỉ ghép cặp tối đa 1 lần; một lượt tương tác chỉ tạo giao dịch tài nguyên nếu thỏa mãn `ResourceExchangeProtocol`.

## 2. Bảo toàn Bộ nhớ Đối tác khi Mạng thay đổi
Trong `ResourceAgent`: `opponent_memory` dùng `opponent_id` làm khóa (`dict[int, Action]`), **không** dùng tọa độ và **không** bị xóa khi cạnh P2P bị ngắt do di chuyển. Nếu A gặp B (B `DEFECT`) ở bước 10, tách nhau ở bước 11 và gặp lại ở bước 50, chiến lược `Tit-for-Tat` của A vẫn nhớ B đã `DEFECT` (đã kiểm chứng trong `tests/test_dynamic_network.py`).

```mermaid
flowchart LR
    MOV["Kết thúc Movement Phase"] --> REBUILD["update_p2p_network(): Xây dựng lại G(t) từ vị trí mới"]
    REBUILD --> CHURN["Tính added_edges, removed_edges & network_history"]
    CHURN --> INTER["Interaction Phase chỉ dùng lân cận trong G(t) mới"]
    INTER --> MEM["opponent_memory[id] giữ nguyên kể cả khi cạnh bị xóa"]
```
