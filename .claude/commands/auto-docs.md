---
description: Chạy tự động các phase của dự án theo PLAN.md, dừng ở các cổng duyệt
argument-hint: <ten-du-an>
---
Chạy pipeline cho dự án: $ARGUMENTS

1. Chưa có `projects/<ten-du-an>/` → chạy các bước của `/khoi-tao` trước.
2. Chưa có `PLAN.md` hoặc khung chưa "Đã duyệt" → chạy `/khung` rồi **dừng** để xin duyệt.
3. Khung đã duyệt → lặp: chạy `python scripts/trang_thai.py <ten-du-an>` (skill **quy-trinh-tuan-tu**), làm phase "TIẾP THEO" theo các bước của `/chay-phase`; dừng khi script báo BỊ CHẶN.
4. **Dừng** khi gặp: kết luận thẩm định No-go hoặc impact "Ảnh hưởng lớn", phase có cổng duyệt, câu hỏi đóng phase cần người dùng, hoặc review đối kháng kết luận "Chưa đạt" (khi đó quay lại sửa tài liệu liên quan, tối đa 2 vòng, rồi review lại).
5. Mỗi lần dừng: chạy `/ket-phien`, rồi báo cáo bảng phase + trạng thái + link tài liệu và việc người dùng cần làm.
