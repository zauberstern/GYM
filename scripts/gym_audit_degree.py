#!/usr/bin/env python3
"""
THE ATHENAEUM (GYM) — Official 108-Credit Degree, External-Judge & Standing Auditor.

Reads `ledger/chain.jsonl`, `ledger/fsrs_cards.jsonl`, and `ledger/external_proofs.json`
to produce a zero-grade-inflation institutional audit:
  - Cryptographic SHA-256 chain & Merkle trace integrity
  - Institutional Academic Standing (PRE-LAUNCH / IN GOOD STANDING / ACADEMIC PROBATION / INTEGRITY BREACH)
  - Indifferent External Judge verification (no course graduates on self-reported hours alone)
  - Verified hours, 108-credit progress, and FSRS 3x-criterion mastery
"""

from __future__ import annotations

import json
import sys
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

from verify_chain import verify

ROOT = Path(__file__).resolve().parent.parent
LEDGER_PATH = ROOT / "ledger" / "chain.jsonl"
FSRS_PATH = ROOT / "ledger" / "fsrs_cards.jsonl"
EXT_PROOFS_PATH = ROOT / "ledger" / "external_proofs.json"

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


def load_external_proofs() -> dict[str, dict]:
    if not EXT_PROOFS_PATH.exists():
        return {}
    data = json.loads(EXT_PROOFS_PATH.read_text(encoding="utf-8"))
    return data.get("tracks", {})


def compute_standing(sessions: list[dict], flagged_bursts: int, fsrs_total: int, fsrs_overdue: int) -> tuple[str, str]:
    if flagged_bursts > 0:
        return "INTEGRITY BREACH", f"{flagged_bursts} uninvestigated paste-burst flag(s)"
    if not sessions:
        return "PRE-LAUNCH", "Genesis anchored; awaiting Day 1 verified block"
    last_ts = sessions[-1].get("timestamp_utc", "")
    try:
        dt = datetime.fromisoformat(last_ts.replace("Z", "+00:00"))
        days_idle = (datetime.now(timezone.utc) - dt).days
    except Exception:
        days_idle = 0
    overdue_ratio = (fsrs_overdue / fsrs_total) if fsrs_total else 0.0
    if days_idle > 10:
        return "ACADEMIC PROBATION", f"{days_idle} days since last verified session (>10d limit)"
    if fsrs_total >= 20 and overdue_ratio > 0.35:
        return "ACADEMIC PROBATION", f"{round(overdue_ratio * 100, 1)}% FSRS cards overdue (>35% limit)"
    return "IN GOOD STANDING", f"Active chain ({days_idle}d since last block)"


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

    fsrs_total = fsrs_mastered = fsrs_overdue = 0
    now_iso = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    if FSRS_PATH.exists():
        for ln in FSRS_PATH.read_text(encoding="utf-8").splitlines():
            if ln.strip():
                card = json.loads(ln)
                fsrs_total += 1
                if card.get("mastered"):
                    fsrs_mastered += 1
                due = str(card.get("due_utc", ""))[:10]
                if due and due < now_iso and not card.get("mastered"):
                    fsrs_overdue += 1

    ext_proofs = load_external_proofs()
    ext_verified = sum(
        1 for code, _, _, _ in CREDIT_SPEC
        if ext_proofs.get(code, {}).get("status") == "VERIFIED" and ext_proofs.get(code, {}).get("proof_urls")
    )
    standing, standing_reason = compute_standing(sessions, flagged_bursts, fsrs_total, fsrs_overdue)

    print("=" * 84)
    print("  THE ATHENAEUM (GYM) — OFFICIAL DEGREE, EXTERNAL-JUDGE & STANDING AUDIT")
    print("=" * 84)
    print(f"  Academic Standing : {standing} ({standing_reason})")
    print(f"  Chain Status      : {msg}")
    print(f"  Merkle Traces     : {merkle_sessions}/{len(sessions)} ({merkle_pct}%) | Exams: {exam_sessions} | Paste Flags: {flagged_bursts}")
    print(f"  External Judges   : {ext_verified} / {len(CREDIT_SPEC)} tracks externally verified (zero self-grading)")
    print(f"  FSRS Mastery (3x) : {fsrs_mastered} / {fsrs_total} cards mastered")
    print("-" * 84)
    print(f"  {'COURSE':<9} {'TRACK':<6} {'VERIFIED HRS':<15} {'CREDITS':<14} {'EXT JUDGE':<12} {'STANDING'}")
    print("-" * 84)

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
        ext_ok = ext_proofs.get(code, {}).get("status") == "VERIFIED" and bool(ext_proofs.get(code, {}).get("proof_urls"))
        ext_lbl = "VERIFIED" if ext_ok else "PENDING"
        if ratio >= 1.0 and ext_ok:
            c_standing = "GRADUATED"
        elif ratio >= 1.0:
            c_standing = "AWAITING_EXT_PROOF"
        elif h > 0:
            c_standing = "IN_PROGRESS"
        else:
            c_standing = "UNSTARTED"
        print(f"  {code:<9} {track:<6} {h:5.1f}h / {req_hrs:5.0f}h   {earned:5.2f}/{max_cr:2d} cr   {ext_lbl:<12} {c_standing}")

    print("-" * 84)
    print(f"  CORE INTENSIVE (Seasons I-II) : {core_earned:5.2f} / 68.00 credits")
    print(f"  GRAND YAO FRONTIER (Season III): {yao_earned:5.2f} / 40.00 credits")
    print(f"  TOTAL ATHENAEUM DEGREE        : {core_earned + yao_earned:5.2f} / 108.00 credits")
    print("=" * 84)


if __name__ == "__main__":
    main()
