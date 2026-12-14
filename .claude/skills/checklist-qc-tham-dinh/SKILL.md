---
name: checklist-qc-tham-dinh
description: Danh mục trường hợp QC và tiêu chí chấm tính hợp lý dùng để thẩm định tính năng trước khi viết PRD, sinh kịch bản test và bàn giao QC — biên, lỗi, đồng thời, phân quyền, dữ liệu, trạng thái. Dùng khi thẩm định tính năng, viết AC, hoặc viết kịch bản test.
user-invocable: false
---
# Checklist QC & tính hợp lý

## 1. Danh mục trường hợp — áp cho từng luồng
| Nhóm | Ví dụ cần hỏi |
|---|---|
| Dữ liệu đầu vào | Rỗng, quá dài, ký tự đặc biệt/tiếng Việt có dấu, sai định dạng, trùng, số âm/0/rất lớn, ngày quá khứ/tương lai |
| Trạng thái | Thao tác trên đối tượng đã huỷ/đã xoá/đã hoàn tất; chuyển trạng thái không hợp lệ |
| Đồng thời | 2 người cùng sửa; bấm 2 lần; 2 tab; hết hàng/hết chỗ giữa chừng |
| Phân quyền | Vai trò không có quyền; mất quyền giữa phiên; truy cập trực tiếp bằng link |
| Gián đoạn | Mất mạng, timeout, đóng app giữa chừng, thanh toán/tích hợp ngoài lỗi hoặc chậm |
| Huỷ & hoàn tác | Huỷ giữa luồng, quay lại, làm lại; dữ liệu nháp có được giữ? |
| Khối lượng | Danh sách rỗng, 1 phần tử, rất nhiều phần tử; phân trang |
| Thời gian | Múi giờ, cuối tháng/năm, hết hạn, thao tác lặp theo lịch |
| Thông báo | Gửi trùng, không gửi, gửi sai người, nội dung khi thiếu dữ liệu |
| Regression | Các F-xx trong phạm vi regression của impact |

## 2. Kiểm thử được?
Một yêu cầu kiểm thử được khi có: điều kiện ban đầu rõ, hành động rõ, kết quả quan sát được (hiển thị/lưu/gửi gì), và ngưỡng đo (số, thời gian). Thiếu một trong bốn → ghi vào "Yêu cầu không kiểm thử được" kèm đề xuất viết lại.

## 3. Tính hợp lý — 5 câu hỏi
1. Giải quyết đúng vấn đề trong brief, cho đúng người dùng?
2. Có cách đơn giản hơn đạt ≥ 80% giá trị?
3. Có làm chậm/rối luồng người dùng đang quen?
4. Giá trị (KPI trong BRD) có tương xứng công sức ước tính?
5. Có rủi ro pháp lý/bảo mật/dữ liệu chưa được nêu?

## 4. Kết luận
- **Go**: không có vấn đề Cao, trường hợp quan trọng đều đã có câu trả lời.
- **Go có điều kiện**: còn vấn đề nhưng có cách xử lý rõ — liệt kê điều kiện, mỗi điều kiện phải được PRD đáp ứng.
- **No-go**: luồng chính mâu thuẫn, không kiểm thử được phần cốt lõi, hoặc giá trị không tương xứng — kèm phương án thay thế.

## 5. Kịch bản QC
Định dạng: `Given … When … Then …`, mỗi kịch bản gắn loại (chính/biên/lỗi/regression) và ID liên quan (BR/US/F).
