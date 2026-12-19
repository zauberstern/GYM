# 🧠 Learning Science Constitution & GitHub Creator Hireability Engine

This document defines the **non-negotiable pedagogical engine** and **career-leverage flywheel** governing every track in `50_MASTERY_AND_LIFESTYLE/`.

---

## 1. The 6 Scientifically Proven Learning Laws

Every study block must obey these six empirically validated principles — passive highlighting and endless video bingeing are banned.

| Law | Evidence Base | Operational Rule in This Workspace |
| :--- | :--- | :--- |
| **1. Testing Effect (Active Recall)** | Roediger & Karpicke (2006) | Close the book/video after every 25 minutes and write down the core mechanism, invariant, or formula **from a blank page**. |
| **2. Desirable Difficulty & Generation** | Bjork & Bjork (2011) | Struggle for **15–25 minutes** on every algorithm, design prompt, or DB bug before consulting hints. Attempting and failing wires stronger retrieval cues than reading the answer first. |
| **3. Deliberate Practice** | Ericsson (1993) | Never grind what you already know. Work strictly at the **edge of failure**, log every miss in an `ERROR_LOG`, and isolate the exact sub-skill until 3 consecutive clean reps. |
| **4. FSRS Spaced Repetition & Successive Relearning** | Ye et al. (KDD 2022) · Rawson & Dunlosky (2013/2018) · Cepeda et al. (*Psych Bull* 2006) | Run `scripts/gym_fsrs.py` (**DSR power-law model**: Difficulty, Stability, Retrievability targeting 90% retention with 20–30% fewer reviews) and require **3 consecutive clean spaced recalls** (`criterion_streak >= 3`, `S >= 21d`) before marking a concept `MASTERED`. |
| **5. Pretesting & Forward Testing Effect** | Kornell et al. (2009) · Pan & Sana (2021) · Szpunar et al. (*PNAS* 2013) | **Pretest for 3 minutes before opening any chapter/PDF** (primes encoding 1.5–2×) and run a **5-minute interpolated quiz between Zone A sprints** to reset proactive interference and potentiate new learning. |
| **6. Analogical Encoding & Mnemonic Medium** | Gentner et al. (2003) · Matuschak & Nielsen (*Orbit* / *Quantum Country*) | Pair every system with its **hard structural/philosophical parallel** (doubles transfer to unseen problems) and embed inline `<!-- Q: ... --><!-- A: ... -->` prompts in Markdown notes harvested automatically via `scripts/gym_mnemonic.py sync`. |
| **7. Waking Micro-Rest (20× Neural Replay)** | Bönstrup et al. (*Current Biology* 2019) · Buch et al. (*Cell Reports* 2021) · Rasch & Born (2013) | During motor/procedural sprints (**Piano `MUS-101`** & **Twitch Keyboard Excel `FIN-501`**), take **10-second eyes-closed micro-breaks** every 10–30 seconds of intense drilling to trigger 20× compressed neural replay, plus protect `7.5h` sleep consolidation. |
| **8. Feynman, Protégé Effect & TIL Proof-of-Work** | Nestojko et al. (2014) · Bisra et al. (2018) · `simonw/til` · `build-your-own-x` | Ship daily atomic TILs (`scripts/gym_til.py`), 30-second Merkle-verified builds (`scripts/gym_watch.py`), benchmarked OSS PRs, and live Twitch speedruns. |

---

## 2. The Standard Weekly Course Workflow (5-Stage Loop)

Every active track executes the same university/conservatory cycle:

```mermaid
flowchart LR
    R["1. Readings\n(Papers & Books)"] --> L["2. Lectures\n(Feynman Synthesis)"]
    L --> C["3. Recitations\n(Timed Drills & SRS)"]
    C --> A["4. Assignments\n(OSS PRs & Capstones)"]
    A --> E["5. Exams\n(Proctored Mocks & Chaos Audits)"]
    E -->|Error Log -> Anki| C
```

1. **Readings (`01_readings/`):** Read with a concrete question in mind (SQ3R). Extract 3–5 falsifiable claims or invariants.
2. **Lectures (`02_lectures/`):** Produce a 1-page Feynman note with an ASCII/Mermaid diagram and failure-mode table — no copy-pasting.
3. **Recitations (`03_recitations/`):** Timed, closed-book drills (HackerRank/ICPC timer, 45-min whiteboard, 30-min German output, BA II Plus blind drills). Every miss enters `ERROR_LOG` → Anki.
4. **Assignments (`04_assignments/`):** Real-world engineering artifacts — merged open-source PRs, deterministic simulation tests, benchmarked DBMS modules, German client escalations, live Excel models.
5. **Exams (`05_exams/`):** High-fidelity, timed simulations with strict **Go / No-Go Gates** (Jepsen fault injection, 90-min HackerRank SWE assessments, Staff mock interviews, *telc B2+ Beruf* full mocks).

---

## 3. The High-Starred GitHub Creator & Hireability Flywheel

In a hyper-competitive SWE / Staff / Quant market, resumes get filtered; **public engineering artifacts that engineers actually star, fork, and cite** bypass ATS filters completely.

### Architectural Rule (`AGENTS.md` Compliance)
- **Never nest external codebases inside `zauberstern`.** All GitHub repos live in their own clean directories (registered in `20_VENTURES_AND_GITHUB/portfolio_registry.yaml`).
- `50_MASTERY_AND_LIFESTYLE/` holds the **curricula, RFCs, benchmark logs, launch checklists, and study records**.

### The 4-Layer GitHub Portfolio ("One Flagship Star + High-Signal Decore")

| Layer | Role in Hireability | Target Repos & Public Proof |
| :--- | :--- | :--- |
| **1. Flagship Star Project** | Proves you can architect & ship hard systems from first principles | **Science-Based DBMS** (see `06_dbms_and_oss_creator/`): MVCC + LSM/B-epsilon-tree + Vectorized Execution + Deterministic Simulation Testing (DST) + Benchmarks vs SQLite/DuckDB/RocksDB. |
| **2. Tier-1 OSS Contributions** | Proves you can navigate massive codebases & pass Staff-level code review | Merged PRs in **PostgreSQL, DuckDB, Apache DataFusion, Turso/Limbo, TiKV, or ClickHouse** (bugs, fuzzers, optimizer rules, storage internals). |
| **3. High-Starred "Decore" Repos** | Multiplies GitHub discovery, followers, and recruiter inbound | (a) *Visual System Design & Runnable Chaos Labs* (Track 5)<br>(b) *Algorithmic Invariants & Proof Notebook* (Track 7)<br>(c) *Institutional Excel/Quant Models + Twitch Speedruns* (`excel-portfolio/`) |
| **4. Distribution & Virality Loop** | Turns great engineering into stars, inbound DMs, and offers | Every milestone ships with: **1 clean README with benchmark charts + GIF/architecture diagram** → **1 deep-dive technical post** (Show HN / r/programming / r/rust / r/Database / Lobste.rs / LinkedIn) → **1 live Twitch build or 5-min demo video**. |

### GitHub Star-Magnet Quality Bar (Non-Negotiable)
1. **Zero-Friction Quickstart:** `cargo run` / `docker run` / single binary working in `< 60 seconds`.
2. **Reproducible Benchmarks:** Never claim "fast" — publish exact hardware specs, methodology, p50/p95/p99 latency, and throughput plots.
3. **Deterministic Simulation / Chaos Proof:** Show a fuzzing/DST seed that survives 100,000 injected crashes/packet-drops with zero corruption.
4. **Weekly Public Cadence:** Ship 1 visible artifact/PR/devlog every week so your GitHub graph and technical writing compound.
