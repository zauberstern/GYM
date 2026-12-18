# Case 02 — Options & Volatility Lab

## Question

For a given spot, strike, rate, dividend yield, and volatility, do **Black–Scholes** and a **CRR / Leisen–Reimer binomial** agree as \(N\) grows; how do we extract **implied vol**; how does a **model-free IV** estimator behave on a synthetic smile; what do **model-free higher moments** and a **digital/barrier exotic** vignette show; and how large is **discrete delta-hedging error** on a sample path?

## Algorithm (breadcrumbed)

1. **BSM call/put + Greeks** with continuous dividend (`BlackScholes1973`, `Jackson2001_Ch11`, `Rouah2007_Ch7`).
2. **Finite-difference Greeks** — bump \(S\) and reprice; compare to closed-form Δ (`Rouah2007_Ch7`).
3. **CRR** \(u=e^{\sigma\sqrt{\Delta t}}\), \(d=1/u\), risk-neutral \(p^*\) with steps from Inputs (`CoxRossRubinstein1979`, `Jackson2001_Ch10`).
4. **Leisen–Reimer** tree for improved European convergence (`Jackson2001_Ch10`, `Rouah2007_Ch3`).
5. **American put** early exercise via backward induction (`Jackson2001_Ch10`).
6. **Implied vol**: Newton step using vega; GoalSeek instructions (`Rouah2007_Ch10`, `Griffiths2024_Ch14`).
7. **Model-free IV** discrete sum over OTM options; compare to CBOE/FRED VIX series in Sources (`Rouah2007_Ch11`).
8. **Model-free skewness/kurtosis** sketch from OTM wing prices (`Rouah2007_Ch12`).
9. **Exotic vignette**: digital (cash-or-nothing) closed form + barrier qualitative liquidity note (`Rouah2007_Ch8`, `Taleb1997_Ch4`).
10. **Discrete hedge**: rebalance every \(n\) days; RMSE vs BS (`BoyleEmanuel1980`, `Leland1985`, `Taleb1997`).

## Evidence for design choices

| Claim | Evidence |
|---|---|
| Discrete hedge error scales with rehedge interval | Boyle & Emanuel (1980) (`BoyleEmanuel1980`) |
| Transaction costs alter optimal hedge frequency | Leland (1985) (`Leland1985`) |
| Liquidity holes amplify barrier risk | Taleb Dynamic Hedging Ch.4 (`Taleb1997_Ch4`) |

## Assumption register

| Input | Typical demo | Sensitivity |
|---|---|---|
| Spot \(S\), Strike \(K\) | 100 / 100 | Moneyness drives Δ and IV |
| \(\sigma\) | 20% | Vega / MFIV; hedge error |
| \(r\), \(q\) | 4% / 1% | Forward / carry |
| \(T\), tree \(N\) | 1y / Inputs!N | CRR–BS gap shrinks with \(N\) |
| Hedge rebalance days | 5 | RMSE of DiscreteHedge |
| MFIV strike grid / mid prices | Synthetic | Truncation bias (`Rouah2007_Ch11`) |

See workbook `Inputs` + `Sources`.

## Replication

```bash
source .venv/bin/activate
python scripts/fetch/fetch_all.py
node scripts/build/build_model_02.js
# Open models/02_Options_Volatility_Lab.xlsx in Microsoft 365
# Check: Audit parity PASS; CRR vs BS gap; FD Δ vs closed-form Δ; Sources VIX row
```

## Limitations

- Synthetic surface / path by design. Full live vol surface needs commercial chains.
- Heston CF pricing remains **deferred stretch** (`Heston1993`, `Rouah2007_Ch5`).
- Lattice depth is educational (not production N=500).

## Workbook

`models/02_Options_Volatility_Lab.xlsx`
