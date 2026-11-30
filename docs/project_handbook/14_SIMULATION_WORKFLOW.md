# Chương 14: Vòng đời Mô phỏng & Luồng Dữ liệu Đầu cuối (Simulation Workflow)

## 1. Vòng đời một Bước Mô phỏng (`simulation/model.py::step()`)
1. Kiểm tra trạng thái (`COMPLETED`/`STOPPED` → thoát). Tăng `current_step`.
2. **Pha 1 – Movement Phase** *(chỉ chạy khi `mobility_enabled=True`)*: Xáo trộn thứ tự theo `_mobility_rng`, gọi `execute_agent_mobility()` tuần tự cho từng tác tử thiếu tài nguyên (`SingleGrid` chống va chạm).
3. **Pha 2 – Network Update Phase** *(khi `mobility_enabled=True`)*: Gọi `update_p2p_network()` cập nhật `G(t)` và ghi `network_history`.
4. **Pha 3 – Interaction Phase** *(giống hệt V1.0/V1.1)*: Xáo trộn thứ tự theo `_step_rng`. Mỗi tác tử chưa ghép cặp chọn ngẫu nhiên 1 lân cận chưa ghép cặp (`select_partner`), quyết định C/D đồng thời, tính payoff, trao đổi tài nguyên, cập nhật `opponent_memory` và ghi `interaction_logs`, `transaction_logs`.
5. **Pha 4 – Post-Interaction Phase** *(khi `mobility_enabled=True`)*: Cập nhật `search_memory` (nếu bật), đánh dấu `first_transfer_step` / `sufficiency_step`, xóa kế hoạch di chuyển của tác tử đã đạt ngưỡng.
6. **Thu thập dữ liệu**: `self.datacollector.collect(self)`. Nếu `current_step >= simulation_steps` → đặt `SimulationStatus.COMPLETED`.

## 2. Sequence Diagram: Frontend ↔ FastAPI ↔ Mesa

```mermaid
sequenceDiagram
    participant U as Người dùng (React)
    participant API as FastAPI + SimulationAdapter
    participant M as Mesa ResourceSharingModel
    participant WS as WebSocket /ws/simulation

    U->>API: POST /api/v1/simulation/start
    API->>API: Kiểm tra _thread (chống chạy trùng vòng lặp)
    loop Mỗi bước (delay = speed_ms)
        API->>M: Acquire _lock -> model.step()
        M-->>API: Hoàn tất 4 pha + DataCollector
        API->>API: Tạo Snapshot nhất quán (sim_id, step) -> Release _lock
        API-->>WS: broadcast_threadsafe(snapshot)
        WS-->>U: Cập nhật Grid SVG, Cytoscape P2P, KPIs, Recharts
    end
```

## 3. Cơ chế Chống Lỗi Đồng bộ
- **Chống chạy nhiều vòng lặp**: `SimulationAdapter.start()` kiểm tra `self._thread.is_alive()` dưới `self._lock`.
- **Chống Race Condition**: Mọi thao tác đọc/ghi `model` trong `SimulationAdapter` đều dùng `threading.RLock()`.
- **Chống Stale State khi WebSocket reconnect**: Mỗi gói tin mang `(simulation_id, step)`; `simulationStore.tsx` bỏ qua gói tin có `step < prev.step` trong cùng `simulation_id`, và backend gửi ngay snapshot hiện tại khi reconnect mà không chạy lại bước mô phỏng.
