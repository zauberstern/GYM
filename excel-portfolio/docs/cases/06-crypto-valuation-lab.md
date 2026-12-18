# Case 06 — Crypto Valuation Lab

## Question

Given CoinGecko market snapshots (and optional Coin Metrics MVRV paste), what do **fee-stream DCF sketches**, **MVRV**, and **volatility / fat-tail diagnostics** say — without treating them as prophecy, and with **stock-to-flow excluded**?

## Algorithm (breadcrumbed)

1. Fetch BTC/ETH price and market cap (`CoinGeckoAPI`).
2. MVRV = market cap / realized cap when realized cap pasted from Coin Metrics (`CoinMetricsMVRV`).
3. Fee-run-rate Gordon sketch as scenario only (no legal cash claim).
4. Vol / return diagnostics from available history endpoints or documented sample (`CoinGeckoAPI`).
5. Explicit **Anti-S2F** sheet: method excluded due to failed out-of-sample performance (cite critiques in Sources).
6. Risk sheet states epistemic limits.

## Evidence for design choices

| Claim | Evidence |
|---|---|
| Use on-chain/market diagnostics, not S2F | Case/Cover policy; literature critiques of S2F OOS failure |
| MVRV as diagnostic | Coin Metrics CapMVRVCur docs (`CoinMetricsMVRV`) |

## Assumption register

| Input | Sensitivity |
|---|---|
| Spot / market cap | Levels only |
| Realized cap (manual) | MVRV |
| Fee run-rate, growth, high discount rate | Fee DCF sketch |
| History window | Vol estimates |

## Replication

```bash
python scripts/fetch/fetch_coingecko.py
node scripts/build/build_model_06.js
# Paste realized cap into Market sheet if using Coin Metrics community data
```

## Limitations

- Weak peer-reviewed valuation consensus for tokens.
- Demo API rate limits; MVRV not free by default.
- Not a price target.

## Workbook

`models/06_Crypto_Valuation_Lab.xlsx`
