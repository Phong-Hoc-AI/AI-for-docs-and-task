---
description: Đăng tài liệu của dự án (hoặc bộ guideline/hướng dẫn) lên Confluence qua Atlassian MCP
argument-hint: <ten-du-an> | huong-dan
---
Đăng lên Confluence: $ARGUMENTS

1. Đọc `cau-hinh/tich-hop.md` để lấy site, space, trang gốc. Kiểm tra có công cụ Atlassian MCP (server `atlassian`); chưa có → hướng dẫn người dùng chạy `/mcp` để đăng nhập Atlassian rồi dừng.
2. Xác định nội dung:
   - `huong-dan`: `docs/huong-dan-su-dung.md` và các file trong `guidelines/` → dưới trang gốc "AI Docs — Hướng dẫn & Guideline".
   - `<ten-du-an>`: các tài liệu đã "Đã duyệt"/"Đã đóng" trong `progress.md` (BRD, thẩm định, PRD + user stories, design spec, bàn giao QC) → trang cha `<ten-du-an>` dưới "AI Docs — Dự án". Không đăng tài liệu nháp.
3. Hiển thị danh sách trang sẽ tạo/cập nhật (tiêu đề, trang cha) và **hỏi xác nhận**.
4. Với mỗi trang: tìm trang cùng tiêu đề trong space trước (tránh trùng); có rồi → cập nhật, chưa có → tạo. Nội dung chuyển từ Markdown; sơ đồ Mermaid để trong khối code; thêm dòng đầu "Nguồn: <đường dẫn file trong repo> @ <commit ngắn>".
5. Ghi link các trang vào `progress.md` và báo người dùng.
