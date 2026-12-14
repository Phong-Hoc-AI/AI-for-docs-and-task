---
description: Phân tích impact — tính năng/luồng sắp viết có ảnh hưởng tới tính năng hiện có không
argument-hint: <ten-du-an> | "<mô tả tính năng nhanh>"
---
Phân tích impact cho: $ARGUMENTS

1. Nếu đối số là tên dự án có trong `projects/`: đọc `brief.md`, `PLAN.md`, `progress.md`, `phien-ke.md`, BRD (và PRD nếu có).
   Nếu đối số là mô tả tự do (chưa có dự án): phân tích nhanh từ mô tả, ghi kết quả vào câu trả lời và gợi ý `/khoi-tao` nếu cần làm tiếp.
2. Kiểm tra `san-pham/tinh-nang.md`. Còn trống → dừng, đề nghị người dùng chạy `/cap-nhat-san-pham` (hoặc đưa tài liệu/repo mô tả hiện trạng).
3. Giao cho subagent **impact-analyst**. Đầu ra: `projects/<ten-du-an>/tham-dinh/impact-analysis.md`.
4. Kết luận "Ảnh hưởng lớn — cần quyết định" → dừng, trình bày các ảnh hưởng mức Cao và hỏi người dùng.
5. Cập nhật `progress.md`; báo lại: kết luận, số ảnh hưởng theo mức độ, phạm vi regression, việc phát sinh.
