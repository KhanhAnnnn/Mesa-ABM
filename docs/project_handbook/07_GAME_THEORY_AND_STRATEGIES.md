# Chương 07: Lý thuyết Trò chơi & Động cơ Chiến lược (Game Theory & Strategies)

## 1. Thế lưỡng nan của Tù nhân Lặp lại (Iterated Prisoner's Dilemma)
Tham chiếu: `simulation/game_theory.py` (`GameTheoryEngine.evaluate`).
Hai tác tử quyết định **đồng thời và độc lập** (`COOPERATE` hoặc `DEFECT`) trước khi biết lựa chọn hiện tại của đối phương (`simulation/interaction.py::interact()`).

| Tác tử A \ Tác tử B | Hợp tác (`COOPERATE`) | Không hợp tác (`DEFECT`) |
|---|---|---|
| **Hợp tác (`COOPERATE`)** | `R = 3` / `R = 3` | `S = 0` / `T = 5` |
| **Không hợp tác (`DEFECT`)** | `T = 5` / `S = 0` | `P = 1` / `P = 1` |

- **Điều kiện toán học bắt buộc** (`PayoffMatrixConfig.validate()`):
  1. `T > R > P > S` (`5 > 3 > 1 > 0`): Luôn có động lực ích kỷ đơn phương (`T > R`) và sợ bị lợi dụng (`P > S`), nên trong trò chơi 1 lượt duy nhất, `(DEFECT, DEFECT)` là **Cân bằng Nash** (*chiến lược trội*).
  2. `2R > T + S` (`6 > 5`): Cùng hợp tác liên tục mang lại tổng phúc lợi xã hội (`6`) cao hơn luân phiên lừa dối (`5`). Khi lặp lại nhiều lượt, hợp tác có thể duy trì thông qua cơ chế đáp trả.
- **Lưu ý khoa học**: Trong V1.0–V1.2, các tác tử dùng **quy tắc chiến lược cố định**, không tự tối ưu hóa hay tiến hóa chiến lược.

## 2. Phân tích 4 Chiến lược (`simulation/strategies.py`)

| Chiến lược | Quy tắc quyết định | Dùng `opponent_memory`? | Ưu điểm | Hạn chế |
|---|---|---|---|---|
| **Always Cooperate** (`always_cooperate`) | Luôn trả về `COOPERATE` | Không | Thúc đẩy chia sẻ tài nguyên tối đa | Dễ bị `Always Defect` lợi dụng (*Free-Riding*, nhận `S=0`) |
| **Always Defect** (`always_defect`) | Luôn trả về `DEFECT` | Không | Đạt payoff cao khi gặp Cooperator (`T=5`), không mất tài nguyên | Khi gặp nhau chỉ nhận `P=1`; phá hủy hợp tác cộng đồng |
| **Tit-for-Tat** (`tit_for_tat`) | Lần đầu gặp `opponent_id`: `COOPERATE`. Các lần sau: sao chép `opponent_memory[opponent_id]` | **Có (riêng từng ID)** | Hợp tác với Cooperator, tự vệ trước Defector ngay từ lượt 2 | Nhạy cảm với hành động `DEFECT` ngẫu nhiên từ `Random` |
| **Random** (`random`) | Chọn `COOPERATE` với xác suất `p` (mặc định `0.5`) theo `_decision_rng` | Không | Tạo nhiễu kiểm chứng tính bền vững của hệ thống | Không nhất quán, có thể kích hoạt trả đũa từ `Tit-for-Tat` |

### Ví dụ 5 lượt giữa `Tit-for-Tat (A)` và `Always Defect (B)`:
- Lượt 1: A chưa có lịch sử B → A chọn `C`, B chọn `D` → Payoff A=0, B=5. A lưu `opponent_memory[B]=D`.
- Lượt 2..5: A đọc `opponent_memory[B]=D` → A chọn `D`, B chọn `D` → Payoff A=1, B=1. A chặn được việc bị lợi dụng dài hạn.
*(Nếu A và B mất kết nối P2P rồi gặp lại ở bước 50, `opponent_memory[B]=D` vẫn còn nguyên vẹn!)*
