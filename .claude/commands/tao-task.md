---
description: Sinh task triển khai từ PRD, user story và design spec (tasks.md + tasks.csv, tuỳ chọn GitHub Issues)
argument-hint: <ten-du-an> [jira|github]
---
Bước **05 Tasks**. Đối số: $ARGUMENTS

1. Đọc `brief.md`, `progress.md`, `phien-ke.md`, PRD, user stories, design spec và review mới nhất.
2. Nếu review mới nhất còn phát hiện mức **Chặn** chưa xử lý: dừng, liệt kê chúng và hỏi người dùng có muốn đi tiếp không.
3. Giao cho subagent **task-planner** sinh `05-tasks/tasks.md` và `05-tasks/tasks.csv`.
4. Nếu đối số có `jira`: làm theo skill **xuat-task** mục "Đẩy ra Jira" (hỏi xác nhận trước). Nếu đối số có `github`: hiển thị số lượng và danh sách tiêu đề issue sẽ tạo, **hỏi xác nhận**, rồi mới tạo GitHub Issues trong repo hiện tại. Ghi số issue vào `tasks.md`.
5. Cập nhật `progress.md`, báo người dùng: số task theo loại, tổng ước lượng, đường găng (chuỗi phụ thuộc dài nhất).
