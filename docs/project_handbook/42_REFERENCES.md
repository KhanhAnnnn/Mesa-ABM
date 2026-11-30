# Chương 42: Tài liệu Tham khảo Học thuật (Academic References)

*(Lưu ý: Môi trường phân tích hiện tại không tra cứu Internet bên ngoài; các nguồn dưới đây là tài liệu kinh điển nền tảng tương ứng với các thuật toán thực sự sử dụng trong dự án.)*

## 1. Tài liệu Nền tảng đã Áp dụng Trực tiếp
1. **Mesa Framework**: Kazil, J., Masad, D., & Crooks, A. (2020). *Utilizing Python for Agent-Based Modeling: The Mesa Framework*. Springer (tài liệu nền tảng của thư viện `mesa 3.5.4` đang dùng).
2. **Iterated Prisoner's Dilemma & Tit-for-Tat**: Axelrod, R. (1984). *The Evolution of Cooperation*. Basic Books.
3. **A* Search Algorithm**: Hart, P. E., Nilsson, N. J., & Raphael, B. (1968). *A Formal Basis for the Heuristic Determination of Minimum Cost Paths*. IEEE Transactions on Systems Science and Cybernetics.
4. **Gini Coefficient**: Gini, C. (1912). *Variabilità e mutabilità* (đo lường bất bình đẳng phân phối thu nhập/tài nguyên).

## 2. Công thức Thiết kế Riêng của Dự án (Không lấy từ bài báo ngoài)
- **Target Scoring Function**: $\text{score}_{ij} = \frac{\text{surplus}_j}{\text{path\_length}_{ij} + 1}$ (`simulation/mobility/target_selection.py`).
- **P2P Resource Exchange Protocol**: $\text{Transfer} = \min(\text{Surplus}_d, \text{Deficit}_r, M_{\max})$ (`simulation/resource_exchange.py`).

## 3. Hướng Đọc Mở rộng Đề xuất
- *Dynamic Path Planning / D* Lite*: Koenig, S., & Likhachev, M. (2002).
- *Evolutionary Game Theory on Graphs*: Nowak, M. A. (2006). *Evolutionary Dynamics*.
