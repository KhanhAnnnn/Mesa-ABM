# Kiến trúc hệ thống (System Architecture)

## 1. Nguyên tắc thiết kế

Hệ thống được thiết kế theo nguyên tắc **Separation of Concerns**:
- `simulation/`: Lõi ABM (Mesa 3.x), chiến lược, trao đổi tài nguyên, di chuyển A* và mạng P2P.
- `analytics/`: Chỉ số, nhật ký, thí nghiệm và xuất dữ liệu.
- `backend/`: FastAPI REST, WebSocket và adapter đồng bộ mô phỏng.
- `frontend/`: React, TypeScript, Vite và giao diện tiếng Việt.
- `visualization/`: Các phần giao diện Solara legacy dành cho chạy dự phòng.

## 2. Sơ đồ quyết định của Tác tử (Agent Decision Workflow)

```mermaid
flowchart TD
    S["Bắt đầu lượt của ResourceAgent"] --> O["Quan sát tài nguyên bản thân (DEFICIENT / SUFFICIENT / SURPLUS)"]
    O --> N["Tìm các tác tử lân cận trong bán kính R"]
    N --> P{"Có đối tác chưa ghép cặp?"}
    P -- Không --> SKIP["Bỏ qua lượt"]
    P -- Có --> SEL["Chọn ngẫu nhiên 1 đối tác hợp lệ"]
    SEL --> MEM["Truy xuất opponent_memory theo ID đối tác"]
    MEM --> DEC["Chiến lược quyết định COOPERATE hoặc DEFECT (không thấy hành động hiện tại của đối phương)"]
```

## 3. Sơ đồ giao dịch tài nguyên P2P (P2P Resource Exchange Workflow)

```mermaid
flowchart TD
    A["Hai tác tử hoàn tất quyết định C/D"] --> B{"Bên chia sẻ chọn COOPERATE?"}
    B -- Không --> S1["Bỏ qua giao dịch (DONOR_DEFECTED / MUTUAL_DEFECTION)"]
    B -- Có --> C{"DonorResources > Threshold?"}
    C -- Không --> S2["Bỏ qua giao dịch (INSUFFICIENT_RESOURCES)"]
    C -- Có --> D{"ReceiverResources < Threshold?"}
    D -- Không --> S3["Bỏ qua giao dịch (RECEIVER_NOT_DEFICIENT)"]
    D -- Có --> E["TransferAmount = min(Surplus, Deficit, MaxTransferAmount)"]
    E --> F["Donor -= TransferAmount; Receiver += TransferAmount; Ghi TransactionLog"]
```
