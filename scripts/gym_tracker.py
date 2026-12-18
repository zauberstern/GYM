#!/usr/bin/env python3
"""
GYM (ZITP Neo-University) — Cryptographic Proof-of-Work & Keystroke Telemetry Recorder.

Privacy-First Design:
  - NEVER records raw characters, passwords, or private text.
  - Records ONLY quantitative telemetry: keystroke count, cadence (WPM),
    session duration, Zone A/B classification, git diff stats, XP, and artifacts.
  - Chains every session into an append-only SHA-256 hash ledger (`ledger/chain.jsonl`)
    so any observer on GitHub can mathematically verify progressive mastery over time.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
import termios
import time
import tty
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LEDGER_PATH = ROOT / "ledger" / "chain.jsonl"
GENESIS_PREV_HASH = "0" * 64

VALID_COURSES = {
    "SYS-601", "ALG-601", "CLD-502", "GER-402", "DBS-701",
    "MUS-101", "FIN-501", "FIN-501b", "SIL-701", "THY-801",
    "QNT-801", "PHD-901", "GENESIS",
}


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def canonical_hash(payload: dict) -> str:
    body = {k: v for k, v in payload.items() if k != "block_hash"}
    encoded = json.dumps(body, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(encoded).hexdigest()


def read_chain() -> list[dict]:
    if not LEDGER_PATH.exists():
        return []
    blocks = []
    with LEDGER_PATH.open("r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                blocks.append(json.loads(line))
    return blocks


def git_head_sha() -> str:
    try:
        out = subprocess.check_output(
            ["git", "rev-parse", "--short=12", "HEAD"],
            cwd=ROOT,
            stderr=subprocess.DEVNULL,
        )
        return out.decode().strip()
    except Exception:
        return "uncommitted"


def git_diff_stats() -> tuple[int, int]:
    try:
        out = subprocess.check_output(
            ["git", "diff", "--numstat"],
            cwd=ROOT,
            stderr=subprocess.DEVNULL,
        ).decode()
        added, deleted = 0, 0
        for line in out.splitlines():
            parts = line.split("\t")
            if len(parts) >= 2 and parts[0].isdigit() and parts[1].isdigit():
                added += int(parts[0])
                deleted += int(parts[1])
        return added, deleted
    except Exception:
        return 0, 0


def append_block(
    *,
    course: str,
    zone: str,
    duration_min: float,
    keystrokes: int,
    artifact: str,
    xp: int,
    note: str,
    mode: str = "cli",
) -> dict:
    if course not in VALID_COURSES:
        raise ValueError(f"Unknown course '{course}'. Valid: {sorted(VALID_COURSES)}")

    LEDGER_PATH.parent.mkdir(parents=True, exist_ok=True)
    chain = read_chain()
    index = len(chain)
    prev_hash = chain[-1]["block_hash"] if chain else GENESIS_PREV_HASH
    lines_added, lines_deleted = git_diff_stats()
    cadence_wpm = round((keystrokes / 5.0) / max(duration_min, 0.1), 1) if keystrokes > 0 else 0.0

    block = {
        "index": index,
        "timestamp_utc": utc_now_iso(),
        "prev_hash": prev_hash,
        "course": course,
        "zone": zone,
        "mode": mode,
        "duration_min": round(duration_min, 2),
        "keystrokes": int(keystrokes),
        "cadence_wpm": cadence_wpm,
        "git_head": git_head_sha(),
        "lines_added": lines_added,
        "lines_deleted": lines_deleted,
        "artifact": artifact,
        "xp": int(xp),
        "note": note,
    }
    block["block_hash"] = canonical_hash(block)

    with LEDGER_PATH.open("a", encoding="utf-8") as f:
        f.write(json.dumps(block, sort_keys=True) + "\n")
    return block


def cmd_init(_args: argparse.Namespace) -> None:
    if LEDGER_PATH.exists() and read_chain():
        print(f"Ledger already initialized at {LEDGER_PATH} ({len(read_chain())} blocks).")
        return
    blk = append_block(
        course="GENESIS",
        zone="INIT",
        duration_min=0.0,
        keystrokes=0,
        artifact="ZITP Neo-University GYM Genesis",
        xp=0,
        note="Genesis block anchoring the cryptographic breadcrumb trail for GYM (ZITP).",
        mode="genesis",
    )
    print(f"Minted Genesis Block #0 -> {blk['block_hash']}")


def cmd_log(args: argparse.Namespace) -> None:
    blk = append_block(
        course=args.course,
        zone=args.zone,
        duration_min=args.minutes,
        keystrokes=args.keystrokes,
        artifact=args.artifact,
        xp=args.xp,
        note=args.note,
        mode="log",
    )
    print(f"Sealed Block #{blk['index']} [{blk['course']}] -> {blk['block_hash'][:16]}...")
    subprocess.run([sys.executable, str(ROOT / "scripts" / "verify_chain.py")], check=True)
    subprocess.run([sys.executable, str(ROOT / "scripts" / "build_dashboard.py")], check=True)


def cmd_live(args: argparse.Namespace) -> None:
    """Privacy-safe live terminal keystroke cadence & duration tracker (never stores characters)."""
    print(f"\n[GYM LIVE TELEMETRY] Course: {args.course} | Zone: {args.zone} | Artifact: {args.artifact}")
    print("Privacy Mode: Counting keystroke timestamps ONLY (zero plaintext stored).")
    print("Type/drill freely or press Ctrl+D to seal cryptographic block...\n")

    fd = sys.stdin.fileno()
    old_settings = termios.tcgetattr(fd)
    start_ts = time.time()
    keystrokes = 0
    try:
        tty.setraw(fd)
        while True:
            ch = sys.stdin.read(1)
            if not ch or ord(ch) == 4:  # Ctrl+D
                break
            keystrokes += 1
            elapsed_m = max((time.time() - start_ts) / 60.0, 0.01)
            wpm = (keystrokes / 5.0) / elapsed_m
            sys.stdout.write(f"\r  Keystrokes: {keystrokes:6d} | Elapsed: {elapsed_m:5.1f}m | Cadence: {wpm:5.1f} WPM  ")
            sys.stdout.flush()
    finally:
        termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)
        print("\n")

    duration_min = max((time.time() - start_ts) / 60.0, 0.1)
    blk = append_block(
        course=args.course,
        zone=args.zone,
        duration_min=duration_min,
        keystrokes=keystrokes,
        artifact=args.artifact,
        xp=args.xp,
        note=args.note,
        mode="live_keystroke",
    )
    print(f"Sealed LIVE Block #{blk['index']} -> {blk['block_hash']}")
    subprocess.run([sys.executable, str(ROOT / "scripts" / "verify_chain.py")], check=True)
    subprocess.run([sys.executable, str(ROOT / "scripts" / "build_dashboard.py")], check=True)


def main() -> None:
    parser = argparse.ArgumentParser(description="GYM Cryptographic Mastery & Keystroke Telemetry")
    sub = parser.add_subparsers(dest="cmd", required=True)

    sub.add_parser("init", help="Mint Genesis Block #0")

    p_log = sub.add_parser("log", help="Seal a completed study/coding session block")
    p_log.add_argument("--course", required=True, help="Course code (e.g., CLD-502, SYS-601, DBS-701)")
    p_log.add_argument("--zone", default="A", choices=["A", "B", "EXAM", "LAB"], help="Cognitive zone")
    p_log.add_argument("--minutes", type=float, required=True, help="Session duration in minutes")
    p_log.add_argument("--keystrokes", type=int, default=0, help="Verified keystrokes count")
    p_log.add_argument("--artifact", required=True, help="Shipped artifact / lab / exam name")
    p_log.add_argument("--xp", type=int, default=50, help="XP earned")
    p_log.add_argument("--note", default="", help="Concise session note / invariant learned")

    p_live = sub.add_parser("live", help="Run a live privacy-safe keystroke cadence session")
    p_live.add_argument("--course", required=True)
    p_live.add_argument("--zone", default="A", choices=["A", "B", "EXAM", "LAB"])
    p_live.add_argument("--artifact", required=True)
    p_live.add_argument("--xp", type=int, default=100)
    p_live.add_argument("--note", default="Live keystroke-verified session")

    args = parser.parse_args()
    if args.cmd == "init":
        cmd_init(args)
    elif args.cmd == "log":
        cmd_log(args)
    elif args.cmd == "live":
        cmd_live(args)


if __name__ == "__main__":
    main()
