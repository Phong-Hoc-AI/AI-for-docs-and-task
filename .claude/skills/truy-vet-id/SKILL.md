---
name: truy-vet-id
description: Quy tắc cấp và truy vết ID (BR, RULE, UC, FR, NFR, EP, US, SCR, T, F) xuyên suốt BRD → PRD → design → task, và cách chạy/sửa lỗi scripts/check_docs.py. Dùng khi tạo ID mới, khi viết bất kỳ tài liệu nào có ID, và trước khi đóng phase.
user-invocable: false
---
# Truy vết ID

Bảng tiền tố: `guidelines/viet-docs.md` mục 3. Thêm: `F-xx` = tính năng hiện có, chỉ định nghĩa trong `san-pham/`.

## Cấp ID
- Tìm số lớn nhất đang dùng trong dự án (Grep `BR-\d+` …) rồi +1. Không tái sử dụng, không đánh lại số.
- **Định nghĩa** một ID = đặt nó ở đầu dòng bảng (`| BR-01 |`), đầu tiêu đề (`### US-03: …`) hoặc đầu dòng danh sách. Mọi chỗ khác là **tham chiếu**.
- Bỏ yêu cầu: giữ ID, gạch ngang, ghi lý do.

## Chuỗi truy vết bắt buộc
```
BR ← FR ← US ← SCR
          US ← T
F  ← (impact) ← T regression
```
- FR ghi BR nó phục vụ (cùng dòng bảng). US ghi FR (cùng mục). SCR ghi US. T ghi US (và F nếu là regression/sửa tính năng cũ).
- Ma trận truy vết trong PRD cập nhật mỗi khi thêm FR/US.

## Kiểm tra
```
python scripts/check_docs.py projects
```
- `::error:: X được nhắc … nhưng chưa định nghĩa` → định nghĩa X ở tài liệu đúng phase, hoặc sửa tham chiếu sai.
- `::error:: F-xx … không có trong san-pham/` → sai số F hoặc cần `/cap-nhat-san-pham`.
- `::warning:: BR chưa có FR` / `FR chưa có US` → bổ sung, hoặc ghi rõ lý do (ngoài MVP) trong PRD.
Agent không có Bash: ghi vào kết quả "cần chạy check_docs" để phiên chính chạy.
