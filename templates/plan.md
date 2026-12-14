# PLAN — <Tên dự án>

> **Phiên bản:** 0.1 · **Ngày:** YYYY-MM-DD · **Trạng thái khung:** Nháp | Đã duyệt · **Người duyệt:** <tên>

Đây là **khung** của dự án. Không phase nào được chạy khi khung chưa "Đã duyệt". Đổi khung sau khi duyệt → tăng phiên bản, ghi lý do vào "Lịch sử thay đổi", hỏi duyệt lại.

## 1. Mục tiêu
<Dự án này tạo ra gì, cho ai, đo thành công bằng gì.>

## 2. Phạm vi
**Trong phạm vi:**
**Ngoài phạm vi:**

## 3. Sản phẩm đầu ra
| Tài liệu / đầu ra | Đường dẫn | Phase |
|---|---|---|

## 4. Danh sách phase
Mỗi phase chạy trong **một phiên riêng**, có README ở `phases/<n>-<ten>/README.md`.

| # | Phase | Agent chính | Đầu vào | Đầu ra | Điều kiện xong | Cổng duyệt |
|---|---|---|---|---|---|---|
| 0 | khung | product-owner | brief.md | PLAN.md | Người dùng duyệt | Có |
| 1 | research | researcher | brief, PLAN | 00-research/ | Đủ câu hỏi NC có nguồn | Không |
| 2 | brd | business-analyst | research | 01-brd/brd.md | Không còn câu hỏi chặn | Có |
| 3 | tham-dinh | impact-analyst + feature-validator | brd, san-pham/ | tham-dinh/ | Kết luận Go/Go có điều kiện, ảnh hưởng Cao đã có quyết định | Có |
| 4 | prd | product-owner | brd, tham-dinh | 02-prd/ | MVP được chốt | Có |
| 5 | design | ux-designer | prd | 03-design/ | Mọi US Must có màn hình | Không |
| 6 | review-doi-khang | doc-reviewer | 00–03, tham-dinh | 04-review/review-doi-khang.md | Kết luận ≥ "Đạt có điều kiện" | Không |
| 7 | tasks | task-planner | prd, design, review, impact | 05-tasks/ | Mọi US MVP có task, có task regression | Có (trước khi đẩy ra ngoài) |
| 8 | ban-giao | qc-lead | tất cả | ban-giao/ | QC xác nhận nhận bàn giao | Có |

<Xoá / thêm phase cho phù hợp dự án. Có thể thêm phase triển khai sau phase 7. Sau khi bàn giao, chạy `/cap-nhat-san-pham <ten-du-an>`.>

## 5. Thiết kế chung (nếu cần)
<Liên kết tới `design/*.md`: kiến trúc, tích hợp, dữ liệu…>

## 6. Rủi ro & phụ thuộc
## 7. Câu hỏi mở
## Lịch sử thay đổi
