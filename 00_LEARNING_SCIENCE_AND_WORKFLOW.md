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
| **4. Spaced Repetition (SRS)** | Ebbinghaus / Cepeda et al. | Convert every missed invariant, SQL/DB edge case, algorithm trick, and German *Redemittel* into atomic Anki cards (`1d → 3d → 7d → 21d`). |
| **5. Interleaving** | Rohrer & Taylor (2007) | Mix problem categories in every Friday/weekend recitation so your brain learns **problem discrimination** (*which* tool applies), not just execution. |
| **6. Feynman Public Proof-of-Work** | Nestojko et al. (2014) | Learn with the expectation of teaching. Every major module ends with a public artifact: a benchmarked PR, a clean GitHub repo, an architecture RFC, a blog post, or a live Twitch build. |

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
