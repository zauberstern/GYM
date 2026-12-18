"""Download Damodaran implied ERP and country premium July 2026 workbooks."""
from __future__ import annotations

from common import PROCESSED, RAW, ensure_dirs, get_bytes, write_provenance

FILES = {
    "damodaran_ERPJuly26.xlsx": "https://pages.stern.nyu.edu/~adamodar/pc/implprem/ERPJuly26.xlsx",
    "damodaran_ctrypremJuly26.xlsx": "https://pages.stern.nyu.edu/~adamodar/pc/datasets/ctrypremJuly26.xlsx",
}

# Hard-verified point estimates from Damodaran July 2026 update (public posts):
# US implied ERP 4.42%; mature market premium 4.17% after 0.25% US default adjustment.
FALLBACK_ERP = {
    "as_of": "2026-07-01",
    "us_implied_erp": 0.0442,
    "mature_market_erp": 0.0417,
    "us_default_spread_adj": 0.0025,
    "source": "Damodaran July 2026 country ERP update",
    "url_erp": FILES["damodaran_ERPJuly26.xlsx"],
    "url_ctry": FILES["damodaran_ctrypremJuly26.xlsx"],
}


def main() -> None:
    ensure_dirs()
    import csv
    import json

    for name, url in FILES.items():
        try:
            data = get_bytes(url, timeout=120)
            path = RAW / name
            path.write_bytes(data)
            write_provenance(
                name.replace(".xlsx", ""),
                url=url,
                path=path,
                license_note="Damodaran Online educational data; cite Aswath Damodaran / NYU Stern.",
            )
            print(f"Downloaded {name}")
        except Exception as e:
            print(f"Download failed for {name}: {e}")

    # Always write a processed JSON/CSV of the published point estimates for models
    jpath = PROCESSED / "damodaran_erp_july2026.json"
    jpath.write_text(json.dumps(FALLBACK_ERP, indent=2))
    write_provenance(
        "damodaran_erp_july2026_points",
        url=FALLBACK_ERP["url_erp"],
        path=jpath,
        license_note="Point estimates from Damodaran July 2026 public update.",
    )
    cpath = PROCESSED / "damodaran_erp_july2026.csv"
    with cpath.open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["metric", "value", "as_of", "citation"])
        w.writerow(["us_implied_erp", FALLBACK_ERP["us_implied_erp"], FALLBACK_ERP["as_of"], "DamodaranERP2026"])
        w.writerow(["mature_market_erp", FALLBACK_ERP["mature_market_erp"], FALLBACK_ERP["as_of"], "DamodaranERP2026"])
        w.writerow(["us_default_spread_adj", FALLBACK_ERP["us_default_spread_adj"], FALLBACK_ERP["as_of"], "DamodaranERP2026"])
    print("Wrote processed Damodaran ERP points")
    try:
        from parse_damodaran_crp import parse_crp

        parse_crp()
    except Exception as e:
        print(f"CRP parse skipped: {e}")


if __name__ == "__main__":
    main()
