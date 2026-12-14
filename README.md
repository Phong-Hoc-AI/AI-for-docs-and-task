# AI for Docs & Task

Bộ agent + template + workflow để Claude làm việc BA/PO theo quy trình **khung → research → BRD → thẩm định (impact + QC) → PRD → design spec → review đối kháng → task → bàn giao QC**, mỗi phase một phiên, bàn giao qua `phien-ke.md`.

## Cài đặt & đồng bộ
Đọc [docs/huong-dan-su-dung.md](docs/huong-dan-su-dung.md). Tóm tắt: **clone repo (không tải zip)**, mở Claude Code trong thư mục, `/mcp` để đăng nhập Atlassian + Figma. Mỗi lần mở Claude Code, hook tự kéo bản mới nhất từ GitHub (`scripts/dong-bo.sh`), nên agent/skill/template luôn đồng bộ.

## Bắt đầu nhanh (Claude Code)
0. Lần đầu: `/cap-nhat-san-pham "<link tài liệu / repo / mô tả sản phẩm hiện có>"` để dựng danh mục tính năng cho phân tích impact.
1. `/khoi-tao ten-du-an "mô tả ý tưởng hoặc dán yêu cầu"`
2. `/khung ten-du-an` → đọc `PLAN.md`, duyệt khung.
3. Không nhớ đang ở đâu? `/quy-trinh-tuan-tu ten-du-an` → Claude cho biết phase tiếp theo.
4. `/chay-phase ten-du-an 1` (mỗi phase một phiên) — hoặc `/auto-docs ten-du-an` để chạy nối tiếp tới cổng duyệt kế tiếp.
5. `/ket-phien ten-du-an` trước khi đóng phiên.

## Bắt đầu nhanh (GitHub, không cần mở máy)
1. Thêm secret `ANTHROPIC_API_KEY` vào repo (Settings › Secrets and variables › Actions).
2. Tạo nhãn `auto-docs`.
3. Tạo issue bằng mẫu **Yêu cầu tài liệu mới** → Claude mở PR khung.
4. Duyệt khung trong PR, rồi comment `@claude /chay-phase ten-du-an 1` để chạy tiếp — hoặc vào tab **Actions › Claude — chạy phase**, nhập tên dự án và số phase (`auto` để chạy nối tiếp).

## Thành phần
| Thư mục | Nội dung |
|---|---|
| `.claude/agents/` | 10 agent: researcher, business-analyst, impact-analyst, feature-validator, product-owner, ux-designer, doc-writer, doc-reviewer, task-planner, qc-lead |
| `.claude/skills/` | 7 skill: quy-trinh-tuan-tu (giữ thứ tự phase), mo-dong-phien, checklist-impact, checklist-qc-tham-dinh, viet-user-story-ac, truy-vet-id, xuat-task |
| `.claude/commands/` | `/khoi-tao`, `/khung`, `/chay-phase`, `/auto-docs`, `/research`, `/brd`, `/tham-dinh`, `/phan-tich-impact`, `/prd`, `/design`, `/review-doi-khang`, `/tao-task`, `/ban-giao`, `/ket-phien`, `/cap-nhat-san-pham`, `/dang-confluence` |
| `guidelines/` | Quy tắc viết docs, user story & AC, task |
| `templates/` | brief, PLAN, phase README, research, BRD, use case, impact, thẩm định tính năng, tính năng sản phẩm, PRD, user story, design spec, review, task, bàn giao QC, progress, phiên kế |
| `scripts/check_docs.py` | Kiểm tra cấu trúc dự án và truy vết ID |
| `scripts/trang_thai.py` | Cho biết dự án đang ở phase nào, phase tiếp theo, có bị chặn không |
| `.github/` | Workflow Claude, workflow kiểm tra docs, mẫu issue, mẫu PR |
| `san-pham/` | Danh mục tính năng đang có (F-xx) — nguồn cho phân tích impact |
| `.mcp.json` | MCP Figma + Atlassian (Confluence, Jira) |
| `cau-hinh/tich-hop.md` | Đích Confluence space, Jira project, Figma |
| `docs/` | Hướng dẫn sử dụng |
| `projects/` | Mỗi dự án một thư mục |

Chi tiết quy trình và quy tắc: [CLAUDE.md](CLAUDE.md).

## Task đi đâu?
Mặc định: `05-tasks/tasks.md` (đọc) + `tasks.csv` (import vào Jira, Linear, GitHub Projects, Google Sheets). `/tao-task ten-du-an github` tạo GitHub Issues trực tiếp — Claude luôn hỏi trước khi tạo.
