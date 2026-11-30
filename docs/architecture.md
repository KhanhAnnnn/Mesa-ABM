# Kiến trúc hệ thống (System Architecture)

## 1. Nguyên tắc thiết kế

Hệ thống được thiết kế theo nguyên tắc **Separation of Concerns**, tách biệt hoàn toàn giữa:
- `simulation/`: Lõi ABM (Mesa 3.x), Lý thuyết trò chơi, Giao thức trao đổi tài nguyên P2P và Mạng lân cận.
- `analytics/`: Thu thập dữ liệu, tính toán chỉ số nghiên cứu, chạy thí nghiệm hàng loạt và xuất CSV/JSON.
- `localization/`: Quản lý tập trung toàn bộ giao diện tiếng Việt (`vi.json`, `translator.py`).
- `visualization/`: Giao diện Solara tương tác, có thể thay thế hoặc tách rời mà không ảnh hưởng tới `simulation/`.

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
