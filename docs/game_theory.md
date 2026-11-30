# Lý thuyết trò chơi & Chiến lược (Game Theory & Strategies)

## 1. Trình tự tương tác (Game Theory Interaction Sequence)

```mermaid
sequenceDiagram
    participant A as ResourceAgent A
    participant B as ResourceAgent B
    participant GT as GameTheoryEngine
    participant EX as ResourceExchangeProtocol

    Note over A,B: Ra quyết định đồng thời (Simultaneous)
    A->>A: decide_action(B.id) từ bộ nhớ cục bộ
    B->>B: decide_action(A.id) từ bộ nhớ cục bộ
    A->>GT: action_a
    B->>GT: action_b
    GT-->>A: Payoff A (T, R, P, hoặc S)
    GT-->>B: Payoff B (T, R, P, hoặc S)
    GT->>EX: Đánh giá trao đổi tài nguyên dựa trên action_a, action_b
    EX-->>A: Cập nhật tài nguyên (nếu hợp lệ)
    EX-->>B: Cập nhật tài nguyên (nếu hợp lệ)
    A->>A: Cập nhật opponent_memory[B.id] = action_b
    B->>B: Cập nhật opponent_memory[A.id] = action_a
```

## 2. Bốn chiến lược trong V1.0

1. **Always Cooperate (Luôn hợp tác)**: Luôn chọn `COOPERATE`.
2. **Always Defect (Luôn ích kỷ)**: Luôn chọn `DEFECT`, có thể hưởng lợi (*Free-Riding*) khi nhận tài nguyên từ tác tử hợp tác.
3. **Tit-for-Tat (Có qua có lại)**: Hợp tác ở lần gặp đầu tiên với mỗi đối tác; các lần sau sao chép hành động gần nhất của chính đối tác đó.
4. **Random (Ngẫu nhiên)**: Chọn `COOPERATE` với xác suất cấu hình (mặc định 0,5) bằng bộ sinh số ngẫu nhiên tái lập được.
