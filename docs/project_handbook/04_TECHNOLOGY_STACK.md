# Chương 04: Phân tích Công nghệ Sử dụng (Technology Stack)

## 1. Backend

| Công nghệ | Vai trò & Lý do sử dụng | Vị trí sử dụng | Ảnh hưởng nếu loại bỏ |
|---|---|---|---|
| **Python 3.14** | Ngôn ngữ triển khai toàn bộ ABM, phân tích và API | Toàn bộ `.py` | Không thể chạy lõi mô phỏng và server |
| **Mesa 3.5.4** | Framework ABM chuẩn học thuật (`Model`, `Agent`, `SingleGrid`, `DataCollector`) | `simulation/model.py`, `agent.py`, `analytics/data_collector.py` | Phải tự viết lại quản lý không gian lưới và thu thập dữ liệu |
| **FastAPI 0.165** | Web framework hiệu năng cao hỗ trợ OpenAPI & WebSocket | `backend/main.py`, `backend/api/v1.py` | Mất giao tiếp REST/WS với React Frontend |
| **Pydantic 2.14** | Xác thực dữ liệu đầu vào/ra bằng type schema | `backend/schemas/simulation.py` | Không tự động kiểm tra kiểu & ràng buộc request API |
| **Uvicorn 0.55** | ASGI server chạy FastAPI và WebSocket | `start.ps1`, `backend/main.py` | Không thể khởi chạy server HTTP/WS |
| **NetworkX 3.7** | Biểu diễn đồ thị mạng P2P `G(t)`, tính connected components & degree | `simulation/network.py`, `analytics/network_metrics.py` | Mất tính toán cấu trúc đồ thị và thành phần liên thông |
| **NumPy 2.5** | Bộ sinh số ngẫu nhiên độc lập (`SeedSequence`, `default_rng`) & tính toán ma trận Gini/Std | `simulation/model.py`, `analytics/metrics.py` | Không đảm bảo tách luồng RNG tái lập và tính Gini nhanh |
| **Pandas 3.1** | Xử lý bảng dữ liệu `DataCollector` và xuất CSV UTF-8-SIG | `analytics/exporter.py`, `backend/api/v1.py` | Phải tự serialize thủ công toàn bộ bảng CSV |

## 2. Frontend

| Công nghệ | Vai trò & Lý do sử dụng | Vị trí sử dụng | Ảnh hưởng nếu loại bỏ |
|---|---|---|---|
| **React 19 + TypeScript 5.7** | Xây dựng UI component hướng dữ liệu an toàn kiểu | `frontend/src/**` | Mất toàn bộ giao diện web V1.1/V1.2 |
| **Vite 6.4** | Build tool nhanh & proxy `/api`, `/ws` tới Backend | `frontend/vite.config.ts` | Không thể bundle hoặc dev-proxy sang FastAPI |
| **Tailwind CSS 4.0** | Utility-first styling, hỗ trợ Dark/Light Mode | `frontend/src/styles/index.css`, all pages | Mất toàn bộ bố cục responsive và theme |
| **React Router 7** | Điều hướng SPA qua 11 routes mà không reload trang | `frontend/src/App.tsx`, `MainLayout.tsx` | Không thể chuyển trang mà giữ nguyên kết nối WebSocket |
| **TanStack Query 5** | Quản lý cache & fetch dữ liệu chi tiết theo `simulation_id` và `step` | `SimulationPage`, `AgentInspectorPage`, Journals | Phải tự viết logic caching/loading/refetch thủ công |
| **Recharts 2.15** | Biểu đồ nghiên cứu trực quan đáp ứng (LineChart, BarChart) | `frontend/src/charts/SimulationCharts.tsx` | Không hiển thị được các biểu đồ chuỗi thời gian và so sánh |
| **Cytoscape.js 3.30** | Đồ thị mạng P2P tương tác, giữ cố định tọa độ, highlight cạnh động | `frontend/src/components/P2PNetworkGraph.tsx` | Mất trực quan hóa mạng P2P tương tác |
| **SVG** | Lưới không gian tác tử độ nét cao + overlay đường đi A* & vùng quan sát | `frontend/src/components/AgentGridSvg.tsx` | Mất bản đồ không gian và trực quan hóa thuật toán A* |
| **Lucide React** | Bộ icon nhất quán cho Sidebar và nút điều khiển | `MainLayout.tsx`, `SimulationPage.tsx` | Thiếu biểu tượng trực quan trên giao diện |

*(Lưu ý: `shadcn/ui` được đề cập trong prompt V1.1 nhưng mã nguồn thực tế sử dụng Tailwind CSS thuần kết hợp component tự xây dựng theo phong cách tối giản khoa học; không cài gói `@radix-ui`.)*

## 3. Testing
- **Pytest 9.2.0**: Kiểm thử đơn vị, tích hợp, hồi quy V1.1, bất biến bảo toàn tài nguyên, tối ưu A* (đối chứng BFS) và FastAPI/WebSocket (`tests/`, `backend/tests/`).
- **Vitest 3.2.7 + React Testing Library**: Kiểm thử localization tiếng Việt, SVG Grid và điều hướng Frontend (`frontend/src/test/App.test.tsx`).
