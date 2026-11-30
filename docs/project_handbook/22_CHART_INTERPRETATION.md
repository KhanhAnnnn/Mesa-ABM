# Chương 22: Hướng dẫn Đọc và Diễn giải Biểu đồ (Chart Interpretation)

Tham chiếu: `frontend/src/charts/SimulationCharts.tsx`, `OverviewPage.tsx`, `SimulationPage.tsx`, `ExperimentComparePage.tsx`.

1. **Tỷ lệ hợp tác theo thời gian (`cooperation_rate`)**:
   - Trục X: Bước mô phỏng; Trục Y: `%` (`0–100`).
   - *Xu hướng giảm dần rồi đi ngang*: Nhóm `Tit-for-Tat` ban đầu hợp tác (`C`), sau khi gặp `Always Defect` chuyển sang trả đũa (`D`) và ổn định ở mức cân bằng.
2. **Hệ số Gini theo thời gian (`gini_coefficient`)**:
   - Trục X: Bước mô phỏng; Trục Y: `[0, 1]`.
   - *Xu hướng giảm*: Tài nguyên đang chảy từ tác tử dư thừa sang tác tử thiếu hụt. *Đi ngang*: Không còn cặp lân cận thỏa mãn điều kiện chia sẻ (hết dư thừa hoặc bị chặn bởi `Always Defect`).
3. **Tỷ lệ tác tử đủ tài nguyên theo thời gian (`resource_sufficiency_rate`)**:
   - *Tăng*: Nhiều tác tử vượt ngưỡng `50.0`. *Đi ngang ở <100%*: Có thể do tổng tài nguyên không đủ hoặc tác tử thiếu bị cô lập/gặp Defector.
4. **Phân bố chiến lược & Điểm lợi ích trung bình theo chiến lược**:
   - Biểu đồ cột màu chuẩn (`Xanh lá`: Always Cooperate, `Đỏ`: Always Defect, `Xanh dương`: Tit-for-Tat, `Vàng`: Random).
   - *Diễn giải*: Nếu cột `Always Defect` cao nhất về Payoff nhưng cột tài nguyên không cao hơn nhiều, điều đó phản ánh Payoff chỉ là điểm trò chơi, không đồng nghĩa với hiệu quả phân phối.
5. **Phân bố tài nguyên giữa các tác tử (Histogram)**:
   - Trục X: Khoảng tài nguyên (`0-10`, `10-20`, ..., `90-100`); Trục Y: Số tác tử.
   - *Diễn giải*: Khi chia sẻ hiệu quả, phân phối thu hẹp và tập trung quanh ngưỡng `50`.
6. **Số lượt di chuyển tích lũy & Số tác tử đang tìm kiếm**:
   - *Số lượt di chuyển tăng chậm rồi dừng*: Tác tử đã tìm được nguồn và đạt ngưỡng. *Tăng tuyến tính mãi*: Có thể đang chạy `Random Walk` hoặc kẹt bởi `Always Defect` khi tắt `Search Memory`.
7. **Số kết nối P2P & Mật độ mạng P2P theo thời gian**:
   - Cho biết tác tử di chuyển có xu hướng tụ cụm lại quanh nguồn tài nguyên (mật độ tăng) hay phân tán.
8. **Biểu đồ So sánh thí nghiệm (`ExperimentComparePage.tsx`)**:
   - So sánh đồng thời `Tỷ lệ hợp tác (%)`, `Tỷ lệ đủ tài nguyên (%)` và `Hệ số Gini (×100)` giữa các kịch bản Batch.
