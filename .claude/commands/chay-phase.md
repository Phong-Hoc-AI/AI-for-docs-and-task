---
description: Chạy một phase của dự án trong phiên hiện tại, kết thúc bằng câu hỏi đóng phase và phiên kế
argument-hint: <ten-du-an> <so-phase>
---
Chạy phase cho: $ARGUMENTS

1. Dùng skill **quy-trinh-tuan-tu**: chạy `python scripts/trang_thai.py <ten-du-an>`. Khung chưa duyệt, phase bị chặn, hoặc phase yêu cầu không phải phase "TIẾP THEO" → dừng và làm theo skill (hỏi người dùng, không nhảy cóc).
2. Mở phiên theo skill **mo-dong-phien** (đọc brief → PLAN → progress → phien-ke → README phase).
3. Đổi trạng thái phase thành "Đang làm". Giao cho đúng agent (cột "Agent chính" trong PLAN) theo lệnh tương ứng (`/research`, `/brd`, `/tham-dinh`, `/prd`, `/design`, `/review-doi-khang`, `/tao-task`, `/ban-giao`).
4. Tick "Việc cần làm" và "Điều kiện xong" trong README của phase.
5. **Câu hỏi đóng phase**: trả lời từng câu. Câu chưa trả lời được → hỏi người dùng; nếu họ vắng, ghi vào `phien-ke.md` và để phase ở trạng thái "Chờ đóng".
6. Nếu phase có cổng duyệt → xin duyệt trước khi "Đã đóng".
7. Đóng phiên theo skill **mo-dong-phien** (`/ket-phien`). Gợi ý lệnh cho phiên kế: `/chay-phase <ten-du-an> <n+1>`.
