#!/usr/bin/env python3
"""
Collects recall cards written inline in Markdown notes.

Write a question and answer as two HTML comments anywhere in a note:

    <!-- Q: Why does Snapshot Isolation permit write skew? -->
    <!-- A: Two transactions read overlapping data, write disjoint rows, and neither sees a write-write conflict. -->

`python3 scripts/gym_mnemonic.py sync` scans the repository, adds each new pair to
`ledger/fsrs_cards.jsonl` once (keyed by a fingerprint of course and question), and leaves
existing cards untouched. The inline-prompt idea follows Matuschak and Nielsen's
"mnemonic medium" (Quantum Country, 2019).
"""

from __future__ import annotations

import argparse
import hashlib
import re
from pathlib import Path

from gym_fsrs import load_cards, save_cards
from gym_tracker import load_program, utc_now_iso

ROOT = Path(__file__).resolve().parent.parent
QA_PATTERN = re.compile(
    r"<!--\s*Q:\s*(.*?)\s*-->\s*\n\s*<!--\s*A:\s*(.*?)\s*-->",
    re.DOTALL | re.IGNORECASE,
)

def dir_to_course() -> dict[str, str]:
    return {c["dir"]: c["code"] for c in load_program()["courses"]}


HEADING_CODE = re.compile(r"^#{1,3} .*?`([A-Z]{3}-\d{3})`", re.M)


def infer_course(md_path: Path, text: str = "", pos: int = 0) -> str | None:
    """Course for a card: the course folder it sits in, else the nearest heading above it that names a course."""
    rel = md_path.relative_to(ROOT)
    top = rel.parts[0] if rel.parts else ""
    mapping = dir_to_course()
    if top in mapping:
        return mapping[top]
    if top == "til" and len(rel.parts) >= 2:
        return rel.parts[1]
    codes = [m.group(1) for m in HEADING_CODE.finditer(text[:pos])]
    return codes[-1] if codes else None


def fingerprint(course: str, front: str) -> str:
    return hashlib.sha256(f"{course}::{front.strip()}".encode("utf-8")).hexdigest()[:16]


FENCE_PATTERN = re.compile(r"```.*?```", re.DOTALL)


def _blank_fences(markdown_text: str) -> str:
    """Replace fenced code blocks with spaces of equal length so positions stay valid."""
    return FENCE_PATTERN.sub(lambda m: " " * len(m.group(0)), markdown_text)


def extract_qa_pairs(markdown_text: str) -> list[tuple[str, str]]:
    """Question and answer pairs outside fenced code blocks."""
    return [(q, a) for q, a, _pos in extract_qa_with_pos(markdown_text)]


def extract_qa_with_pos(markdown_text: str) -> list[tuple[str, str, int]]:
    cleaned = _blank_fences(markdown_text)
    return [(" ".join(m.group(1).split()), " ".join(m.group(2).split()), m.start()) for m in QA_PATTERN.finditer(cleaned)]


def sync_cards() -> tuple[int, int, int]:
    cards = load_cards()
    existing_fps = {c.get("fingerprint") or fingerprint(c.get("course", ""), c.get("front", "")) for c in cards}

    scanned = added = skipped = 0
    for md in sorted(ROOT.rglob("*.md")):
        if any(skip in md.parts for skip in (".git", "node_modules", ".venv", ".research")):
            continue
        text = md.read_text(encoding="utf-8", errors="ignore")
        matches = extract_qa_with_pos(text)
        if not matches:
            continue
        scanned += 1
        for q, a, pos in matches:
            course = infer_course(md, text, pos)
            if course is None:
                skipped += 1
                continue
            fp = fingerprint(course, q)
            if fp in existing_fps:
                continue
            existing_fps.add(fp)
            cards.append({
                "id": len(cards) + 1,
                "fingerprint": fp,
                "course": course,
                "front": q,
                "back": a,
                "tag": f"{course.lower()}::note",
                "source": md.relative_to(ROOT).as_posix(),
                "created_utc": utc_now_iso(),
                "due_utc": utc_now_iso(),
                "last_review_utc": "",
                "reps": 0,
                "difficulty": 5.0,
                "stability": 0.0,
                "criterion_streak": 0,
                "mastered": False,
            })
            added += 1

    if added > 0:
        save_cards(cards)
    return scanned, added, skipped


def main() -> None:
    parser = argparse.ArgumentParser(description="Collect inline recall cards from Markdown notes")
    sub = parser.add_subparsers(dest="cmd", required=True)
    sub.add_parser("sync", help="Add new inline cards to the review deck")
    args = parser.parse_args()
    if args.cmd == "sync":
        scanned, added, skipped = sync_cards()
        print(f"Scanned {scanned} note(s) with cards, added {added} new card(s), skipped {skipped} with no course.")


if __name__ == "__main__":
    main()
