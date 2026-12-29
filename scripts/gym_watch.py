#!/usr/bin/env python3
"""
Work-session tracer (`scripts/gym_watch.py`).

While you work, this samples the watched files every 30 seconds and records their total
size, line count and a SHA-256 of their state into `ledger/sessions/<id>.jsonl`. When you
stop it, the hash of the whole trace (a Merkle root) goes into the session log, so the
trace cannot be swapped afterwards.

What a trace shows: the files grew gradually over the stated time.
What it does not show: who typed, or where the text came from. A single 30-second jump
of more than 2,500 bytes is counted as a flag for review; it is not proof of anything.

With `--replay` the session also keeps an edit replay: every change to the text of the
watched files, in order, so a reader can play back how the work was written. Only the
files named with `--watch` are read. See `scripts/gym_replay.py` for what that adds and
what it still does not show.

Usage:
  python3 scripts/gym_watch.py --course DBS-701 --artifact "WAL CRC32C" --watch path/to/file.rs
  python3 scripts/gym_watch.py --replay --course DBS-701 --artifact "WAL CRC32C" --watch path/to/file.rs
"""

from __future__ import annotations

import argparse
import hashlib
import json
import signal
import time
from datetime import datetime, timezone
from pathlib import Path

from gym_tracker import BLOCKS, append_block, rebuild_outputs, utc_now_iso

ROOT = Path(__file__).resolve().parent.parent
SESSIONS_DIR = ROOT / "ledger" / "sessions"
PASTE_BURST_THRESHOLD_BYTES = 2500


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def merkle_root(hashes: list[str]) -> str:
    if not hashes:
        return "0" * 64
    layer = list(hashes)
    while len(layer) > 1:
        if len(layer) % 2 == 1:
            layer.append(layer[-1])
        next_layer = []
        for i in range(0, len(layer), 2):
            combined = (layer[i] + layer[i + 1]).encode("utf-8")
            next_layer.append(hashlib.sha256(combined).hexdigest())
        layer = next_layer
    return layer[0]


IGNORED_PARTS = {".git", "__pycache__", ".venv", "node_modules", ".DS_Store"}


def snapshot_targets(paths: list[Path]) -> dict:
    total_bytes = 0
    total_lines = 0
    file_hashes = {}
    for p in paths:
        if p.is_file() and p.name not in IGNORED_PARTS:
            raw = p.read_bytes()
            total_bytes += len(raw)
            total_lines += raw.count(b"\n") + (1 if raw and not raw.endswith(b"\n") else 0)
            file_hashes[str(p)] = sha256_bytes(raw)
        elif p.is_dir():
            for child in sorted(p.rglob("*")):
                if child.is_file() and not (IGNORED_PARTS & set(child.parts)):
                    raw = child.read_bytes()
                    total_bytes += len(raw)
                    total_lines += raw.count(b"\n")
                    file_hashes[str(child)] = sha256_bytes(raw)
    combined_hash = sha256_bytes(json.dumps(file_hashes, sort_keys=True).encode("utf-8"))
    return {
        "total_bytes": total_bytes,
        "total_lines": total_lines,
        "file_count": len(file_hashes),
        "state_sha256": combined_hash,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Trace a work session by sampling file growth")
    parser.add_argument("--course", required=True, help="Course code (e.g., CLD-502, DBS-701, SYS-601)")
    parser.add_argument("--block", default="practice", choices=BLOCKS, help="deep = demanding new material")
    parser.add_argument("--artifact", required=True, help="Assignment / homework / lab title")
    parser.add_argument("--watch", nargs="+", required=True, help="File(s) or directory to watch")
    parser.add_argument("--interval", type=int, default=30, help="Snapshot interval in seconds (default: 30)")
    parser.add_argument("--note", default="")
    parser.add_argument("--replay", action="store_true", help="Also keep a replayable history of every edit to the watched files")
    parser.add_argument("--replay-interval", type=float, default=2.0, help="Seconds between reads of the watched files for the replay (default: 2)")
    parser.add_argument("--checkpoint-every", type=float, default=10.0, help="Minutes between outside timestamps inside a replay (default: 10)")
    args = parser.parse_args()
    if args.interval < 1 or args.replay_interval < 0.2 or args.checkpoint_every < 1:
        parser.error("--interval must be at least 1 s, --replay-interval at least 0.2 s and --checkpoint-every at least 1 min")

    watch_paths = [Path(w).resolve() for w in args.watch]
    SESSIONS_DIR.mkdir(parents=True, exist_ok=True)
    session_id = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ") + f"_{args.course}"
    trace_path = SESSIONS_DIR / f"{session_id}.jsonl"

    print(f"\nTracing session {session_id}")
    print(f"Watching: {', '.join(str(p) for p in watch_paths)} (every {args.interval}s)")
    print("Work normally in your editor. Press Ctrl+C when finished.\n")

    import gym_anchor
    start_beacon = gym_anchor.beacon()
    start_ts = time.time()
    recorder = None
    if args.replay:
        import gym_replay
        recorder = gym_replay.Recorder(
            SESSIONS_DIR / f"{session_id}{gym_replay.SUFFIX}", watch_paths, session_id, args.course, start_beacon,
            interval_ms=int(args.replay_interval * 1000), checkpoint_ms=int(args.checkpoint_every * 60000),
        )
        print(f"Recording an edit replay of {len(recorder.text)} text file(s). Turn on autosave in your editor so the replay is fine-grained.\n")
    prev = snapshot_targets(watch_paths)
    tick = 0
    tick_hashes: list[str] = []
    pos_bytes = 0
    neg_bytes = 0
    max_burst = 0
    paste_flags = 0

    def record_tick(curr: dict, delta_b: int, delta_l: int) -> None:
        nonlocal tick
        entry = {
            "tick": tick,
            "timestamp_utc": utc_now_iso(),
            "total_bytes": curr["total_bytes"],
            "total_lines": curr["total_lines"],
            "delta_bytes": delta_b,
            "delta_lines": delta_l,
            "state_sha256": curr["state_sha256"],
        }
        h = sha256_bytes(json.dumps(entry, sort_keys=True, separators=(",", ":")).encode("utf-8"))
        entry["tick_hash"] = h
        tick_hashes.append(h)
        with trace_path.open("a", encoding="utf-8") as f:
            f.write(json.dumps(entry, sort_keys=True) + "\n")
        tick += 1

    record_tick(prev, 0, 0)

    # Ctrl+C sets a flag, so a stop never lands in the middle of writing an event. A second Ctrl+C breaks out
    # of whatever is running (a slow checkpoint, say); the session is still closed and logged below.
    stopping = False

    def on_interrupt(_signum, _frame) -> None:
        nonlocal stopping
        if stopping:
            raise KeyboardInterrupt
        stopping = True

    previous_handler = signal.signal(signal.SIGINT, on_interrupt)
    # Waiting uses the monotonic clock, so an adjusted system clock cannot stall the loop.
    mono = time.monotonic
    next_tick = mono() + args.interval
    next_checkpoint = mono() + args.checkpoint_every * 60.0
    step = args.replay_interval if recorder else args.interval
    replay_error = ""
    try:
        while not stopping:
            wake = mono() + step
            while not stopping and mono() < wake:
                time.sleep(min(0.25, max(wake - mono(), 0.01)))
            if stopping:
                break
            if recorder and not replay_error:
                try:
                    recorder.poll()
                    if mono() >= next_checkpoint:
                        mark = recorder.checkpoint()
                        print(f"  checkpoint | outside timestamp: {', '.join(mark['tokens']) or 'none (offline)'}")
                        next_checkpoint = mono() + args.checkpoint_every * 60.0
                except Exception as ex:   # the replay is extra; a fault in it must not cost the session
                    replay_error = f"{type(ex).__name__}: {ex}"
                    print(f"  edit replay stopped: {replay_error}")
            if mono() < next_tick:
                continue
            next_tick = max(next_tick + args.interval, mono())   # after a suspend, one tick, not a burst of them
            curr = snapshot_targets(watch_paths)
            delta_b = curr["total_bytes"] - prev["total_bytes"]
            delta_l = curr["total_lines"] - prev["total_lines"]
            if delta_b > 0:
                pos_bytes += delta_b
                max_burst = max(max_burst, delta_b)
                if delta_b > PASTE_BURST_THRESHOLD_BYTES:
                    paste_flags += 1
            elif delta_b < 0:
                neg_bytes += abs(delta_b)
            record_tick(curr, delta_b, delta_l)
            elapsed_m = (time.time() - start_ts) / 60.0
            print(
                f"  tick={tick-1:03d} | {elapsed_m:5.1f}m | bytes={curr['total_bytes']:6d} ({delta_b:+5d}) "
                f"| lines={curr['total_lines']:4d} ({delta_l:+4d}) | flags={paste_flags}"
            )
            prev = curr
    except KeyboardInterrupt:
        pass
    finally:
        signal.signal(signal.SIGINT, previous_handler)
    print("\nStopping and logging the session.")

    duration_min = max((time.time() - start_ts) / 60.0, 0.1)
    m_root = merkle_root(tick_hashes)
    revision_ratio = round(neg_bytes / max(pos_bytes, 1), 3)
    replay_ref = None
    if recorder and not replay_error:
        try:
            replay_ref = {"file": f"ledger/sessions/{session_id}{gym_replay.SUFFIX}", **recorder.close()}
        except Exception as ex:
            replay_error = f"{type(ex).__name__}: {ex}"
    if replay_error:
        # The file stays on disk for inspection but the session log does not name it, so it proves nothing.
        print(f"The edit replay could not be completed ({replay_error}). The session is logged without it.")
        args.note = (args.note + " " if args.note else "") + "edit replay incomplete"

    blk = append_block(
        course=args.course,
        kind="study",
        evidence="traced", beacon=start_beacon,
        duration_min=duration_min,
        artifact=args.artifact,
        block=args.block,
        note=args.note,
        extra={
            "trace": f"ledger/sessions/{session_id}.jsonl",
            "merkle": m_root,
            "ticks": len(tick_hashes),
            "bytes_added": pos_bytes,
            "bytes_removed": neg_bytes,
            "revision_ratio": revision_ratio,
            "max_jump_bytes": max_burst,
            "review_flags": paste_flags,
            **({"replay": replay_ref} if replay_ref else {}),
        },
    )
    print(f"Logged #{blk['index']} {blk['course']} {blk['duration_min']} min (traced, {len(tick_hashes)} samples).")
    print(f"Added {pos_bytes} B, removed {neg_bytes} B, largest single jump {max_burst} B, flags for review: {paste_flags}")
    if replay_ref:
        print(f"Edit replay: {replay_ref['edits']} edits, {replay_ref['chars_in']} characters written, {replay_ref['chars_out']} removed, "
              f"{replay_ref['large_inserts']} marked for review, {replay_ref['checkpoints']} checkpoint(s).")
        print(f"Look at it: python3 scripts/gym_replay.py stats {session_id}")
    rebuild_outputs()


if __name__ == "__main__":
    main()
