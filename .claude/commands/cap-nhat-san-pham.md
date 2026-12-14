---
description: Dựng hoặc cập nhật danh mục tính năng hiện có (san-pham/) — nguồn cho phân tích impact
argument-hint: [<ten-du-an> | "<nguồn: link, đường dẫn repo, mô tả>"]
---
Cập nhật hiện trạng sản phẩm. Đối số: $ARGUMENTS

**Dựng lần đầu** (chưa có `F-xx` nào, hoặc đối số là nguồn):
1. Hỏi/nhận nguồn: tài liệu, link, repo code, mô tả của người dùng. Đọc nguồn (repo code: route, model, màn hình, quyền).
2. Liệt kê tính năng theo module, mỗi tính năng một `F-xx` theo `templates/tinh-nang-san-pham.md`; luồng phức tạp ghi `san-pham/luong/<ten>.md`.
3. Chỗ không chắc → ghi "Cần xác nhận", không suy đoán.

**Cập nhật sau dự án** (đối số là tên dự án đã bàn giao):
1. Đọc PRD, design spec, `tham-dinh/impact-analysis.md` của dự án.
2. Thêm `F-xx` mới, sửa `F-xx` bị ảnh hưởng (hành vi, dữ liệu, phụ thuộc), ghi nguồn là dự án đó.

Cuối cùng: cập nhật bảng tổng ở đầu `san-pham/tinh-nang.md` và ngày cập nhật; báo người dùng số tính năng thêm/sửa và các điểm cần xác nhận.
