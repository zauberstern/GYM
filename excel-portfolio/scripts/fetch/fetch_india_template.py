"""India data path: prefer official RBI rates / NSE archives.

This script does NOT scrape nseindia.com interactively (ToS risk).
It writes a template CSV for manual/official archive drops and optional
Damodaran India CRP line once user pastes from ctrypremJuly26.xlsx.
"""
from __future__ import annotations

import csv
from pathlib import Path

from common import PROCESSED, ensure_dirs, write_provenance

TEMPLATE = PROCESSED / "india_inputs_template.csv"


def main() -> None:
    ensure_dirs()
    rows = [
        {
            "metric": "india_gsec_10y",
            "value": "",
            "as_of": "",
            "source": "RBI / CCIL official release",
            "url": "https://www.rbi.org.in/",
            "note": "Paste official yield; do not use blocked scrapers in public repo",
        },
        {
            "metric": "india_crp",
            "value": "",
            "as_of": "2026-07-01",
            "source": "Damodaran ctrypremJuly26.xlsx India row",
            "url": "https://pages.stern.nyu.edu/~adamodar/pc/datasets/ctrypremJuly26.xlsx",
            "note": "Copy Total Equity Risk Premium or CRP column for India",
        },
        {
            "metric": "nse_bhavcopy_path",
            "value": "data/raw/nse/",
            "as_of": "",
            "source": "NSE official archive drop",
            "url": "https://www.nseindia.com/",
            "note": "Place official downloaded files under data/raw/nse/",
        },
    ]
    with TEMPLATE.open("w", newline="") as f:
        w = csv.DictWriter(
            f, fieldnames=["metric", "value", "as_of", "source", "url", "note"]
        )
        w.writeheader()
        w.writerows(rows)
    write_provenance(
        "india_inputs_template",
        url="local-template",
        path=TEMPLATE,
        license_note="Template only; fill from official sources.",
    )
    print(f"Wrote {TEMPLATE}")


if __name__ == "__main__":
    main()
