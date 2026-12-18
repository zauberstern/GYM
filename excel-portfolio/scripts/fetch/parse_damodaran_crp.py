"""Parse Damodaran country premia workbook into processed CSV; update India template."""
from __future__ import annotations

import csv
from pathlib import Path

import openpyxl

from common import PROCESSED, RAW, ensure_dirs, write_provenance

CTRY = RAW / "damodaran_ctrypremJuly26.xlsx"


def parse_crp() -> Path:
    ensure_dirs()
    if not CTRY.exists():
        raise FileNotFoundError(CTRY)
    wb = openpyxl.load_workbook(CTRY, data_only=True)
    ws = wb["ERPs by country"]
    # Header at row index 7 (1-based row 8)
    out_rows = []
    for r in ws.iter_rows(min_row=9, values_only=True):
        country = r[0]
        if not country or not isinstance(country, str):
            continue
        out_rows.append(
            {
                "country": country.strip(),
                "region": r[1],
                "moodys_rating": r[2],
                "default_spread": r[3],
                "total_erp": r[4],
                "country_risk_premium": r[5],
                "cds_net_swiss": r[6],
            }
        )
    out = PROCESSED / "damodaran_crp_by_country.csv"
    with out.open("w", newline="") as f:
        w = csv.DictWriter(
            f,
            fieldnames=[
                "country",
                "region",
                "moodys_rating",
                "default_spread",
                "total_erp",
                "country_risk_premium",
                "cds_net_swiss",
            ],
        )
        w.writeheader()
        w.writerows(out_rows)
    write_provenance(
        "damodaran_crp_by_country",
        url="https://pages.stern.nyu.edu/~adamodar/pc/datasets/ctrypremJuly26.xlsx",
        path=out,
        license_note="Parsed from Damodaran Online country premia; cite Damodaran.",
        extra={"n_countries": len(out_rows)},
    )
    # India slice + mature ERP from sheet E3 (row3 col E) = 0.042 typically
    india = next((x for x in out_rows if x["country"] == "India"), None)
    mature = None
    for r in ws.iter_rows(min_row=1, max_row=5, values_only=True):
        if r[0] and "mature equity market" in str(r[0]).lower():
            mature = r[4]
            break
    india_out = PROCESSED / "damodaran_india_crp.csv"
    with india_out.open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["metric", "value", "as_of", "citation"])
        w.writerow(["mature_market_erp", mature if mature is not None else 0.0417, "2026-07-01", "DamodaranCtry2026"])
        if india:
            w.writerow(["india_total_erp", india["total_erp"], "2026-07-01", "DamodaranCtry2026"])
            w.writerow(["india_crp", india["country_risk_premium"], "2026-07-01", "DamodaranCtry2026"])
            w.writerow(["india_default_spread", india["default_spread"], "2026-07-01", "DamodaranCtry2026"])
            w.writerow(["india_moodys", india["moodys_rating"], "2026-07-01", "DamodaranCtry2026"])
    write_provenance(
        "damodaran_india_crp",
        url=str(CTRY),
        path=india_out,
        license_note="India row from Damodaran ctryprem July 2026.",
    )
    # Merge into india_inputs_template values for CRP
    tpl = PROCESSED / "india_inputs_template.csv"
    if india and tpl.exists():
        rows = list(csv.DictReader(tpl.open()))
        for row in rows:
            if row["metric"] == "india_crp":
                row["value"] = india["country_risk_premium"]
                row["as_of"] = "2026-07-01"
        with tpl.open("w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=["metric", "value", "as_of", "source", "url", "note"])
            w.writeheader()
            w.writerows(rows)
    print(f"Wrote {out} ({len(out_rows)} countries); India CRP={india and india['country_risk_premium']}")
    return out


def main() -> None:
    parse_crp()


if __name__ == "__main__":
    main()
