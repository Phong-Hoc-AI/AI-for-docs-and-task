---
description: Phase thẩm định — chạy phân tích impact rồi thẩm định QC và tính hợp lý của tính năng trước khi viết PRD
argument-hint: <ten-du-an>
---
Phase **thẩm định** cho dự án: $ARGUMENTS

1. Đọc `brief.md`, `PLAN.md`, `progress.md`, `phien-ke.md`, research và BRD.
2. Chạy các bước của `/phan-tich-impact` (subagent **impact-analyst**) → `tham-dinh/impact-analysis.md`.
3. Giao cho subagent **feature-validator**, kèm kết quả impact → `tham-dinh/tham-dinh-tinh-nang.md`.
4. Tổng hợp cho người dùng (cổng duyệt):
   - Kết luận impact + kết luận thẩm định (Go / Go có điều kiện / No-go)
   - Ảnh hưởng mức Cao, trường hợp BRD chưa trả lời, điều kiện cần đáp ứng
   - Đề xuất: sửa BRD (quay lại `/brd`), đi tiếp `/prd`, hoặc dừng dự án
5. Kết luận No-go hoặc còn ảnh hưởng Cao chưa quyết → phase ở "Chờ duyệt", không chạy `/prd`.
6. Cập nhật `progress.md`, ghi quyết định của người dùng vào "Quyết định đã chốt".
