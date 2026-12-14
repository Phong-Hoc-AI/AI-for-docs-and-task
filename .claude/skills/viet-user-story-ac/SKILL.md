---
name: viet-user-story-ac
description: Quy trình viết và tự kiểm user story, acceptance criteria (Given/When/Then), epic và độ ưu tiên MoSCoW theo guidelines của repo. Dùng khi viết hoặc sửa user-stories.md, PRD, hoặc khi chia task từ story.
user-invocable: false
---
# Viết user story & AC

Quy tắc gốc: `guidelines/user-story-va-ac.md` (đọc trước). Template: `templates/user-story.md`.

## Quy trình
1. Mỗi FR trong PRD → 1..n story. Ghi `FR-xx` trên dòng thông tin của story.
2. Viết câu story: vai trò cụ thể (không "người dùng" chung chung nếu có nhiều vai trò), hành động, giá trị gắn với KPI/mục tiêu.
3. Viết AC:
   - AC1 luồng chính; AC2+ lấy từ trường hợp biên/lỗi trong `tham-dinh/tham-dinh-tinh-nang.md` (mục "Kịch bản QC sớm", "Trường hợp chưa được trả lời").
   - Then phải quan sát được; có số khi nói về thời gian, giới hạn.
4. Gắn ưu tiên MoSCoW và release (MVP/R2…). Must chỉ dành cho story mà thiếu nó MVP không dùng được.
5. Ước lượng sơ bộ; story > 1 sprint → tách theo `guidelines/user-story-va-ac.md` (mục "Tách story lớn").

## Tự kiểm trước khi nộp
- [ ] INVEST đạt; ≥ 2 AC (1 lỗi/biên)
- [ ] Mọi điều kiện "Go có điều kiện" của thẩm định đã có story/AC đáp ứng
- [ ] Ảnh hưởng mức Cao trong impact đã có story xử lý (sửa tính năng cũ, migrate, thông báo)
- [ ] Không có từ mơ hồ: "nhanh", "dễ", "thân thiện", "hợp lý" mà không có số
