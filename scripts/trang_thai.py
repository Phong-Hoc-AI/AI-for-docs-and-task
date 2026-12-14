#!/usr/bin/env python3
"""Xác định phase hiện tại / tiếp theo của một dự án và lý do bị chặn.

Dùng: python scripts/trang_thai.py <ten-du-an>   (hoặc đường dẫn thư mục dự án)
Đọc PLAN.md ("Trạng thái khung") và bảng phase trong progress.md.
Thoát mã 0 nếu được phép chạy phase tiếp theo, 2 nếu đang bị chặn, 1 nếu lỗi.
"""
import re
import sys
from pathlib import Path

LENH = {
    "khung": "/khung", "research": "/research", "brd": "/brd", "tham-dinh": "/tham-dinh",
    "prd": "/prd", "design": "/design", "review-doi-khang": "/review-doi-khang",
    "tasks": "/tao-task", "ban-giao": "/ban-giao",
}
XONG = {"đã đóng"}
CHAN = {"chờ duyệt", "chờ đóng", "cần sửa"}


def doc_bang(progress: str):
    rows = []
    for line in progress.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) >= 3 and cells[0].isdigit():
            rows.append({"so": int(cells[0]), "phase": cells[1], "trang_thai": cells[2]})
    return rows


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 1
    p = Path(sys.argv[1])
    if not p.is_dir():
        p = Path("projects") / sys.argv[1]
    if not p.is_dir():
        print(f"Không thấy dự án: {sys.argv[1]} — chạy /khoi-tao trước.")
        return 1

    progress_f, plan_f = p / "progress.md", p / "PLAN.md"
    if not progress_f.exists():
        print("Thiếu progress.md — chạy /khoi-tao.")
        return 1
    rows = doc_bang(progress_f.read_text(encoding="utf-8"))
    if not rows:
        print("progress.md không có bảng phase.")
        return 1

    khung_duyet = False
    if plan_f.exists():
        m = re.search(r"Trạng thái khung:\*{0,2}\s*([^·\n]+)", plan_f.read_text(encoding="utf-8"))
        khung_duyet = bool(m) and "đã duyệt" in m.group(1).lower() and "|" not in m.group(1)

    print(f"Dự án: {p.name} · Khung: {'Đã duyệt' if khung_duyet else 'CHƯA duyệt'}")
    for r in rows:
        print(f"  {r['so']}. {r['phase']:<18} {r['trang_thai']}")

    if not plan_f.exists() or not khung_duyet:
        print("\nTIẾP THEO: /khung — dựng/sửa PLAN.md rồi xin người dùng duyệt. Chưa được chạy phase nào khác.")
        return 0 if not plan_f.exists() else 2

    chan = [r for r in rows if r["trang_thai"].lower() in CHAN]
    if chan:
        r = chan[0]
        print(f"\nBỊ CHẶN: phase {r['so']} ({r['phase']}) đang '{r['trang_thai']}'. "
              "Xử lý câu hỏi/duyệt trong phien-ke.md trước khi đi tiếp.")
        return 2

    for r in rows:
        if r["trang_thai"].lower() not in XONG:
            lenh = LENH.get(r["phase"], f"/chay-phase {p.name} {r['so']}")
            print(f"\nTIẾP THEO: phase {r['so']} ({r['phase']}) — `/chay-phase {p.name} {r['so']}` (lệnh bước: {lenh}).")
            return 0
    print("\nTất cả phase đã đóng. Gợi ý: /cap-nhat-san-pham " + p.name)
    return 0


if __name__ == "__main__":
    sys.exit(main())
