# Hướng dẫn sử dụng — AI for Docs & Task

Dành cho người mới: cài một lần, sau đó mọi agent, skill, template luôn tự cập nhật bản mới nhất từ GitHub.

## 1. Cài đặt (một lần)

### Cần có
- [Claude Code](https://code.claude.com) (terminal, VS Code/JetBrains hoặc app Claude desktop) — đăng nhập tài khoản Claude.
- Git, và quyền đọc repo `Phong-Hoc-AI/AI-for-docs-and-task` (quyền ghi nếu bạn sẽ mở PR).
- Tài khoản Atlassian (Confluence, Jira) và Figma nếu dùng tích hợp.

### Các bước
1. **Clone repo** (không tải file zip — zip sẽ không tự cập nhật):
   ```bash
   git clone https://github.com/Phong-Hoc-AI/AI-for-docs-and-task.git
   cd AI-for-docs-and-task
   ```
   Hoặc trong app Claude desktop / claude.ai/code: chọn repo này trực tiếp, không cần clone tay.
2. **Mở Claude Code trong thư mục repo**: `claude` (hoặc mở thư mục bằng VS Code có extension Claude Code).
3. **Tin cậy thư mục** khi được hỏi (workspace trust) — cần để hook đồng bộ và MCP hoạt động.
4. **Kết nối MCP**: gõ `/mcp`, chọn `atlassian` → đăng nhập Atlassian; chọn `figma` → đăng nhập Figma. Chỉ làm một lần trên mỗi máy.
5. Kiểm tra: gõ `/quy-trinh-tuan-tu` hoặc hỏi "liệt kê agent và skill đang có".

## 2. Luôn dùng bản mới nhất — cơ chế đồng bộ
- Mỗi lần mở Claude Code, hook `SessionStart` chạy `scripts/dong-bo.sh`:
  - Đang ở `main`, không có thay đổi dở → tự `git fetch` + fast-forward lên bản mới nhất. Bạn thấy dòng `[dong-bo] Đã cập nhật N commit mới…`.
  - Đang ở nhánh khác hoặc có thay đổi chưa commit → **không động vào** việc của bạn, chỉ báo có bản mới. Commit xong rồi `git merge origin/main` (hoặc nhờ Claude "đồng bộ bản mới nhất").
  - Mất mạng → dùng bản local, có cảnh báo.
- Vì vậy: **không sửa trực tiếp agent/skill trên máy rồi để đó**. Muốn đổi quy trình → sửa trên nhánh, mở PR; khi merge, mọi người tự nhận bản mới ở lần mở kế tiếp.
- Cấu hình MCP (`.mcp.json`), hook và quyền (`.claude/settings.json`) cũng nằm trong repo nên cũng được đồng bộ.

## 3. Quy trình làm việc
```
/cap-nhat-san-pham  (lần đầu: dựng danh mục tính năng hiện có)
/khoi-tao <du-an> "<yêu cầu>"  →  /khung <du-an>  →  [duyệt khung]
/chay-phase <du-an> <n>   (mỗi phase một phiên; không nhớ phase nào → /quy-trinh-tuan-tu <du-an>)
/ket-phien <du-an>
```
| # | Phase | Kết quả | Cổng duyệt |
|---|---|---|---|
| 0 | Khung | PLAN.md | Có |
| 1 | Research | Báo cáo nghiên cứu | |
| 2 | BRD | Yêu cầu nghiệp vụ | Có |
| 3 | Thẩm định | Phân tích impact + thẩm định QC/tính hợp lý | Có (Go/No-go) |
| 4 | PRD | PRD, user story, AC | Có (MVP) |
| 5 | Design | Design spec (đọc Figma nếu có) | |
| 6 | Review đối kháng | Danh sách vấn đề, kết luận | |
| 7 | Tasks | tasks.md, tasks.csv → Jira KAN (khi đồng ý) | Có |
| 8 | Bàn giao QC | Tài liệu bàn giao | Có |

Đăng tài liệu: `/dang-confluence <du-an>` (tài liệu đã duyệt) hoặc `/dang-confluence huong-dan` (guideline + hướng dẫn này).

## 4. Làm trên GitHub không cần mở máy
- Tạo issue bằng mẫu **Yêu cầu tài liệu mới** → Claude dựng khung và mở PR.
- Comment `@claude /chay-phase <du-an> <n>` trong issue/PR, hoặc tab **Actions › Claude — chạy phase**.
- Lưu ý: chạy trên GitHub không có Confluence/Jira/Figma (chưa đăng nhập MCP); các bước đó làm trên máy.

## 5. Tích hợp
| Công cụ | Dùng để | Cấu hình |
|---|---|---|
| Confluence | Đăng tài liệu đã duyệt, đọc tài liệu cũ làm đầu vào | `cau-hinh/tich-hop.md` |
| Jira | Tạo Epic/Story/Task từ tasks; tra issue cũ khi phân tích impact | `cau-hinh/tich-hop.md` (project KAN) |
| Figma | Đọc thiết kế để viết design spec; dựng wireframe khi được yêu cầu | link Figma trong `PLAN.md` |

Mọi thao tác tạo/sửa trên Confluence, Jira, Figma: Claude luôn hỏi trước.

## 6. Câu hỏi thường gặp
- **Không thấy agent/skill mới?** Thoát và mở lại Claude Code để hook đồng bộ chạy; kiểm tra dòng `[dong-bo]`. Đang ở nhánh khác thì merge `origin/main`.
- **MCP báo chưa kết nối?** `/mcp` → đăng nhập lại server đó.
- **Muốn dùng bộ agent trong repo khác?** Hiện bộ này gắn với cấu trúc `projects/`, `templates/` của repo; làm tài liệu ngay trong repo này.
