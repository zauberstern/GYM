#!/usr/bin/env python3
"""
GYM (ZITP Neo-University) — Granular Mastery Dashboard & GitHub README Builder.

Reads `ledger/chain.jsonl`, verifies the SHA-256 breadcrumb chain, and renders:
  1. `README.md`       — Live GitHub repository landing page & cryptographic audit table
  2. `docs/index.html` — Interactive Obsidian & Imperial Gold GitHub Pages Telemetry Console
"""

from __future__ import annotations

import argparse
import html
import json
import sys
from collections import defaultdict
from pathlib import Path

from verify_chain import verify

ROOT = Path(__file__).resolve().parent.parent
LEDGER_PATH = ROOT / "ledger" / "chain.jsonl"
README_PATH = ROOT / "README.md"
DOCS_HTML_PATH = ROOT / "docs" / "index.html"

COURSES = [
    ("SYS-601", "P0-#1", "System Design & HackerRank SWE", "05_system_design_and_eng/README.md", 120.0),
    ("ALG-601", "P0-#1", "First-Principles Algorithmic Thinker", "07_algorithmic_thinker/README.md", 100.0),
    ("CLD-502", "P0-#2", "AWS Solutions Architect (SAA -> SAP)", "02_aws_solutions_architect/README.md", 180.0),
    ("GER-402", "P0-#3", "Deutsch B2 Beruf -> C1 Fluency", "03_deutsch_b2_beruf/README.md", 120.0),
    ("DBS-701", "P0-#4", "Flagship DBMS v0.1, DST & Tier-1 OSS", "06_dbms_and_oss_creator/README.md", 200.0),
    ("MUS-101", "P1", "Beginner Piano (Daily 5-5-5 Motor)", "04_piano_beginner/README.md", 40.0),
    ("FIN-501", "P1", "Institutional Excel & Twitch Speedruns", "excel-portfolio/TWITCH_SPEEDRUN_PLAYBOOK.md", 60.0),
    ("FIN-501b", "P2", "CFA Level 1 (Staged Exam Window)", "01_cfa_level_1/README.md", 300.0),
    ("SIL-701", "P3 Yao", "OS Kernels (rCore), Compilers & Silicon", "08_os_compilers_and_silicon/README.md", 180.0),
    ("THY-801", "P3 Yao", "Complexity, Lattice Crypto & Quantum", "09_theory_crypto_and_quantum/README.md", 160.0),
    ("QNT-801", "P3 Yao", "Stochastic Calculus, Diffusion & Deep RL", "10_stochastic_ml_rl_and_quant/README.md", 160.0),
    ("PHD-901", "P3 Yao", "Direct-PhD Research & 8-Reviewer Audit", "11_phd_research_and_ccf_gauntlet/README.md", 200.0),
]


def load_chain() -> list[dict]:
    if not LEDGER_PATH.exists():
        return []
    return [json.loads(ln) for ln in LEDGER_PATH.read_text(encoding="utf-8").splitlines() if ln.strip()]


def progress_bar(pct: float, width: int = 16) -> str:
    clamped = max(0.0, min(100.0, pct))
    filled = int(round((clamped / 100.0) * width))
    return "█" * filled + "░" * (width - filled)


def compute_stats(chain: list[dict]) -> dict:
    sessions = [b for b in chain if b.get("course") != "GENESIS"]
    by_course = defaultdict(lambda: {"minutes": 0.0, "keystrokes": 0, "xp": 0, "sessions": 0})
    zone_min = defaultdict(float)
    total_min = 0.0
    total_keys = 0
    total_xp = 0
    total_lines = 0
    active_days = set()

    for b in sessions:
        c = b["course"]
        m = float(b.get("duration_min", 0.0))
        k = int(b.get("keystrokes", 0))
        xp = int(b.get("xp", 0))
        la = int(b.get("lines_added", 0))
        by_course[c]["minutes"] += m
        by_course[c]["keystrokes"] += k
        by_course[c]["xp"] += xp
        by_course[c]["sessions"] += 1
        zone_min[b.get("zone", "A")] += m
        total_min += m
        total_keys += k
        total_xp += xp
        total_lines += la
        ts = b.get("timestamp_utc", "")
        if len(ts) >= 10:
            active_days.add(ts[:10])

    fsrs_path = ROOT / "ledger" / "fsrs_cards.jsonl"
    fsrs_total = fsrs_mastered = 0
    if fsrs_path.exists():
        for ln in fsrs_path.read_text(encoding="utf-8").splitlines():
            if ln.strip():
                fsrs_total += 1
                if json.loads(ln).get("mastered"):
                    fsrs_mastered += 1

    til_dir = ROOT / "til"
    til_count = sum(1 for p in til_dir.rglob("*.md") if p.name != "README.md") if til_dir.exists() else 0

    return {
        "blocks": len(chain),
        "sessions": len(sessions),
        "head_hash": chain[-1]["block_hash"] if chain else "0" * 64,
        "head_ts": chain[-1]["timestamp_utc"] if chain else "—",
        "total_hours": round(total_min / 60.0, 2),
        "zone_a_hours": round(zone_min["A"] / 60.0, 2),
        "zone_b_hours": round((zone_min["B"] + zone_min["LAB"] + zone_min["EXAM"]) / 60.0, 2),
        "total_keys": total_keys,
        "total_xp": total_xp,
        "total_lines": total_lines,
        "active_days": len(active_days),
        "fsrs_total": fsrs_total,
        "fsrs_mastered": fsrs_mastered,
        "til_count": til_count,
        "by_course": by_course,
    }


def render_readme(chain: list[dict], stats: dict) -> str:
    head_short = stats["head_hash"][:16]
    rows = []
    for code, tier, title, link, target_hrs in COURSES:
        c = stats["by_course"][code]
        hrs = c["minutes"] / 60.0
        pct = min(100.0, (hrs / target_hrs) * 100.0) if target_hrs > 0 else 0.0
        bar = progress_bar(pct, 12)
        rows.append(
            f"| **`{code}`** | {tier} | [{title}]({link}) | `{bar}` `{pct:5.1f}%` | `{hrs:.1f}h / {target_hrs:.0f}h` | `{c['keystrokes']:,}` | `{c['xp']:,}` |"
        )
    course_table = "\n".join(rows)

    recent_blocks = list(reversed(chain[-10:]))
    crumb_rows = []
    for b in recent_blocks:
        crumb_rows.append(
            f"| `#{b['index']}` | `{b['timestamp_utc']}` | **`{b['course']}`** | `{b['zone']}` | `{b['duration_min']}m` | `{b['keystrokes']:,}` | {b['artifact']} | `{b['block_hash'][:12]}...` |"
        )
    crumb_table = "\n".join(crumb_rows)

    return f"""# 🏛️ GYM — Zauberstern Institute of Technology & Polymathematics (ZITP)

> ***Nulla Verba Sine Codice, Nulla Theoria Sine Invariante.***
> A **cryptographically verifiable, keystroke-tracked Neo-University** proving progressive, first-principles engineering mastery in public — from AWS & Staff System Design to a science-based DBMS, Executive German, and Tsinghua Yao-Class frontiers.

![Chain Status](https://img.shields.io/badge/SHA--256_CHAIN-VERIFIED-16a34a?style=for-the-badge)
![Blocks](https://img.shields.io/badge/BLOCKS-{stats['blocks']}-0f172a?style=for-the-badge)
![Verified Keystrokes](https://img.shields.io/badge/KEYSTROKES-{stats['total_keys']:,}-b48a3e?style=for-the-badge)
![Deep Work](https://img.shields.io/badge/VERIFIED_HOURS-{stats['total_hours']}h-1d4ed8?style=for-the-badge)
![XP](https://img.shields.io/badge/ZITP_XP-{stats['total_xp']:,}-7c3aed?style=for-the-badge)

**Cryptographic HEAD:** `{stats['head_hash']}` (`{stats['head_ts']}`)
**Verify Locally Anytime:** `python3 scripts/verify_chain.py` · **Interactive Dashboard:** [`docs/index.html`](docs/index.html)

---

## 📊 Live Mastery Telemetry Snapshot

| Metric | Verified Value | Audit Mechanism |
| :--- | :---: | :--- |
| **Cryptographic Chain Integrity** | `VERIFIED ({stats['blocks']} blocks)` | Append-only SHA-256 hash chain in [`ledger/chain.jsonl`](ledger/chain.jsonl) |
| **Verified Deep-Work Output** | `{stats['total_hours']} hrs` (`Zone A: {stats['zone_a_hours']}h` · `Zone B: {stats['zone_b_hours']}h`) | Monotonic UTC timestamps + GitHub Actions CI audit |
| **Verified Keystrokes Logged** | `{stats['total_keys']:,}` | Privacy-safe cadence counter (counts keystrokes & WPM only — **zero plaintext stored**) |
| **Active Training Days** | `{stats['active_days']} days` | Progressive daily breadcrumb proof |
| **FSRS Memory Cards (90% Target)** | `{stats['fsrs_mastered']} mastered / {stats['fsrs_total']} total` | DSR power-law model + 3× Successive Relearning (`scripts/gym_fsrs.py`) |
| **Atomic Public TILs** | `{stats['til_count']} TIL(s)` | Indexed in [`til/README.md`](til/README.md) via `scripts/gym_til.py` |
| **Cumulative ZITP XP** | `{stats['total_xp']:,} XP` | Earned via labs, timed OAs, OSS PRs, and Hell Weeks |

---

## 🎯 Granular 12-Course Mastery Progression

| Code | Priority | Course & Syllabus | Progress | Hours | Keystrokes | XP |
| :---: | :---: | :--- | :--- | :---: | :---: | :---: |
{course_table}

---

## 🔗 Cryptographic Breadcrumb Trail (Latest 10 Verified Blocks)

Every session is chained via `block_hash = SHA256(prev_hash || timestamp_utc || telemetry_payload)`. Retroactive tampering breaks every downstream hash and fails GitHub Actions CI.

| Block | UTC Timestamp | Course | Zone | Duration | Keystrokes | Artifact / Milestone | SHA-256 Proof |
| :-: | :--- | :---: | :---: | :---: | :---: | :--- | :--- |
{crumb_table}

---

## 📜 Official ZITP Neo-University LaTeX Publications (`00_ZITP_ADMIN_LATEX/`)

- **[Vol I — Academic Charter, Season I–III Roadmap & Course Catalog](00_ZITP_ADMIN_LATEX/01_ZITP_Academic_Charter_and_Catalog.pdf)**
- **[Vol II — Official Academic Transcript & Exam Sign-Off Ledger](00_ZITP_ADMIN_LATEX/02_ZITP_Official_Transcript_and_Exams.pdf)**
- **[Vol III — The Crucible Manual: Hell Weeks I–IV & 16-Question Oral Defense Bank](00_ZITP_ADMIN_LATEX/03_ZITP_Hell_Weeks_and_Oral_Defense_Rubric.pdf)**
- **[Vol IV — Codex Philosophia, Secret Collegia, Simulated Faculty & XP Economy](00_ZITP_ADMIN_LATEX/04_ZITP_Codex_Philosophia_Collegia_and_Gamification.pdf)**
- **[Vol V — Grand Yao Class (Tsinghua IIIS/DCST) Curriculum & Metaphysics](00_ZITP_ADMIN_LATEX/05_ZITP_Yao_Class_Grand_Curriculum_and_Metaphysics.pdf)**

---

## 🛡️ Anti-AI-Slop Verification Architecture ("Brick by Brick")

Anyone can paste LLM output into a repo and claim they studied it. `GYM` makes human authorship **falsifiable and auditable** across 4 orthogonal layers:
1. **30-Second Merkle Micro-Snapshots (`scripts/gym_watch.py`):** Records file SHA-256, byte/line deltas, and deletions (`rev_ratio`) every 30s into `ledger/sessions/*.jsonl`, seals their Merkle Root into `ledger/chain.jsonl`, and **automatically flags paste bursts (`> 2,500 B` in a single 30s tick)**.
2. **Append-Only SHA-256 Chain + GitHub Actions Witness:** Every push runs `scripts/verify_chain.py` on GitHub's immutable runners, checking monotonic UTC timestamps, block hashes, and every session's Merkle tree.
3. **External Wall-Clock Proof:** Daily small commits (and optional `git commit -S` + OpenTimestamps) anchor work to GitHub's server push timestamps — impossible to backdate retroactively.
4. **Adversarial & Live Proof:** Failing-to-passing test traces, timed closed-book exams, and unedited blank-sheet Twitch speedruns.

## ⚡ How to Log & Verify Sessions

```bash
# 1. RECOMMENDED: Watch homework/code brick-by-brick (30s Merkle snapshots + paste-burst detector)
python3 scripts/gym_watch.py --course DBS-701 --zone A --artifact "WAL CRC32C" \\
  --watch path/to/file.rs --interval 30 --xp 150

# 2. Live privacy-safe terminal keystroke cadence session (press Ctrl+D to seal SHA-256 block)
python3 scripts/gym_tracker.py live --course CLD-502 --zone A --artifact "AWS Lab L01" --xp 150

# 3. Independently audit the entire SHA-256 chain AND every 30s Merkle micro-trace
python3 scripts/verify_chain.py
```

*(Auto-generated by `scripts/build_dashboard.py` · Chain HEAD `{head_short}`)*
"""


def render_html(chain: list[dict], stats: dict) -> str:
    course_cards = []
    for code, tier, title, link, target_hrs in COURSES:
        c = stats["by_course"][code]
        hrs = c["minutes"] / 60.0
        pct = min(100.0, (hrs / target_hrs) * 100.0) if target_hrs > 0 else 0.0
        tier_cls = "p0" if tier.startswith("P0") else ("p1" if tier == "P1" else "p3")
        course_cards.append(f"""
        <div class="course-card">
          <div class="course-top">
            <span class="code">{html.escape(code)}</span>
            <span class="badge {tier_cls}">{html.escape(tier)}</span>
          </div>
          <div class="course-title">{html.escape(title)}</div>
          <div class="bar-bg"><div class="bar-fill" style="width:{pct:.1f}%"></div></div>
          <div class="course-meta">
            <span>{hrs:.1f}h / {target_hrs:.0f}h ({pct:.1f}%)</span>
            <span>{c['keystrokes']:,} keys · {c['xp']:,} XP</span>
          </div>
        </div>""")

    crumb_items = []
    for b in reversed(chain):
        crumb_items.append(f"""
        <tr data-course="{html.escape(b['course'])}">
          <td class="mono">#{b['index']}</td>
          <td class="mono">{html.escape(b['timestamp_utc'])}</td>
          <td><span class="code">{html.escape(b['course'])}</span></td>
          <td class="mono">{html.escape(b['zone'])}</td>
          <td class="mono">{b['duration_min']}m</td>
          <td class="mono">{b['keystrokes']:,}</td>
          <td>{html.escape(b['artifact'])}</td>
          <td class="mono hash" title="{html.escape(b['block_hash'])}">{html.escape(b['block_hash'][:16])}…</td>
        </tr>""")

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>GYM — ZITP Cryptographic Mastery Dashboard</title>
  <style>
    :root {{
      --bg: #0b1120; --panel: #111827; --border: #1f2937;
      --gold: #d4a853; --cobalt: #3b82f6; --green: #22c55e;
      --text: #f1f5f9; --muted: #94a3b8;
    }}
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    body {{
      font-family: -apple-system, BlinkMacSystemFont, "Inter", "Segoe UI", sans-serif;
      background: var(--bg); color: var(--text); line-height: 1.5; padding: 2rem;
    }}
    .wrap {{ max-width: 1200px; margin: 0 auto; }}
    header {{
      border: 1px solid var(--gold); background: linear-gradient(135deg, #0f172a, #1e293b);
      border-radius: 12px; padding: 2rem; margin-bottom: 1.75rem;
    }}
    .kicker {{ color: var(--gold); font-size: 0.78rem; letter-spacing: 0.14em; font-weight: 700; text-transform: uppercase; }}
    h1 {{ font-size: 2rem; margin: 0.35rem 0; }}
    .motto {{ color: var(--muted); font-style: italic; font-size: 0.95rem; }}
    .chain-pill {{
      display: inline-flex; align-items: center; gap: 0.5rem; margin-top: 1rem;
      background: rgba(34, 197, 94, 0.12); border: 1px solid var(--green);
      color: #86efac; padding: 0.35rem 0.85rem; border-radius: 999px; font-size: 0.82rem; font-family: ui-monospace, monospace;
    }}
    .kpis {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 1rem; margin-bottom: 2rem; }}
    .kpi {{
      background: var(--panel); border: 1px solid var(--border); border-radius: 10px; padding: 1.1rem 1.25rem;
    }}
    .kpi-label {{ color: var(--muted); font-size: 0.78rem; text-transform: uppercase; letter-spacing: 0.08em; }}
    .kpi-val {{ font-size: 1.65rem; font-weight: 700; color: var(--gold); margin-top: 0.2rem; }}
    .kpi-sub {{ color: var(--muted); font-size: 0.8rem; margin-top: 0.15rem; }}
    h2 {{ font-size: 1.2rem; margin: 1.5rem 0 0.9rem; color: var(--gold); letter-spacing: 0.04em; }}
    .grid {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 1rem; }}
    .course-card {{
      background: var(--panel); border: 1px solid var(--border); border-radius: 10px; padding: 1rem;
    }}
    .course-top {{ display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.4rem; }}
    .code {{ font-family: ui-monospace, monospace; font-weight: 700; color: #93c5fd; font-size: 0.85rem; }}
    .badge {{ font-size: 0.7rem; padding: 0.15rem 0.5rem; border-radius: 999px; font-weight: 700; }}
    .badge.p0 {{ background: rgba(212,168,83,0.18); color: var(--gold); border: 1px solid var(--gold); }}
    .badge.p1 {{ background: rgba(59,130,246,0.15); color: #93c5fd; }}
    .badge.p3 {{ background: rgba(148,163,184,0.15); color: #cbd5e1; }}
    .course-title {{ font-size: 0.94rem; font-weight: 600; margin-bottom: 0.65rem; }}
    .bar-bg {{ height: 7px; background: #1e293b; border-radius: 999px; overflow: hidden; margin-bottom: 0.5rem; }}
    .bar-fill {{ height: 100%; background: linear-gradient(90deg, var(--cobalt), var(--gold)); }}
    .course-meta {{ display: flex; justify-content: space-between; font-size: 0.76rem; color: var(--muted); font-family: ui-monospace, monospace; }}
    table {{ width: 100%; border-collapse: collapse; background: var(--panel); border: 1px solid var(--border); border-radius: 10px; overflow: hidden; font-size: 0.85rem; }}
    th, td {{ padding: 0.7rem 0.85rem; text-align: left; border-bottom: 1px solid var(--border); }}
    th {{ background: #0f172a; color: var(--gold); font-size: 0.76rem; text-transform: uppercase; letter-spacing: 0.06em; }}
    .mono {{ font-family: ui-monospace, monospace; font-size: 0.8rem; }}
    .hash {{ color: #86efac; }}
    .filter-bar {{ margin-bottom: 0.75rem; }}
    input.search {{
      background: var(--panel); border: 1px solid var(--border); color: var(--text);
      padding: 0.5rem 0.85rem; border-radius: 8px; width: 300px; font-size: 0.85rem;
    }}
  </style>
</head>
<body>
  <div class="wrap">
    <header>
      <div class="kicker">Zauberstern Institute of Technology &amp; Polymathematics (ZITP) · Repo: GYM</div>
      <h1>Cryptographic Mastery &amp; Keystroke Telemetry Console</h1>
      <div class="motto">Nulla Verba Sine Codice, Nulla Theoria Sine Invariante.</div>
      <div class="chain-pill">● SHA-256 CHAIN VERIFIED · {stats['blocks']} BLOCK(S) · HEAD {html.escape(stats['head_hash'][:20])}…</div>
    </header>

    <section class="kpis">
      <div class="kpi"><div class="kpi-label">Verified Deep Work</div><div class="kpi-val">{stats['total_hours']}h</div><div class="kpi-sub">Zone A: {stats['zone_a_hours']}h · Zone B: {stats['zone_b_hours']}h</div></div>
      <div class="kpi"><div class="kpi-label">Verified Keystrokes</div><div class="kpi-val">{stats['total_keys']:,}</div><div class="kpi-sub">Privacy-safe cadence count</div></div>
      <div class="kpi"><div class="kpi-label">ZITP XP Earned</div><div class="kpi-val">{stats['total_xp']:,}</div><div class="kpi-sub">{stats['sessions']} sealed session(s)</div></div>
      <div class="kpi"><div class="kpi-label">Active Days</div><div class="kpi-val">{stats['active_days']}</div><div class="kpi-sub">Latest: {html.escape(stats['head_ts'])}</div></div>
      <div class="kpi"><div class="kpi-label">FSRS &amp; TILs</div><div class="kpi-val">{stats['fsrs_mastered']}/{stats['fsrs_total']}</div><div class="kpi-sub">Mastered cards · {stats['til_count']} TIL(s)</div></div>
    </section>

    <h2>Granular 12-Course Mastery Progression</h2>
    <section class="grid">{''.join(course_cards)}</section>

    <h2>Cryptographic Breadcrumb Trail (Append-Only SHA-256 Ledger)</h2>
    <div class="filter-bar">
      <input class="search" id="filter" type="text" placeholder="Filter by course code (e.g. CLD-502, DBS-701)..." />
    </div>
    <table>
      <thead>
        <tr><th>Block</th><th>UTC Timestamp</th><th>Course</th><th>Zone</th><th>Dur</th><th>Keystrokes</th><th>Artifact</th><th>SHA-256 Hash</th></tr>
      </thead>
      <tbody id="crumbs">{''.join(crumb_items)}</tbody>
    </table>
  </div>
  <script>
    document.getElementById('filter').addEventListener('input', e => {{
      const q = e.target.value.trim().toUpperCase();
      document.querySelectorAll('#crumbs tr').forEach(tr => {{
        tr.style.display = (!q || tr.dataset.course.includes(q)) ? '' : 'none';
      }});
    }});
  </script>
</body>
</html>
"""


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--verify", action="store_true", help="Exit non-zero if README/HTML are out of sync")
    args = parser.parse_args()

    ok, msg = verify()
    if not ok:
        print(f"ERROR: {msg}", file=sys.stderr)
        sys.exit(1)

    chain = load_chain()
    stats = compute_stats(chain)
    readme_text = render_readme(chain, stats)
    html_text = render_html(chain, stats)

    if args.verify:
        if not README_PATH.exists() or README_PATH.read_text(encoding="utf-8") != readme_text:
            print("ERROR: README.md is out of sync with ledger/chain.jsonl", file=sys.stderr)
            sys.exit(1)
        if not DOCS_HTML_PATH.exists() or DOCS_HTML_PATH.read_text(encoding="utf-8") != html_text:
            print("ERROR: docs/index.html is out of sync with ledger/chain.jsonl", file=sys.stderr)
            sys.exit(1)
        print("[GYM DASHBOARD] README.md and docs/index.html match ledger/chain.jsonl.")
        return

    DOCS_HTML_PATH.parent.mkdir(parents=True, exist_ok=True)
    README_PATH.write_text(readme_text, encoding="utf-8")
    DOCS_HTML_PATH.write_text(html_text, encoding="utf-8")
    print(f"[GYM DASHBOARD] Generated {README_PATH.name} and docs/index.html ({stats['blocks']} blocks).")


if __name__ == "__main__":
    main()
