# Chương 05: Lý thuyết Mô hình Đa Tác tử (Agent-Based Modeling)

## 1. Khái niệm nền tảng (Level 1 – Beginner)
- **Agent-Based Modeling (ABM)** là phương pháp mô phỏng từ dưới lên (*bottom-up*), trong đó hành vi toàn hệ thống không được lập trình sẵn bằng một phương trình tổng quát, mà **tự nổi lên (*Emergent Behavior*)** từ các tương tác cục bộ của nhiều cá thể độc lập (*tác tử*).
- **So sánh 3 mô hình**:
  - *Mô hình tập trung*: Có bộ điều phối trung tâm nắm toàn bộ thông tin và ra lệnh cho từng nút.
  - *Mô hình phi tập trung*: Không có bộ điều phối trung tâm; mỗi nút tự quyết định dựa trên thông tin cục bộ.
  - *Mô hình đa tác tử (ABM)*: Dùng để mô phỏng hệ thống phi tập trung bằng cách mô hình hóa từng thực thể tự trị (`ResourceAgent`), môi trường (`SingleGrid`), và quy tắc tương tác (`P2PInteractionEngine`).

## 2. Cách Mesa 3.5.4 quản lý mô phỏng (Level 2 – Technical)
Trong mã nguồn thực tế (`simulation/model.py`, `simulation/agent.py`):
- **`mesa.Model` (`ResourceSharingModel`)**: Quản lý vòng đời mô phỏng, `self.current_step`, `self.status`, 5 luồng `np.random.Generator` độc lập (`_env_rng`, `_strategy_rng`, `_step_rng`, `decision_children`, `_mobility_rng`), và `self.datacollector`.
- **`mesa.Agent` (`ResourceAgent`)**: Tự động gán `unique_id` tuần tự `1..N` và đăng ký vào `model.agents`.
- **`mesa.space.SingleGrid`**: Lưới 2D sức chứa tối đa 1 tác tử/ô (`torus=False`, không nối biên).
- **Kích hoạt ngẫu nhiên tái lập**: Thay vì scheduler cũ của Mesa 2.x (đã bị loại bỏ trong Mesa 3.x), `model.py` dùng `self._step_rng.permutation(len(self.resource_agents))` để xáo trộn thứ tự kích hoạt mỗi bước.
- **`mesa.DataCollector`**: Thu thập đồng thời chỉ số cấp mô hình (`model_reporters`) và cấp tác tử (`agent_reporters`) tại Step 0 và sau mỗi bước.

```mermaid
flowchart TD
    M["ResourceSharingModel (mesa.Model)"] --> G["SingleGrid (width x height, torus=False)"]
    M --> A["ResourceAgent (1..N)"]
    M --> DC["mesa.DataCollector"]
    A --> OBS["Quan sát cục bộ trên SingleGrid"]
    A --> DEC["Quyết định C/D & Di chuyển A*"]
    M -- "Kích hoạt ngẫu nhiên theo _step_rng" --> A
    DC -- "Thu thập Step 0..T" --> M
```
