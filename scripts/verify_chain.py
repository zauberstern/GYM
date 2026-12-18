#!/usr/bin/env python3
"""
GYM Independent Cryptographic Chain Verifier.

Walks `ledger/chain.jsonl` from Genesis Block #0 to HEAD and verifies:
  1. Sequential indexing (0, 1, 2, ...)
  2. Prev-hash linkage (block[i].prev_hash == block[i-1].block_hash)
  3. Exact SHA-256 integrity of every payload
  4. Monotonic non-decreasing UTC timestamps (anti-backdating)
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


def verify() -> tuple[bool, str]:
    if not LEDGER_PATH.exists():
        return False, f"Ledger not found: {LEDGER_PATH}"

    lines = [ln.strip() for ln in LEDGER_PATH.read_text(encoding="utf-8").splitlines() if ln.strip()]
    if not lines:
        return False, "Ledger is empty."

    prev_hash = GENESIS_PREV_HASH
    prev_ts = ""

    for expected_idx, raw in enumerate(lines):
        blk = json.loads(raw)
        if blk.get("index") != expected_idx:
            return False, f"Index mismatch at line {expected_idx}: got {blk.get('index')}"
        if blk.get("prev_hash") != prev_hash:
            return False, f"Broken hash link at Block #{expected_idx}"
        recomputed = canonical_hash(blk)
        if blk.get("block_hash") != recomputed:
            return False, f"Tampered payload at Block #{expected_idx}: expected {recomputed}, got {blk.get('block_hash')}"
        ts = blk.get("timestamp_utc", "")
        if prev_ts and ts < prev_ts:
            return False, f"Non-monotonic timestamp at Block #{expected_idx}: {ts} < {prev_ts}"
        prev_hash = blk["block_hash"]
        prev_ts = ts

    return True, f"VERIFIED {len(lines)} block(s) | HEAD SHA-256: {prev_hash}"


if __name__ == "__main__":
    ok, msg = verify()
    print(f"[GYM CHAIN AUDIT] {msg}")
    sys.exit(0 if ok else 1)
