#!/usr/bin/env python3
"""Run all fetchers. Usage: python scripts/fetch/fetch_all.py [TICKER]"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import ensure_dirs


def main() -> None:
    ensure_dirs()
    ticker = sys.argv[1] if len(sys.argv) > 1 else "MSFT"
    import fetch_damodaran
    import fetch_fred
    import fetch_french
    import fetch_sec
    import fetch_coingecko
    import fetch_india_template
    import fetch_treasury
    import fetch_vix
    import parse_damodaran_crp

    print("=== Damodaran ===")
    fetch_damodaran.main()
    print("=== Damodaran CRP parse ===")
    try:
        parse_damodaran_crp.main()
    except Exception as e:
        print(f"CRP parse failed: {e}")
    print("=== FRED ===")
    fetch_fred.main()
    print("=== Treasury yield curve ===")
    fetch_treasury.main()
    print("=== VIX ===")
    fetch_vix.main()
    print("=== French ===")
    fetch_french.main()
    print("=== SEC ===")
    fetch_sec.main(ticker)
    print("=== CoinGecko ===")
    fetch_coingecko.main()
    print("=== India template ===")
    fetch_india_template.main()
    # Re-apply India CRP into template after template rewrite
    try:
        parse_damodaran_crp.main()
    except Exception:
        pass
    print("=== DONE ===")


if __name__ == "__main__":
    main()
