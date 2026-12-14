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
  3 tham-dinh         impact-analyst    /tham-dinh      [duyệt: Go / Go có điều kiện / No-go]
                      + feature-validator
  4 prd + story       product-owner     /prd            [duyệt MVP]
  5 design spec       ux-designer       /design
  6 review-doi-khang  doc-reviewer      /review-doi-khang
  7 tasks             task-planner      /tao-task       [duyệt trước khi đẩy ra ngoài]
  8 ban-giao QC       qc-lead           /ban-giao       [duyệt]
  sau bàn giao                          /cap-nhat-san-pham <du-an>
```
- `/khoi-tao` tạo dự án → `/khung` dựng PLAN.md + phases/ → người dùng duyệt khung.
- `/chay-phase <du-an> <n>` chạy **một phase trong một phiên**. `/auto-docs <du-an>` tự chạy nối tiếp và dừng ở cổng duyệt.
- `doc-writer` dùng bất cứ lúc nào để biên tập / chuẩn hoá tài liệu.
- `/phan-tich-impact "<mô tả>"` dùng nhanh bất cứ lúc nào, không cần dự án.

## Phân vai kiểm tra (tránh chồng chéo)
| Agent | Kiểm tra cái gì | Khi nào |
|---|---|---|
| impact-analyst | Tính năng mới **ảnh hưởng tới tính năng đang có** (F-xx) thế nào; phạm vi regression | Phase 3, hoặc khi phạm vi đổi |
| feature-validator | **Bản thân tính năng** có logic, đủ trường hợp, test được, hợp lý, khả thi không — góc nhìn QC | Phase 3, trước khi viết PRD |
| doc-reviewer | **Tài liệu đã viết** có đủ, nhất quán, truy vết, đã xử lý kết quả thẩm định chưa | Phase 6 |
| qc-lead | **Bàn giao cho QC** sau khi dev xong: kịch bản test, mã lỗi, regression | Phase 8 |

## Skills (`.claude/skills/`) — agent là "ai làm", skill là "làm thế nào"
| Skill | Dùng khi | Nạp sẵn cho agent |
|---|---|---|
| quy-trinh-tuan-tu | Trước mọi việc trong dự án; `/quy-trinh-tuan-tu <du-an>` để xem làm gì tiếp | (phiên chính) |
| mo-dong-phien | Mở/đóng phiên và phase | (phiên chính) |
| checklist-impact | Phân tích / review impact | impact-analyst, doc-reviewer |
| checklist-qc-tham-dinh | Thẩm định, AC, kịch bản test | feature-validator, doc-reviewer, qc-lead |
| viet-user-story-ac | Viết story/AC/PRD | product-owner, task-planner |
| truy-vet-id | Cấp ID, kiểm tra truy vết | hầu hết agent |
| xuat-task | tasks.md, tasks.csv, GitHub Issues | task-planner |

Skill tham chiếu `guidelines/` chứ không chép lại; sửa quy tắc thì sửa ở `guidelines/`.

## Hiện trạng sản phẩm (`san-pham/`)
- `san-pham/tinh-nang.md` là danh mục tính năng đang có (`F-xx`); impact-analyst đối chiếu với nó. Trống → chạy `/cap-nhat-san-pham` trước.
- Sau mỗi dự án bàn giao: `/cap-nhat-san-pham <du-an>` để danh mục luôn đúng.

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
  tham-dinh/impact-analysis.md, tham-dinh-tinh-nang.md
  02-prd/prd.md, user-stories.md
  03-design/design-spec.md
  04-review/review-doi-khang.md   # mỗi vòng review là một mục
  05-tasks/tasks.md, tasks.csv
  ban-giao/<YYYY-MM-DD>-<pham-vi>.md
```

## Quy tắc bắt buộc
0. **Tuần tự**: trước khi làm bất cứ gì trong một dự án, dùng skill `quy-trinh-tuan-tu` (`python scripts/trang_thai.py <du-an>`) và chỉ làm phase "TIẾP THEO".
1. **Khung trước**: không chạy phase nào khi `PLAN.md` chưa "Đã duyệt". Đổi khung → tăng phiên bản và xin duyệt lại.
2. **Mở phiên**: đọc `brief.md` → `PLAN.md` → `progress.md` → `phien-ke.md` → README của phase sắp làm.
3. **Đóng phase**: trả lời hết "Câu hỏi đóng phase" trong README; câu nào chưa trả lời được → hỏi người dùng hoặc ghi vào `phien-ke.md`, để phase ở "Chờ đóng".
4. **Đóng phiên** (`/ket-phien`): cập nhật `progress.md` và viết lại `phien-ke.md`. Phiên sau phải làm tiếp được chỉ bằng các file trên.
5. **Luôn dùng template** trong `templates/` và tuân theo `guidelines/`.
6. **Không bịa**: số liệu, đối thủ, quy định, endpoint, mã lỗi phải có nguồn. Chưa chắc → "Giả định" hoặc "Câu hỏi mở".
7. **Truy vết**: ID `BR / RULE / UC / FR / NFR / EP / US / SCR / T`, tính năng hiện có `F` (định nghĩa trong `san-pham/`). Task trỏ về story, story trỏ về FR, FR trỏ về BR. Kiểm tra bằng `python scripts/check_docs.py`.
8. Mọi thay đổi đi qua **nhánh + PR** (`docs/<ten-du-an>-<phase>`), không commit thẳng lên `main`. Commit: `docs(<ten-du-an>): <tóm tắt>`.

## Tích hợp (MCP: `.mcp.json`; đích: `cau-hinh/tich-hop.md`)
- **Confluence**: `/dang-confluence <du-an>|huong-dan` đăng tài liệu đã duyệt; BA/impact-analyst đọc tài liệu cũ làm nguồn.
- **Jira** (project KAN): `/tao-task <du-an> jira` tạo Epic/Story/Task; impact-analyst tra issue liên quan.
- **Figma**: ux-designer đọc thiết kế để viết design spec.
- Repo là nguồn sự thật; mọi thao tác ghi ra Confluence/Jira/Figma phải hỏi người dùng trước.
- Đồng bộ: hook `SessionStart` chạy `scripts/dong-bo.sh` để kéo bản mới nhất từ `main`. Người dùng hỏi "đồng bộ bản mới nhất" → commit việc đang dở rồi `git merge origin/main`.

## Thông báo
- Kết thúc mỗi phase hoặc khi dừng ở cổng duyệt: gửi tóm tắt ≤ 5 dòng + link PR/tài liệu + câu hỏi cần trả lời.
- Nếu có Slack connector và người dùng đã chỉ định kênh, gửi tóm tắt đó vào kênh/thread của dự án; nếu không, ghi vào comment PR/issue.

## Tự động hoá trên GitHub
- Issue tạo từ mẫu **"Yêu cầu tài liệu mới"** (nhãn `auto-docs`) → workflow `claude.yml` tự `/khoi-tao` + `/khung` và mở PR khung.
- Comment `@claude ...` trong issue/PR → Claude làm theo yêu cầu (ví dụ: `@claude /chay-phase quan-ly-kho 2`).
- Tab **Actions › Claude — chạy phase** (`chay-phase.yml`): chạy tay một phase hoặc `auto`, kết quả là một PR.
- Workflow theo sự kiện issue chỉ chạy bản nằm trên `main`; khi Claude chạy trên GitHub, mỗi phase kết thúc bằng một PR để duyệt.
- `docs-check.yml` chạy `scripts/check_docs.py` trên mọi PR đụng tới `projects/`.
