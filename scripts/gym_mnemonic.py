#!/usr/bin/env python3
"""
ATHENAEUM / GYM — Mnemonic Medium Harvester (`scripts/gym_mnemonic.py`).

Inspired directly by Andy Matuschak & Michael Nielsen's *Mnemonic Medium* (Orbit / Quantum Country):
Write inline memory prompts directly inside any Markdown lecture note, reading summary, or TIL:

    <!-- Q: Why does Snapshot Isolation permit Write Skew (G2-item)? -->
    <!-- A: Two concurrent txns read overlapping predicates, write disjoint rows, and bypass first-committer-wins. -->

Running `python3 scripts/gym_mnemonic.py sync` scans the entire repository, extracts every
Q/A pair idempotently (by SHA-256 fingerprint), and syncs new cards into `ledger/fsrs_cards.jsonl`
for FSRS DSR scheduling (`scripts/gym_fsrs.py review`).
"""

from __future__ import annotations

import argparse
import hashlib
import re
from pathlib import Path

from gym_fsrs import load_cards, save_cards
from gym_tracker import utc_now_iso

ROOT = Path(__file__).resolve().parent.parent
QA_PATTERN = re.compile(
    r"<!--\s*Q:\s*(.*?)\s*-->\s*\n\s*<!--\s*A:\s*(.*?)\s*-->",
    re.DOTALL | re.IGNORECASE,
)

DIR_TO_COURSE = {
    "01_cfa_level_1": "FIN-501b",
    "02_aws_solutions_architect": "CLD-502",
    "03_deutsch_b2_beruf": "GER-402",
    "04_piano_beginner": "MUS-101",
    "05_system_design_and_eng": "SYS-601",
    "06_dbms_and_oss_creator": "DBS-701",
    "07_algorithmic_thinker": "ALG-601",
    "08_os_compilers_and_silicon": "SIL-701",
    "09_theory_crypto_and_quantum": "THY-801",
    "10_stochastic_ml_rl_and_quant": "QNT-801",
    "11_phd_research_and_ccf_gauntlet": "PHD-901",
    "excel-portfolio": "FIN-501",
}


def infer_course(md_path: Path) -> str:
    rel = md_path.relative_to(ROOT)
    top = rel.parts[0] if rel.parts else ""
    if top in DIR_TO_COURSE:
        return DIR_TO_COURSE[top]
    if top == "til" and len(rel.parts) >= 2:
        return rel.parts[1]
    return "SYS-601"


def fingerprint(course: str, front: str) -> str:
    return hashlib.sha256(f"{course}::{front.strip()}".encode("utf-8")).hexdigest()[:16]


FENCE_PATTERN = re.compile(r"```.*?```", re.DOTALL)


def extract_qa_pairs(markdown_text: str) -> list[tuple[str, str]]:
    """Strip fenced code blocks before harvesting so doc examples are never imported."""
    cleaned = FENCE_PATTERN.sub("", markdown_text)
    return [(" ".join(q.split()), " ".join(a.split())) for q, a in QA_PATTERN.findall(cleaned)]


def sync_mnemonic_medium() -> tuple[int, int]:
    cards = load_cards()
    existing_fps = {
        c.get("fingerprint") or fingerprint(c.get("course", ""), c.get("front", ""))
        for c in cards
    }

    scanned = 0
    added = 0
    for md in sorted(ROOT.rglob("*.md")):
        if any(skip in md.parts for skip in (".git", "node_modules", ".venv", ".research")):
            continue
        text = md.read_text(encoding="utf-8", errors="ignore")
        matches = extract_qa_pairs(text)
        if not matches:
            continue
        scanned += 1
        course = infer_course(md)
        for q, a in matches:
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
                "tag": f"{course.lower()}::mnemonic",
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
    return scanned, added


def main() -> None:
    parser = argparse.ArgumentParser(description="ATHENAEUM Mnemonic Medium Harvester")
    sub = parser.add_subparsers(dest="cmd", required=True)
    sub.add_parser("sync", help="Harvest inline <!-- Q: ... --><!-- A: ... --> cards into FSRS")
    args = parser.parse_args()
    if args.cmd == "sync":
        scanned, added = sync_mnemonic_medium()
        print(f"[MNEMONIC MEDIUM] Scanned {scanned} annotated note(s) | Harvested {added} new FSRS card(s).")


if __name__ == "__main__":
    main()
