#!/usr/bin/env python3
"""
GYM Today-I-Learned (TIL) Cryptographic Logger (`scripts/gym_til.py`).

Inspired by `jbranchaud/til` & `simonw/til` (Learn-in-Public GitHub Star Magnets):
  - Creates a clean atomic Markdown TIL under `til/<course>/<slug>.md`
  - Auto-updates `til/README.md` index
  - Seals a SHA-256 block into `ledger/chain.jsonl` and rebuilds dashboards.
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

from gym_tracker import append_block, utc_now_iso

ROOT = Path(__file__).resolve().parent.parent
TIL_DIR = ROOT / "til"


def slugify(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")[:60]


def rebuild_til_index() -> None:
    TIL_DIR.mkdir(parents=True, exist_ok=True)
    entries = sorted(p for p in TIL_DIR.rglob("*.md") if p.name != "README.md")
    lines = ["# 💡 GYM — Today I Learned (TIL) Index\n", f"Total atomic engineering TILs: **{len(entries)}**\n"]
    for p in reversed(entries):
        rel = p.relative_to(TIL_DIR).as_posix()
        first_heading = p.read_text(encoding="utf-8").splitlines()[0].lstrip("# ").strip()
        lines.append(f"- **[{p.parent.name}]** [{first_heading}]({rel})")
    (TIL_DIR / "README.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="Add a cryptographically logged TIL entry")
    parser.add_argument("--course", required=True, help="Course code (e.g., CLD-502, DBS-701)")
    parser.add_argument("--title", required=True, help="Crisp TIL title")
    parser.add_argument("--body", required=True, help="Core invariant / takeaway (Markdown)")
    parser.add_argument("--xp", type=int, default=30)
    args = parser.parse_args()

    course_dir = TIL_DIR / args.course
    course_dir.mkdir(parents=True, exist_ok=True)
    slug = slugify(args.title)
    date_prefix = utc_now_iso()[:10]
    out_file = course_dir / f"{date_prefix}_{slug}.md"

    content = f"# {args.title}\n\n- **Course:** `{args.course}`\n- **Date (UTC):** `{utc_now_iso()}`\n\n{args.body}\n"
    out_file.write_text(content, encoding="utf-8")
    rebuild_til_index()

    blk = append_block(
        course=args.course,
        zone="B",
        duration_min=10.0,
        keystrokes=len(content),
        artifact=f"TIL: {args.title}",
        xp=args.xp,
        note=f"Published til/{args.course}/{out_file.name}",
        mode="til",
    )
    print(f"[TIL] Created {out_file.relative_to(ROOT)} & sealed Block #{blk['index']} -> {blk['block_hash'][:16]}...")
    subprocess.run([sys.executable, str(ROOT / "scripts" / "verify_chain.py")], check=True)
    subprocess.run([sys.executable, str(ROOT / "scripts" / "build_dashboard.py")], check=True)


if __name__ == "__main__":
    main()
