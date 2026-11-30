# Chương 08: Giao thức Trao đổi Tài nguyên P2P (Resource Exchange)

## 1. Công thức và Điều kiện Trao đổi
Tham chiếu: `simulation/resource_exchange.py` (`ResourceExchangeProtocol.execute_pair_exchange`, `_transfer`).

Một hướng chuyển giao `Donor → Receiver` chỉ xảy ra khi thỏa mãn đồng thời 4 điều kiện:
1. `Donor` lựa chọn `Action.COOPERATE`.
2. `Donor` có dư thừa: `Surplus = max(0, DonorResources - DonorThreshold) > 0`.
3. `Receiver` đang thiếu hụt: `Deficit = max(0, ReceiverThreshold - ReceiverResources) > 0`.
4. `TransferAmount = min(Surplus, Deficit, MaximumTransferAmount) > 0`.

## 2. Các trường hợp điển hình (Threshold = 50, MaxTransfer = 5)
1. **A(80, C) & B(30, C)**: `Surplus(A)=30`, `Deficit(B)=20` → A chuyển **5** cho B → `A=75, B=35`.
2. **A(80, C) & B(30, D) [Free-Riding]**: A vẫn chuyển **5** cho B vì protocol không bắt buộc bên nhận phải hợp tác (`A=75, B=35`).
3. **A(80, D) & B(30, C)**: A chọn `DEFECT` → không chuyển (`SKIPPED`, lý do `DONOR_DEFECTED`).
4. **A(20, C) & B(30, C)**: Cả hai đều thiếu → không chuyển (`SKIPPED`, `INSUFFICIENT_RESOURCES`).
5. **A(80, C) & B(60, C)**: Cả hai đều dư → không chuyển (`SKIPPED`, `RECEIVER_NOT_DEFICIENT`).
6. **A(52, C) & B(49, C)**: `Surplus(A)=2`, `Deficit(B)=1` → chuyển `min(2, 1, 5) = 1` → `A=51, B=50`.

## 3. Chứng minh Bảo toàn Tài nguyên & Tách biệt Payoff
- Trong `_transfer()`: `donor.resources = donor_before - amount` và `receiver.resources = receiver_before + amount`, tổng cộng luôn bằng `donor_before + receiver_before`.
- Hệ thống đóng: không sản sinh, không tiêu thụ, `resource_movement_cost = 0.0`, và `cumulative_payoff` **không bao giờ** được cộng vào `resources`.
- Kiểm chứng qua `model.verify_resource_conservation(tol=1e-6)`: luôn `True` ở mọi bước và mọi kịch bản.
