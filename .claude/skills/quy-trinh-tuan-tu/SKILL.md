---
name: quy-trinh-tuan-tu
description: Giữ mọi việc trong projects/ đi đúng thứ tự khung → research → BRD → thẩm định → PRD → design → review đối kháng → task → bàn giao. Dùng TRƯỚC KHI làm bất kỳ phase hay tài liệu nào của một dự án, khi người dùng hỏi "làm gì tiếp", hoặc khi được yêu cầu nhảy cóc phase.
argument-hint: <ten-du-an>
---
# Quy trình tuần tự

## Bước 1 — Xác định vị trí hiện tại (bắt buộc)
Chạy:
```
python scripts/trang_thai.py <ten-du-an>
```
- `TIẾP THEO: ...` → chỉ được làm đúng phase đó.
- `BỊ CHẶN: ...` (mã thoát 2) → không làm phase mới. Đọc `phien-ke.md`, hỏi người dùng đúng câu hỏi/duyệt đang chờ.
- Không chạy được Bash → đọc `PLAN.md` + `progress.md` và áp dụng đúng quy tắc ở Bước 2 bằng tay.

## Bước 2 — Thứ tự và cổng
| # | Phase | Lệnh | Agent | Điều kiện để bắt đầu | Cổng duyệt khi xong |
|---|---|---|---|---|---|
| 0 | khung | `/khung` | product-owner | Có `brief.md` | Có |
| 1 | research | `/research` | researcher | Khung "Đã duyệt" | Không |
| 2 | brd | `/brd` | business-analyst | Phase 1 đã đóng | Có |
| 3 | tham-dinh | `/tham-dinh` | impact-analyst → feature-validator | BRD đã duyệt; `san-pham/tinh-nang.md` có dữ liệu | Có (Go/Go có điều kiện/No-go) |
| 4 | prd | `/prd` | product-owner | Thẩm định Go/Go có điều kiện | Có (MVP) |
| 5 | design | `/design` | ux-designer | PRD đã duyệt | Không |
| 6 | review-doi-khang | `/review-doi-khang` | doc-reviewer | Phase 5 đã đóng | Không (nhưng "Chưa đạt" → quay lại sửa) |
| 7 | tasks | `/tao-task` | task-planner | Review ≥ "Đạt có điều kiện", không còn mục Chặn | Có trước khi đẩy ra ngoài |
| 8 | ban-giao | `/ban-giao` | qc-lead | Task liên quan đã xong dev | Có |
| — | sau bàn giao | `/cap-nhat-san-pham <du-an>` | — | Phase 8 đã đóng | — |

PLAN.md của dự án có thể bỏ bớt phase; khi đó theo PLAN, nhưng **không đổi thứ tự** các phase còn lại.

## Bước 3 — Quy tắc khi đi
1. **Một phiên = một phase.** Xong phase → đóng phiên (skill `mo-dong-phien`), không tự sang phase kế trừ khi đang chạy `/auto-docs`.
2. **Không nhảy cóc.** Người dùng yêu cầu làm phase sau khi phase trước chưa đóng → nói rõ phase nào chưa xong, hỏi có chấp nhận rủi ro không; đồng ý → ghi vào "Quyết định đã chốt" trong `progress.md` rồi mới làm.
3. **Quay lui có kiểm soát.** Phase sau phát hiện lỗi ở phase trước → đặt phase trước về "Cần sửa", sửa tài liệu đó, rồi các phase phụ thuộc phía sau về "Cần sửa" nếu bị ảnh hưởng.
4. **Đổi phạm vi** sau thẩm định → chạy lại `/phan-tich-impact`.
5. Cập nhật trạng thái trong `progress.md` ngay khi bắt đầu ("Đang làm") và khi kết thúc ("Chờ đóng" / "Chờ duyệt" / "Đã đóng").

## Trạng thái hợp lệ
Chưa làm → Đang làm → (Chờ đóng | Chờ duyệt) → Đã đóng. Bất kỳ lúc nào: → Cần sửa → Đang làm.
