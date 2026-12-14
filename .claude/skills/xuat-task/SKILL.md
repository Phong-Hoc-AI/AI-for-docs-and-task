---
name: xuat-task
description: Định dạng và thủ tục xuất task — tasks.md, tasks.csv (import Jira/Linear/GitHub Projects/Sheets) và tạo GitHub Issues sau khi người dùng đồng ý. Dùng khi sinh task, sửa backlog, hoặc đẩy task ra công cụ ngoài.
user-invocable: false
---
# Xuất task

Quy tắc gốc: `guidelines/viet-task.md`. Template từng task: `templates/task.md`.

## tasks.md
- Nhóm theo Epic → Story; mỗi story liệt kê task `T-xxx` (3 chữ số).
- Cuối file: bảng tổng (số task theo loại, tổng ước lượng) và **đường găng** (chuỗi `depends_on` dài nhất).
- Mục riêng "Regression & việc phát sinh" từ `tham-dinh/impact-analysis.md`.

## tasks.csv
Header cố định (UTF-8, dấu phẩy, bọc chuỗi bằng `"` khi có dấu phẩy/xuống dòng):
```
id,title,description,type,epic,story,affected_features,estimate,priority,depends_on,labels,acceptance_criteria
```
- `depends_on`, `labels`, `affected_features`: nhiều giá trị ngăn bằng `;`.
- `acceptance_criteria`: các AC ngăn bằng ` || `.
- Kiểm tra: số dòng CSV = số task trong tasks.md; mọi `story` tồn tại.

## Đẩy ra Jira (mặc định, chỉ khi người dùng đồng ý)
Đích: project và loại issue trong `cau-hinh/tich-hop.md` (mặc định `KAN`). Dùng công cụ Atlassian MCP.
1. Hiển thị số Epic/Story/Task sẽ tạo; chờ xác nhận.
2. Tìm trước bằng JQL `project = KAN AND summary ~ "[T-xxx]"` (tương tự `[US-xx]`, `[EP-xx]`) để không tạo trùng.
3. Tạo theo thứ tự Epic → Story (gắn Epic) → Task (gắn Story/Epic). Tiêu đề có tiền tố ID (`[US-03] …`), mô tả gồm AC dạng checklist và link trang Confluence/PRD nếu có.
4. Ghi key Jira (KAN-xx) vào tasks.md, cột `labels` hoặc ghi chú của tasks.csv, và `progress.md`.

## Đẩy ra GitHub Issues (khi người dùng chọn GitHub, chỉ khi đồng ý)
1. Hiển thị: số issue, danh sách tiêu đề, nhãn sẽ dùng. Chờ xác nhận.
2. Tạo nhãn còn thiếu (`type:fe`, `prio:must`, `epic:EP-01`…).
3. Mỗi task một issue: tiêu đề `[T-xxx] <title>`, body gồm mô tả, AC dạng checkbox, `Story: US-xx`, link tới `projects/<du-an>/02-prd/user-stories.md`.
   ```
   gh api repos/<owner>/<repo>/issues -f title="[T-001] ..." -f body="..." -f "labels[]=type:be"
   ```
4. Ghi số issue vào cột/ghi chú của task trong tasks.md và vào `progress.md`.
5. Không tạo lại issue đã có (tìm `[T-xxx]` trong tiêu đề issue trước khi tạo).
