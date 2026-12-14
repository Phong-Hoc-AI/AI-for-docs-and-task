#!/usr/bin/env bash
# Tự đồng bộ repo với bản mới nhất trên GitHub mỗi khi mở Claude Code (hook SessionStart).
# An toàn: chỉ fast-forward khi đang ở main và không có thay đổi chưa commit; không bao giờ ghi đè việc đang làm.
set -u
cd "${CLAUDE_PROJECT_DIR:-$(dirname "$0")/..}" 2>/dev/null || exit 0
git rev-parse --is-inside-work-tree >/dev/null 2>&1 || exit 0
git remote get-url origin >/dev/null 2>&1 || exit 0

if ! timeout 15 git fetch --quiet origin main 2>/dev/null; then
  echo "[dong-bo] Không kết nối được GitHub — đang dùng bản local, có thể chưa mới nhất."
  exit 0
fi

branch=$(git rev-parse --abbrev-ref HEAD)
behind=$(git rev-list --count HEAD..origin/main 2>/dev/null || echo 0)
[ "$behind" = "0" ] && exit 0

if [ "$branch" = "main" ] && [ -z "$(git status --porcelain)" ]; then
  if git merge --ff-only --quiet origin/main 2>/dev/null; then
    echo "[dong-bo] Đã cập nhật $behind commit mới từ GitHub (agents, skills, templates mới nhất)."
  else
    echo "[dong-bo] main local đã khác GitHub, không tự cập nhật được. Chạy: git status rồi git pull --rebase origin main."
  fi
else
  echo "[dong-bo] GitHub có $behind commit mới trên main. Bạn đang ở '$branch' hoặc có thay đổi chưa commit, nên chưa tự cập nhật."
  echo "[dong-bo] Khi rảnh: commit việc đang làm rồi chạy 'git merge origin/main' (hoặc hỏi Claude: 'đồng bộ bản mới nhất')."
fi
exit 0
