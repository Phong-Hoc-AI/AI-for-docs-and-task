---
name: checklist-impact
description: Checklist và thang đánh giá để phân tích impact của tính năng mới lên tính năng hiện có (san-pham/, F-xx) — danh mục điểm chạm, cách dò, phân loại, mức độ, độ tin cậy, phạm vi regression. Dùng khi phân tích impact hoặc khi review một phân tích impact.
user-invocable: false
---
# Checklist phân tích impact

## 1. Liệt kê điểm chạm — đi qua đủ 10 nhóm
| Nhóm | Câu hỏi |
|---|---|
| Luồng / màn hình | Luồng nào hiện có bị thêm bước, đổi thứ tự, đổi điều hướng? |
| Thực thể dữ liệu | Đối tượng nào bị thêm trường, đổi ý nghĩa, đổi ràng buộc? |
| Trạng thái | Có thêm/bớt trạng thái, đổi điều kiện chuyển trạng thái? |
| Quy tắc nghiệp vụ | Quy tắc nào (RULE) bị đổi, thêm ngoại lệ, mâu thuẫn? |
| Vai trò / phân quyền | Ai thấy/làm được gì khác đi? Vai trò mới? |
| Tích hợp / API | Hệ thống ngoài, webhook, API nào bị đổi hợp đồng? |
| Thông báo | Email/SMS/push nào được thêm, đổi nội dung, đổi thời điểm? |
| Báo cáo / số liệu | KPI, dashboard, export nào bị đổi cách tính? |
| Cấu hình / thiết lập | Tham số, cài đặt hệ thống nào thêm/đổi giá trị mặc định? |
| Phi chức năng | Hiệu năng, bảo mật, quyền riêng tư, khả năng truy cập |

## 2. Cách dò trong `san-pham/`
- Grep theo **danh từ** (tên thực thể, màn hình), **trạng thái**, **vai trò**, **tên tích hợp** — từng cái một.
- Đi theo "Phụ thuộc vào / Được dùng bởi" của mỗi F-xx tìm được (impact gián tiếp, tối đa 2 bậc).
- Không thấy trong danh mục nhưng nghi ngờ có → ghi "Cần xác nhận", không bỏ qua.

## 3. Thang đánh giá
**Mức độ**
- **Cao**: người dùng hiện tại thấy hành vi khác; có thể mất/sai dữ liệu; sai số liệu tài chính/báo cáo; vi phạm quyền.
- **TB**: thay đổi nội bộ cần sửa code/tài liệu cũ nhưng người dùng không thấy khác; cần migrate có thể tự động.
- **Thấp**: chỉ cần cập nhật tài liệu hoặc test lại nhẹ.

**Độ tin cậy**: Chắc chắn (tài liệu ghi rõ) · Suy luận (suy ra từ quan hệ) · Cần xác nhận (thiếu thông tin).

**Kết luận**: có ≥ 1 mục Cao chưa có phương án → "Ảnh hưởng lớn — cần quyết định"; chỉ TB/Thấp có phương án → "Kiểm soát được"; còn lại → "Không ảnh hưởng đáng kể".

## 4. Đầu ra bắt buộc
- Mỗi dòng ma trận có: F-xx, yêu cầu mới gây ra (BR/FR), loại, mức độ, độ tin cậy, đề xuất.
- Phạm vi regression: mọi F-xx có ảnh hưởng ≥ TB.
- Việc phát sinh: sửa tính năng cũ, migrate, thông báo người dùng, cập nhật `san-pham/`.
