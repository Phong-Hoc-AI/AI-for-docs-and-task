# Hướng dẫn viết tài liệu

## 1. Nguyên tắc chung
- **Người đọc trước**: mở đầu bằng ai đọc, đọc để làm gì. Tài liệu dài có mục "Tóm tắt" ≤ 5 dòng.
- **Một ý một đoạn**, câu ngắn, thể chủ động. Tránh "có thể", "nên chăng" khi đó là yêu cầu bắt buộc.
- **Từ khoá yêu cầu**: "PHẢI" (bắt buộc), "NÊN" (khuyến nghị), "CÓ THỂ" (tuỳ chọn).
- **Kiểm chứng được**: thay "nhanh", "dễ dùng" bằng con số ("phản hồi < 2 giây với 95% yêu cầu").
- **Có nguồn**: số liệu, quy định, đối thủ phải có link + ngày truy cập.

## 2. Định dạng
- Markdown. Tiêu đề `#` một lần cho tên tài liệu; dùng `##`, `###` cho mục.
- Bảng cho so sánh/ma trận; danh sách đánh số cho các bước; sơ đồ dùng Mermaid.
- Đầu mỗi tài liệu có khối thông tin: Dự án, Phiên bản, Ngày, Tác giả (agent/người), Trạng thái (Nháp / Đang review / Đã duyệt).
- Thay đổi lớn ghi vào mục "Lịch sử thay đổi" ở cuối.

## 3. ID và truy vết
| Loại | Tiền tố | Ví dụ |
|---|---|---|
| Yêu cầu nghiệp vụ | BR | BR-01 |
| Quy tắc nghiệp vụ | RULE | RULE-03 |
| Use case | UC | UC-02 |
| Yêu cầu chức năng | FR | FR-12 |
| Yêu cầu phi chức năng | NFR | NFR-04 |
| Epic / User story | EP / US | EP-01 / US-07 |
| Màn hình | SCR | SCR-05 |
| Task | T | T-021 |

ID đã cấp không đổi, không tái sử dụng. Bỏ yêu cầu → đánh dấu ~~gạch ngang~~ và ghi lý do.

## 4. Giả định, câu hỏi mở, rủi ro
Mọi tài liệu có 3 mục này (có thể rỗng). Không im lặng đoán — ghi ra để người duyệt thấy.

## 5. Thuật ngữ
Thuật ngữ riêng của dự án đưa vào mục "Thuật ngữ" của BRD; các tài liệu sau dùng thống nhất.

## 6. Checklist trước khi nộp
- [ ] Đúng template, đủ mục
- [ ] Mọi yêu cầu có ID và kiểm chứng được
- [ ] Có truy vết lên tài liệu trước
- [ ] Số liệu có nguồn
- [ ] Đã ghi giả định / câu hỏi mở / rủi ro
- [ ] Đã cập nhật `progress.md`
