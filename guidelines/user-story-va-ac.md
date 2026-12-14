# Hướng dẫn viết User Story & Acceptance Criteria

## Mẫu story
> Là **<vai trò>**, tôi muốn **<hành động>**, để **<giá trị>**.

## Tiêu chí INVEST
Independent (độc lập) · Negotiable (thương lượng được) · Valuable (có giá trị) · Estimable (ước lượng được) · Small (≤ 1 sprint) · Testable (kiểm thử được).

## Acceptance Criteria (Given / When / Then)
```
AC1 – Thành công
  Given <bối cảnh>
  When  <hành động>
  Then  <kết quả quan sát được>
AC2 – Lỗi / biên
  Given ...
```
- Ít nhất 2 AC: 1 luồng chính, 1 lỗi/biên.
- Then phải quan sát được (hiển thị gì, lưu gì, gửi gì), không mô tả cách cài đặt.

## Definition of Ready (story sẵn sàng)
- [ ] Có ID, trỏ về FR/BR
- [ ] Đủ AC, không còn câu hỏi mở chặn
- [ ] Có màn hình liên quan (nếu có UI)
- [ ] Đã ước lượng

## Tách story lớn
Tách theo: luồng (chính/phụ), vai trò người dùng, thao tác CRUD, quy tắc nghiệp vụ, nền tảng (web/mobile), dữ liệu (đơn giản trước, phức tạp sau).
