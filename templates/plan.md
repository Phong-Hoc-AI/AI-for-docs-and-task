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
| 3 | prd | product-owner | brd | 02-prd/ | MVP được chốt | Có |
| 4 | design | ux-designer | prd | 03-design/ | Mọi US Must có màn hình | Không |
| 5 | review-doi-khang | doc-reviewer | 00–03 | 04-review/review-doi-khang.md | Kết luận ≥ "Đạt có điều kiện" | Không |
| 6 | tasks | task-planner | prd, design, review | 05-tasks/ | Mọi US MVP có task | Có (trước khi đẩy ra ngoài) |
| 7 | ban-giao | qc-lead | tất cả | ban-giao/ | QC xác nhận nhận bàn giao | Có |

<Xoá / thêm phase cho phù hợp dự án. Có thể thêm phase triển khai sau phase 6.>

## 5. Thiết kế chung (nếu cần)
<Liên kết tới `design/*.md`: kiến trúc, tích hợp, dữ liệu…>

## 6. Rủi ro & phụ thuộc
## 7. Câu hỏi mở
## Lịch sử thay đổi
