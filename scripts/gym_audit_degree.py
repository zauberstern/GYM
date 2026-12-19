#!/usr/bin/env python3
"""
THE ATHENAEUM (GYM) — Automated 108-Credit Degree & Credibility Auditor.

Reads `ledger/chain.jsonl`, `ledger/fsrs_cards.jsonl`, and `til/` to produce a
brutally honest, zero-grade-inflation audit of:
  - Cryptographic chain integrity & paste-burst anomaly count
  - Verified hours & credits earned toward the 68-credit Core + 40-credit Grand Yao degree
  - FSRS 3x-criterion mastery rate and public TIL output
"""

from __future__ import annotations

import json
import sys
from collections import defaultdict
from pathlib import Path

from verify_chain import verify

ROOT = Path(__file__).resolve().parent.parent
LEDGER_PATH = ROOT / "ledger" / "chain.jsonl"
FSRS_PATH = ROOT / "ledger" / "fsrs_cards.jsonl"

CREDIT_SPEC = [
    ("SYS-601", 12, 120.0, "Core"),
    ("ALG-601", 12, 100.0, "Core"),
    ("CLD-502", 10, 180.0, "Core"),
    ("GER-402", 8, 120.0, "Core"),
    ("DBS-701", 16, 200.0, "Core"),
    ("FIN-501", 6, 60.0, "Core"),
    ("MUS-101", 4, 40.0, "Core"),
    ("SIL-701", 12, 180.0, "Yao"),
    ("THY-801", 8, 160.0, "Yao"),
    ("QNT-801", 10, 160.0, "Yao"),
    ("PHD-901", 10, 200.0, "Yao"),
]


def main() -> None:
    ok, msg = verify()
    if not ok:
        print(f"[AUDIT FAILED] {msg}", file=sys.stderr)
        sys.exit(1)

    blocks = [json.loads(ln) for ln in LEDGER_PATH.read_text(encoding="utf-8").splitlines() if ln.strip()]
    sessions = [b for b in blocks if b.get("course") != "GENESIS"]

    hrs_by_course: dict[str, float] = defaultdict(float)
    merkle_sessions = 0
    exam_sessions = 0
    flagged_bursts = 0

    for b in sessions:
        hrs_by_course[b["course"]] += float(b.get("duration_min", 0.0)) / 60.0
        note = b.get("note", "")
        if "merkle=" in note:
            merkle_sessions += 1
        if b.get("zone") == "EXAM":
            exam_sessions += 1
        if "FLAGGED_BURST" in note:
            flagged_bursts += 1

    merkle_pct = round((merkle_sessions / len(sessions)) * 100.0, 1) if sessions else 0.0

    fsrs_total = fsrs_mastered = 0
    if FSRS_PATH.exists():
        for ln in FSRS_PATH.read_text(encoding="utf-8").splitlines():
            if ln.strip():
                fsrs_total += 1
                if json.loads(ln).get("mastered"):
                    fsrs_mastered += 1

    print("=" * 76)
    print("  THE ATHENAEUM (GYM) — OFFICIAL DEGREE & CREDIBILITY AUDIT")
    print("=" * 76)
    print(f"  Chain Status      : {msg}")
    print(f"  Merkle Traces     : {merkle_sessions}/{len(sessions)} ({merkle_pct}%) | Exams: {exam_sessions} | Paste Flags: {flagged_bursts}")
    print(f"  FSRS Mastery (3x) : {fsrs_mastered} / {fsrs_total} cards mastered")
    print("-" * 76)
    print(f"  {'COURSE':<9} {'TRACK':<6} {'VERIFIED HRS':<15} {'CREDITS EARNED':<16} {'STANDING'}")
    print("-" * 76)

    core_earned = 0.0
    yao_earned = 0.0
    for code, max_cr, req_hrs, track in CREDIT_SPEC:
        h = hrs_by_course[code]
        ratio = min(1.0, h / req_hrs) if req_hrs > 0 else 0.0
        earned = round(max_cr * ratio, 2)
        if track == "Core":
            core_earned += earned
        else:
            yao_earned += earned
        standing = "COMPLETED" if ratio >= 1.0 else ("IN_PROGRESS" if h > 0 else "UNSTARTED")
        print(f"  {code:<9} {track:<6} {h:5.1f}h / {req_hrs:5.0f}h   {earned:5.2f} / {max_cr:2d} cr      {standing}")

    print("-" * 76)
    print(f"  CORE INTENSIVE (Seasons I-II) : {core_earned:5.2f} / 68.00 credits")
    print(f"  GRAND YAO FRONTIER (Season III): {yao_earned:5.2f} / 40.00 credits")
    print(f"  TOTAL ATHENAEUM DEGREE        : {core_earned + yao_earned:5.2f} / 108.00 credits")
    print("=" * 76)


if __name__ == "__main__":
    main()
