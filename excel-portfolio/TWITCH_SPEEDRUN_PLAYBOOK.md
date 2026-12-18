# 🎬 Financial Modeling Showcase & Twitch Speedrun Playbook

> **Dual Objective:**
> 1. **Institutional Showcase:** Build museum-grade, audit-clean Excel models in [`models/`](models/) with citation trails ([`docs/cases/`](docs/cases/)) that command instant respect from buy-side, IB, and quant finance practitioners.
> 2. **Live Speedrun Mastery:** Replicate flagship models **from a blank workbook on a Twitch livestream in record time** — zero mouse dependency, zero broken references, clean formatting on the first pass.

---

## 1. Showcase Quality Bar ("Big-Player Ready")
Every model in [`standards/MODELING.md`](standards/MODELING.md) must satisfy:
- **Color Discipline:** Blue (`#0000FF`) hardcoded inputs · Black formulas · Green (`#008000`) cross-sheet links · Red (`#FF0000`) warnings/checks.
- **Zero-Error Audit Strip:** Top-left banner on every tab with `BS Balance == 0`, `CFS Ties == 0`, `No #REF!/#DIV/0!/#VALUE!`.
- **Dynamic M365 Architecture:** Clean `LET`, `LAMBDA`, `XLOOKUP`, `INDEX/MATCH`, and structured sensitivity tables.
- **Evidence Spine:** Every assumption linked to SEC/FRED/Damodaran/French/Treasury provenance in [`data/`](data/).

---

## 2. Twitch Speedrun Ladder (Blank Sheet → Full Model)

| Tier | Model to Replicate | Target Time | Core Muscle Tested |
| :---: | :--- | :---: | :--- |
| **Tier 1** | **3-Statement + DCF Skeleton** (`Model 01` core) | `< 25 min` | Keyboard navigation, dynamic debt/interest sweep, FCF & WACC bridge |
| **Tier 2** | **LBO Sources & Uses + Debt Waterfall + IRR Matrix** (`Model 03`) | `< 30 min` | Cash sweep priority, revolver plug, 2-way `DATA TABLE` sensitivity |
| **Tier 3** | **Black-Scholes + Binomial CRR + Greeks Surface** (`Model 02`) | `< 20 min` | `NORM.S.DIST`, delta/gamma/vega/theta formulas, parity audit |
| **Tier 4** | **Full Integrated Valuation** (`Model 01` complete) | `< 45 min` | Multi-method valuation + comps + Monte Carlo summary |

---

## 3. Pre-Stream & Keyboard-Only Rules
1. **Unplug / Tape Over the Mouse** during practice runs — 100% keyboard shortcuts (`Ctrl+R`, `Ctrl+D`, `Alt+H+B`, `F5` Go To, `Ctrl+[` trace precedent).
2. **Narrate While Typing:** Explain *why* each line item links the way it does (e.g., *"Change in NWC is subtracted in CFO because an increase in AR ties up cash"*).
3. **Run `Audit` Strip Live on Stream:** Finish every speedrun by zooming to the Audit panel showing `ALL CHECKS PASS (0.00)`.

## Speedrun Personal Bests (PB Log)

| Date | Model | Time | Errors / Re-fixes | VOD / Notes |
| :--- | :--- | :---: | :---: | :--- |
| `YYYY-MM-DD` | *Tier 1: 3-Statement + DCF* | `—:—` | `0` | *Baseline run* |
