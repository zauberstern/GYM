"""Shared helpers for fetch scripts: User-Agent, provenance JSON, SHA256."""
from __future__ import annotations

import hashlib
import json
import os
from datetime import datetime, timezone
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / "data" / "raw"
PROCESSED = ROOT / "data" / "processed"
PROVENANCE = ROOT / "data" / "provenance"

# SEC requires a descriptive User-Agent with contact info.
# https://www.sec.gov/search-filings/edgar-application-programming-interfaces
USER_AGENT = os.environ.get(
    "PORTFOLIO_USER_AGENT",
    "ExcelFinancePortfolio research@example.com",
)


def ensure_dirs() -> None:
    for d in (RAW, PROCESSED, PROVENANCE):
        d.mkdir(parents=True, exist_ok=True)


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def write_provenance(
    name: str,
    *,
    url: str,
    path: Path,
    license_note: str,
    extra: dict | None = None,
) -> Path:
    ensure_dirs()
    payload = {
        "name": name,
        "url": url,
        "fetched_at": datetime.now(timezone.utc).isoformat(),
        "path": str(path.relative_to(ROOT)),
        "sha256": sha256_file(path) if path.exists() else None,
        "bytes": path.stat().st_size if path.exists() else None,
        "license_note": license_note,
        "user_agent": USER_AGENT,
    }
    if extra:
        payload["extra"] = extra
    out = PROVENANCE / f"{name}.json"
    out.write_text(json.dumps(payload, indent=2))
    return out


def session() -> requests.Session:
    s = requests.Session()
    s.headers.update({"User-Agent": USER_AGENT, "Accept-Encoding": "gzip, deflate"})
    return s


def get_bytes(url: str, timeout: int = 60) -> bytes:
    r = session().get(url, timeout=timeout)
    r.raise_for_status()
    return r.content
