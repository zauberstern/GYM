"""Fetch VIX history: prefer CBOE CSV; fallback FRED VIXCLS."""
from __future__ import annotations

import csv
from io import StringIO

from common import PROCESSED, RAW, ensure_dirs, get_bytes, write_provenance

CBOE_URL = "https://cdn.cboe.com/api/global/us_indices/daily_prices/VIX_History.csv"
FRED_URL = "https://fred.stlouisfed.org/graph/fredgraph.csv?id=VIXCLS"


def main() -> None:
    ensure_dirs()
    source = None
    try:
        data = get_bytes(CBOE_URL, timeout=60)
        if b"VIX" in data[:200] or b"DATE" in data[:200] or b"Date" in data[:200]:
            path = RAW / "cboe_vix_history.csv"
            path.write_bytes(data)
            write_provenance(
                "cboe_vix_history",
                url=CBOE_URL,
                path=path,
                license_note="CBOE public VIX history; cite CBOE.",
            )
            source = ("CBOE", path, data.decode("utf-8", errors="replace"))
            print("Fetched CBOE VIX history")
        else:
            raise ValueError("Unexpected CBOE payload")
    except Exception as e:
        print(f"CBOE VIX failed ({e}); falling back to FRED VIXCLS")
        data = get_bytes(FRED_URL, timeout=60)
        path = RAW / "fred_VIXCLS.csv"
        path.write_bytes(data)
        write_provenance(
            "fred_VIXCLS",
            url=FRED_URL,
            path=path,
            license_note="FRED VIXCLS fallback when CBOE unavailable; cite FRED/CBOE methodology.",
        )
        source = ("FRED", path, data.decode("utf-8", errors="replace"))

    text = source[2]
    reader = csv.DictReader(StringIO(text))
    rows = list(reader)
    # normalize last 30 observations
    out = PROCESSED / "vix_recent.csv"
    if not rows:
        out.write_text("date,vix,source\n")
    else:
        fields = reader.fieldnames or list(rows[0].keys())
        date_key = next((k for k in fields if "date" in k.lower()), fields[0])
        val_key = next(
            (k for k in fields if k.upper() in ("VIXCLS", "CLOSE", "VIX") or "close" in k.lower()),
            fields[-1],
        )
        tail = rows[-30:]
        with out.open("w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=["date", "vix", "source"])
            w.writeheader()
            for r in tail:
                w.writerow(
                    {
                        "date": r.get(date_key),
                        "vix": r.get(val_key),
                        "source": source[0],
                    }
                )
    write_provenance(
        "vix_recent",
        url=CBOE_URL if source[0] == "CBOE" else FRED_URL,
        path=out,
        license_note=f"Derived from {source[0]} VIX series.",
    )
    print(f"Wrote {out}")


if __name__ == "__main__":
    main()
