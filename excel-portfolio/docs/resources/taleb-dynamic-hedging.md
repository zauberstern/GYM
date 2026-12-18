# Taleb — Dynamic Hedging: Managing Vanilla and Exotic Options

## Bibliographic header

| Field | Value |
|---|---|
| Title | Dynamic Hedging: Managing Vanilla and Exotic Options |
| Author | Nassim Nicholas Taleb |
| Year | 1997 (Wiley Finance; EPUB package in resources dated 2007) |
| Publisher | John Wiley & Sons |
| Format | EPUB |
| Citation key | `Taleb1997` |

## Purpose for this portfolio

Practitioner counterweight to closed-form Greeks: **liquidity holes**, **discrete hedging reality**, barrier/path-dependent risk, market-making constraints. Feeds Model 02’s hedging P&L block and citations alongside Boyle–Emanuel / Leland.

## Chapter-by-chapter map (complete EPUB `toc.ncx`)

This EPUB’s NCX contains **Introduction + Chapters 1–5** (51 nav points). No further numbered chapters appear in the packaged TOC.

| Ch | Title | Techniques | Portfolio use |
|---|---|---|---|
| Intro | Dynamic Hedging / General Risk Management | Framing | Model 02 Cover |
| 1 | Introduction to the Instruments | Synthetics; time-dependent linear/nonlinear; simple options; hard/soft optionality; mirror image; Americans / early exercise; forwards/futures/forward-forwards; credit; forward-forward | Instrument taxonomy; parity warnings |
| 2 | The Generalized Option | Continuous vs discontinuous payoffs; barriers; order of options; path dependence | Exotic / barrier flags |
| 3 | Market Making and Market Using | Commoditized vs nonstandard; adverse selection; value vs greater-fool; ArcSine law of P/L; trader monitoring | Desk realism notes |
| 4 | Liquidity and Liquidity Holes | Liquidity vacuums around barriers; one-way traps; limits/market failures; triple witching; liquidity vs option pricing | **Hedging error / barrier vignette** |
| 5 | Arbitrage and the Arbitrageurs | Mechanical vs behavioral stability; squeezes; accounting arbitrage; nonmarket arb | Risk of “arb” assumptions |

## Technique index

`DynamicHedging`, `DiscreteHedging`, `LiquidityHoles`, `BarrierLiquidity`, `PathDependence`, `MarketMakingRisk`, `AdverseSelection`, `EarlyExercisePractice`, `SyntheticEquivalents`, `ArcSinePL`

## Algorithms / demonstrations worth implementing

1. **Discrete delta-hedge simulation** — rehedge every *n* steps; track error vs continuous ideal (`BoyleEmanuel1980`, `Leland1985`).
2. **Barrier proximity liquidity stress** — qualitative gamma/liquidity note (not a liquidity predictor).
3. **Put-call / synthetic parity checks** under financing frictions.

## Citation keys

`Taleb1997_Ch1` … `Taleb1997_Ch5`; pair with `BoyleEmanuel1980`, `Leland1985`.

## Gaps / caveats

- Narrative/practitioner book—not a formula cookbook. Extract principles; do not copy long prose.
- EPUB TOC ends at Ch.5 — digest is complete relative to this package.
- Microstructure claims can be era-specific; always pair with measurable hedge-error experiments.
- Not a crypto or equity DCF source.
