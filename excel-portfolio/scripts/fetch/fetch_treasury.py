"""Fetch US Treasury daily par yield curve (treasury.gov yield.xml) + Fiscal Data note."""
from __future__ import annotations

import csv
import re
import xml.etree.ElementTree as ET

from common import PROCESSED, RAW, ensure_dirs, get_bytes, write_provenance

URL = "https://home.treasury.gov/sites/default/files/interest-rates/yield.xml"


def main() -> None:
    ensure_dirs()
    try:
        data = get_bytes(URL, timeout=60)
        path = RAW / "treasury_yield.xml"
        path.write_bytes(data)
        write_provenance(
            "treasury_yield_xml",
            url=URL,
            path=path,
            license_note="U.S. Treasury public interest rate data; cite Treasury / Fiscal Data.",
        )
        root = ET.fromstring(data)
        # Flatten G_NEW_DATE / G_BC_CAT nodes
        rows = []
        for gdate in root.iter("G_NEW_DATE"):
            date = (gdate.findtext("BID_CURVE_DATE") or "").strip()
            cat = gdate.find("LIST_G_BC_CAT/G_BC_CAT")
            if cat is None:
                # sometimes nested differently
                for c in gdate.iter("G_BC_CAT"):
                    cat = c
                    break
            if cat is None:
                continue
            row = {"date": date}
            for child in cat:
                tag = child.tag
                if tag.startswith("BC_"):
                    row[tag] = (child.text or "").strip()
            rows.append(row)
        out = PROCESSED / "treasury_yield_curve_recent.csv"
        if not rows:
            # regex fallback
            text = data.decode("utf-8", errors="replace")
            dates = re.findall(r"<BID_CURVE_DATE>([^<]+)</BID_CURVE_DATE>", text)
            m10 = re.findall(r"<BC_10YEAR>([^<]+)</BC_10YEAR>", text)
            m2 = re.findall(r"<BC_2YEAR>([^<]+)</BC_2YEAR>", text)
            for i, d in enumerate(dates[:30]):
                rows.append(
                    {
                        "date": d,
                        "BC_2YEAR": m2[i] if i < len(m2) else "",
                        "BC_10YEAR": m10[i] if i < len(m10) else "",
                    }
                )
        keys = sorted({k for r in rows for k in r.keys()})
        # prefer date first
        keys = ["date"] + [k for k in keys if k != "date"]
        with out.open("w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=keys, extrasaction="ignore")
            w.writeheader()
            w.writerows(rows[:60])
        write_provenance(
            "treasury_yield_curve_recent",
            url=URL,
            path=out,
            license_note="Parsed from Treasury yield.xml",
            extra={"n": len(rows)},
        )
        print(f"Treasury curve rows: {len(rows)}; wrote {out.name}")
    except Exception as e:
        print(f"Treasury fetch failed: {e}")
        out = PROCESSED / "treasury_yield_curve_recent.csv"
        out.write_text("date,BC_2YEAR,BC_10YEAR\n")
        write_provenance(
            "treasury_yield_curve_recent",
            url=URL,
            path=out,
            license_note="PLACEHOLDER",
            extra={"error": str(e)},
        )


if __name__ == "__main__":
    main()
