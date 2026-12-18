"""Fetch SEC EDGAR companyfacts + tickers for a US large-cap (default MSFT).

API docs: https://www.sec.gov/search-filings/edgar-application-programming-interfaces
Requires User-Agent. Fair access ~10 req/s.
"""
from __future__ import annotations

import json
import time
from pathlib import Path

from common import PROCESSED, RAW, ensure_dirs, get_bytes, write_provenance

TICKER = "MSFT"
# Microsoft CIK
DEFAULT_CIKS = {"MSFT": "0000789019", "AAPL": "0000320193", "JNJ": "0000200406"}


def load_tickers() -> dict:
    url = "https://www.sec.gov/files/company_tickers.json"
    data = get_bytes(url)
    path = RAW / "sec_company_tickers.json"
    path.write_bytes(data)
    write_provenance(
        "sec_company_tickers",
        url=url,
        path=path,
        license_note="SEC public data; comply with SEC.gov fair access / Privacy and Security Policy.",
    )
    return json.loads(data.decode("utf-8"))


def cik_for_ticker(ticker: str, tickers_json: dict | None = None) -> str:
    if ticker in DEFAULT_CIKS:
        return DEFAULT_CIKS[ticker]
    tickers_json = tickers_json or load_tickers()
    t = ticker.upper()
    for row in tickers_json.values():
        if str(row.get("ticker", "")).upper() == t:
            return f"{int(row['cik_str']):010d}"
    raise KeyError(f"CIK not found for {ticker}")


def fetch_companyfacts(cik: str) -> Path:
    ensure_dirs()
    cik10 = f"{int(cik):010d}"
    url = f"https://data.sec.gov/api/xbrl/companyfacts/CIK{cik10}.json"
    time.sleep(0.15)
    data = get_bytes(url)
    path = RAW / f"sec_companyfacts_{cik10}.json"
    path.write_bytes(data)
    write_provenance(
        f"sec_companyfacts_{cik10}",
        url=url,
        path=path,
        license_note="SEC EDGAR XBRL companyfacts; public; User-Agent required.",
        extra={"cik": cik10},
    )
    return path


def extract_key_facts(facts_path: Path, ticker: str) -> Path:
    """Pull a compact annual series for modeling: revenue, operating income, etc."""
    payload = json.loads(facts_path.read_text())
    us = payload.get("facts", {}).get("us-gaap", {})
    tags = {
        "Revenue": ["RevenueFromContractWithCustomerExcludingAssessedTax", "SalesRevenueNet", "Revenues"],
        "OperatingIncome": ["OperatingIncomeLoss"],
        "NetIncome": ["NetIncomeLoss"],
        "Assets": ["Assets"],
        "Liabilities": ["Liabilities"],
        "StockholdersEquity": ["StockholdersEquity"],
        "Cash": ["CashAndCashEquivalentsAtCarryingValue"],
        "LongTermDebt": ["LongTermDebtNoncurrent", "LongTermDebt"],
        "SharesDiluted": ["WeightedAverageNumberOfDilutedSharesOutstanding"],
        "EpsDiluted": ["EarningsPerShareDiluted"],
        "Capex": ["PaymentsToAcquirePropertyPlantAndEquipment"],
        "Depreciation": ["DepreciationDepletionAndAmortization", "Depreciation"],
    }

    rows = []
    for label, candidates in tags.items():
        series = None
        used = None
        for tag in candidates:
            if tag in us:
                units = us[tag].get("units", {})
                # Prefer USD or shares
                for unit_key in ("USD", "shares", "USD/shares"):
                    if unit_key in units:
                        series = units[unit_key]
                        used = f"{tag}:{unit_key}"
                        break
            if series:
                break
        if not series:
            continue
        # Prefer annual (FY) forms 10-K
        annual = [
            x
            for x in series
            if x.get("form") in ("10-K", "10-K/A") and x.get("fp") == "FY"
        ]
        # Keep latest per fy end
        by_end = {}
        for x in annual:
            end = x.get("end")
            if not end:
                continue
            prev = by_end.get(end)
            if prev is None or str(x.get("filed", "")) > str(prev.get("filed", "")):
                by_end[end] = {**x, "label": label, "tag_used": used}
        for end, x in sorted(by_end.items()):
            rows.append(
                {
                    "ticker": ticker,
                    "label": label,
                    "end": end,
                    "val": x.get("val"),
                    "filed": x.get("filed"),
                    "form": x.get("form"),
                    "tag_used": x.get("tag_used"),
                }
            )

    import csv

    out = PROCESSED / f"sec_key_facts_{ticker.upper()}.csv"
    with out.open("w", newline="") as f:
        w = csv.DictWriter(
            f,
            fieldnames=["ticker", "label", "end", "val", "filed", "form", "tag_used"],
        )
        w.writeheader()
        w.writerows(rows)
    write_provenance(
        f"sec_key_facts_{ticker.upper()}",
        url=str(facts_path),
        path=out,
        license_note="Derived from SEC companyfacts.",
        extra={"ticker": ticker, "n_rows": len(rows)},
    )
    return out


def main(ticker: str = TICKER) -> None:
    ensure_dirs()
    try:
        tickers = load_tickers()
    except Exception as e:
        print(f"Warning: company_tickers fetch failed ({e}); using built-in CIK map")
        tickers = None
    cik = cik_for_ticker(ticker, tickers)
    facts = fetch_companyfacts(cik)
    extract_key_facts(facts, ticker)
    print(f"SEC fetch complete for {ticker} CIK {cik}")


if __name__ == "__main__":
    import sys

    main(sys.argv[1] if len(sys.argv) > 1 else TICKER)
