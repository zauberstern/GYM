"""Fetch CoinGecko simple price snapshot for BTC/ETH (Demo API limits apply)."""
from __future__ import annotations

import csv
import json

from common import PROCESSED, RAW, ensure_dirs, get_bytes, write_provenance

URL = (
    "https://api.coingecko.com/api/v3/simple/price"
    "?ids=bitcoin,ethereum&vs_currencies=usd&include_market_cap=true"
    "&include_24hr_vol=true&include_24hr_change=true"
)


def main() -> None:
    ensure_dirs()
    try:
        data = get_bytes(URL, timeout=60)
        path = RAW / "coingecko_simple_price.json"
        path.write_bytes(data)
        write_provenance(
            "coingecko_simple_price",
            url=URL,
            path=path,
            license_note="CoinGecko Demo API; attribution required; rate limits apply.",
        )
        payload = json.loads(data.decode("utf-8"))
        rows = []
        for asset, vals in payload.items():
            rows.append(
                {
                    "id": asset,
                    "usd": vals.get("usd"),
                    "usd_market_cap": vals.get("usd_market_cap"),
                    "usd_24h_vol": vals.get("usd_24h_vol"),
                    "usd_24h_change": vals.get("usd_24h_change"),
                }
            )
        out = PROCESSED / "coingecko_prices.csv"
        with out.open("w", newline="") as f:
            w = csv.DictWriter(
                f,
                fieldnames=["id", "usd", "usd_market_cap", "usd_24h_vol", "usd_24h_change"],
            )
            w.writeheader()
            w.writerows(rows)
        print("CoinGecko snapshot written")
    except Exception as e:
        print(f"CoinGecko fetch failed: {e}")
        out = PROCESSED / "coingecko_prices.csv"
        out.write_text("id,usd,usd_market_cap,usd_24h_vol,usd_24h_change\nbitcoin,,,,\nethereum,,,,\n")
        write_provenance(
            "coingecko_prices",
            url=URL,
            path=out,
            license_note="PLACEHOLDER — fetch failed",
            extra={"error": str(e)},
        )


if __name__ == "__main__":
    main()
