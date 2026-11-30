export function HelpPage() {
  return (
    <div className="space-y-4 text-sm">
      <div className="app-surface rounded-xl border p-5 shadow-sm">
        <h3 className="mb-2 text-base font-semibold">
          Hướng dẫn sử dụng – Mô phỏng chia sẻ tài nguyên phi tập trung (V1.2)
        </h3>
        <p className="text-muted text-xs leading-relaxed">
          Hệ thống kết hợp Mô hình đa tác tử (Mesa ABM) với Lý thuyết trò chơi (Thế lưỡng nan của tù nhân lặp lại)
          và mạng ngang hàng P2P để nghiên cứu sự hình thành hợp tác, cạnh tranh và phân phối tài nguyên khi không có bộ điều phối trung tâm.
        </p>

        <ol className="text-muted mt-3 list-decimal space-y-1.5 pl-5 text-xs">
          <li>Vào trang <strong>Mô phỏng</strong>, điều chỉnh tham số ở bảng cấu hình bên phải và nhấn <strong>Khởi tạo</strong>.</li>
          <li>Nhấn <strong>Bắt đầu</strong> hoặc <strong>Chạy một bước</strong> để quan sát tương tác trên lưới SVG và mạng Cytoscape P2P.</li>
          <li>Nhấn vào bất kỳ tác tử nào để kiểm tra trạng thái, bộ nhớ đối tác và lịch sử tại trang <strong>Chi tiết tác tử</strong>.</li>
          <li>Sử dụng <strong>Phòng thí nghiệm</strong> và <strong>So sánh thí nghiệm</strong> để chạy 6 kịch bản mẫu với nhiều hạt giống ngẫu nhiên.</li>
        </ol>
      </div>

      <div className="rounded-xl border border-amber-500/30 bg-amber-500/10 p-5 text-xs text-amber-200">
        <h4 className="mb-2 text-sm font-semibold">Giới hạn khoa học của mô hình (V1.0 – V1.2)</h4>
        <ul className="list-disc space-y-1 pl-5">
          <li>Chiến lược của tác tử được cố định trong suốt mô phỏng (không có tiến hóa chiến lược hay học tăng cường).</li>
          <li>Hệ thống tài nguyên đóng: tổng tài nguyên toàn hệ thống luôn được bảo toàn, không sản sinh hoặc tiêu thụ.</li>
          <li>Di chuyển chỉ hoạt động khi bật cấu hình A*; hành vi tĩnh của mô hình V1.0 được giữ nguyên mặc định.</li>
          <li>Điểm lợi ích (Payoff) chỉ dùng đánh giá chiến lược và tách biệt hoàn toàn với tài nguyên thực tế.</li>
        </ul>
      </div>
    </div>
  )
}
