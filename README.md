# AI for Docs & Task

Bộ agent + template + workflow để Claude làm việc BA/PO theo quy trình **khung → research → BRD → PRD → design spec → review đối kháng → task → bàn giao QC**, mỗi phase một phiên, bàn giao qua `phien-ke.md`.

## Bắt đầu nhanh (Claude Code)
1. `/khoi-tao ten-du-an "mô tả ý tưởng hoặc dán yêu cầu"`
2. `/khung ten-du-an` → đọc `PLAN.md`, duyệt khung.
3. `/chay-phase ten-du-an 1` (mỗi phase một phiên) — hoặc `/auto-docs ten-du-an` để chạy nối tiếp tới cổng duyệt kế tiếp.
4. `/ket-phien ten-du-an` trước khi đóng phiên.

## Bắt đầu nhanh (GitHub, không cần mở máy)
1. Thêm secret `ANTHROPIC_API_KEY` vào repo (Settings › Secrets and variables › Actions).
2. Tạo nhãn `auto-docs`.
3. Tạo issue bằng mẫu **Yêu cầu tài liệu mới** → Claude mở PR khung.
4. Duyệt khung trong PR, rồi comment `@claude /chay-phase ten-du-an 1` để chạy tiếp — hoặc vào tab **Actions › Claude — chạy phase**, nhập tên dự án và số phase (`auto` để chạy nối tiếp).

## Thành phần
| Thư mục | Nội dung |
|---|---|
| `.claude/agents/` | 8 agent: researcher, business-analyst, product-owner, ux-designer, doc-writer, doc-reviewer, task-planner, qc-lead |
| `.claude/commands/` | `/khoi-tao`, `/khung`, `/chay-phase`, `/auto-docs`, `/research`, `/brd`, `/prd`, `/design`, `/review-doi-khang`, `/tao-task`, `/ban-giao`, `/ket-phien` |
| `guidelines/` | Quy tắc viết docs, user story & AC, task |
| `templates/` | brief, PLAN, phase README, research, BRD, use case, PRD, user story, design spec, review, task, bàn giao QC, progress, phiên kế |
| `scripts/check_docs.py` | Kiểm tra cấu trúc dự án và truy vết ID |
| `.github/` | Workflow Claude, workflow kiểm tra docs, mẫu issue, mẫu PR |
| `projects/` | Mỗi dự án một thư mục |

Chi tiết quy trình và quy tắc: [CLAUDE.md](CLAUDE.md).

## Task đi đâu?
Mặc định: `05-tasks/tasks.md` (đọc) + `tasks.csv` (import vào Jira, Linear, GitHub Projects, Google Sheets). `/tao-task ten-du-an github` tạo GitHub Issues trực tiếp — Claude luôn hỏi trước khi tạo.
