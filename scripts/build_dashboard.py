#!/usr/bin/env python3
"""
GYM (ZITP Neo-University) — Granular Mastery Dashboard & GitHub README Builder.

Reads `ledger/chain.jsonl`, `ledger/fsrs_cards.jsonl`, and `til/`, verifies the
SHA-256 breadcrumb chain, and renders:
  1. `README.md`       — Live GitHub landing page with ZITP Grand Seal & Collegia Sigils
  2. `docs/index.html` — Interactive Dark-Academia Obsidian & Imperial Gold Telemetry Console
"""

from __future__ import annotations

import argparse
import html
import json
import shutil
import sys
from collections import defaultdict
from pathlib import Path

from verify_chain import verify

ROOT = Path(__file__).resolve().parent.parent
LEDGER_PATH = ROOT / "ledger" / "chain.jsonl"
README_PATH = ROOT / "README.md"
DOCS_HTML_PATH = ROOT / "docs" / "index.html"

COURSES = [
    ("SYS-601", "P0-#1", "p0", "System Design & HackerRank SWE", "05_system_design_and_eng/README.md", 120.0),
    ("ALG-601", "P0-#1", "p0", "First-Principles Algorithmic Thinker", "07_algorithmic_thinker/README.md", 100.0),
    ("CLD-502", "P0-#2", "p0", "AWS Solutions Architect (SAA -> SAP)", "02_aws_solutions_architect/README.md", 180.0),
    ("GER-402", "P0-#3", "p0", "Deutsch B2 Beruf -> C1 Fluency", "03_deutsch_b2_beruf/README.md", 120.0),
    ("DBS-701", "P0-#4", "p0", "Flagship DBMS v0.1, DST & Tier-1 OSS", "06_dbms_and_oss_creator/README.md", 200.0),
    ("MUS-101", "P1", "p1", "Beginner Piano (Daily 5-5-5 Motor)", "04_piano_beginner/README.md", 40.0),
    ("FIN-501", "P1", "p1", "Institutional Excel & Twitch Speedruns", "excel-portfolio/TWITCH_SPEEDRUN_PLAYBOOK.md", 60.0),
    ("FIN-501b", "P2", "p2", "CFA Level 1 (Staged Exam Window)", "01_cfa_level_1/README.md", 300.0),
    ("SIL-701", "P3 Yao", "p3", "OS Kernels (rCore), Compilers & Silicon", "08_os_compilers_and_silicon/README.md", 180.0),
    ("THY-801", "P3 Yao", "p3", "Complexity, Lattice Crypto & Quantum", "09_theory_crypto_and_quantum/README.md", 160.0),
    ("QNT-801", "P3 Yao", "p3", "Stochastic Calculus, Diffusion & Deep RL", "10_stochastic_ml_rl_and_quant/README.md", 160.0),
    ("PHD-901", "P3 Yao", "p3", "Direct-PhD Research & 8-Reviewer Audit", "11_phd_research_and_ccf_gauntlet/README.md", 200.0),
]

COLLEGIA = [
    ("Accademia Ferri", "DBS-701", "assets/sigils/accademia_ferri.jpg", "100k DST seeds + 3 Tier-1 DB OSS PRs"),
    ("Accademia Euclidea", "ALG-601", "assets/sigils/accademia_euclidea.jpg", "4x 90m HackerRank OAs + Sketch/SkipList"),
    ("Accademia Causalis", "SYS-601", "assets/sigils/accademia_causalis.jpg", "6x Staff Strong Hire + Fencing Chaos Lab"),
    ("Accademia Aetheria", "CLD-502", "assets/sigils/accademia_aetheria.jpg", "SAA-C03 (Day 40) + SAP-C02 Gate C >=90%"),
    ("Der Frankfurter Salon", "GER-402", "assets/sigils/frankfurter_salon.jpg", "2x telc B2+ Beruf >=75% + German CTO Pitch"),
    ("Accademia Linceorum", "PHD-901", "assets/sigils/accademia_linceorum.jpg", "rCore/minidecaf + 8-Reviewer Blind Audit"),
]

VOLUMES = [
    ("Vol I", "Academic Charter, Season I–III & Catalog", "00_ZITP_ADMIN_LATEX/01_ZITP_Academic_Charter_and_Catalog.pdf"),
    ("Vol II", "Official Transcript & Exam Sign-Off Ledger", "00_ZITP_ADMIN_LATEX/02_ZITP_Official_Transcript_and_Exams.pdf"),
    ("Vol III", "The Crucible: Hell Weeks I–IV & Oral Defense", "00_ZITP_ADMIN_LATEX/03_ZITP_Hell_Weeks_and_Oral_Defense_Rubric.pdf"),
    ("Vol IV", "Codex Philosophia, Collegia & XP Economy", "00_ZITP_ADMIN_LATEX/04_ZITP_Codex_Philosophia_Collegia_and_Gamification.pdf"),
    ("Vol V", "Grand Yao Class (Tsinghua) & Metaphysics", "00_ZITP_ADMIN_LATEX/05_ZITP_Yao_Class_Grand_Curriculum_and_Metaphysics.pdf"),
]


def load_chain() -> list[dict]:
    if not LEDGER_PATH.exists():
        return []
    return [json.loads(ln) for ln in LEDGER_PATH.read_text(encoding="utf-8").splitlines() if ln.strip()]


def progress_bar(pct: float, width: int = 12) -> str:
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
    active_days = set()

    for b in sessions:
        c = b["course"]
        m = float(b.get("duration_min", 0.0))
        k = int(b.get("keystrokes", 0))
        xp = int(b.get("xp", 0))
        by_course[c]["minutes"] += m
        by_course[c]["keystrokes"] += k
        by_course[c]["xp"] += xp
        by_course[c]["sessions"] += 1
        zone_min[b.get("zone", "A")] += m
        total_min += m
        total_keys += k
        total_xp += xp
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

    credit_map = {
        "SYS-601": (12, 120.0), "ALG-601": (12, 100.0), "CLD-502": (10, 180.0),
        "GER-402": (8, 120.0), "DBS-701": (16, 200.0), "FIN-501": (6, 60.0),
        "MUS-101": (4, 40.0), "SIL-701": (12, 180.0), "THY-801": (8, 160.0),
        "QNT-801": (10, 160.0), "PHD-901": (10, 200.0),
    }
    credits_earned = round(sum(
        max_cr * min(1.0, (by_course[c]["minutes"] / 60.0) / req_h)
        for c, (max_cr, req_h) in credit_map.items()
    ), 2)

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
        "credits_earned": credits_earned,
        "active_days": len(active_days),
        "fsrs_total": fsrs_total,
        "fsrs_mastered": fsrs_mastered,
        "til_count": til_count,
        "by_course": by_course,
    }


def render_readme(chain: list[dict], stats: dict) -> str:
    head_short = stats["head_hash"][:16]
    rows = []
    for code, tier, _cls, title, link, target_hrs in COURSES:
        c = stats["by_course"][code]
        hrs = c["minutes"] / 60.0
        pct = min(100.0, (hrs / target_hrs) * 100.0) if target_hrs > 0 else 0.0
        bar = progress_bar(pct, 12)
        rows.append(
            f"| **`{code}`** | {tier} | [{title}]({link}) | `{bar}` `{pct:5.1f}%` | `{hrs:.1f}h / {target_hrs:.0f}h` | `{c['keystrokes']:,}` | `{c['xp']:,}` |"
        )
    course_table = "\n".join(rows)

    recent_blocks = list(reversed(chain[-10:]))
    crumb_rows = [
        f"| `#{b['index']}` | `{b['timestamp_utc']}` | **`{b['course']}`** | `{b['zone']}` | `{b['duration_min']}m` | `{b['keystrokes']:,}` | {b['artifact']} | `{b['block_hash'][:12]}...` |"
        for b in recent_blocks
    ]
    crumb_table = "\n".join(crumb_rows)

    sigil_cells = " | ".join(f'<img src="{img}" width="112" alt="{name}"/><br/><sub><b>{name}</b><br/>`{code}`</sub>' for name, code, img, _ in COLLEGIA)
    sigil_align = " | ".join([":-:"] * len(COLLEGIA))
    vol_lines = "\n".join(f"- **[{v} — {title}]({path})**" for v, title, path in VOLUMES)

    return f"""<div align="center">
  <img src="assets/sigils/athenaeum_grand_seal.jpg" width="210" alt="The Athenaeum — Grand Seal" />
  <h1>THE ATHENAEUM — <em>Gymnasion</em> (<code>GYM</code>)</h1>
  <p><em>Nulla Verba Sine Codice, Nulla Theoria Sine Invariante.</em></p>
  <p>A Renaissance-rooted, cryptographically verifiable ledger of first-principles systems, algorithmic, linguistic, and quantitative mastery.</p>

  <p><code>CHAIN: VERIFIED ({stats['blocks']} blocks)</code> &nbsp;·&nbsp; <code>CREDITS: {stats['credits_earned']:.2f}/108</code> &nbsp;·&nbsp; <code>HOURS: {stats['total_hours']}h</code> &nbsp;·&nbsp; <code>KEYSTROKES: {stats['total_keys']:,}</code> &nbsp;·&nbsp; <code>FSRS: {stats['fsrs_mastered']}/{stats['fsrs_total']}</code> &nbsp;·&nbsp; <code>XP: {stats['total_xp']:,}</code></p>
  <p><code>HEAD: {stats['head_hash']}</code></p>
  <p><a href="docs/index.html"><strong>Telemetry Console</strong></a> &nbsp;·&nbsp; <a href="00_START_TODAY_DAY_1.md"><strong>Day I Launchpad</strong></a> &nbsp;·&nbsp; <a href="00_DEGREE_CREDIT_AND_PSET_REQUIREMENTS.md"><strong>108-Credit Standard</strong></a> &nbsp;·&nbsp; <a href="00_ZITP_ADMIN_LATEX/01_ZITP_Academic_Charter_and_Catalog.pdf"><strong>Academic Charter (PDF)</strong></a></p>
</div>

---

## I. The Six Academies (*Accademie*)

| {sigil_cells} |
| {sigil_align} |

---

## II. Verified Telemetry Ledger

| Metric | Verified Value | Audit Mechanism |
| :--- | :---: | :--- |
| **Cryptographic Chain Integrity** | `VERIFIED ({stats['blocks']} blocks)` | Append-only SHA-256 hash chain in [`ledger/chain.jsonl`](ledger/chain.jsonl) |
| **Verified Deep-Work Output** | `{stats['total_hours']} hrs` (`Zone A: {stats['zone_a_hours']}h` · `Zone B: {stats['zone_b_hours']}h`) | Monotonic UTC timestamps + GitHub Actions CI audit |
| **Verified Keystrokes Logged** | `{stats['total_keys']:,}` | Privacy-safe cadence counter (**zero plaintext stored**) |
| **Active Training Days** | `{stats['active_days']} days` | Progressive daily breadcrumb proof |
| **FSRS Memory Cards (90% Target)** | `{stats['fsrs_mastered']} mastered / {stats['fsrs_total']} total` | DSR power-law model + 3× Successive Relearning (`scripts/gym_fsrs.py`) |
| **Atomic Public TILs** | `{stats['til_count']} TIL(s)` | Indexed in [`til/README.md`](til/README.md) via `scripts/gym_til.py` |
| **Cumulative Standing** | `{stats['total_xp']:,} XP` | Earned via labs, timed OAs, OSS PRs, and Hell Weeks |

---

## III. Twelve-Course Mastery Progression

| Code | Priority | Course & Syllabus | Progress | Hours | Keystrokes | XP |
| :---: | :---: | :--- | :--- | :---: | :---: | :---: |
{course_table}

---

## IV. Cryptographic Breadcrumb Trail (Latest 10 Verified Blocks)

| Block | UTC Timestamp | Course | Zone | Duration | Keystrokes | Artifact / Milestone | SHA-256 Proof |
| :-: | :--- | :---: | :---: | :---: | :---: | :--- | :--- |
{crumb_table}

---

## V. Official Five-Volume LaTeX Monograph Suite (`00_ZITP_ADMIN_LATEX/`)

{vol_lines}

---

## VI. Anti-AI-Slop Verification Architecture ("Brick by Brick")

1. **30-Second Merkle Micro-Snapshots (`scripts/gym_watch.py`):** Captures file SHA-256, byte/line deltas, and human deletions (`rev_ratio`) every 30s into `ledger/sessions/*.jsonl`, seals their Merkle Root into `ledger/chain.jsonl`, and **flags paste bursts (`> 2,500 B` in a single 30s tick)**.
2. **Append-Only SHA-256 Chain + GitHub Actions Witness:** Every push runs `test_gym.py`, `verify_chain.py`, and `build_dashboard.py --verify` on GitHub's immutable runners.
3. **External Wall-Clock Proof:** Daily small commits anchor work to GitHub server timestamps (impossible to backdate).
4. **Adversarial & Live Proof:** Failing-to-passing test traces, timed closed-book exams, and unedited blank-sheet Twitch speedruns.

```bash
# Watch homework/code brick-by-brick (30s Merkle snapshots + paste-burst detector)
python3 scripts/gym_watch.py --course CLD-502 --zone A --artifact "AWS Lab L01" --watch 02_aws_solutions_architect/labs/ --xp 150

# Harvest inline Mnemonic Medium (Orbit-style) Q/A cards from Markdown notes into FSRS
python3 scripts/gym_mnemonic.py sync

# Review FSRS DSR spaced-repetition queue (90% retention + 3x Successive Relearning)
python3 scripts/gym_fsrs.py review

# Independently verify the SHA-256 chain & every 30s Merkle trace
python3 scripts/verify_chain.py
```

*(Auto-generated by `scripts/build_dashboard.py` · Chain HEAD `{head_short}`)*
"""


def sync_docs_assets() -> None:
    """Mirror crests and compiled PDFs inside docs/ so GitHub Pages (/docs root) has zero 404s."""
    sigil_dst = ROOT / "docs" / "sigils"
    mono_dst = ROOT / "docs" / "monographs"
    sigil_dst.mkdir(parents=True, exist_ok=True)
    mono_dst.mkdir(parents=True, exist_ok=True)
    for img in (ROOT / "assets" / "sigils").glob("*.jpg"):
        shutil.copy2(img, sigil_dst / img.name)
    for pdf in (ROOT / "00_ZITP_ADMIN_LATEX").glob("*.pdf"):
        shutil.copy2(pdf, mono_dst / pdf.name)


def render_html(chain: list[dict], stats: dict) -> str:
    sigil_cards = []
    for name, code, svg, gate in COLLEGIA:
        img_name = Path(svg).name
        sigil_cards.append(f"""
        <div class="sigil-card" title="{html.escape(gate)}">
          <img src="sigils/{html.escape(img_name)}" alt="{html.escape(name)}" />
          <div class="sigil-name">{html.escape(name)}</div>
          <div class="sigil-code">{html.escape(code)} · LOCKED</div>
          <div class="sigil-gate">{html.escape(gate)}</div>
        </div>""")

    course_cards = []
    for code, tier, tier_cls, title, link, target_hrs in COURSES:
        c = stats["by_course"][code]
        hrs = c["minutes"] / 60.0
        pct = min(100.0, (hrs / target_hrs) * 100.0) if target_hrs > 0 else 0.0
        course_cards.append(f"""
        <div class="course-card" data-tier="{tier_cls}">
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

    vol_cards = []
    for v, title, path in VOLUMES:
        pdf_name = Path(path).name
        vol_cards.append(f"""
        <a class="vol-card" href="monographs/{html.escape(pdf_name)}" target="_blank">
          <span class="vol-tag">{html.escape(v)}</span>
          <span class="vol-title">{html.escape(title)}</span>
          <span class="vol-arrow">PDF ↗</span>
        </a>""")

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
          <td class="mono hash" onclick="copyHash('{html.escape(b['block_hash'])}', this)" title="Click to copy full SHA-256">{html.escape(b['block_hash'][:16])}…</td>
        </tr>""")

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>GYM — ZITP Cryptographic Mastery Console</title>
  <style>
    :root {{
      --bg: #070b14; --panel: #0f172a; --panel-2: #111c33; --border: #1e293b;
      --gold: #d4a853; --gold-soft: rgba(212, 168, 83, 0.14);
      --cobalt: #3b82f6; --green: #22c55e; --violet: #a78bfa;
      --text: #f8fafc; --muted: #94a3b8;
    }}
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    body {{
      font-family: -apple-system, BlinkMacSystemFont, "Inter", "Segoe UI", sans-serif;
      background: radial-gradient(circle at top center, #131d36 0%, var(--bg) 52%);
      color: var(--text); line-height: 1.55; padding: 2rem 1.5rem 4rem;
    }}
    .wrap {{ max-width: 1240px; margin: 0 auto; }}
    header {{
      display: grid; grid-template-columns: 150px 1fr; gap: 1.75rem; align-items: center;
      border: 1px solid rgba(212,168,83,0.45);
      background: linear-gradient(135deg, rgba(15,23,42,0.95), rgba(30,41,59,0.75));
      border-radius: 16px; padding: 1.85rem 2rem; margin-bottom: 1.75rem;
      box-shadow: 0 20px 50px rgba(0,0,0,0.45);
    }}
    @media (max-width: 720px) {{ header {{ grid-template-columns: 1fr; text-align: center; justify-items: center; }} }}
    .seal {{ width: 155px; height: 155px; border-radius: 50%; border: 1px solid rgba(212,168,83,0.45); box-shadow: 0 12px 32px rgba(0,0,0,0.6); }}
    .kicker {{ color: var(--gold); font-size: 0.76rem; letter-spacing: 0.16em; font-weight: 700; text-transform: uppercase; }}
    h1 {{ font-size: 1.95rem; margin: 0.3rem 0; letter-spacing: -0.01em; }}
    .motto {{ color: var(--muted); font-style: italic; font-size: 0.95rem; font-family: Georgia, serif; }}
    .chain-pill {{
      display: inline-flex; align-items: center; gap: 0.5rem; margin-top: 0.9rem;
      background: rgba(34, 197, 94, 0.12); border: 1px solid rgba(34,197,94,0.6);
      color: #86efac; padding: 0.35rem 0.9rem; border-radius: 999px; font-size: 0.8rem; font-family: ui-monospace, monospace;
    }}
    .kpis {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 1rem; margin-bottom: 2rem; }}
    .kpi {{
      background: var(--panel); border: 1px solid var(--border); border-radius: 12px; padding: 1.1rem 1.25rem;
      transition: transform 0.15s ease, border-color 0.15s ease;
    }}
    .kpi:hover {{ transform: translateY(-2px); border-color: rgba(212,168,83,0.45); }}
    .kpi-label {{ color: var(--muted); font-size: 0.74rem; text-transform: uppercase; letter-spacing: 0.1em; }}
    .kpi-val {{ font-size: 1.7rem; font-weight: 700; color: var(--gold); margin-top: 0.2rem; }}
    .kpi-sub {{ color: var(--muted); font-size: 0.78rem; margin-top: 0.15rem; }}
    h2 {{ font-size: 1.1rem; margin: 2rem 0 0.95rem; color: var(--gold); letter-spacing: 0.08em; text-transform: uppercase; }}
    .seasons {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 1rem; margin-bottom: 1.5rem; }}
    @media (max-width: 820px) {{ .seasons {{ grid-template-columns: 1fr; }} }}
    .season {{ background: var(--panel); border: 1px solid var(--border); border-radius: 12px; padding: 1rem 1.15rem; }}
    .season.active {{ border-color: var(--gold); background: linear-gradient(180deg, rgba(212,168,83,0.09), var(--panel)); }}
    .season-tag {{ font-size: 0.72rem; font-weight: 700; letter-spacing: 0.1em; color: var(--gold); text-transform: uppercase; }}
    .season-title {{ font-weight: 700; margin: 0.25rem 0; font-size: 0.98rem; }}
    .season-desc {{ font-size: 0.82rem; color: var(--muted); }}
    .sigils {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(175px, 1fr)); gap: 0.9rem; }}
    .sigil-card {{
      background: var(--panel); border: 1px solid var(--border); border-radius: 12px; padding: 1rem 0.85rem; text-align: center;
      transition: transform 0.18s ease, border-color 0.18s ease;
    }}
    .sigil-card:hover {{ transform: translateY(-3px); border-color: var(--gold); }}
    .sigil-card img {{ width: 112px; height: 112px; object-fit: cover; border-radius: 10px; margin-bottom: 0.65rem; border: 1px solid rgba(212,168,83,0.28); }}
    .sigil-name {{ font-size: 0.86rem; font-weight: 700; }}
    .sigil-code {{ font-size: 0.72rem; color: var(--gold); font-family: ui-monospace, monospace; margin: 0.15rem 0 0.35rem; }}
    .sigil-gate {{ font-size: 0.73rem; color: var(--muted); }}
    .pills {{ display: flex; flex-wrap: wrap; gap: 0.5rem; margin-bottom: 1rem; }}
    .pill {{
      background: var(--panel); border: 1px solid var(--border); color: var(--muted);
      padding: 0.35rem 0.85rem; border-radius: 999px; font-size: 0.78rem; font-weight: 600; cursor: pointer;
    }}
    .pill.active, .pill:hover {{ border-color: var(--gold); color: var(--gold); background: var(--gold-soft); }}
    .grid {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 1rem; }}
    a.course-card {{
      display: block; text-decoration: none; color: inherit;
      background: var(--panel); border: 1px solid var(--border); border-radius: 12px; padding: 1.05rem;
      transition: transform 0.15s ease, border-color 0.15s ease;
    }}
    a.course-card:hover {{ transform: translateY(-2px); border-color: var(--gold); }}
    .course-top {{ display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.4rem; }}
    .code {{ font-family: ui-monospace, monospace; font-weight: 700; color: #93c5fd; font-size: 0.85rem; }}
    .badge {{ font-size: 0.7rem; padding: 0.15rem 0.55rem; border-radius: 999px; font-weight: 700; }}
    .badge.p0 {{ background: var(--gold-soft); color: var(--gold); border: 1px solid var(--gold); }}
    .badge.p1 {{ background: rgba(59,130,246,0.16); color: #93c5fd; }}
    .badge.p2 {{ background: rgba(148,163,184,0.14); color: #cbd5e1; }}
    .badge.p3 {{ background: rgba(167,139,250,0.15); color: #c4b5fd; border: 1px solid rgba(167,139,250,0.4); }}
    .course-title {{ font-size: 0.94rem; font-weight: 600; margin-bottom: 0.7rem; }}
    .bar-bg {{ height: 7px; background: #1e293b; border-radius: 999px; overflow: hidden; margin-bottom: 0.5rem; }}
    .bar-fill {{ height: 100%; background: linear-gradient(90deg, var(--cobalt), var(--gold)); }}
    .course-meta {{ display: flex; justify-content: space-between; font-size: 0.76rem; color: var(--muted); font-family: ui-monospace, monospace; }}
    .vols {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 0.85rem; }}
    a.vol-card {{
      display: flex; flex-direction: column; gap: 0.35rem; text-decoration: none; color: var(--text);
      background: var(--panel); border: 1px solid var(--border); border-radius: 10px; padding: 0.9rem 1rem;
      transition: border-color 0.15s ease;
    }}
    a.vol-card:hover {{ border-color: var(--gold); }}
    .vol-tag {{ font-size: 0.72rem; font-weight: 700; color: var(--gold); font-family: ui-monospace, monospace; }}
    .vol-title {{ font-size: 0.86rem; font-weight: 600; }}
    .vol-arrow {{ font-size: 0.74rem; color: #93c5fd; margin-top: auto; }}
    table {{ width: 100%; border-collapse: collapse; background: var(--panel); border: 1px solid var(--border); border-radius: 12px; overflow: hidden; font-size: 0.84rem; }}
    th, td {{ padding: 0.72rem 0.85rem; text-align: left; border-bottom: 1px solid var(--border); }}
    th {{ background: #0b1222; color: var(--gold); font-size: 0.74rem; text-transform: uppercase; letter-spacing: 0.06em; }}
    .mono {{ font-family: ui-monospace, monospace; font-size: 0.8rem; }}
    .hash {{ color: #86efac; cursor: pointer; }}
    .hash:hover {{ text-decoration: underline; }}
    .filter-bar {{ margin-bottom: 0.75rem; }}
    input.search {{
      background: var(--panel); border: 1px solid var(--border); color: var(--text);
      padding: 0.55rem 0.9rem; border-radius: 8px; width: 320px; font-size: 0.85rem;
    }}
  </style>
</head>
<body>
  <div class="wrap">
    <header>
      <img class="seal" src="sigils/athenaeum_grand_seal.jpg" alt="The Athenaeum — Grand Seal" />
      <div>
      <div class="kicker">THE ATHENAEUM · Schola Polymathica · Repo: GYM (Gymnasion)</div>
      <h1>Cryptographic Mastery &amp; Keystroke Telemetry Console</h1>
        <div class="motto">Nulla Verba Sine Codice, Nulla Theoria Sine Invariante.</div>
        <div class="chain-pill">● SHA-256 CHAIN VERIFIED · {stats['blocks']} BLOCK(S) · HEAD {html.escape(stats['head_hash'][:20])}…</div>
      </div>
    </header>

    <section class="kpis">
      <div class="kpi"><div class="kpi-label">Athenaeum Credits</div><div class="kpi-val">{stats['credits_earned']:.2f}<span style="font-size:0.9rem;color:var(--muted)">/108</span></div><div class="kpi-sub">68 Core · 40 Grand Yao</div></div>
      <div class="kpi"><div class="kpi-label">Verified Deep Work</div><div class="kpi-val">{stats['total_hours']}h</div><div class="kpi-sub">Zone A: {stats['zone_a_hours']}h · Zone B: {stats['zone_b_hours']}h</div></div>
      <div class="kpi"><div class="kpi-label">Verified Keystrokes</div><div class="kpi-val">{stats['total_keys']:,}</div><div class="kpi-sub">30s Merkle + cadence count</div></div>
      <div class="kpi"><div class="kpi-label">ZITP XP Earned</div><div class="kpi-val">{stats['total_xp']:,}</div><div class="kpi-sub">{stats['sessions']} sealed session(s)</div></div>
      <div class="kpi"><div class="kpi-label">Active Days</div><div class="kpi-val">{stats['active_days']}</div><div class="kpi-sub">Latest: {html.escape(stats['head_ts'])}</div></div>
      <div class="kpi"><div class="kpi-label">FSRS &amp; TILs</div><div class="kpi-val">{stats['fsrs_mastered']}/{stats['fsrs_total']}</div><div class="kpi-sub">Mastered cards · {stats['til_count']} TIL(s)</div></div>
    </section>

    <h2>3-Season Zero-Fragmentation Macro Roadmap</h2>
    <section class="seasons">
      <div class="season active"><div class="season-tag">Season I · Days 1–45 (ACTIVE)</div><div class="season-title">Hireability &amp; Cloud Blitz</div><div class="season-desc">40% SYS/ALG · 35% AWS (SAA-C03 by Day 40) · 15% Deutsch · 10% DBMS v0.1 + 5 live apps/wk.</div></div>
      <div class="season"><div class="season-tag">Season II · Days 46–90</div><div class="season-title">SAP-C02 Graduation &amp; DBMS v0.1</div><div class="season-desc">Graduate SAP-C02 (Gate C ≥90%) permanently · Launch DBMS v0.1 (100k DST) on Show HN · telc Mock ≥75%.</div></div>
      <div class="season"><div class="season-tag">Season III · Days 91+</div><div class="season-title">Sovereign Creator &amp; Grand Yao</div><div class="season-desc">1,000★ Flagship DBMS v0.2 · Tier-1 OSS Perf PR · Top-0.1% Offers · Unlock Tsinghua Yao Frontier.</div></div>
    </section>

    <h2>The Six Renaissance Academies (Accademie)</h2>
    <section class="sigils">{''.join(sigil_cards)}</section>

    <h2>Granular 12-Course Mastery Progression</h2>
    <div class="pills">
      <button class="pill active" onclick="filterTier('all', this)">All (12)</button>
      <button class="pill" onclick="filterTier('p0', this)">P0 Active Sprint (5)</button>
      <button class="pill" onclick="filterTier('p1', this)">P1 Showcase (2)</button>
      <button class="pill" onclick="filterTier('p2', this)">P2 Staged (1)</button>
      <button class="pill" onclick="filterTier('p3', this)">P3 Grand Yao (4)</button>
    </div>
    <section class="grid" id="courses">{''.join(course_cards)}</section>

    <h2>Official 5-Volume ZITP LaTeX Library</h2>
    <section class="vols">{''.join(vol_cards)}</section>

    <h2>Cryptographic Breadcrumb Trail (Click Any Hash to Copy)</h2>
    <div class="filter-bar">
      <input class="search" id="filter" type="text" placeholder="Filter by course code (e.g. CLD-502, DBS-701)..." />
    </div>
    <table>
      <thead>
        <tr><th>Block</th><th>UTC Timestamp</th><th>Course</th><th>Zone</th><th>Dur</th><th>Keystrokes</th><th>Artifact</th><th>SHA-256 Proof</th></tr>
      </thead>
      <tbody id="crumbs">{''.join(crumb_items)}</tbody>
    </table>
  </div>
  <script>
    function filterTier(tier, btn) {{
      document.querySelectorAll('.pill').forEach(p => p.classList.remove('active'));
      btn.classList.add('active');
      document.querySelectorAll('#courses .course-card').forEach(card => {{
        card.style.display = (tier === 'all' || card.dataset.tier === tier) ? '' : 'none';
      }});
    }}
    function copyHash(fullHash, el) {{
      navigator.clipboard?.writeText(fullHash);
      const prev = el.textContent;
      el.textContent = 'COPIED ✓';
      setTimeout(() => el.textContent = prev, 1100);
    }}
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
    sync_docs_assets()
    README_PATH.write_text(readme_text, encoding="utf-8")
    DOCS_HTML_PATH.write_text(html_text, encoding="utf-8")
    print(f"[GYM DASHBOARD] Generated {README_PATH.name} and docs/index.html ({stats['blocks']} blocks).")


if __name__ == "__main__":
    main()
