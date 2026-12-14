---
description: Tạo dự án mới trong projects/ từ một ý tưởng hoặc yêu cầu
argument-hint: <ten-du-an> "<mô tả ý tưởng / yêu cầu>"
---
Tạo dự án mới với đối số: $ARGUMENTS

1. Lấy từ đầu tiên làm `<ten-du-an>` (kebab-case, không dấu). Phần còn lại là yêu cầu gốc.
2. Tạo `projects/<ten-du-an>/` với các thư mục con: `design`, `phases`, `00-research`, `01-brd`, `tham-dinh`, `02-prd`, `03-design`, `04-review`, `05-tasks`, `ban-giao` (mỗi thư mục trống đặt file `.gitkeep`).
3. Tạo `brief.md` từ `templates/brief.md`, dán nguyên văn yêu cầu gốc.
4. Tạo `progress.md` và `phien-ke.md` từ template.
5. Đọc brief, liệt kê tối đa 5 câu hỏi làm rõ quan trọng nhất và hỏi người dùng; nếu họ muốn đi tiếp luôn, ghi câu hỏi vào `phien-ke.md` mục "Đang chờ người dùng".
6. Gợi ý bước tiếp theo: `/khung <ten-du-an>`.
