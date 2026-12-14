---
name: mo-dong-phien
description: Thủ tục mở phiên và đóng phiên/phase cho dự án trong projects/ — đọc gì trước khi làm, trả lời câu hỏi đóng phase, cập nhật progress.md và viết phien-ke.md để phiên sau làm tiếp được. Dùng ở đầu và cuối mỗi phiên làm việc trên một dự án.
user-invocable: false
---
# Mở và đóng phiên

## Mở phiên — đọc theo đúng thứ tự
1. `brief.md` — yêu cầu gốc
2. `PLAN.md` — khung, phase hiện tại, điều kiện xong
3. `progress.md` — trạng thái, quyết định đã chốt
4. `phien-ke.md` — việc dở, câu hỏi chờ, bẫy cần tránh
5. `phases/<n>-<ten>/README.md` của phase sắp làm
6. Tài liệu đầu vào của phase (cột "Đầu vào" trong PLAN)

Sau khi đọc: nêu lại trong 3 dòng "đang ở phase nào, làm gì, xong khi nào". Có câu hỏi chờ người dùng trong `phien-ke.md` mà chưa được trả lời và nó chặn phase này → hỏi trước.

## Đóng phase
1. Tick "Việc cần làm" và "Điều kiện xong" trong README phase.
2. Trả lời từng "Câu hỏi đóng phase". Câu chưa trả lời được → hỏi người dùng; vắng → ghi vào `phien-ke.md`, phase ở "Chờ đóng".
3. Phase có cổng duyệt → "Chờ duyệt" cho tới khi người dùng đồng ý; ghi quyết định vào `progress.md`.

## Đóng phiên — `phien-ke.md` (viết lại toàn bộ, theo `templates/phien-ke.md`)
- **Đã làm**: file nào, mục nào, ID nào mới.
- **Đang dở**: cụ thể tới mức phiên sau làm tiếp không cần đoán.
- **Việc tiếp theo**: theo thứ tự; dòng đầu là lệnh cần chạy (ví dụ `/chay-phase quan-ly-kho 4`).
- **Đang chờ người dùng**: câu hỏi, việc cần duyệt.
- **Lưu ý / bẫy**: giả định đang dùng, chỗ dễ sai.

Kiểm tra cuối: chạy `python scripts/check_docs.py projects` (nếu có Bash), sửa lỗi; rồi commit `docs(<ten-du-an>): <tóm tắt>` lên nhánh `docs/<ten-du-an>-<phase>`.
