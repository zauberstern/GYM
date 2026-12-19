#!/usr/bin/env python3
"""
THE ATHENAEUM (GYM) — 100% Observability Telemetry Console & README Builder.

Reads `ledger/chain.jsonl`, `ledger/fsrs_cards.jsonl`, and `til/`, verifies the
SHA-256 + Merkle breadcrumb chain, mirrors static assets into `docs/` for zero-404
GitHub Pages hosting, and renders:
  1. `README.md`       — Minimalist editorial GitHub landing page
  2. `docs/index.html` — High-density Swiss-Editorial / Observatory Telemetry Console
"""

from __future__ import annotations

import argparse
import html
import json
import shutil
import sys
from collections import defaultdict
from datetime import datetime, timedelta, timezone
from pathlib import Path

from verify_chain import verify

ROOT = Path(__file__).resolve().parent.parent
LEDGER_PATH = ROOT / "ledger" / "chain.jsonl"
README_PATH = ROOT / "README.md"
DOCS_HTML_PATH = ROOT / "docs" / "index.html"

# (code, priority_label, tier_cls, title, syllabus_link, target_hours, max_credits)
COURSES = [
    ("SYS-601", "P0-#1", "p0", "System Design & HackerRank SWE", "05_system_design_and_eng/README.md", 120.0, 12),
    ("ALG-601", "P0-#1", "p0", "Algorithmic Thinker & ITMO Gauntlet", "07_algorithmic_thinker/README.md", 100.0, 12),
    ("CLD-502", "P0-#2", "p0", "AWS Solutions Architect (SAA -> SAP)", "02_aws_solutions_architect/README.md", 180.0, 10),
    ("GER-402", "P0-#3", "p0", "Deutsch B2 Beruf -> C1 Fluency", "03_deutsch_b2_beruf/README.md", 120.0, 8),
    ("DBS-701", "P0-#4", "p0", "Flagship DBMS v0.1, DST & Tier-1 OSS", "06_dbms_and_oss_creator/README.md", 200.0, 16),
    ("MUS-101", "P1", "p1", "Beginner Piano (Daily 5-5-5 Motor)", "04_piano_beginner/README.md", 40.0, 4),
    ("FIN-501", "P1", "p1", "Institutional Excel & Twitch Speedruns", "excel-portfolio/TWITCH_SPEEDRUN_PLAYBOOK.md", 60.0, 6),
    ("FIN-501b", "P2", "p2", "CFA Level 1 (Staged Exam Window)", "01_cfa_level_1/README.md", 300.0, 0),
    ("SIL-701", "P3 Yao", "p3", "OS Kernels (rCore), Compilers & Silicon", "08_os_compilers_and_silicon/README.md", 180.0, 12),
    ("THY-801", "P3 Yao", "p3", "Complexity, Lattice Crypto & Quantum", "09_theory_crypto_and_quantum/README.md", 160.0, 8),
    ("QNT-801", "P3 Yao", "p3", "Stochastic Calculus, Diffusion & Deep RL", "10_stochastic_ml_rl_and_quant/README.md", 160.0, 10),
    ("PHD-901", "P3 Yao", "p3", "Direct-PhD Research & 8-Reviewer Audit", "11_phd_research_and_ccf_gauntlet/README.md", 200.0, 10),
]

COLLEGIA = [
    ("Accademia Ferri", "DBS-701", "assets/sigils/accademia_ferri.jpg", "100k DST seeds + 3 Tier-1 DB OSS PRs"),
    ("Accademia Euclidea", "ALG-601", "assets/sigils/accademia_euclidea.jpg", "4x 90m HackerRank OAs + ITMO Stress Kit"),
    ("Accademia Causalis", "SYS-601", "assets/sigils/accademia_causalis.jpg", "6x Staff Strong Hire + Fencing Chaos Lab"),
    ("Accademia Aetheria", "CLD-502", "assets/sigils/accademia_aetheria.jpg", "SAA-C03 (Day 40) + SAP-C02 Gate C >=90%"),
    ("Der Frankfurter Salon", "GER-402", "assets/sigils/frankfurter_salon.jpg", "2x telc B2+ Beruf >=75% + German CTO Pitch"),
    ("Accademia Linceorum", "PHD-901", "assets/sigils/accademia_linceorum.jpg", "rCore/minidecaf + 8-Reviewer Blind Audit"),
]

VOLUMES = [
    ("Vol. I", "Academic Charter, Season I–III & Catalog", "00_ZITP_ADMIN_LATEX/01_ZITP_Academic_Charter_and_Catalog.pdf"),
    ("Vol. II", "Official Transcript & Exam Sign-Off Ledger", "00_ZITP_ADMIN_LATEX/02_ZITP_Official_Transcript_and_Exams.pdf"),
    ("Vol. III", "The Crucible: Hell Weeks I–IV & Oral Defense", "00_ZITP_ADMIN_LATEX/03_ZITP_Hell_Weeks_and_Oral_Defense_Rubric.pdf"),
    ("Vol. IV", "Codex Philosophia, Accademie & XP Economy", "00_ZITP_ADMIN_LATEX/04_ZITP_Codex_Philosophia_Collegia_and_Gamification.pdf"),
    ("Vol. V", "Grand Yao Class (Tsinghua) & Metaphysics", "00_ZITP_ADMIN_LATEX/05_ZITP_Yao_Class_Grand_Curriculum_and_Metaphysics.pdf"),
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
    by_course = defaultdict(lambda: {
        "minutes": 0.0, "keystrokes": 0, "xp": 0, "sessions": 0,
        "merkle": 0, "last_ts": "—", "fsrs_mastered": 0, "fsrs_total": 0,
    })
    by_day: dict[str, dict[str, float]] = defaultdict(lambda: {"minutes": 0.0, "keystrokes": 0})
    zone_min = defaultdict(float)
    total_min = 0.0
    total_keys = 0
    total_xp = 0
    total_added = 0
    total_deleted = 0
    merkle_sessions = 0
    exam_sessions = 0
    paste_flags = 0

    for b in sessions:
        c = b["course"]
        m = float(b.get("duration_min", 0.0))
        k = int(b.get("keystrokes", 0))
        xp = int(b.get("xp", 0))
        note = b.get("note", "")
        ts = b.get("timestamp_utc", "")

        by_course[c]["minutes"] += m
        by_course[c]["keystrokes"] += k
        by_course[c]["xp"] += xp
        by_course[c]["sessions"] += 1
        by_course[c]["last_ts"] = ts[:10] if len(ts) >= 10 else "—"

        if "merkle=" in note:
            merkle_sessions += 1
            by_course[c]["merkle"] += 1
        if "FLAGGED_BURST" in note:
            paste_flags += 1
        if b.get("zone") == "EXAM":
            exam_sessions += 1

        zone_min[b.get("zone", "A")] += m
        total_min += m
        total_keys += k
        total_xp += xp
        total_added += int(b.get("lines_added", 0))
        total_deleted += int(b.get("lines_deleted", 0))
        if len(ts) >= 10:
            by_day[ts[:10]]["minutes"] += m
            by_day[ts[:10]]["keystrokes"] += k

    fsrs_path = ROOT / "ledger" / "fsrs_cards.jsonl"
    fsrs_total = fsrs_mastered = 0
    if fsrs_path.exists():
        for ln in fsrs_path.read_text(encoding="utf-8").splitlines():
            if ln.strip():
                card = json.loads(ln)
                fsrs_total += 1
                cc = card.get("course", "")
                if cc:
                    by_course[cc]["fsrs_total"] += 1
                if card.get("mastered"):
                    fsrs_mastered += 1
                    if cc:
                        by_course[cc]["fsrs_mastered"] += 1

    til_dir = ROOT / "til"
    til_count = sum(1 for p in til_dir.rglob("*.md") if p.name != "README.md") if til_dir.exists() else 0

    credits_earned = round(sum(
        max_cr * min(1.0, (by_course[code]["minutes"] / 60.0) / target_hrs)
        for code, _t, _c, _title, _link, target_hrs, max_cr in COURSES
        if max_cr > 0
    ), 2)

    merkle_pct = round((merkle_sessions / len(sessions)) * 100.0, 1) if sessions else 0.0
    zone_a_hrs = round(zone_min["A"] / 60.0, 2)
    zone_b_hrs = round((zone_min["B"] + zone_min["LAB"] + zone_min["EXAM"]) / 60.0, 2)
    zone_a_pct = round((zone_a_hrs / max(zone_a_hrs + zone_b_hrs, 0.01)) * 100.0, 1) if (zone_a_hrs + zone_b_hrs) > 0 else 0.0

    return {
        "blocks": len(chain),
        "sessions": len(sessions),
        "head_hash": chain[-1]["block_hash"] if chain else "0" * 64,
        "head_ts": chain[-1]["timestamp_utc"] if chain else "—",
        "total_hours": round(total_min / 60.0, 2),
        "zone_a_hours": zone_a_hrs,
        "zone_b_hours": zone_b_hrs,
        "zone_a_pct": zone_a_pct,
        "total_keys": total_keys,
        "total_xp": total_xp,
        "total_added": total_added,
        "total_deleted": total_deleted,
        "merkle_sessions": merkle_sessions,
        "merkle_pct": merkle_pct,
        "exam_sessions": exam_sessions,
        "paste_flags": paste_flags,
        "credits_earned": credits_earned,
        "active_days": len(by_day),
        "by_day": by_day,
        "fsrs_total": fsrs_total,
        "fsrs_mastered": fsrs_mastered,
        "til_count": til_count,
        "by_course": by_course,
    }


def build_heatmap_svg(by_day: dict[str, dict[str, float]], head_ts: str) -> str:
    """Render a crisp 16-week (112-day) monochrome-gold activity matrix SVG."""
    try:
        anchor = datetime.strptime(head_ts[:10], "%Y-%m-%d").replace(tzinfo=timezone.utc)
    except Exception:
        anchor = datetime(2026, 12, 19, tzinfo=timezone.utc)

    start = anchor - timedelta(days=111)
    cell = 13
    gap = 3
    rects = []
    for idx in range(112):
        d = start + timedelta(days=idx)
        key = d.strftime("%Y-%m-%d")
        mins = by_day[key]["minutes"] if key in by_day else 0.0
        keys = int(by_day[key]["keystrokes"]) if key in by_day else 0
        if mins == 0:
            fill = "#12161F"
        elif mins < 60:
            fill = "#4A3A1E"
        elif mins < 180:
            fill = "#7D612F"
        elif mins < 360:
            fill = "#AD8744"
        else:
            fill = "#DFB76B"
        col = idx // 7
        row = idx % 7
        x = col * (cell + gap)
        y = row * (cell + gap)
        title = f"{key}: {mins:.0f}m · {keys:,} keys"
        rects.append(
            f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="2" fill="{fill}" stroke="#1C212B" stroke-width="0.6">'
            f"<title>{title}</title></rect>"
        )
    w = 16 * (cell + gap)
    h = 7 * (cell + gap)
    return f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="112-Day Verified Telemetry Heatmap">{"".join(rects)}</svg>'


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


def render_readme(chain: list[dict], stats: dict) -> str:
    head_short = stats["head_hash"][:16]
    rows = []
    for code, tier, _cls, title, link, target_hrs, max_cr in COURSES:
        c = stats["by_course"][code]
        hrs = c["minutes"] / 60.0
        pct = min(100.0, (hrs / target_hrs) * 100.0) if target_hrs > 0 else 0.0
        bar = progress_bar(pct, 12)
        cr_earned = round(max_cr * min(1.0, hrs / target_hrs), 2) if max_cr > 0 else 0.0
        cr_str = f"`{cr_earned:.1f}/{max_cr}`" if max_cr > 0 else "`—`"
        rows.append(
            f"| **`{code}`** | {tier} | [{title}]({link}) | {cr_str} | `{bar}` `{pct:5.1f}%` | `{hrs:.1f}h / {target_hrs:.0f}h` | `{c['keystrokes']:,}` | `{c['xp']:,}` |"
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
    flag_status = "0 (CLEAN)" if stats["paste_flags"] == 0 else f"{stats['paste_flags']} FLAGGED"

    return f"""<div align="center">
  <img src="assets/sigils/athenaeum_grand_seal.jpg" width="210" alt="The Athenaeum — Grand Seal" />
  <h1>THE ATHENAEUM — <em>Gymnasion</em> (<code>GYM</code>)</h1>
  <p><em>Nulla Verba Sine Codice, Nulla Theoria Sine Invariante.</em></p>
  <p>A Renaissance-rooted, cryptographically verifiable ledger of first-principles systems, algorithmic, linguistic, and quantitative mastery.</p>

  <p><code>CHAIN: VERIFIED ({stats['blocks']} blocks)</code> &nbsp;·&nbsp; <code>CREDITS: {stats['credits_earned']:.2f}/108</code> &nbsp;·&nbsp; <code>MERKLE: {stats['merkle_pct']}%</code> &nbsp;·&nbsp; <code>PASTE FLAGS: {flag_status}</code> &nbsp;·&nbsp; <code>KEYSTROKES: {stats['total_keys']:,}</code> &nbsp;·&nbsp; <code>XP: {stats['total_xp']:,}</code></p>
  <p><code>HEAD: {stats['head_hash']}</code></p>
  <p><a href="docs/index.html"><strong>Observatory Console</strong></a> &nbsp;·&nbsp; <a href="00_START_TODAY_DAY_1.md"><strong>Day I Launchpad</strong></a> &nbsp;·&nbsp; <a href="00_DEGREE_CREDIT_AND_PSET_REQUIREMENTS.md"><strong>108-Credit Standard</strong></a> &nbsp;·&nbsp; <a href="00_ACADEMIC_INTEGRITY_AND_THREAT_MODEL.md"><strong>Threat Model</strong></a> &nbsp;·&nbsp; <a href="00_ZITP_ADMIN_LATEX/01_ZITP_Academic_Charter_and_Catalog.pdf"><strong>Charter (PDF)</strong></a></p>
</div>

---

## I. The Six Academies (*Accademie*)

| {sigil_cells} |
| {sigil_align} |

---

## II. Verified Observability Ledger

| Metric | Verified Value | Audit Mechanism |
| :--- | :---: | :--- |
| **Cryptographic Chain Integrity** | `VERIFIED ({stats['blocks']} blocks)` | Append-only SHA-256 hash chain in [`ledger/chain.jsonl`](ledger/chain.jsonl) |
| **Athenaeum Degree Progress** | `{stats['credits_earned']:.2f} / 108.00 cr` | Tsinghua/KAIST/SNU volume bar ([108-Credit Standard](00_DEGREE_CREDIT_AND_PSET_REQUIREMENTS.md)) |
| **Brick-by-Brick Merkle Coverage** | `{stats['merkle_sessions']}/{stats['sessions']} ({stats['merkle_pct']}%)` | 30-second file SHA-256 micro-traces (`scripts/gym_watch.py`) |
| **Paste-Burst Anomaly Detector** | `{flag_status}` | Permanently flags any single 30s burst `> 2,500 B` ([Threat Model](00_ACADEMIC_INTEGRITY_AND_THREAT_MODEL.md)) |
| **Verified Deep-Work Output** | `{stats['total_hours']} hrs` (`Zone A: {stats['zone_a_hours']}h` · `Zone B: {stats['zone_b_hours']}h`) | Ericsson 5.5h/day novel-synthesis cap + monotonic UTC timestamps |
| **Verified Keystrokes & Diffs** | `{stats['total_keys']:,} keys` (`+{stats['total_added']} / -{stats['total_deleted']} LOC`) | Privacy-safe cadence counter (**zero plaintext stored**) |
| **FSRS Memory Cards (90% Target)** | `{stats['fsrs_mastered']} mastered / {stats['fsrs_total']} total` | DSR power-law model + 3× Successive Relearning (`scripts/gym_fsrs.py`) |
| **Atomic Public TILs & Exams** | `{stats['til_count']} TIL(s)` · `{stats['exam_sessions']} Exam(s)` | Indexed in [`til/README.md`](til/README.md) & CI verified |

---

## III. Twelve-Course Mastery Matrix

| Code | Priority | Course & Syllabus | Credits | Progress | Hours | Keystrokes | XP |
| :---: | :---: | :--- | :---: | :--- | :---: | :---: | :---: |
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

## VI. Independent Verification (`10-Second Audit`)

```bash
# Independently verify all 6 cryptographic/FSRS tests, every SHA-256 block,
# every 30s Merkle trace, the 108-credit degree audit, and dashboard consistency:
make audit

# Watch homework/code brick-by-brick (30s Merkle snapshots + paste-burst detector):
python3 scripts/gym_watch.py --course CLD-502 --zone A --artifact "AWS Lab L01" --watch 02_aws_solutions_architect/labs/ --xp 150

# Harvest inline Mnemonic Medium (Orbit-style) Q/A cards & review FSRS queue:
make sync && make review
```

*(Auto-generated by `scripts/build_dashboard.py` · Chain HEAD `{head_short}`)*
"""


def render_html(chain: list[dict], stats: dict) -> str:
    heatmap_svg = build_heatmap_svg(stats["by_day"], stats["head_ts"])
    flag_color = "#2E8B57" if stats["paste_flags"] == 0 else "#C53030"
    flag_label = "0 ANOMALIES (CLEAN ORGANIC)" if stats["paste_flags"] == 0 else f"{stats['paste_flags']} FLAGGED BURST(S)"

    sigil_cards = []
    for name, code, img, gate in COLLEGIA:
        img_name = Path(img).name
        sigil_cards.append(f"""
        <div class="sigil-cell" title="{html.escape(gate)}">
          <img src="sigils/{html.escape(img_name)}" alt="{html.escape(name)}" />
          <div class="sigil-name">{html.escape(name)}</div>
          <div class="sigil-code">{html.escape(code)} · LOCKED</div>
          <div class="sigil-gate">{html.escape(gate)}</div>
        </div>""")

    course_rows = []
    for code, tier, tier_cls, title, _link, target_hrs, max_cr in COURSES:
        c = stats["by_course"][code]
        hrs = c["minutes"] / 60.0
        pct = min(100.0, (hrs / target_hrs) * 100.0) if target_hrs > 0 else 0.0
        cr_earned = round(max_cr * min(1.0, hrs / target_hrs), 2) if max_cr > 0 else 0.0
        m_pct = round((c["merkle"] / c["sessions"]) * 100.0) if c["sessions"] > 0 else 0
        standing = "COMPLETE" if pct >= 100.0 else ("ACTIVE" if hrs > 0 else "PENDING")
        course_rows.append(f"""
        <tr data-tier="{tier_cls}">
          <td class="mono gold">{html.escape(code)}</td>
          <td class="mono muted">{html.escape(tier)}</td>
          <td><strong>{html.escape(title)}</strong></td>
          <td class="mono">{cr_earned:.1f}/{max_cr if max_cr else '—'}</td>
          <td class="bar-cell">
            <div class="mini-bar"><div class="mini-fill" style="width:{pct:.1f}%"></div></div>
            <span class="mono muted">{hrs:.1f}h / {target_hrs:.0f}h</span>
          </td>
          <td class="mono">{m_pct}%</td>
          <td class="mono">{c['keystrokes']:,}</td>
          <td class="mono">{c['fsrs_mastered']}/{c['fsrs_total']}</td>
          <td class="mono">{c['xp']:,}</td>
          <td class="mono muted">{html.escape(c['last_ts'])}</td>
          <td class="mono status-{standing.lower()}">{standing}</td>
        </tr>""")

    vol_links = []
    for v, title, path in VOLUMES:
        pdf_name = Path(path).name
        vol_links.append(f"""
        <a class="vol-row" href="monographs/{html.escape(pdf_name)}" target="_blank">
          <span class="mono gold">{html.escape(v)}</span>
          <span class="vol-name">{html.escape(title)}</span>
          <span class="mono muted">PDF ↗</span>
        </a>""")

    crumb_items = []
    for b in reversed(chain):
        note = b.get("note", "")
        has_merkle = "merkle=" in note
        is_flagged = "FLAGGED_BURST" in note
        audit_tag = '<span class="tag-flag">BURST</span>' if is_flagged else ('<span class="tag-ok">MERKLE</span>' if has_merkle else '<span class="tag-std">SEALED</span>')
        crumb_items.append(f"""
        <tr data-course="{html.escape(b['course'])}">
          <td class="mono muted">#{b['index']}</td>
          <td class="mono">{html.escape(b['timestamp_utc'])}</td>
          <td class="mono gold">{html.escape(b['course'])}</td>
          <td class="mono">{html.escape(b['zone'])}</td>
          <td class="mono">{b['duration_min']}m</td>
          <td class="mono">{b['keystrokes']:,}</td>
          <td>{html.escape(b['artifact'])}</td>
          <td>{audit_tag}</td>
          <td class="mono hash" onclick="copyHash('{html.escape(b['block_hash'])}', this)" title="Click to copy full SHA-256">{html.escape(b['block_hash'][:16])}…</td>
        </tr>""")

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>THE ATHENAEUM (GYM) — Observability &amp; Cryptographic Ledger</title>
  <style>
    :root {{
      --bg: #07090D; --surface: #0C0F16; --line: #1C212B; --line-strong: #2A3140;
      --ivory: #EDE8DC; --muted: #8892A2; --gold: #C69B53; --gold-dim: rgba(198,155,83,0.12);
      --green: #2E8B57; --crimson: #B22222;
    }}
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    body {{
      background: var(--bg); color: var(--ivory);
      font-family: -apple-system, BlinkMacSystemFont, "Inter", "Helvetica Neue", sans-serif;
      font-size: 14px; line-height: 1.55; padding: 2.2rem 1.5rem 4rem;
      -webkit-font-smoothing: antialiased;
    }}
    .wrap {{ max-width: 1280px; margin: 0 auto; }}
    .serif {{ font-family: Georgia, "Times New Roman", serif; }}
    .mono {{ font-family: ui-monospace, "SF Mono", Menlo, monospace; font-variant-numeric: tabular-nums; font-size: 12px; }}
    .gold {{ color: var(--gold); }}
    .muted {{ color: var(--muted); }}

    /* Masthead */
    header {{
      display: grid; grid-template-columns: 128px 1fr auto; gap: 1.75rem; align-items: center;
      border-top: 2px solid var(--gold); border-bottom: 1px solid var(--line-strong);
      padding: 1.75rem 0; margin-bottom: 1.75rem;
    }}
    @media (max-width: 820px) {{ header {{ grid-template-columns: 1fr; text-align: left; }} }}
    .seal {{ width: 124px; height: 124px; border-radius: 50%; border: 1px solid var(--gold); display: block; }}
    .kicker {{ font-size: 11px; letter-spacing: 0.18em; text-transform: uppercase; color: var(--gold); font-weight: 600; }}
    h1 {{ font-family: Georgia, "Times New Roman", serif; font-size: 28px; font-weight: 400; letter-spacing: 0.02em; margin: 0.25rem 0; }}
    .motto {{ font-family: Georgia, serif; font-style: italic; color: var(--muted); font-size: 14px; }}
    .status-col {{ text-align: right; }}
    @media (max-width: 820px) {{ .status-col {{ text-align: left; }} }}
    .verdict {{
      display: inline-block; border: 1px solid var(--green); color: #7FD19E;
      padding: 4px 10px; font-size: 11px; letter-spacing: 0.1em; font-weight: 600;
    }}
    .head-sha {{ margin-top: 6px; color: var(--muted); font-size: 11px; }}

    /* Telemetry Strip */
    .strip {{
      display: grid; grid-template-columns: repeat(6, 1fr); border: 1px solid var(--line);
      background: var(--surface); margin-bottom: 2rem;
    }}
    @media (max-width: 980px) {{ .strip {{ grid-template-columns: repeat(3, 1fr); }} }}
    @media (max-width: 560px) {{ .strip {{ grid-template-columns: repeat(2, 1fr); }} }}
    .metric {{ padding: 1rem 1.1rem; border-right: 1px solid var(--line); border-bottom: 1px solid var(--line); }}
    .metric-k {{ font-size: 10px; letter-spacing: 0.12em; text-transform: uppercase; color: var(--muted); }}
    .metric-v {{ font-family: ui-monospace, Menlo, monospace; font-size: 20px; font-weight: 600; color: var(--ivory); margin: 4px 0 2px; }}
    .metric-s {{ font-size: 11px; color: var(--muted); }}

    /* Section Headings */
    .sec-head {{
      display: flex; justify-content: space-between; align-items: baseline;
      border-bottom: 1px solid var(--line-strong); padding-bottom: 0.45rem; margin: 2.2rem 0 1rem;
    }}
    .sec-head h2 {{ font-family: Georgia, serif; font-size: 16px; font-weight: 400; letter-spacing: 0.06em; text-transform: uppercase; color: var(--gold); }}
    .sec-head span {{ font-size: 11px; color: var(--muted); }}

    /* Observability Split (Heatmap + Zone/Integrity Panel) */
    .obs-grid {{ display: grid; grid-template-columns: 1.35fr 1fr; gap: 1.25rem; }}
    @media (max-width: 900px) {{ .obs-grid {{ grid-template-columns: 1fr; }} }}
    .panel {{ background: var(--surface); border: 1px solid var(--line); padding: 1.15rem 1.25rem; }}
    .panel-title {{ font-size: 11px; letter-spacing: 0.12em; text-transform: uppercase; color: var(--gold); margin-bottom: 0.75rem; }}
    .heatmap-wrap {{ overflow-x: auto; padding-bottom: 4px; }}
    .zone-bar {{ display: flex; height: 8px; background: #141923; border: 1px solid var(--line); margin: 0.5rem 0 0.75rem; }}
    .zone-a {{ background: var(--gold); }}
    .zone-b {{ background: #475569; }}
    .kv-list {{ display: grid; gap: 0.45rem; font-size: 12px; }}
    .kv {{ display: flex; justify-content: space-between; border-bottom: 1px dotted var(--line); padding-bottom: 0.35rem; }}

    /* Accademie Grid */
    .sigils {{ display: grid; grid-template-columns: repeat(6, 1fr); border-top: 1px solid var(--line); border-left: 1px solid var(--line); }}
    @media (max-width: 980px) {{ .sigils {{ grid-template-columns: repeat(3, 1fr); }} }}
    @media (max-width: 560px) {{ .sigils {{ grid-template-columns: repeat(2, 1fr); }} }}
    .sigil-cell {{
      background: var(--surface); border-right: 1px solid var(--line); border-bottom: 1px solid var(--line);
      padding: 1rem 0.75rem; text-align: center;
    }}
    .sigil-cell img {{ width: 96px; height: 96px; object-fit: cover; border: 1px solid var(--line-strong); margin-bottom: 0.55rem; }}
    .sigil-name {{ font-family: Georgia, serif; font-size: 13px; color: var(--ivory); }}
    .sigil-code {{ font-family: ui-monospace, Menlo, monospace; font-size: 10px; color: var(--gold); margin: 2px 0 4px; }}
    .sigil-gate {{ font-size: 11px; color: var(--muted); line-height: 1.35; }}

    /* Filter Pills & Tables */
    .controls {{ display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 0.75rem; margin-bottom: 0.75rem; }}
    .pills {{ display: flex; gap: 0.4rem; flex-wrap: wrap; }}
    .pill {{
      background: var(--surface); border: 1px solid var(--line-strong); color: var(--muted);
      padding: 4px 11px; font-size: 11px; letter-spacing: 0.06em; text-transform: uppercase; cursor: pointer;
    }}
    .pill.active, .pill:hover {{ border-color: var(--gold); color: var(--gold); background: var(--gold-dim); }}
    input.search {{
      background: var(--surface); border: 1px solid var(--line-strong); color: var(--ivory);
      padding: 5px 10px; width: 280px; font-size: 12px; font-family: ui-monospace, Menlo, monospace;
    }}
    .table-wrap {{ overflow-x: auto; border: 1px solid var(--line); background: var(--surface); }}
    table {{ width: 100%; border-collapse: collapse; }}
    th, td {{ padding: 0.62rem 0.75rem; text-align: left; border-bottom: 1px solid var(--line); white-space: nowrap; }}
    th {{ background: #090C12; color: var(--gold); font-size: 10px; letter-spacing: 0.1em; text-transform: uppercase; font-weight: 600; }}
    tr:hover td {{ background: #101520; }}
    .bar-cell {{ display: flex; align-items: center; gap: 8px; }}
    .mini-bar {{ width: 72px; height: 5px; background: #171D28; }}
    .mini-fill {{ height: 100%; background: var(--gold); }}
    .status-complete {{ color: #7FD19E; }}
    .status-active {{ color: var(--gold); }}
    .status-pending {{ color: var(--muted); }}
    .tag-ok {{ border: 1px solid var(--green); color: #7FD19E; padding: 1px 6px; font-size: 10px; font-family: ui-monospace, monospace; }}
    .tag-std {{ border: 1px solid var(--line-strong); color: var(--muted); padding: 1px 6px; font-size: 10px; font-family: ui-monospace, monospace; }}
    .tag-flag {{ border: 1px solid var(--crimson); color: #F87171; padding: 1px 6px; font-size: 10px; font-family: ui-monospace, monospace; }}
    .hash {{ color: #7FD19E; cursor: pointer; }}
    .hash:hover {{ text-decoration: underline; }}

    /* Monographs & Audit Footer */
    .vols {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(230px, 1fr)); border-top: 1px solid var(--line); border-left: 1px solid var(--line); }}
    a.vol-row {{
      display: flex; flex-direction: column; gap: 4px; text-decoration: none; color: var(--ivory);
      background: var(--surface); border-right: 1px solid var(--line); border-bottom: 1px solid var(--line);
      padding: 0.9rem 1rem;
    }}
    a.vol-row:hover {{ background: #111723; }}
    .vol-name {{ font-family: Georgia, serif; font-size: 13px; }}
    .audit-bar {{
      margin-top: 2rem; border: 1px solid var(--line-strong); background: var(--surface);
      padding: 0.9rem 1.15rem; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 0.75rem;
    }}
  </style>
</head>
<body>
  <div class="wrap">
    <header>
      <img class="seal" src="sigils/athenaeum_grand_seal.jpg" alt="The Athenaeum — Grand Seal" />
      <div>
        <div class="kicker">The Athenaeum · Schola Polymathica · Gymnasion (GYM)</div>
        <h1>Cryptographic Mastery &amp; Observability Ledger</h1>
        <div class="motto">Nulla Verba Sine Codice, Nulla Theoria Sine Invariante.</div>
      </div>
      <div class="status-col">
        <div class="verdict mono">SHA-256 CHAIN VERIFIED · {stats['blocks']} BLOCK(S)</div>
        <div class="head-sha mono">HEAD {html.escape(stats['head_hash'][:24])}…</div>
        <div class="head-sha mono">UTC {html.escape(stats['head_ts'])}</div>
      </div>
    </header>

    <section class="strip">
      <div class="metric"><div class="metric-k">Degree Credits</div><div class="metric-v">{stats['credits_earned']:.2f}<span class="muted" style="font-size:13px">/108</span></div><div class="metric-s">68 Core · 40 Grand Yao</div></div>
      <div class="metric"><div class="metric-k">Verified Hours</div><div class="metric-v">{stats['total_hours']}h</div><div class="metric-s">Zone A {stats['zone_a_hours']}h · B {stats['zone_b_hours']}h</div></div>
      <div class="metric"><div class="metric-k">Merkle Coverage</div><div class="metric-v">{stats['merkle_pct']}%</div><div class="metric-s">{stats['merkle_sessions']}/{stats['sessions']} brick-by-brick</div></div>
      <div class="metric"><div class="metric-k">Keystrokes &amp; LOC</div><div class="metric-v">{stats['total_keys']:,}</div><div class="metric-s">+{stats['total_added']} / -{stats['total_deleted']} lines</div></div>
      <div class="metric"><div class="metric-k">FSRS 3x Mastery</div><div class="metric-v">{stats['fsrs_mastered']}/{stats['fsrs_total']}</div><div class="metric-s">90% DSR · {stats['til_count']} TIL(s)</div></div>
      <div class="metric"><div class="metric-k">Paste-Burst Audit</div><div class="metric-v" style="color:{flag_color};font-size:15px;padding-top:4px">{stats['paste_flags']} FLAGS</div><div class="metric-s">{flag_label}</div></div>
    </section>

    <div class="sec-head">
      <h2>I. Deep-Work Cadence &amp; Integrity Observability</h2>
      <span class="mono">112-DAY ROLLING MATRIX · ERICSSON 5.5H ZONE-A CAP</span>
    </div>
    <section class="obs-grid">
      <div class="panel">
        <div class="panel-title">16-Week Verified Output Heatmap (Hover Any Day)</div>
        <div class="heatmap-wrap">{heatmap_svg}</div>
        <div class="mono muted" style="margin-top:8px">Active Days: {stats['active_days']} · Sealed Sessions: {stats['sessions']} · Proctored Exams: {stats['exam_sessions']}</div>
      </div>
      <div class="panel">
        <div class="panel-title">Cognitive Partition &amp; Anti-Slop Telemetry</div>
        <div class="mono muted">Zone A Novel Synthesis ({stats['zone_a_pct']}%) vs. Zone B Execution</div>
        <div class="zone-bar">
          <div class="zone-a" style="width:{stats['zone_a_pct']}%"></div>
          <div class="zone-b" style="width:{max(0.0, 100.0 - stats['zone_a_pct']) if stats['sessions'] > 0 else 0.0}%"></div>
        </div>
        <div class="kv-list mono">
          <div class="kv"><span class="muted">Active Macro-Season</span><span class="gold">SEASON I (Days 1–45 · Cloud &amp; SWE Blitz)</span></div>
          <div class="kv"><span class="muted">Priority Stack</span><span>#1 SYS/ALG · #2 AWS · #3 GER · #4 DBMS</span></div>
          <div class="kv"><span class="muted">Cumulative XP Standing</span><span>{stats['total_xp']:,} XP</span></div>
          <div class="kv"><span class="muted">Paste-Burst Threshold</span><span>&gt; 2,500 B / 30s tick (Auto-Flagged)</span></div>
        </div>
      </div>
    </section>

    <div class="sec-head">
      <h2>II. Twelve-Course Granular Mastery Matrix</h2>
      <span class="mono">BENCHMARKED TO TSINGHUA YAO CLASS · KAIST · SNU · ITMO</span>
    </div>
    <div class="controls">
      <div class="pills">
        <button class="pill active" onclick="filterTier('all', this)">All (12)</button>
        <button class="pill" onclick="filterTier('p0', this)">P0 Active (5)</button>
        <button class="pill" onclick="filterTier('p1', this)">P1 Showcase (2)</button>
        <button class="pill" onclick="filterTier('p2', this)">P2 Staged (1)</button>
        <button class="pill" onclick="filterTier('p3', this)">P3 Grand Yao (4)</button>
      </div>
    </div>
    <div class="table-wrap">
      <table>
        <thead>
          <tr><th>Code</th><th>Tier</th><th>Course</th><th>Credits</th><th>Verified Hours</th><th>Merkle</th><th>Keystrokes</th><th>FSRS</th><th>XP</th><th>Last Active</th><th>Standing</th></tr>
        </thead>
        <tbody id="course-rows">{''.join(course_rows)}</tbody>
      </table>
    </div>

    <div class="sec-head">
      <h2>III. The Six Renaissance Academies (Accademie)</h2>
      <span class="mono">UNLOCKED STRICTLY BY FALSIFIABLE INITIATION GATES</span>
    </div>
    <section class="sigils">{''.join(sigil_cards)}</section>

    <div class="sec-head">
      <h2>IV. Official Five-Volume LaTeX Monograph Suite</h2>
      <span class="mono">COMPILED VIA TECTONIC · SELF-CONTAINED IN DOCS/MONOGRAPHS/</span>
    </div>
    <section class="vols">{''.join(vol_links)}</section>

    <div class="sec-head">
      <h2>V. Append-Only Cryptographic Breadcrumb Trail</h2>
      <span class="mono">CLICK ANY SHA-256 DIGEST TO COPY FULL 64-HEX HASH</span>
    </div>
    <div class="controls">
      <input class="search" id="filter" type="text" placeholder="Filter by course (e.g. CLD-502, DBS-701)..." />
    </div>
    <div class="table-wrap">
      <table>
        <thead>
          <tr><th>Blk</th><th>UTC Timestamp</th><th>Course</th><th>Zone</th><th>Dur</th><th>Keystrokes</th><th>Artifact / Milestone</th><th>Proof</th><th>SHA-256 Digest</th></tr>
        </thead>
        <tbody id="crumbs">{''.join(crumb_items)}</tbody>
      </table>
    </div>

    <div class="audit-bar mono">
      <span class="muted">INDEPENDENT THIRD-PARTY AUDIT (ZERO EXTERNAL DEPS):</span>
      <span class="gold">git clone &lt;repo&gt; &amp;&amp; cd GYM &amp;&amp; make audit</span>
    </div>
  </div>
  <script>
    function filterTier(tier, btn) {{
      document.querySelectorAll('.pill').forEach(p => p.classList.remove('active'));
      btn.classList.add('active');
      document.querySelectorAll('#course-rows tr').forEach(tr => {{
        tr.style.display = (tier === 'all' || tr.dataset.tier === tier) ? '' : 'none';
      }});
    }}
    function copyHash(fullHash, el) {{
      navigator.clipboard?.writeText(fullHash);
      const prev = el.textContent;
      el.textContent = 'COPIED';
      setTimeout(() => el.textContent = prev, 1000);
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
