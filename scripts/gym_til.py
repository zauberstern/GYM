#!/usr/bin/env python3
"""
Adds a short "today I learned" note under `til/<course>/` and records it in the session log.

The note is the artifact. No duration is logged for it; log the session it came out of
separately.
"""

from __future__ import annotations

import argparse
import re
from pathlib import Path

from gym_tracker import append_block, rebuild_outputs, utc_now_iso

ROOT = Path(__file__).resolve().parent.parent
TIL_DIR = ROOT / "til"


def slugify(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")[:60]


def rebuild_til_index() -> None:
    TIL_DIR.mkdir(parents=True, exist_ok=True)
    entries = sorted(p for p in TIL_DIR.rglob("*.md") if p.name != "README.md")
    lines = ["# Today I Learned\n", f"Short notes written after sessions: **{len(entries)}**\n"]
    for p in reversed(entries):
        rel = p.relative_to(TIL_DIR).as_posix()
        first_heading = p.read_text(encoding="utf-8").splitlines()[0].lstrip("# ").strip()
        lines.append(f"- **[{p.parent.name}]** [{first_heading}]({rel})")
    (TIL_DIR / "README.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="Add a short note and record it in the session log")
    parser.add_argument("--course", required=True, help="Course code (e.g., CLD-502, DBS-701)")
    parser.add_argument("--title", required=True, help="Crisp TIL title")
    parser.add_argument("--body", required=True, help="Core invariant / takeaway (Markdown)")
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
        kind="note",
        evidence="self_reported",
        duration_min=0.0,
        artifact=f"TIL: {args.title}",
        note=f"til/{args.course}/{out_file.name}",
    )
    print(f"Wrote {out_file.relative_to(ROOT)} and logged #{blk['index']}.")
    rebuild_outputs()


if __name__ == "__main__":
    main()
