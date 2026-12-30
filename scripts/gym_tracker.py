#!/usr/bin/env python3
"""
Session log for the study program (`ledger/chain.jsonl`).

Each line is one logged event: a study session, a card review, a score, a note or a
closed-book sitting of a reading unit (`gym_reading.py`).
Every line stores the SHA-256 hash of the previous line, so a line cannot be edited
or removed later without `verify_chain.py` noticing. That makes the log tamper-evident.
It does not make it true: a session logged with `log` is a typed-in number, and is
labelled `self_reported` for that reason.

Nothing here records keystrokes, file contents or clipboard data.

Usage:
  python3 scripts/gym_tracker.py init
  python3 scripts/gym_tracker.py log   --course CLD-502 --minutes 120 --artifact "Lab L01"
  python3 scripts/gym_tracker.py live  --course ALG-601 --artifact "Timed set 3"
  python3 scripts/gym_tracker.py score --course CLD-502 --score 46 --max 65 --source "Practice exam 1"
"""

from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

import gym_anchor

ROOT = Path(__file__).resolve().parent.parent
LEDGER_PATH = ROOT / "ledger" / "chain.jsonl"
PROGRAM_PATH = ROOT / "program.json"
GENESIS_PREV_HASH = "0" * 64

BLOCKS = ("deep", "practice", "lab", "exam")
EVIDENCE = ("traced", "timed", "self_reported")
KINDS = ("study", "review", "score", "note", "mastery", "genesis")


def load_program() -> dict:
    return json.loads(PROGRAM_PATH.read_text(encoding="utf-8"))


def course_codes() -> set[str]:
    return {c["code"] for c in load_program()["courses"]}


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def canonical_hash(payload: dict) -> str:
    body = {k: v for k, v in payload.items() if k != "block_hash"}
    encoded = json.dumps(body, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(encoded).hexdigest()


def read_chain() -> list[dict]:
    if not LEDGER_PATH.exists():
        return []
    return [json.loads(ln) for ln in LEDGER_PATH.read_text(encoding="utf-8").splitlines() if ln.strip()]


def git_head_sha() -> str:
    try:
        out = subprocess.check_output(["git", "rev-parse", "--short=12", "HEAD"], cwd=ROOT, stderr=subprocess.DEVNULL)
        return out.decode().strip()
    except Exception:
        return "uncommitted"


def append_block(
    *,
    course: str,
    kind: str,
    evidence: str,
    duration_min: float,
    artifact: str,
    block: str = "practice",
    note: str = "",
    extra: dict | None = None,
    beacon: dict | None = None,
) -> dict:
    """Append one event to the session log and return it.

    `beacon` is the public random value fetched when the session started. It goes inside
    the hashed line, so the line cannot have been written before that value existed. After
    the line is written its hash is sent to two timestamp authorities; their signed replies
    are stored in `ledger/anchors/`. A timed or traced session that ends up without both
    is counted as self-reported.
    """
    if kind != "genesis" and course not in course_codes():
        raise ValueError(f"Unknown course '{course}'. Valid: {sorted(course_codes())}")
    if kind not in KINDS:
        raise ValueError(f"Unknown kind '{kind}'")
    if kind != "genesis" and evidence not in EVIDENCE:
        raise ValueError(f"Unknown evidence label '{evidence}'")
    if duration_min < 0:
        raise ValueError("duration_min cannot be negative")

    # A timed or traced session must carry the value fetched when it started. If that fetch failed, a value
    # fetched now would sit at the end of the session and contradict the claimed start, so the line goes without.
    if beacon is None and not (kind in ("study", "mastery") and evidence in ("timed", "traced")):
        beacon = gym_anchor.beacon()

    LEDGER_PATH.parent.mkdir(parents=True, exist_ok=True)
    chain = read_chain()
    entry = {
        "index": len(chain),
        "timestamp_utc": utc_now_iso(),
        "prev_hash": chain[-1]["block_hash"] if chain else GENESIS_PREV_HASH,
        "course": course,
        "kind": kind,
        "evidence": evidence,
        "block": block,
        "duration_min": round(float(duration_min), 2),
        "artifact": artifact,
        "note": note,
        "git_head": git_head_sha(),
        "beacon": beacon,
    }
    if extra:
        entry.update(extra)
    entry["block_hash"] = canonical_hash(entry)
    with LEDGER_PATH.open("a", encoding="utf-8") as f:
        f.write(json.dumps(entry, sort_keys=True) + "\n")
    if LEDGER_PATH == ROOT / "ledger" / "chain.jsonl":
        stamped = gym_anchor.stamp(entry["block_hash"], f"chain_{entry['index']:06d}")
        if gym_anchor.enabled():
            print(f"Outside timestamp: {', '.join(stamped) if stamped else 'none (offline); run `make anchor` within ten minutes, or the line is counted as self-reported'}.")
    return entry


def rebuild_outputs() -> None:
    subprocess.run([sys.executable, str(ROOT / "scripts" / "verify_chain.py")], check=True)
    subprocess.run([sys.executable, str(ROOT / "scripts" / "build_dashboard.py")], check=True)


def cmd_init(_args: argparse.Namespace) -> None:
    if read_chain():
        print(f"Session log already exists at {LEDGER_PATH} ({len(read_chain())} lines).")
        return
    blk = append_block(course="GENESIS", kind="genesis", evidence="none", duration_min=0.0, artifact=f"{load_program()['name']} study record opened")
    print(f"Created the session log. First hash: {blk['block_hash']}")


def cmd_log(args: argparse.Namespace) -> None:
    blk = append_block(
        course=args.course, kind="study", evidence="self_reported", duration_min=args.minutes,
        artifact=args.artifact, block=args.block, note=args.note,
    )
    print(f"Logged #{blk['index']} {blk['course']} {blk['duration_min']} min (self-reported).")
    rebuild_outputs()


def cmd_live(args: argparse.Namespace) -> None:
    """Time a session from start to Ctrl+C. The tool measures the duration; nothing else is recorded."""
    print(f"Timing {args.course}: {args.artifact}. Press Ctrl+C to stop and log.")
    start_beacon = gym_anchor.beacon()
    start = time.time()
    try:
        while True:
            time.sleep(30)
            print(f"  {(time.time() - start) / 60.0:5.1f} min", end="\r", flush=True)
    except KeyboardInterrupt:
        print()
    minutes = max((time.time() - start) / 60.0, 0.1)
    blk = append_block(
        course=args.course, kind="study", evidence="timed", duration_min=minutes,
        artifact=args.artifact, block=args.block, note=args.note, beacon=start_beacon,
    )
    print(f"Logged #{blk['index']} {blk['course']} {blk['duration_min']} min (timed).")
    rebuild_outputs()


def cmd_score(args: argparse.Namespace) -> None:
    if args.max <= 0 or args.score < 0 or args.score > args.max:
        raise SystemExit("score must be between 0 and max, and max must be positive")
    blk = append_block(
        course=args.course, kind="score", evidence="self_reported", duration_min=args.minutes,
        artifact=args.source, block="exam", note=args.note,
        extra={"score": args.score, "max_score": args.max, "timed": bool(args.timed)},
    )
    pct = 100.0 * args.score / args.max
    print(f"Logged #{blk['index']} {blk['course']} score {args.score:g}/{args.max:g} ({pct:.0f}%) from {args.source}.")
    rebuild_outputs()


def main() -> None:
    parser = argparse.ArgumentParser(description="Session log for the study program")
    sub = parser.add_subparsers(dest="cmd", required=True)
    sub.add_parser("init", help="Create the session log")

    p_log = sub.add_parser("log", help="Log a finished session by hand (self-reported)")
    p_live = sub.add_parser("live", help="Time a session until Ctrl+C (timed)")
    for p in (p_log, p_live):
        p.add_argument("--course", required=True, help="Course code, for example CLD-502")
        p.add_argument("--artifact", required=True, help="What was worked on")
        p.add_argument("--block", default="practice", choices=BLOCKS, help="deep = demanding new material")
        p.add_argument("--note", default="")
    p_log.add_argument("--minutes", type=float, required=True)

    p_score = sub.add_parser("score", help="Log a mock-exam or practice score")
    p_score.add_argument("--course", required=True)
    p_score.add_argument("--score", type=float, required=True)
    p_score.add_argument("--max", type=float, required=True)
    p_score.add_argument("--source", required=True, help="Which paper or problem set")
    p_score.add_argument("--minutes", type=float, default=0.0, help="Time taken, if it was not logged separately")
    p_score.add_argument("--timed", action="store_true", help="Taken under exam timing, closed book")
    p_score.add_argument("--note", default="")

    args = parser.parse_args()
    {"init": cmd_init, "log": cmd_log, "live": cmd_live, "score": cmd_score}[args.cmd](args)


if __name__ == "__main__":
    main()
