---
description: Viết BRD (yêu cầu nghiệp vụ) cho dự án
argument-hint: <ten-du-an> [ghi chú thêm]
---
Bước **01 BRD** cho dự án. Đối số: $ARGUMENTS

1. Đọc `projects/<ten-du-an>/brief.md`, `progress.md`, `phien-ke.md` và tài liệu của các bước trước.
2. Giao cho subagent **business-analyst** thực hiện, kèm đường dẫn dự án và ghi chú thêm (nếu có).
3. Đầu ra: `projects/<ten-du-an>/01-brd/brd.md`, đúng template trong `templates/` và `guidelines/viet-docs.md`.
4. Cập nhật dòng "01 BRD" trong `progress.md` (trạng thái, ngày, ghi chú).
5. Báo lại cho người dùng: tóm tắt ≤ 5 dòng, link file, và các câu hỏi mở cần họ trả lời.
