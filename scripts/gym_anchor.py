#!/usr/bin/env python3
"""
Outside clocks for the ledger, so the student's own clock is never the only witness.

Two independent facts are attached to a ledger line:

  * a drand beacon round, fetched when a session starts and stored inside the line.
    The value did not exist before its round was published, so the line cannot be older.
  * RFC 3161 timestamp tokens for the line's hash, from two timestamp authorities, stored
    in `ledger/anchors/`. A token is the authority's signature over "this hash existed at
    time T", so the line cannot be newer than T.

Together they bracket a session in real time. They do not show that anyone was studying.
Only hashes leave the machine. Standard library only; `openssl` is used to check tokens.

  python3 scripts/gym_anchor.py verify        # check every token and beacon in the ledger
  python3 scripts/gym_anchor.py verify --online   # also re-fetch each beacon round
  python3 scripts/gym_anchor.py pending       # stamp the latest line of each chain if it has no token yet
                                              # and was written in the last few minutes
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
import ssl
import subprocess
import sys
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LEDGER_DIR = ROOT / "ledger"
ANCHOR_DIR = LEDGER_DIR / "anchors"
TSA_DIR = ANCHOR_DIR / "tsa"

# name -> (endpoint, CA file under ledger/anchors/tsa or None for the system store, untrusted chain file or None)
AUTHORITIES = {
    "freetsa": ("https://freetsa.org/tsr", "freetsa_cacert.pem", "freetsa_tsa.crt"),
    "digicert": ("http://timestamp.digicert.com", None, None),
    "sigstore": ("https://timestamp.sigstore.dev/api/v1/timestamp", "sigstore_chain.pem", None),
}
PRIMARY = ("freetsa", "digicert")

DRAND_CHAIN = "52db9ba70e0cc0f6eaf7803dd07447a1f5477735fd3f661792ba94600c84e971"  # quicknet
DRAND_RELAYS = ("https://api.drand.sh", "https://drand.cloudflare.com")
DRAND_GENESIS, DRAND_PERIOD = 1692803367, 3

CLOCK_SLACK = timedelta(seconds=120)      # allowed disagreement between this machine and the outside clocks
TOKEN_WINDOW = timedelta(minutes=10)      # a token must follow its line's claimed time within this
START_WINDOW = timedelta(seconds=180)     # a session's beacon must sit this close to its claimed start
CHAINS = {"chain": "chain.jsonl", "commit": "commitments.jsonl"}


def enabled() -> bool:
    """Anchoring is on unless GYM_OFFLINE=1 (used by the tests, which must not touch the network)."""
    return os.environ.get("GYM_OFFLINE") != "1"


def _get(url: str, timeout: float = 8.0) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": "gym-anchor"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


# ----------------------------------------------------------------------------- beacon

def round_time(rnd: int) -> datetime:
    return datetime.fromtimestamp(DRAND_GENESIS + (int(rnd) - 1) * DRAND_PERIOD, tz=timezone.utc)


def fetch_round(rnd: int | None = None, relay: str | None = None) -> dict | None:
    for base in ((relay,) if relay else DRAND_RELAYS):
        try:
            d = json.loads(_get(f"{base}/{DRAND_CHAIN}/public/{rnd if rnd else 'latest'}"))
            if hashlib.sha256(bytes.fromhex(d["signature"])).hexdigest() != d["randomness"]:
                continue
            return {"net": "quicknet", "round": int(d["round"]), "randomness": d["randomness"]}
        except Exception:
            continue
    return None


def beacon() -> dict | None:
    """The newest public random value, or None when offline."""
    return fetch_round() if enabled() else None


# ----------------------------------------------------------------------------- tokens

def timestamp_query(digest_hex: str) -> bytes:
    """A DER TimeStampReq for a SHA-256 digest, asking for the signer's certificate."""
    return bytes.fromhex("30390201013031300d060960864801650304020105000420") + bytes.fromhex(digest_hex) + bytes.fromhex("0101ff")


def _request_token(name: str, digest_hex: str) -> bytes | None:
    url = AUTHORITIES[name][0]
    try:
        req = urllib.request.Request(url, data=timestamp_query(digest_hex),
                                     headers={"Content-Type": "application/timestamp-query", "User-Agent": "gym-anchor"})
        with urllib.request.urlopen(req, timeout=12) as r:
            body = r.read()
    except Exception:
        return None
    # A granted reply is a DER sequence whose status integer is 0 or 1, followed by a token of some size.
    return body if len(body) > 500 and body[:1] == b"\x30" else None


def token_paths(stem: str) -> list[Path]:
    return sorted(ANCHOR_DIR.glob(f"{stem}.*.tsr"))


def stamp(digest_hex: str, stem: str, want: int = 2, order: tuple[str, ...] | None = None) -> list[str]:
    """Ask `want` authorities to timestamp a hash, trying them in `order`. Returns the names that answered."""
    if not enabled():
        return []
    ANCHOR_DIR.mkdir(parents=True, exist_ok=True)
    got = []
    for name in order or PRIMARY + tuple(n for n in AUTHORITIES if n not in PRIMARY):
        if len(got) >= want:
            break
        token = _request_token(name, digest_hex)
        if token:
            (ANCHOR_DIR / f"{stem}.{name}.tsr").write_bytes(token)
            got.append(name)
    return got


def _system_cafile() -> str | None:
    for cand in (ssl.get_default_verify_paths().cafile, "/etc/ssl/cert.pem", "/etc/ssl/certs/ca-certificates.crt"):
        if cand and Path(cand).exists():
            return cand
    return None


def token_time(path: Path) -> datetime | None:
    out = subprocess.run(["openssl", "ts", "-reply", "-in", str(path), "-text"], capture_output=True, text=True).stdout
    m = re.search(r"Time stamp: (\w{3}) +(\d+) (\d\d:\d\d:\d\d)(?:\.\d+)? (\d{4}) GMT", out)
    if not m:
        return None
    return datetime.strptime(f"{m.group(1)} {m.group(2)} {m.group(3)} {m.group(4)}", "%b %d %H:%M:%S %Y").replace(tzinfo=timezone.utc)


def token_verifies(path: Path, digest_hex: str) -> bool:
    name = path.name.split(".")[-2]
    _, ca, untrusted = AUTHORITIES.get(name, (None, None, None))
    cafile = str(TSA_DIR / ca) if ca else _system_cafile()
    if not cafile or not Path(cafile).exists():
        return False
    cmd = ["openssl", "ts", "-verify", "-digest", digest_hex, "-in", str(path), "-CAfile", cafile]
    if untrusted:
        cmd += ["-untrusted", str(TSA_DIR / untrusted)]
    r = subprocess.run(cmd, capture_output=True, text=True)
    return r.returncode == 0 and "Verification: OK" in (r.stdout + r.stderr)


def first_token_time(prefix: str, line: dict) -> datetime | None:
    """The earliest time an outside authority signed this line's hash, or None when no token verifies."""
    if shutil.which("openssl") is None:
        return None
    times = [token_time(t) for t in token_paths(f"{prefix}_{int(line['index']):06d}") if token_verifies(t, line["block_hash"])]
    times = [t for t in times if t]
    return min(times) if times else None


# ----------------------------------------------------------------------------- rules

def parse_utc(ts: str) -> datetime:
    return datetime.fromisoformat(ts.replace("Z", "+00:00"))


def is_anchored(prefix: str, line: dict) -> bool:
    """Cheap check used for labels: does this line carry a beacon and at least one token file?"""
    return bool(line.get("beacon")) and bool(token_paths(f"{prefix}_{int(line['index']):06d}"))


def check_lines(prefix: str, lines: list[dict], online: bool = False) -> tuple[list[str], dict]:
    """Check every beacon and token on one chain. Returns (problems, counts)."""
    problems: list[str] = []
    have_openssl = shutil.which("openssl") is not None
    counts = {"lines": len(lines), "with_token": 0, "tokens_ok": 0, "with_beacon": 0, "openssl": have_openssl, "rounds_rechecked": 0}
    last_token_time: datetime | None = None
    for line in lines:
        i = int(line["index"])
        where = f"{CHAINS.get(prefix, prefix)} line {i}"
        ts = parse_utc(line["timestamp_utc"])
        b = line.get("beacon")
        if b:
            counts["with_beacon"] += 1
            born = round_time(b["round"])
            if born > ts + CLOCK_SLACK:
                problems.append(f"{where}: claims {line['timestamp_utc']} but contains a beacon value first published at {born:%Y-%m-%dT%H:%M:%SZ}")
            if line.get("evidence") in ("timed", "traced") and line.get("kind") in ("study", "mastery"):
                start = ts - timedelta(minutes=float(line.get("duration_min", 0.0)))
                if abs(born - start) > START_WINDOW:
                    problems.append(f"{where}: beacon is {abs(born - start).total_seconds():.0f} s away from the claimed session start")
            if online:
                seen = [fetch_round(b["round"], relay) for relay in DRAND_RELAYS]
                seen = [s for s in seen if s]
                if seen:
                    counts["rounds_rechecked"] += 1
                    if any(s["randomness"] != b["randomness"] for s in seen):
                        problems.append(f"{where}: beacon round {b['round']} does not match the public value")
        tokens = token_paths(f"{prefix}_{i:06d}")
        if not tokens:
            continue
        counts["with_token"] += 1
        if not have_openssl:
            continue
        good_times = [token_time(t) for t in tokens if token_verifies(t, line["block_hash"])]
        good_times = [t for t in good_times if t]
        if not good_times:
            problems.append(f"{where}: no timestamp token verifies for this line's hash")
            continue
        counts["tokens_ok"] += 1
        first = min(good_times)
        if first < ts - CLOCK_SLACK:
            problems.append(f"{where}: token is dated {first:%Y-%m-%dT%H:%M:%SZ}, before the line's own time")
        if first > ts + TOKEN_WINDOW:
            problems.append(f"{where}: claims {line['timestamp_utc']} but was first stamped at {first:%Y-%m-%dT%H:%M:%SZ}")
        if last_token_time and first < last_token_time - CLOCK_SLACK:
            problems.append(f"{where}: token time runs backwards along the chain")
        last_token_time = first
    return problems, counts


def read_lines(path: Path) -> list[dict]:
    if not path.exists():
        return []
    return [json.loads(ln) for ln in path.read_text(encoding="utf-8").splitlines() if ln.strip()]


def verify(online: bool = False) -> tuple[bool, list[str], dict]:
    problems, summary = [], {}
    for prefix, fname in CHAINS.items():
        p, c = check_lines(prefix, read_lines(LEDGER_DIR / fname), online)
        problems += p
        summary[prefix] = c
    return not problems, problems, summary


def describe(summary: dict) -> str:
    parts = []
    for prefix, c in summary.items():
        if not c["lines"]:
            continue
        note = "" if c["openssl"] else " (openssl not found, tokens not checked)"
        parts.append(f"{CHAINS[prefix]}: {c['tokens_ok']} of {c['lines']} line(s) carry a verified outside timestamp, {c['with_beacon']} carry a beacon{note}")
    return "; ".join(parts) or "nothing to check"


def stamp_pending() -> None:
    """Stamp the newest line of each chain if it has no token and is still inside the window.

    An older line is left alone: a token dated long after a line's own time is what a backdated line looks
    like, and the audit rejects it. Such a line stays unstamped and is counted as self-reported. The next
    stamped line pins it anyway, because every line's hash covers the lines before it.
    """
    for prefix, fname in CHAINS.items():
        lines = read_lines(LEDGER_DIR / fname)
        if lines and not token_paths(f"{prefix}_{int(lines[-1]['index']):06d}"):
            age = datetime.now(timezone.utc) - parse_utc(lines[-1]["timestamp_utc"])
            if age > TOKEN_WINDOW - timedelta(minutes=1):
                print(f"[anchor] {fname} line {lines[-1]['index']}: written {age.total_seconds() / 60:.0f} min ago, too late for a timestamp. "
                      "It stays unstamped and is counted as self-reported; the next stamped line pins it.")
                continue
            got = stamp(lines[-1]["block_hash"], f"{prefix}_{int(lines[-1]['index']):06d}")
            print(f"[anchor] {fname} line {lines[-1]['index']}: stamped by {', '.join(got) or 'nobody (offline?)'}")


def main() -> None:
    ap = argparse.ArgumentParser(description="Outside timestamps and beacons for the ledger")
    sub = ap.add_subparsers(dest="cmd", required=True)
    v = sub.add_parser("verify")
    v.add_argument("--online", action="store_true", help="Re-fetch every beacon round from the public relays")
    sub.add_parser("pending")
    args = ap.parse_args()
    if args.cmd == "pending":
        stamp_pending()
        return
    ok, problems, summary = verify(args.online)
    print(f"[anchors] {describe(summary)}")
    for p in problems:
        print(f"  - {p}", file=sys.stderr)
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
