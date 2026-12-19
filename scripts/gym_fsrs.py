#!/usr/bin/env python3
"""
GYM FSRS (Free Spaced Repetition Scheduler — DSR Memory Model, Ye et al., KDD 2022)
+ Successive Relearning to Criterion (Rawson & Dunlosky, 2013/2018).

Zero-dependency Python implementation of the core DSR (Difficulty, Stability, Retrievability)
power-law forgetting curve:
    R(t, S) = (1 + t / (9 * S)) ^ (-1)
Targets 90% retention while enforcing Successive Relearning (3 consecutive clean spaced recalls
before a concept is promoted to MASTERED). Seals every completed review session directly into
`ledger/chain.jsonl`.

Usage:
  python3 scripts/gym_fsrs.py add --course CLD-502 --front "Cut NAT GW cost to S3/DDB?" \\
      --back "Use free VPC Gateway Endpoints (not Interface/PrivateLink)."
  python3 scripts/gym_fsrs.py due
  python3 scripts/gym_fsrs.py review
"""

from __future__ import annotations

import argparse
import json
import math
import subprocess
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

from gym_tracker import append_block, utc_now_iso

ROOT = Path(__file__).resolve().parent.parent
CARDS_PATH = ROOT / "ledger" / "fsrs_cards.jsonl"

# Default FSRS-inspired DSR parameters (calibrated for 90% target retention)
TARGET_RETENTION = 0.90
INIT_STABILITY = {1: 0.4, 2: 1.2, 3: 3.0, 4: 7.5}  # Again, Hard, Good, Easy (days)
INIT_DIFFICULTY = {1: 7.2, 2: 6.0, 3: 4.8, 4: 3.2}


def now_utc() -> datetime:
    return datetime.now(timezone.utc)


def load_cards() -> list[dict]:
    if not CARDS_PATH.exists():
        return []
    return [json.loads(ln) for ln in CARDS_PATH.read_text(encoding="utf-8").splitlines() if ln.strip()]


def save_cards(cards: list[dict]) -> None:
    CARDS_PATH.parent.mkdir(parents=True, exist_ok=True)
    with CARDS_PATH.open("w", encoding="utf-8") as f:
        for c in cards:
            f.write(json.dumps(c, sort_keys=True) + "\n")


def retrievability(elapsed_days: float, stability: float) -> float:
    if stability <= 0:
        return 0.0
    return (1.0 + elapsed_days / (9.0 * stability)) ** (-1.0)


def next_interval_days(stability: float, target_r: float = TARGET_RETENTION) -> float:
    # Solve (1 + t / (9*S))^-1 = R  =>  t = 9 * S * (1/R - 1)
    return max(1.0, round(9.0 * stability * (1.0 / target_r - 1.0), 2))


def update_dsr(card: dict, rating: int, elapsed_days: float) -> dict:
    """Rating: 1=Again, 2=Hard, 3=Good, 4=Easy."""
    reps = card.get("reps", 0)
    d = float(card.get("difficulty", 5.0))
    s = float(card.get("stability", 0.0))
    streak = int(card.get("criterion_streak", 0))

    if reps == 0:
        d = INIT_DIFFICULTY[rating]
        s = INIT_STABILITY[rating]
    else:
        r = retrievability(elapsed_days, s)
        # Difficulty update (clamped 1..10)
        d = max(1.0, min(10.0, d - 0.65 * (rating - 3)))
        if rating == 1:
            # Lapse: stability drops sharply, criterion streak resets
            s = max(0.4, round(s * 0.25, 2))
        else:
            # Recall gain scales with difficulty, current stability, and desirable difficulty (1 - R)
            hard_pen = 0.8 if rating == 2 else (1.3 if rating == 4 else 1.0)
            gain = math.exp(0.18 * (11.0 - d)) * (s ** -0.15) * (math.exp(0.9 * (1.0 - r)) - 1.0 + 0.35)
            s = round(s * (1.0 + gain * hard_pen), 2)

    if rating >= 3:
        streak += 1
    else:
        streak = 0

    ivl = 0.01 if rating == 1 else next_interval_days(s)
    due_dt = now_utc() + timedelta(days=ivl)

    card["reps"] = reps + 1
    card["difficulty"] = round(d, 2)
    card["stability"] = round(s, 2)
    card["criterion_streak"] = streak
    card["mastered"] = streak >= 3 and s >= 21.0
    card["last_review_utc"] = utc_now_iso()
    card["due_utc"] = due_dt.strftime("%Y-%m-%dT%H:%M:%SZ")
    return card


def cmd_add(args: argparse.Namespace) -> None:
    cards = load_cards()
    card = {
        "id": len(cards) + 1,
        "course": args.course,
        "front": args.front,
        "back": args.back,
        "tag": args.tag or args.course.lower(),
        "created_utc": utc_now_iso(),
        "due_utc": utc_now_iso(),
        "last_review_utc": "",
        "reps": 0,
        "difficulty": 5.0,
        "stability": 0.0,
        "criterion_streak": 0,
        "mastered": False,
    }
    cards.append(card)
    save_cards(cards)
    print(f"[FSRS] Added Card #{card['id']} [{card['course']}]: {card['front'][:60]}")


def cmd_due(_args: argparse.Namespace) -> None:
    cards = load_cards()
    now_iso = utc_now_iso()
    due = [c for c in cards if c.get("due_utc", "") <= now_iso]
    mastered = sum(1 for c in cards if c.get("mastered"))
    print(f"[FSRS STATUS] Total: {len(cards)} | Due Now: {len(due)} | Mastered (3x Criterion & S>=21d): {mastered}")
    for c in due[:15]:
        print(f"  #{c['id']:03d} [{c['course']}] D={c['difficulty']} S={c['stability']}d Streak={c['criterion_streak']}/3 | {c['front'][:65]}")


def cmd_review(_args: argparse.Namespace) -> None:
    cards = load_cards()
    now_iso = utc_now_iso()
    due_indices = [i for i, c in enumerate(cards) if c.get("due_utc", "") <= now_iso]
    if not due_indices:
        print("[FSRS] Zero cards due right now. Queue clear!")
        return

    print(f"\n[GYM FSRS MORNING QUEUE] {len(due_indices)} card(s) due. Ratings: 1=Again 2=Hard 3=Good 4=Easy (q=quit)\n")
    start_ts = time.time()
    reviewed_courses: list[str] = []

    for idx in due_indices:
        c = cards[idx]
        print(f"--- Card #{c['id']} [{c['course']}] (D={c['difficulty']} S={c['stability']}d Streak={c['criterion_streak']}/3) ---")
        print(f"Q: {c['front']}")
        inp = input("[Press Enter to reveal answer, or 'q' to stop] ").strip().lower()
        if inp == "q":
            break
        print(f"A: {c['back']}\n")
        rating_str = input("Rate (1=Again, 2=Hard, 3=Good, 4=Easy): ").strip()
        if rating_str not in {"1", "2", "3", "4"}:
            print("Skipping invalid rating.\n")
            continue
        rating = int(rating_str)
        elapsed = 0.0
        if c.get("last_review_utc"):
            last_dt = datetime.strptime(c["last_review_utc"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
            elapsed = max(0.0, (now_utc() - last_dt).total_seconds() / 86400.0)
        cards[idx] = update_dsr(c, rating, elapsed)
        reviewed_courses.append(c["course"])
        print(f"  -> Next due: {cards[idx]['due_utc']} | S={cards[idx]['stability']}d | Mastered={cards[idx]['mastered']}\n")

    reviewed = len(reviewed_courses)
    if reviewed > 0:
        save_cards(cards)
        dur_min = max((time.time() - start_ts) / 60.0, 0.2)
        course_counts: dict[str, int] = {}
        for c_code in reviewed_courses:
            course_counts[c_code] = course_counts.get(c_code, 0) + 1
        primary_course = max(course_counts, key=course_counts.get)
        breakdown = ", ".join(f"{k}:{v}" for k, v in sorted(course_counts.items()))
        blk = append_block(
            course=primary_course,
            zone="B",
            duration_min=dur_min,
            keystrokes=reviewed * 4,
            artifact=f"FSRS SRS Review ({reviewed} cards)",
            xp=reviewed * 5,
            note=f"FSRS DSR review ({breakdown}) at 90% target retention.",
            mode="fsrs_review",
        )
        print(f"[FSRS] Sealed Block #{blk['index']} [{primary_course}] -> {blk['block_hash'][:16]}...")
        subprocess.run([sys.executable, str(ROOT / "scripts" / "verify_chain.py")], check=True)
        subprocess.run([sys.executable, str(ROOT / "scripts" / "build_dashboard.py")], check=True)


def main() -> None:
    parser = argparse.ArgumentParser(description="GYM FSRS DSR Spaced-Repetition Engine")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_add = sub.add_parser("add", help="Add an atomic FSRS card")
    p_add.add_argument("--course", required=True)
    p_add.add_argument("--front", required=True)
    p_add.add_argument("--back", required=True)
    p_add.add_argument("--tag", default="")

    sub.add_parser("due", help="Show due cards and mastery stats")
    sub.add_parser("review", help="Run interactive FSRS review and seal SHA-256 block")

    args = parser.parse_args()
    if args.cmd == "add":
        cmd_add(args)
    elif args.cmd == "due":
        cmd_due(args)
    elif args.cmd == "review":
        cmd_review(args)


if __name__ == "__main__":
    main()
