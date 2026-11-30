# Mô phỏng chia sẻ tài nguyên phi tập trung (Decentralized Resource Sharing Simulation)

**Đề tài nghiên cứu:** *Agent-Based Modeling and Game Theory for Cooperation and Competition in Decentralized Resource Sharing Systems*  
(*Mô phỏng hành vi hợp tác và cạnh tranh trong hệ thống trao đổi tài nguyên phi tập trung dựa trên mô hình đa tác tử và lý thuyết trò chơi*)

---

## 1. Giới thiệu dự án (Project Introduction)

Dự án xây dựng một môi trường mô phỏng đa tác tử (**Agent-Based Modeling - ABM**) trên nền tảng **Mesa 3.x** kết hợp với **Lý thuyết trò chơi (Game Theory)** và **Mạng ngang hàng (Peer-to-Peer - P2P)** nhằm nghiên cứu sự hình thành hành vi hợp tác, cạnh tranh, hiện tượng hưởng lợi không đóng góp (*Free-Riding*) và quá trình phân phối tài nguyên trong hệ thống phi tập trung.

Không tồn tại bộ điều phối trung tâm (Central Coordinator). Toàn bộ hành vi hệ thống được hình thành (*Emergent Behavior*) từ các tương tác cục bộ giữa các tác tử (`ResourceAgent`).

## 2. Mục tiêu nghiên cứu (Research Objectives)

1. Sự hợp tác có thể tự hình thành trong hệ thống phi tập trung hay không?
2. Hành vi ích kỷ ảnh hưởng như thế nào đến khả năng phân phối tài nguyên?
3. Chiến lược nào mang lại lợi ích cá nhân cao nhất trong dài hạn?
4. Chiến lược *Tit-for-Tat* (Có qua có lại) có giúp duy trì sự hợp tác trong môi trường có các tác tử ích kỷ hay không?
5. Tỷ lệ hợp tác ảnh hưởng như thế nào đến mức độ bất bình đẳng tài nguyên (*Gini Coefficient*)?
6. Cơ chế tương tác cục bộ có thể giúp hệ thống tự cân bằng tài nguyên hay không?

## 3. Công nghệ sử dụng (Technology Stack)

### Backend & Mô phỏng (chính)

- **Python**: 3.11+ (đã kiểm thử trên Python 3.14.4)
- **Mesa 3.x**: Agent-Based Modeling Framework
- **FastAPI + Uvicorn + Pydantic**: REST API và quản lý phiên mô phỏng
- **WebSocket**: Đồng bộ trạng thái mô phỏng theo thời gian thực
- **NetworkX**: P2P Network Topology
- **NumPy & Pandas**: Numerical Computation & Data Processing
- **Matplotlib**: Charts & Spatial/Network Visualization
- **Pytest**: Automated Testing

### Frontend (chính, từ V1.1)

- **React + TypeScript + Vite**: Giao diện người dùng (tiếng Việt, sáng/tối)
- **Tailwind CSS + shadcn/ui**: Design system
- **React Router, TanStack Query, Recharts, Cytoscape.js, Lucide React, SVG**

### Dự phòng (legacy V1.0)

- **Solara**: Dashboard mô phỏng đời đầu, chỉ còn vai trò dự phòng — mã nguồn ở thư mục `visualization/` và điểm vào `app.py`. Không dùng cho V1.1/V1.2.

## 4. Kiến trúc hệ thống (System Architecture)

```mermaid
flowchart TD
    UI["Frontend (React + TypeScript + Vite)"] -->|REST API / WebSocket| API["FastAPI Backend"]
    API --> CTRL["Simulation Adapter"]
    CTRL --> MODEL["Simulation Environment (Mesa ResourceSharingModel)"]
    MODEL --> AGENT["Agent Layer (ResourceAgent)"]
    MODEL --> GT["Game Theory Engine (Iterated Prisoner's Dilemma)"]
    MODEL --> P2P["P2P Interaction & Resource Exchange Protocol"]
    MODEL --> NET["NetworkX P2P Graph"]
    MODEL --> DC["Data Collection Layer (Mesa DataCollector)"]
    DC --> ANALYTICS["Analytics & Metrics (Gini, Sufficiency, Payoff)"]
    ANALYTICS --> EXP["Experiment Lab & Batch Runner"]
    ANALYTICS --> EXPORT["CSV / JSON Exporter (outputs/)"]
```

Chi tiết xem thêm tại [docs/architecture.md](docs/architecture.md).

## 5. Luồng mô phỏng (Simulation Workflow)

```mermaid
flowchart LR
    A["Khởi tạo cấu hình & Grid 10x10"] --> B["Tạo 50 ResourceAgent & gán chiến lược"]
    B --> C["Thu thập trạng thái Step 0"]
    C --> D["Bước mô phỏng mới: Xáo trộn thứ tự Agent"]
    D --> E["Agent chọn đối tác lân cận chưa ghép cặp"]
    E --> F["Quyết định C/D độc lập (Simultaneous)"]
    F --> G["Tính Payoff & Trao đổi tài nguyên P2P"]
    G --> H["Cập nhật bộ nhớ đối tác & DataCollector"]
    H --> I{"Đạt Max Steps hoặc Stop?"}
    I -- Chưa --> D
    I -- Rồi --> J["Tổng hợp kết quả & Xuất CSV/JSON"]
```

## 6. Cài đặt và Chạy ứng dụng (Windows PowerShell)

```powershell
cd decentralized_resource_simulation
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### Chạy ứng dụng V1.1 (React + FastAPI – Khuyên dùng)

Khởi động đồng thời Backend (`http://127.0.0.1:8000`) và Frontend (`http://localhost:5173`):

```powershell
.\start.ps1
```

Hoặc chạy riêng từng thành phần:

```powershell
# Terminal 1 – Backend FastAPI
.\.venv\Scripts\python.exe -m uvicorn backend.main:app --host 127.0.0.1 --port 8000

# Terminal 2 – Frontend React + Vite

```

### Chạy Dashboard Solara V1.0 (Dự phòng)

```powershell
.\.venv\Scripts\solara.exe run app.py
```

### Chạy mô phỏng không giao diện (Headless Mode)

Chạy một lần mô phỏng mặc định (50 tác tử, 500 bước) và xuất dữ liệu ra `outputs/`:

```powershell
.\.venv\Scripts\python.exe run_headless.py --mode single --steps 500 --seed 42
```

Chạy thí nghiệm hàng loạt (Batch Experiment) cho tất cả 6 kịch bản mẫu:

```powershell
.\.venv\Scripts\python.exe run_headless.py --mode batch --steps 500 --runs 10 --seed 42
```

Chạy so sánh 6 kịch bản Mobility V1.2 (A–F, định nghĩa tại `configs/mobility_scenarios.json`) và xuất `outputs/mobility_experiment_summary.csv`:

```powershell
.\.venv\Scripts\python.exe run_headless.py --mode mobility --steps 500 --runs 10 --seed 42
```

### Chạy kiểm thử tự động (Pytest)

```powershell
.\.venv\Scripts\python.exe -m pytest tests/ -v
```

## 7. Lý thuyết trò chơi & Giao thức trao đổi tài nguyên

- **Iterated Prisoner's Dilemma**: `T = 5 > R = 3 > P = 1 > S = 0`, thỏa mãn `2R > T + S`.
- **Tách biệt Payoff và Resources**: Điểm lợi ích (*Payoff*) chỉ dùng để đánh giá hiệu quả chiến lược, **không** cộng trực tiếp vào lượng tài nguyên thực tế.
- **Bảo toàn tài nguyên (Closed Resource System)**: Tổng tài nguyên toàn hệ thống luôn không đổi trong suốt quá trình mô phỏng.

Xem chi tiết tại [docs/game_theory.md](docs/game_theory.md), [docs/methodology.md](docs/methodology.md) và [docs/experiment_guide.md](docs/experiment_guide.md).

## 9. Nâng cấp V1.2 – Tìm đường A* & Mạng P2P động (A* Pathfinding & Dynamic Resource Seeking)

### Kiến trúc & Vòng đời mô phỏng V1.2

```mermaid
flowchart LR
    M["1. Movement Phase (Chỉ tác tử thiếu tài nguyên)"] --> N["2. Network Update Phase G(t) = (V, E(t))"]
    N --> I["3. Interaction Phase (Iterated Prisoner's Dilemma + P2P Exchange)"]
    I --> P["4. Post-Interaction Phase (Xóa kế hoạch nếu đủ TN, Search Memory, Metrics)"]
```

### Quan sát cục bộ & Tìm đường A* đa đích (Local Observation & Multi-Goal A*)

- **Khoảng cách**: Manhattan (`|x1-x2| + |y1-y2|`) cho Von Neumann; Chebyshev (`max(|x1-x2|, |y1-y2|)`) cho Moore.
- **Bản đồ cục bộ**: Phân loại `EMPTY`, `OCCUPIED`, `SELF`, `UNKNOWN` (mọi ô ngoài `observation_radius` là `UNKNOWN` và không được đi qua).
- **Hàm đánh giá A***: `f(n) = g(n) + h(n)` với `h(n) = min(distance(n, goal) for goal in valid_goals)`.
- **Đánh giá mục tiêu**: `score_ij = surplus_j / (path_length_ij + 1)`, cam kết mục tiêu và lập lại kế hoạch theo `EVENT_DRIVEN` hoặc `EVERY_STEP` (Repeated A*).
- **Random Walk Fallback**: Khi không có mục tiêu dư thừa hoặc không tìm thấy đường, tác tử khám phá ô trống lân cận bằng random stream riêng.
- **Giới hạn khoa học V1.2**: A* chỉ tối ưu trên bản đồ cục bộ tại thời điểm lập kế hoạch; tiếp cận mục tiêu không bảo đảm nhận được tài nguyên (phụ thuộc chiến lược đối phương); chi phí tài nguyên khi di chuyển luôn bằng 0.

1. Chiến lược của tác tử cố định trong suốt simulation; không có tiến hóa chiến lược hoặc học tăng cường.
2. *Tit-for-Tat* chỉ thay đổi hành động dựa trên bộ nhớ từng đối tác, không thay đổi loại chiến lược.
3. Hệ thống tài nguyên đóng: tổng tài nguyên được bảo toàn, không có sản xuất hay tiêu thụ theo thời gian.
4. Tác tử không di chuyển trên lưới trong V1.0.
5. Payoff là điểm lợi ích trừu tượng, tách biệt hoàn toàn với tài nguyên thực tế.
6. Vị trí và cấu trúc lưới P2P ảnh hưởng trực tiếp đến cơ hội tương tác.
7. Mô hình chạy trên một tiến trình Python đơn nhưng cơ chế ra quyết định ở cấp tác tử hoàn toàn phi tập trung.
