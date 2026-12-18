"""Fetch Kenneth French Fama-French factor CSV zip (monthly)."""
from __future__ import annotations

import zipfile
from io import BytesIO

from common import PROCESSED, RAW, ensure_dirs, get_bytes, write_provenance

# Fama/French 5 Factors (2x3) — well-known public URL on Ken French Data Library
URL = "https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp/F-F_Research_Data_5_Factors_2x3_CSV.zip"


def main() -> None:
    ensure_dirs()
    try:
        data = get_bytes(URL, timeout=120)
        zpath = RAW / "french_ff5_monthly.zip"
        zpath.write_bytes(data)
        write_provenance(
            "french_ff5_monthly_zip",
            url=URL,
            path=zpath,
            license_note="Kenneth French Data Library; cite French Data Library.",
        )
        with zipfile.ZipFile(BytesIO(data)) as zf:
            for name in zf.namelist():
                target = RAW / f"french_{name}"
                target.write_bytes(zf.read(name))
                # Copy a trimmed processed preview (first data lines after headers)
                text = zf.read(name).decode("utf-8", errors="replace")
                lines = text.splitlines()
                # Find header line with Mkt-RF
                start = 0
                for i, line in enumerate(lines):
                    if "Mkt-RF" in line:
                        start = i
                        break
                preview = "\n".join(lines[start : start + 1 + 24])  # header + ~2y monthly if annual skip
                # Actually take last 36 monthly observations from monthly section
                monthly = []
                for line in lines[start + 1 :]:
                    if not line.strip():
                        break
                    parts = [p.strip() for p in line.split(",")]
                    if parts and parts[0].isdigit() and len(parts[0]) == 6:
                        monthly.append(line)
                out = PROCESSED / "french_ff5_monthly_tail.csv"
                header = lines[start]
                out.write_text(header + "\n" + "\n".join(monthly[-36:]) + "\n")
                write_provenance(
                    "french_ff5_monthly_tail",
                    url=URL,
                    path=out,
                    license_note="Derived from Ken French FF5 CSV zip.",
                )
                print(f"Extracted {name}; wrote {out.name}")
                break
    except Exception as e:
        print(f"French fetch failed: {e}")
        # Write placeholder schema so builds still run offline
        out = PROCESSED / "french_ff5_monthly_tail.csv"
        out.write_text(
            "Date,Mkt-RF,SMB,HML,RMW,CMA,RF\n"
            "202401,0.70,-5.74,-2.86,0.00,-1.00,0.47\n"
        )
        write_provenance(
            "french_ff5_monthly_tail",
            url=URL,
            path=out,
            license_note="PLACEHOLDER — live fetch failed; replace by re-running fetch_french.py",
            extra={"error": str(e)},
        )


if __name__ == "__main__":
    main()
