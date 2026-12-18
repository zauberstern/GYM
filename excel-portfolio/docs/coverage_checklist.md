# Coverage checklist — rigor remediation sign-off

Mark each row **Done** or **Deferred** (with Cover/TechIndex/`00-INDEX` label). Zero silent Partial/Missing.

| Requirement | Status | Evidence |
|---|---|---|
| Cases 01–08 five sections + templates | Done | `docs/cases/`, `docs/TEMPLATES.md` |
| Taleb/Mount digests deepened | Done | `docs/resources/taleb-*.md`, `mount-*.md` |
| Damodaran CRP parse + India wire | Done | `parse_damodaran_crp.py`, `damodaran_india_crp.csv`, Model 05 |
| Treasury yield curve fetch | Done | `fetch_treasury.py` |
| CBOE/FRED VIX fetch | Done | `fetch_vix.py`, Model 02 Sources/VIX_History |
| French → Model 04 | Done | Factors + StyleAnalysis |
| Model 01 IS/BS/CFS, antithetic MC, LAMBDA, beta, real options, craft | Done | `build_model_01.js` |
| Model 02 LR, FD Greeks, exotic, MF moments, VIX, N-aligned Δt | Done | `build_model_02.js` |
| Model 03 M01 seed, filled sensitivity, light IS/BS | Done | `build_model_03.js` |
| Model 05 engine parity + CRP | Done | `build_model_05.js` |
| Model 04 frontier + style | Done | `build_model_04.js` |
| Model 06 vol/MVRV diagnostics | Done | `build_model_06.js` |
| Model 07 12-period WF | Done | `build_model_07.js` |
| Model 08 ProcessedData + PQ plan deviation | Done | Cover Limitations + playbook |
| Named ranges, validation, Audit CF, chart PNG | Done | `lib.js` craft helpers |
| sample_outputs.md | Done | `docs/sample_outputs.md` |
| code/vba empty + README | Done | `code/vba/README.md` |
| Heston | Deferred | TechIndex Model 02 |
| Live option chains | Deferred | Cover Model 02 |
| Embedded PQ Data Model | Deferred / deviation | Cover Model 08 |
| NSE scrape | Deferred | Sources Model 05 |

Sign-off after: `node scripts/build/build_all.js` and spot-check Audits in Excel 365 per `docs/sample_outputs.md`.
