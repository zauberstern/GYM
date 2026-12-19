<img src="assets/sigils/athenaeum_grand_seal.jpg" align="right" width="92" alt="The Athenaeum — Grand Seal" />

# Academic Integrity, Threat Model & Independent Verification Protocol

> *"Extraordinary claims of self-directed mastery require extraordinary, falsifiable evidence."*

In an era where anyone can generate polished notes or boilerplate code with an LLM in minutes, **self-reported study hours carry zero credibility**. This document defines the formal **adversarial threat model** of **THE ATHENAEUM (`GYM`)** — explicitly stating what our telemetry proves, what it *cannot* prove alone, and how external, unfakeable witnesses close every gap.

---

## I. Threat Model: How Could Someone Fake This Repository?

| Attack Vector | How a Fraud Could Try to Cheat | GYM Countermeasure & Verification Layer |
| :--- | :--- | :--- |
| **1. Retroactive Backdating** | Generate 200 fake JSONL blocks with past dates in one afternoon and push once. | **GitHub Server Push Timestamps + Signed Commits (`git commit -S`):** GitHub's server records immutable push/event timestamps; monotonic UTC timestamps are enforced by `verify_chain.py` on GitHub Actions CI. Optional OpenTimestamps (`ots stamp`) anchors HEAD to Bitcoin blocks. |
| **2. Bulk LLM Copy-Paste ("AI Slop")** | Paste 500 lines of LLM-generated code or essays into a file and log a 2-hour block. | **30-Second Merkle Micro-Snapshots (`scripts/gym_watch.py`):** Records file SHA-256, byte/line deltas, and deletions (`rev_ratio`) every 30s into `ledger/sessions/*.jsonl`. Any single-tick burst `> 2,500 B` is **permanently stamped `FLAGGED_BURST`** in the immutable chain and surfaced on the public dashboard. |
| **3. Editing Past History** | Alter a past exam score, keystroke count, or remove a `FLAGGED_BURST` entry. | **SHA-256 Hash Chain + Merkle Root Audit:** Mutating a single byte in `ledger/chain.jsonl` or any `ledger/sessions/*.jsonl` breaks every downstream hash and immediately fails `.github/workflows/verify-gym.yml`. |
| **4. Typing Without Understanding** | Type notes manually without actually mastering the underlying invariants or algorithms. | **External Unfakeable Witnesses:** (a) Proctored third-party exams (`AWS SAA-C03 / SAP-C02`, *telc Deutsch B2+ Beruf*), (b) Public rated `Codeforces` / `AtCoder` handles, (c) Upstream Tier-1 DB OSS PRs surviving external maintainer review, (d) Unedited live blank-sheet Twitch speedruns, (e) `FSRS 3×` Successive Relearning logs. |

---

## II. Independent Third-Party Audit (Verify in 10 Seconds)

Any hiring manager, Staff engineer, or skeptical reviewer can independently audit this entire repository with zero third-party Python dependencies:

```bash
git clone https://github.com/<YOUR_HANDLE>/GYM.git
cd GYM
make audit
```

`make audit` executes four independent checks:
1. `python3 scripts/test_gym.py` — Verifies the auditor itself rejects tampered blocks, backdated timestamps, broken Merkle roots, and broken FSRS math (`6/6` tests).
2. `python3 scripts/verify_chain.py` — Walks every block from Genesis (`0000...0000`) to `HEAD` and verifies every referenced 30-second Merkle trace.
3. `python3 scripts/gym_audit_degree.py` — Prints exact verified hours, credits (`0.00 / 108.00`), Merkle trace coverage `%`, Exam count, and Paste-Burst flag count.
4. `python3 scripts/build_dashboard.py --verify` — Proves `README.md` and `docs/index.html` were generated verbatim from `ledger/chain.jsonl` with zero manual inflation.

---

## III. Privacy Guarantee
`gym_tracker.py` and `gym_watch.py` **never** record raw keystrokes, passwords, clipboard contents, or private text. Only quantitative cadence counts, file SHA-256 digests, byte/line deltas, and UTC timestamps are ever persisted.
