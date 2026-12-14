# Cấu hình tích hợp

Các lệnh và agent đọc file này để biết đẩy tài liệu/task đi đâu. Đổi đích → chỉ sửa ở đây.

## Atlassian (MCP server `atlassian` trong `.mcp.json`)
| Mục | Giá trị |
|---|---|
| Site | `phonghocai4ba.atlassian.net` |
| Confluence space | `~7120202437a3ac26fc4dc4b2ee25dd2b9fb931` (space cá nhân) |
| Trang gốc cho tài liệu dự án | `AI Docs — Dự án` (tạo nếu chưa có) |
| Trang gốc cho hướng dẫn | `AI Docs — Hướng dẫn & Guideline` |
| Mẫu trang yêu cầu | Product requirements blueprint (dùng cho PRD) |
| Jira project | `KAN` |
| Loại issue | Epic cho `EP-xx`, Story cho `US-xx`, Task cho `T-xxx` (Subtask nếu cần chia nhỏ). Loại có trong KAN: Epic, Story, Task, Subtask, Feature, Bug |

## Figma (MCP server `figma`)
| Mục | Giá trị |
|---|---|
| File thiết kế mặc định | (chưa có — dán link Figma của dự án vào `PLAN.md` mục "Thiết kế chung") |

## Quy tắc
- Đẩy lên Confluence/Jira/Figma là hành động ra ngoài repo: **luôn hỏi người dùng trước**, hiển thị danh sách trang/issue sẽ tạo.
- Repo là nguồn sự thật. Confluence/Jira là bản phát hành; sửa ở repo rồi đẩy lại, không sửa tay trên Confluence rồi bỏ quên repo.
- Lưu link trang/issue đã tạo vào `progress.md` (cột "PR / Issue") để lần sau cập nhật thay vì tạo trùng.
