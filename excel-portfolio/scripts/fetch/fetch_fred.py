"""Fetch FRED series (DGS10 and helpers). Requires FRED_API_KEY env var for API;
falls back to CSV download endpoint when possible.
"""
from __future__ import annotations

import csv
import os
from io import StringIO

from common import PROCESSED, RAW, ensure_dirs, get_bytes, write_provenance

SERIES = ["DGS10", "DGS3MO", "BAA", "AAA", "CPIAUCSL"]


def fetch_series_csv(series_id: str) -> bytes:
    # Public CSV observation download (no key required for basic fredgraph CSV)
    url = f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={series_id}"
    return get_bytes(url), url


def fetch_series_api(series_id: str, api_key: str) -> tuple[bytes, str]:
    url = (
        "https://api.stlouisfed.org/fred/series/observations"
        f"?series_id={series_id}&api_key={api_key}&file_type=json"
    )
    return get_bytes(url), url


def main() -> None:
    ensure_dirs()
    api_key = os.environ.get("FRED_API_KEY", "").strip()
    latest_rows = []
    for sid in SERIES:
        try:
            if api_key:
                data, url = fetch_series_api(sid, api_key)
                path = RAW / f"fred_{sid}.json"
                path.write_bytes(data)
                # also write a simple latest from JSON
                import json

                obs = json.loads(data.decode("utf-8")).get("observations", [])
                valid = [o for o in obs if o.get("value") not in (".", None, "")]
                if valid:
                    last = valid[-1]
                    latest_rows.append(
                        {"series": sid, "date": last["date"], "value": last["value"]}
                    )
            else:
                data, url = fetch_series_csv(sid)
                path = RAW / f"fred_{sid}.csv"
                path.write_bytes(data)
                text = data.decode("utf-8", errors="replace")
                reader = csv.DictReader(StringIO(text))
                rows = [r for r in reader if r.get(sid) not in (None, "", ".")]
                # fredgraph CSV columns: observation_date (or DATE), SERIESID
                if rows:
                    last = rows[-1]
                    date = (
                        last.get("observation_date")
                        or last.get("DATE")
                        or last.get("date")
                        or list(last.values())[0]
                    )
                    val = last.get(sid) or list(last.values())[-1]
                    latest_rows.append({"series": sid, "date": date, "value": val})
            write_provenance(
                f"fred_{sid}",
                url=url,
                path=path,
                license_note="FRED data © Federal Reserve Bank of St. Louis; cite FRED.",
            )
            print(f"Fetched FRED {sid}")
        except Exception as e:
            print(f"FRED {sid} failed: {e}")

    out = PROCESSED / "fred_latest.csv"
    with out.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["series", "date", "value"])
        w.writeheader()
        w.writerows(latest_rows)
    write_provenance(
        "fred_latest",
        url="aggregate",
        path=out,
        license_note="Derived from FRED series downloads.",
        extra={"n": len(latest_rows)},
    )


if __name__ == "__main__":
    main()
