#!/usr/bin/env python3
"""Kiểm tra cấu trúc và truy vết tài liệu trong projects/.

- Mỗi dự án phải có brief.md, progress.md, phien-ke.md.
- Có PLAN.md thì phải có phases/.
- ID được tham chiếu (BR/FR/NFR/US/SCR/T/...) phải được định nghĩa ở đâu đó trong dự án.
- F-xx (tính năng hiện có) phải có trong san-pham/.
- Cảnh báo BR chưa có FR, FR chưa có US (khi PRD đã tồn tại).
Thoát mã 1 nếu có lỗi; cảnh báo không làm fail.
"""
import re
import sys
from pathlib import Path

ROOT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("projects")
REQUIRED = ["brief.md", "progress.md", "phien-ke.md"]
ID_RE = re.compile(r"\b(BR|RULE|UC|FR|NFR|EP|US|SCR|T|F)-(\d{2,3})\b")
# Định nghĩa = ID đứng đầu ô bảng, đầu tiêu đề, hoặc đầu dòng danh sách.
DEF_RE = re.compile(r"(?:^\|\s*|^#+\s*|^[-*]\s*\*{0,2})(BR|RULE|UC|FR|NFR|EP|US|SCR|T|F)-(\d{2,3})\b", re.M)


def product_ids(root: Path):
    """ID F-xx định nghĩa trong san-pham/ (cùng cấp với thư mục projects)."""
    sp = root.parent / "san-pham"
    ids = set()
    if sp.is_dir():
        for md in sp.rglob("*.md"):
            ids |= {f"{a}-{b}" for a, b in DEF_RE.findall(md.read_text(encoding="utf-8")) if a == "F"}
    return ids


def check_project(p: Path, known_f=frozenset()):
    errors, warnings = [], []
    for f in REQUIRED:
        if not (p / f).exists():
            errors.append(f"{p.name}: thiếu {f}")
    if (p / "PLAN.md").exists() and not (p / "phases").is_dir():
        errors.append(f"{p.name}: có PLAN.md nhưng chưa có phases/")

    defined, referenced, text_by_file = set(known_f), {}, {}
    for md in p.rglob("*.md"):
        text = md.read_text(encoding="utf-8")
        text_by_file[md] = text
        defined |= {f"{a}-{b}" for a, b in DEF_RE.findall(text)}
        for a, b in ID_RE.findall(text):
            referenced.setdefault(f"{a}-{b}", md.relative_to(p))
    for ident, where in sorted(referenced.items()):
        if ident not in defined:
            if ident.startswith("F-"):
                errors.append(f"{p.name}: {ident} được nhắc trong {where} nhưng không có trong san-pham/")
            else:
                errors.append(f"{p.name}: {ident} được nhắc trong {where} nhưng chưa định nghĩa")

    prd = p / "02-prd" / "prd.md"
    if prd.exists():
        # Khối = một dòng bảng hoặc một mục (từ tiêu đề này tới tiêu đề kế tiếp).
        blocks = []
        for text in text_by_file.values():
            blocks += [ln for ln in text.splitlines() if ln.lstrip().startswith("|")]
            blocks += re.split(r"^#+ ", text, flags=re.M)

        def linked(ident, prefix):
            return any(re.search(rf"\b{ident}\b", b) and re.search(rf"\b{prefix}-\d+", b) for b in blocks)

        for br in sorted(i for i in defined if i.startswith("BR-")):
            if not linked(br, "FR"):
                warnings.append(f"{p.name}: {br} chưa có FR nào trỏ tới")
        for fr in sorted(i for i in defined if i.startswith("FR-")):
            if not linked(fr, "US"):
                warnings.append(f"{p.name}: {fr} chưa có US nào trỏ tới")
    return errors, warnings


def main():
    if not ROOT.is_dir():
        print(f"Không thấy thư mục {ROOT}")
        return 0
    projects = [d for d in ROOT.iterdir() if d.is_dir() and not d.name.startswith((".", "_"))]
    known_f = product_ids(ROOT.resolve())
    all_err = all_warn = 0
    for p in sorted(projects):
        errs, warns = check_project(p, known_f)
        for e in errs:
            print(f"::error::{e}")
        for w in warns:
            print(f"::warning::{w}")
        all_err += len(errs)
        all_warn += len(warns)
    print(f"Đã kiểm tra {len(projects)} dự án: {all_err} lỗi, {all_warn} cảnh báo.")
    return 1 if all_err else 0


if __name__ == "__main__":
    sys.exit(main())
