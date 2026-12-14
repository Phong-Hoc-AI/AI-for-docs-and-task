# CLAUDE.md — AI for Docs & Task

Repo này là "xưởng tài liệu" cho công việc BA/PO: từ một ý tưởng hoặc yêu cầu thô, Claude dựng khung, nghiên cứu, viết tài liệu nghiệp vụ và sản phẩm, chuẩn bị thiết kế, review đối kháng, sinh task và bàn giao QC.

## Ngôn ngữ
- Viết tài liệu bằng **tiếng Việt**. Giữ nguyên thuật ngữ tiếng Anh phổ biến (user story, acceptance criteria, backlog, MVP...).
- Trả lời người dùng ngắn gọn, đi thẳng vào kết quả.

## Quy trình (plan-driven, mỗi phase một phiên)
```
brief.md ─▶ Phase 0 KHUNG (PLAN.md) ──[duyệt]──▶ các phase theo PLAN:
  1 research          researcher        /research
  2 brd               business-analyst  /brd            [duyệt]
  3 prd + story       product-owner     /prd            [duyệt MVP]
  4 design spec       ux-designer       /design
  5 review-doi-khang  doc-reviewer      /review-doi-khang
  6 tasks             task-planner      /tao-task       [duyệt trước khi đẩy ra ngoài]
  7 ban-giao QC       qc-lead           /ban-giao       [duyệt]
```
- `/khoi-tao` tạo dự án → `/khung` dựng PLAN.md + phases/ → người dùng duyệt khung.
- `/chay-phase <du-an> <n>` chạy **một phase trong một phiên**. `/auto-docs <du-an>` tự chạy nối tiếp và dừng ở cổng duyệt.
- `doc-writer` dùng bất cứ lúc nào để biên tập / chuẩn hoá tài liệu.

## Cấu trúc một dự án
Mỗi dự án nằm ở `projects/<ten-du-an>/` (kebab-case, không dấu):
```
projects/<ten-du-an>/
  brief.md            # yêu cầu gốc, không sửa nội dung
  PLAN.md             # khung: mục tiêu, phạm vi, danh sách phase, cổng duyệt
  progress.md         # trạng thái từng phase + quyết định đã chốt
  phien-ke.md         # bàn giao cho phiên kế tiếp
  design/*.md         # thiết kế chung (kiến trúc, tích hợp, dữ liệu) nếu cần
  phases/<n>-<ten>/README.md   # việc, đầu ra, điều kiện xong, câu hỏi đóng phase
  00-research/research-report.md
  01-brd/brd.md
  02-prd/prd.md, user-stories.md
  03-design/design-spec.md
  04-review/review-doi-khang.md   # mỗi vòng review là một mục
  05-tasks/tasks.md, tasks.csv
  ban-giao/<YYYY-MM-DD>-<pham-vi>.md
```

## Quy tắc bắt buộc
1. **Khung trước**: không chạy phase nào khi `PLAN.md` chưa "Đã duyệt". Đổi khung → tăng phiên bản và xin duyệt lại.
2. **Mở phiên**: đọc `brief.md` → `PLAN.md` → `progress.md` → `phien-ke.md` → README của phase sắp làm.
3. **Đóng phase**: trả lời hết "Câu hỏi đóng phase" trong README; câu nào chưa trả lời được → hỏi người dùng hoặc ghi vào `phien-ke.md`, để phase ở "Chờ đóng".
4. **Đóng phiên** (`/ket-phien`): cập nhật `progress.md` và viết lại `phien-ke.md`. Phiên sau phải làm tiếp được chỉ bằng các file trên.
5. **Luôn dùng template** trong `templates/` và tuân theo `guidelines/`.
6. **Không bịa**: số liệu, đối thủ, quy định, endpoint, mã lỗi phải có nguồn. Chưa chắc → "Giả định" hoặc "Câu hỏi mở".
7. **Truy vết**: ID `BR / RULE / UC / FR / NFR / EP / US / SCR / T`. Task trỏ về story, story trỏ về FR, FR trỏ về BR. Kiểm tra bằng `python scripts/check_docs.py`.
8. Mọi thay đổi đi qua **nhánh + PR** (`docs/<ten-du-an>-<phase>`), không commit thẳng lên `main`. Commit: `docs(<ten-du-an>): <tóm tắt>`.

## Thông báo
- Kết thúc mỗi phase hoặc khi dừng ở cổng duyệt: gửi tóm tắt ≤ 5 dòng + link PR/tài liệu + câu hỏi cần trả lời.
- Nếu có Slack connector và người dùng đã chỉ định kênh, gửi tóm tắt đó vào kênh/thread của dự án; nếu không, ghi vào comment PR/issue.

## Tự động hoá trên GitHub
- Issue tạo từ mẫu **"Yêu cầu tài liệu mới"** (nhãn `auto-docs`) → workflow `claude.yml` tự `/khoi-tao` + `/khung` và mở PR khung.
- Comment `@claude ...` trong issue/PR → Claude làm theo yêu cầu (ví dụ: `@claude /chay-phase quan-ly-kho 2`).
- Tab **Actions › Claude — chạy phase** (`chay-phase.yml`): chạy tay một phase hoặc `auto`, kết quả là một PR.
- Workflow theo sự kiện issue chỉ chạy bản nằm trên `main`; khi Claude chạy trên GitHub, mỗi phase kết thúc bằng một PR để duyệt.
- `docs-check.yml` chạy `scripts/check_docs.py` trên mọi PR đụng tới `projects/`.
