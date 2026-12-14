---
description: Dựng khung dự án (PLAN.md + phases/) và xin duyệt trước khi chạy bất kỳ phase nào
argument-hint: <ten-du-an>
---
Dựng **khung** cho dự án: $ARGUMENTS

1. Đọc `projects/<ten-du-an>/brief.md`, `progress.md`, `phien-ke.md`.
2. Giao cho subagent **product-owner** viết `PLAN.md` theo `templates/plan.md`: mục tiêu, phạm vi, đầu ra, danh sách phase (chỉnh bảng phase mặc định cho hợp dự án).
3. Với mỗi phase trong PLAN: tạo `phases/<n>-<ten>/README.md` từ `templates/phase-readme.md`, điền mục tiêu, đầu vào, đầu ra, điều kiện xong, câu hỏi đóng phase riêng.
4. Cập nhật `progress.md` theo danh sách phase.
5. **Dừng và xin người dùng duyệt khung.** Trình bày: bảng phase, các giả định, câu hỏi mở. Chỉ khi người dùng duyệt mới đổi "Trạng thái khung" thành "Đã duyệt" và ghi vào "Quyết định đã chốt" trong `progress.md`.
