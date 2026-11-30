# Chương 26: Hướng dẫn Sử dụng Hệ thống (User Manual)

## 1. Yêu cầu Hệ thống & Cài đặt (Windows PowerShell)
- **Python**: 3.11+ (đã kiểm thử trên 3.14.4).
- **Node.js**: 18+ (đã kiểm thử trên v24.15.0).
```powershell
cd "d:\BTL BLOCK C\decentralized_resource_simulation"
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
cd frontend
npm install
```

## 2. Khởi chạy Hệ thống
- **Cách 1 (Khuyên dùng)**: Chạy `.\start.ps1` ở thư mục gốc.
  - **Backend FastAPI**: `http://127.0.0.1:8010` (Swagger Docs: `http://127.0.0.1:8010/docs`)
  - **Frontend React**: `http://localhost:5175`
- **Cách 2 (Thủ công)**:
  ```powershell
  # Terminal 1
  .\.venv\Scripts\python.exe -m uvicorn backend.main:app --host 127.0.0.1 --port 8010
  # Terminal 2
  cd frontend; npm run dev
  ```
- **Chế độ không giao diện (Headless)**: `.\.venv\Scripts\python.exe run_headless.py --mode single --steps 500 --seed 42`

## 3. Chạy Phiên Mô phỏng Đầu tiên & Mô phỏng A*
1. Mở `http://localhost:5175`, chọn **Mô phỏng** trên Sidebar.
2. Để chạy chế độ V1.2: bật **Cho phép tác tử di chuyển**, chọn **Tìm đường A***, đặt `Bán kính quan sát = 3`, `Tốc độ = 1`, nhấn **Khởi tạo**.
3. Nhấn **Bắt đầu** hoặc **Chạy một bước**. Click lên một tác tử thiếu tài nguyên trên lưới SVG để xem vùng quan sát (xanh nhạt), đường đi A* (nét đứt xanh), và mở **Chi tiết tác tử** để xem bảng `g(n), h(n), f(n)` tại `PathfindingInspector`.
4. Vào **Cài đặt** hoặc các trang **Nhật ký** để tải về file CSV/JSON (`utf-8-sig`, mở trực tiếp trên Excel không lỗi font tiếng Việt).
