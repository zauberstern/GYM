#!/usr/bin/env python3
"""
Session log verifier.

Walks `ledger/chain.jsonl` from the first line and checks:
  1. line numbers run 0, 1, 2, ...
  2. each line stores the hash of the line before it
  3. each line's own SHA-256 matches its contents
  4. timestamps never go backwards
  5. every referenced work trace exists and hashes to the recorded Merkle root
  6. every referenced edit replay is intact, rebuilds each state it records, and ends in
     the hash, counts and start value its log line states

Passing means the log has not been edited since it was written. It says nothing about
whether the logged sessions happened.
"""

from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LEDGER_PATH = ROOT / "ledger" / "chain.jsonl"
GENESIS_PREV_HASH = "0" * 64


def canonical_hash(payload: dict) -> str:
    body = {k: v for k, v in payload.items() if k != "block_hash"}
    encoded = json.dumps(body, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(encoded).hexdigest()


def merkle_root(hashes: list[str]) -> str:
    if not hashes:
        return "0" * 64
    layer = list(hashes)
    while len(layer) > 1:
        if len(layer) % 2 == 1:
            layer.append(layer[-1])
        layer = [
            hashlib.sha256((layer[i] + layer[i + 1]).encode("utf-8")).hexdigest()
            for i in range(0, len(layer), 2)
        ]
    return layer[0]


def verify_trace(trace_rel: str, expected_merkle_prefix: str) -> tuple[bool, str]:
    p = ROOT / trace_rel
    if not p.exists():
        return False, f"Missing trace file: {trace_rel}"
    tick_hashes = []
    for i, raw in enumerate(ln.strip() for ln in p.read_text(encoding="utf-8").splitlines() if ln.strip()):
        entry = json.loads(raw)
        body = {k: v for k, v in entry.items() if k != "tick_hash"}
        recomputed = hashlib.sha256(json.dumps(body, sort_keys=True, separators=(",", ":")).encode("utf-8")).hexdigest()
        if entry.get("tick_hash") != recomputed:
            return False, f"Tampered tick #{i} in {trace_rel}"
        tick_hashes.append(recomputed)
    root_hash = merkle_root(tick_hashes)
    if len(expected_merkle_prefix) < 16 or not root_hash.startswith(expected_merkle_prefix):
        return False, f"Merkle root mismatch in {trace_rel}: expected {expected_merkle_prefix}..., got {root_hash[:16]}..."
    return True, f"{len(tick_hashes)} ticks verified"


def verify() -> tuple[bool, str]:
    if not LEDGER_PATH.exists():
        return False, f"Session log not found: {LEDGER_PATH}"

    lines = [ln.strip() for ln in LEDGER_PATH.read_text(encoding="utf-8").splitlines() if ln.strip()]
    if not lines:
        return False, "Session log is empty."

    prev_hash = GENESIS_PREV_HASH
    prev_ts = ""
    traces_verified = 0
    replays_verified = 0

    for expected_idx, raw in enumerate(lines):
        blk = json.loads(raw)
        if blk.get("index") != expected_idx:
            return False, f"Index mismatch at line {expected_idx}: got {blk.get('index')}"
        if blk.get("prev_hash") != prev_hash:
            return False, f"Broken hash link at line #{expected_idx}"
        recomputed = canonical_hash(blk)
        if blk.get("block_hash") != recomputed:
            return False, f"Tampered payload at line #{expected_idx}: expected {recomputed}, got {blk.get('block_hash')}"
        ts = blk.get("timestamp_utc", "")
        if prev_ts and ts < prev_ts:
            return False, f"Non-monotonic timestamp at line #{expected_idx}: {ts} < {prev_ts}"
        if blk.get("evidence") == "traced" and not (blk.get("trace") and blk.get("merkle")):
            return False, f"Line #{expected_idx}: labelled traced but names no work trace"
        if blk.get("trace") and blk.get("merkle"):
            ok_t, msg_t = verify_trace(blk["trace"], blk["merkle"])
            if not ok_t:
                return False, f"Line #{expected_idx}: {msg_t}"
            traces_verified += 1
        if "replay" in blk:
            import gym_replay
            ok_r, msg_r = gym_replay.verify_against_line(blk, ROOT)
            if not ok_r:
                return False, f"Line #{expected_idx}: {msg_r}"
            replays_verified += 1
        prev_hash = blk["block_hash"]
        prev_ts = ts

    replays = f", {replays_verified} edit replay(s)" if replays_verified else ""
    return True, f"{len(lines)} line(s) and {traces_verified} trace(s){replays} intact. Latest hash: {prev_hash}"


if __name__ == "__main__":
    ok, msg = verify()
    print(f"[session log] {msg}")
    sys.exit(0 if ok else 1)
