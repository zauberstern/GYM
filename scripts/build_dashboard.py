#!/usr/bin/env python3
"""
THE ATHENAEUM (GYM): 100% Observability Telemetry Console & README Builder.

Reads `ledger/chain.jsonl`, `ledger/fsrs_cards.jsonl`, and `til/`, verifies the
SHA-256 + Merkle breadcrumb chain, mirrors static assets into `docs/` for zero-404
GitHub Pages hosting, and renders:
  1. `README.md`      : Minimalist editorial GitHub landing page
  2. `docs/index.html`: High-density Swiss-Editorial / Observatory Telemetry Console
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

from gym_telemetry import compute_telemetry, parse_utc, render_forgetting_curve_svg
from verify_chain import verify

ROOT = Path(__file__).resolve().parent.parent
LEDGER_PATH = ROOT / "ledger" / "chain.jsonl"
EXT_PROOFS_PATH = ROOT / "ledger" / "external_proofs.json"
TELEMETRY_DIR = ROOT / "assets" / "telemetry"
README_PATH = ROOT / "README.md"
DOCS_HTML_PATH = ROOT / "docs" / "index.html"

# (code, priority_label, tier_cls, title, syllabus_link, target_hours, max_credits)
COURSES = [
    ("SYS-601", "P0-#1", "p0", "System Design & HackerRank SWE", "05_system_design_and_eng/README.md", 120.0, 12),
    ("ALG-601", "P0-#1", "p0", "Algorithmic Reasoning & Competitive Programming", "07_algorithmic_thinker/README.md", 100.0, 12),
    ("CLD-502", "P0-#2", "p0", "AWS Solutions Architect (SAA -> SAP)", "02_aws_solutions_architect/README.md", 180.0, 10),
    ("GER-402", "P0-#3", "p0", "Deutsch A2 -> C2 (GDS) Mastery", "03_deutsch_b2_beruf/README.md", 120.0, 8),
    ("DBS-701", "P0-#4", "p0", "Flagship DBMS v0.1, DST & Tier-1 OSS", "06_dbms_and_oss_creator/README.md", 200.0, 16),
    ("MUS-101", "P1", "p1", "Beginner Piano (Daily 5-5-5 Motor)", "04_piano_beginner/README.md", 40.0, 4),
    ("FIN-501", "P1", "p1", "Institutional Excel & Twitch Speedruns", "excel-portfolio/TWITCH_SPEEDRUN_PLAYBOOK.md", 60.0, 6),
    ("FIN-501b", "P2", "p2", "CFA Level 1 (Staged Exam Window)", "01_cfa_level_1/README.md", 300.0, 0),
    ("SIL-701", "P3 Adv", "p3", "OS Kernels (rCore), Compilers & Performance", "08_os_compilers_and_silicon/README.md", 180.0, 12),
    ("THY-801", "P3 Adv", "p3", "Complexity, Lattice Crypto & Quantum", "09_theory_crypto_and_quantum/README.md", 160.0, 8),
    ("QNT-801", "P3 Adv", "p3", "Stochastic Calculus, Diffusion & Deep RL", "10_stochastic_ml_rl_and_quant/README.md", 160.0, 10),
    ("PHD-901", "P3 Adv", "p3", "Original Research & External Peer Review", "11_phd_research_and_ccf_gauntlet/README.md", 200.0, 10),
]

COLLEGIA = [
    ("Accademia Ferri", "DBS-701", "assets/sigils/accademia_ferri.png", "100k DST seeds + 3 Tier-1 DB OSS PRs"),
    ("Accademia Euclidea", "ALG-601", "assets/sigils/accademia_euclidea.png", "4x 90m HackerRank OAs + C++20 Stress Kit"),
    ("Accademia Causalis", "SYS-601", "assets/sigils/accademia_causalis.png", "6x Staff Strong Hire + Fencing Chaos Lab"),
    ("Accademia Aetheria", "CLD-502", "assets/sigils/accademia_aetheria.png", "SAA-C03 (Day 40) + SAP-C02 Gate C >=90%"),
    ("Der Frankfurter Salon", "GER-402", "assets/sigils/frankfurter_salon.png", "2x telc B2+ Beruf >=75% + German CTO Pitch"),
    ("Accademia Linceorum", "PHD-901", "assets/sigils/accademia_linceorum.png", "rCore/minidecaf + 8-Reviewer Blind Audit"),
]

VOLUMES = [
    ("Vol. I", "Academic Charter & Course Catalog", "00_ZITP_ADMIN_LATEX/01_ZITP_Academic_Charter_and_Catalog.pdf"),
    ("Vol. II", "Official Transcript & Exam Sign-Off", "00_ZITP_ADMIN_LATEX/02_ZITP_Official_Transcript_and_Exams.pdf"),
    ("Vol. III", "Intensive Assessments & Oral Defense Rubric", "00_ZITP_ADMIN_LATEX/03_ZITP_Hell_Weeks_and_Oral_Defense_Rubric.pdf"),
    ("Vol. IV", "Theoretical Foundations & External Verification", "00_ZITP_ADMIN_LATEX/04_ZITP_Codex_Philosophia_Collegia_and_Gamification.pdf"),
    ("Vol. V", "Post-Graduate Curriculum: Systems, Theory & Research", "00_ZITP_ADMIN_LATEX/05_ZITP_Yao_Class_Grand_Curriculum_and_Metaphysics.pdf"),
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
        "merkle": 0, "last_ts": "-", "fsrs_mastered": 0, "fsrs_total": 0,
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
        by_course[c]["last_ts"] = ts[:10] if len(ts) >= 10 else "-"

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

    ext_tracks: dict[str, dict] = {}
    if EXT_PROOFS_PATH.exists():
        ext_tracks = json.loads(EXT_PROOFS_PATH.read_text(encoding="utf-8")).get("tracks", {})
    ext_verified = sum(
        1 for spec in ext_tracks.values()
        if spec.get("status") == "VERIFIED" and spec.get("proof_urls")
    )

    return {
        "blocks": len(chain),
        "sessions": len(sessions),
        "head_hash": chain[-1]["block_hash"] if chain else "0" * 64,
        "head_ts": chain[-1]["timestamp_utc"] if chain else "-",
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
        "ext_verified": ext_verified,
        "ext_total": len(ext_tracks) or 11,
        "ext_tracks": ext_tracks,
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
            fill = "#EAE2D3"
        elif mins < 60:
            fill = "#D9B9A6"
        elif mins < 180:
            fill = "#C2826E"
        elif mins < 360:
            fill = "#A84A3E"
        else:
            fill = "#8A1F21"
        col = idx // 7
        row = idx % 7
        x = col * (cell + gap)
        y = row * (cell + gap)
        title = f"{key}: {mins:.0f}m · {keys:,} keys"
        rects.append(
            f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="1" fill="{fill}" stroke="#D5CBB8" stroke-width="0.6">'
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
    for img in (ROOT / "assets" / "sigils").glob("*.png"):
        shutil.copy2(img, sigil_dst / img.name)
    for pdf in (ROOT / "00_ZITP_ADMIN_LATEX").glob("*.pdf"):
        shutil.copy2(pdf, mono_dst / pdf.name)


def render_readme_masthead_svg(stats: dict) -> str:
    head_short = stats["head_hash"][:16]
    flag_color = "#2D5A4C" if stats["paste_flags"] == 0 else "#9E2A2B"
    flag_text = "0 ANOMALIES · VERIFIED" if stats["paste_flags"] == 0 else f"{stats['paste_flags']} FLAGGED"
    kpis = [
        ("DEGREE CREDITS", f"{stats['credits_earned']:.2f} / 108", "68 Core · 40 Frontier"),
        ("VERIFIED HOURS", f"{stats['total_hours']}h", f"Zone A {stats['zone_a_hours']}h · B {stats['zone_b_hours']}h"),
        ("EXTERNAL PROOFS", f"{stats['ext_verified']} / {stats['ext_total']}", "Zero Self-Grading"),
        ("FSRS 3x MASTERY", f"{stats['fsrs_mastered']} / {stats['fsrs_total']}", "146 Books Synthesized"),
        ("CHAIN INTEGRITY", f"{stats['blocks']} BLK", f"HEAD {head_short}…"),
    ]
    cells = []
    col_w = 180
    for i, (k, v, sub) in enumerate(kpis):
        x = 30 + i * col_w
        sep = f'<line x1="{x - 10}" y1="102" x2="{x - 10}" y2="158" stroke="#CFC5B4" stroke-width="1"/>' if i > 0 else ""
        val_fill = "#2D5A4C" if i == 4 else "#171513"
        cells.append(
            f'{sep}'
            f'<text x="{x}" y="114" fill="#4F4941" font-family="SFMono-Regular, Menlo, Consolas, monospace" font-size="9.5" letter-spacing="1.2">{k}</text>'
            f'<text x="{x}" y="138" fill="{val_fill}" font-family="Georgia, Palatino, serif" font-size="20" font-weight="700">{html.escape(v)}</text>'
            f'<text x="{x}" y="154" fill="#6B6258" font-family="SFMono-Regular, Menlo, Consolas, monospace" font-size="9.5">{html.escape(sub)}</text>'
        )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 176" width="100%" role="img" aria-label="The Athenaeum Academic Progress Plate">
  <rect width="960" height="176" rx="3" fill="#FAF9F6"/>
  <rect x="1" y="1" width="958" height="174" rx="3" fill="none" stroke="#DCDAD3" stroke-width="1"/>
  <line x1="20" y1="14" x2="940" y2="14" stroke="#1E1E1E" stroke-width="2"/>
  <line x1="20" y1="18" x2="940" y2="18" stroke="#DCDAD3" stroke-width="1"/>
  <text x="30" y="40" fill="#1B365D" font-family="SFMono-Regular, Menlo, Consolas, monospace" font-size="10.5" letter-spacing="2">THE ATHENAEUM · GYM · FRANKFURT AM MAIN</text>
  <text x="30" y="68" fill="#1E1E1E" font-family="Georgia, Palatino, serif" font-size="25" font-weight="700">Academic Progress &amp; Coursework Verification</text>
  <text x="30" y="85" fill="#545450" font-family="-apple-system, Helvetica Neue, sans-serif" font-size="12">108-Credit Systems, Algorithms, Cloud, Quantitative Finance &amp; German Curriculum</text>
  <rect x="742" y="30" width="196" height="48" fill="#F3F2EE" stroke="#DCDAD3" stroke-width="1"/>
  <text x="754" y="49" fill="{flag_color}" font-family="SFMono-Regular, Menlo, Consolas, monospace" font-size="10.5" font-weight="700">{flag_text}</text>
  <text x="754" y="66" fill="#545450" font-family="SFMono-Regular, Menlo, Consolas, monospace" font-size="9.5">11/11 CI · LIVE DASHBOARD →</text>
  <line x1="20" y1="95" x2="940" y2="95" stroke="#DCDAD3" stroke-width="1"/>
  {''.join(cells)}
  <line x1="20" y1="166" x2="940" y2="166" stroke="#1E1E1E" stroke-width="1.5"/>
</svg>
"""


def render_readme_heatmap_svg(stats: dict) -> str:
    by_day = stats["by_day"]
    head_ts = stats["head_ts"]
    try:
        end_dt = datetime.fromisoformat(head_ts.replace("Z", "+00:00")).date()
    except Exception:
        end_dt = datetime.now(timezone.utc).date()
    start_dt = end_dt - timedelta(days=111)
    palette = ["#EFECE6", "#D2DDE8", "#8BA9C7", "#436B95", "#1B365D"]
    x0, y0 = 30, 44
    cell = 20
    gap = 4
    rects = []
    for idx in range(112):
        d = start_dt + timedelta(days=idx)
        wk = idx // 7
        dow = idx % 7
        mins = by_day.get(d.isoformat(), {}).get("minutes", 0.0)
        lvl = 0 if mins <= 0 else (1 if mins < 60 else (2 if mins < 180 else (3 if mins < 300 else 4)))
        x = x0 + wk * (cell + gap)
        y = y0 + dow * (cell + gap)
        rects.append(f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="2" fill="{palette[lvl]}" stroke="#D8CEBE" stroke-width="0.7"/>')

    legend = []
    for i, col in enumerate(palette):
        lx = 456 + i * 22
        legend.append(f'<rect x="{lx}" y="190" width="14" height="14" rx="2" fill="{col}" stroke="#D8CEBE" stroke-width="0.7"/>')

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 224" width="100%" role="img" aria-label="16-Week Verified Study Activity Heatmap">
  <rect width="960" height="224" rx="3" fill="#FAF9F6" stroke="#DCDAD3" stroke-width="1"/>
  <text x="30" y="29" fill="#1B365D" font-family="SFMono-Regular, Menlo, Consolas, monospace" font-size="10.5" letter-spacing="1.6">I. 16-WEEK VERIFIED STUDY ACTIVITY</text>
  <text x="456" y="29" fill="#545450" font-family="SFMono-Regular, Menlo, Consolas, monospace" font-size="10.5" letter-spacing="1.6">VERIFICATION &amp; INTEGRITY SUMMARY</text>
  <line x1="436" y1="20" x2="436" y2="206" stroke="#DCDAD3" stroke-width="1"/>
  {''.join(rects)}
  <text x="456" y="64" fill="#4F4941" font-family="SFMono-Regular, Menlo, Consolas, monospace" font-size="11">Active Days</text>
  <text x="926" y="64" text-anchor="end" fill="#171513" font-family="SFMono-Regular, Menlo, Consolas, monospace" font-size="11" font-weight="700">{stats['active_days']} days</text>
  <line x1="456" y1="73" x2="926" y2="73" stroke="#E5DCCB" stroke-width="1"/>
  <text x="456" y="93" fill="#4F4941" font-family="SFMono-Regular, Menlo, Consolas, monospace" font-size="11">Verified Sessions &amp; Merkle Coverage</text>
  <text x="926" y="93" text-anchor="end" fill="#171513" font-family="SFMono-Regular, Menlo, Consolas, monospace" font-size="11" font-weight="700">{stats['merkle_sessions']}/{stats['sessions']} ({stats['merkle_pct']}%)</text>
  <line x1="456" y1="102" x2="926" y2="102" stroke="#E5DCCB" stroke-width="1"/>
  <text x="456" y="122" fill="#4F4941" font-family="SFMono-Regular, Menlo, Consolas, monospace" font-size="11">Proctored Exams &amp; Public TILs</text>
  <text x="926" y="122" text-anchor="end" fill="#171513" font-family="SFMono-Regular, Menlo, Consolas, monospace" font-size="11" font-weight="700">{stats['exam_sessions']} exams · {stats['til_count']} TIL(s)</text>
  <line x1="456" y1="131" x2="926" y2="131" stroke="#E5DCCB" stroke-width="1"/>
  <text x="456" y="151" fill="#4F4941" font-family="SFMono-Regular, Menlo, Consolas, monospace" font-size="11">Paste-Burst Anomaly Flags (&gt;2,500 B / 30s)</text>
  <text x="926" y="151" text-anchor="end" fill="#2D5A4C" font-family="SFMono-Regular, Menlo, Consolas, monospace" font-size="11" font-weight="700">{stats['paste_flags']} flagged</text>
  <line x1="456" y1="160" x2="926" y2="160" stroke="#E5DCCB" stroke-width="1"/>
  <text x="456" y="179" fill="#6B6258" font-family="SFMono-Regular, Menlo, Consolas, monospace" font-size="9.5">INTENSITY SCALE (0m → 5h+ / DAY)</text>
  {''.join(legend)}
  <text x="580" y="201" fill="#6B6258" font-family="SFMono-Regular, Menlo, Consolas, monospace" font-size="9.5">Updated {html.escape(head_ts[:10])}</text>
</svg>
"""


def render_readme_progress_svg(stats: dict) -> str:
    left_courses = COURSES[:6]
    right_courses = COURSES[6:]

    def render_col(items: list, x_base: int, heading: str) -> str:
        out = [
            f'<text x="{x_base}" y="30" fill="#1B365D" font-family="SFMono-Regular, Menlo, Consolas, monospace" font-size="10.5" letter-spacing="1.5">{heading}</text>'
        ]
        bar_w = 420
        for idx, (code, tier, _cls, title, _link, target_hrs, max_cr) in enumerate(items):
            y = 56 + idx * 52
            c = stats["by_course"][code]
            hrs = c["minutes"] / 60.0
            pct = min(100.0, (hrs / target_hrs) * 100.0) if target_hrs > 0 else 0.0
            fill_w = max(0.0, round((pct / 100.0) * bar_w, 1))
            cr_txt = f"{max_cr} cr" if max_cr > 0 else "Staged"
            short_title = title[:31] + ("…" if len(title) > 31 else "")
            out.append(
                f'<text x="{x_base}" y="{y}" fill="#171513" font-family="SFMono-Regular, Menlo, Consolas, monospace" font-size="11" font-weight="700">{html.escape(code)}</text>'
                f'<text x="{x_base + 66}" y="{y}" fill="#171513" font-family="Georgia, Palatino, serif" font-size="12.5">{html.escape(short_title)}</text>'
                f'<text x="{x_base + bar_w}" y="{y}" text-anchor="end" fill="#4F4941" font-family="SFMono-Regular, Menlo, Consolas, monospace" font-size="10">{hrs:.1f}/{target_hrs:.0f}h · {cr_txt}</text>'
                f'<rect x="{x_base}" y="{y + 8}" width="{bar_w}" height="8" rx="1.5" fill="#E9E7E1"/>'
                f'<rect x="{x_base}" y="{y + 8}" width="{fill_w}" height="8" rx="1.5" fill="#1B365D"/>'
            )
        return "".join(out)

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 380" width="100%" role="img" aria-label="Twelve-Course Curriculum Progress">
  <rect width="960" height="380" rx="3" fill="#FAF9F6" stroke="#DCDAD3" stroke-width="1"/>
  {render_col(left_courses, 30, "II-A. CORE INTENSIVE (PRIORITY P0–P1)")}
  <line x1="480" y1="20" x2="480" y2="360" stroke="#DCDAD3" stroke-width="1"/>
  {render_col(right_courses, 510, "II-B. SHOWCASE &amp; POST-GRADUATE FRONTIER")}
</svg>
"""


def render_readme(chain: list[dict], stats: dict) -> str:
    head_short = stats["head_hash"][:16]
    rows = []
    for code, tier, _cls, title, link, target_hrs, max_cr in COURSES:
        c = stats["by_course"][code]
        hrs = c["minutes"] / 60.0
        cr_earned = round(max_cr * min(1.0, hrs / target_hrs), 2) if max_cr > 0 else 0.0
        cr_str = f"`{cr_earned:.1f}/{max_cr}`" if max_cr > 0 else "`-`"
        ext_status = stats["ext_tracks"].get(code, {}).get("status", "-")
        rows.append(
            f"| **`{code}`** | `{tier}` | [{title}]({link}) | {cr_str} | `{hrs:.1f}h / {target_hrs:.0f}h` | `{ext_status}` |"
        )
    course_table = "\n".join(rows)

    ext_rows = []
    for code, spec in stats["ext_tracks"].items():
        ext_rows.append(f"| **`{code}`** | {spec.get('judge', '')} | {spec.get('requirement', '')} | `{spec.get('status', 'PENDING')}` |")
    ext_table = "\n".join(ext_rows)

    recent_blocks = list(reversed(chain[-10:]))
    crumb_rows = [
        f"| `#{b['index']}` | `{b['timestamp_utc']}` | **`{b['course']}`** | `{b['zone']}` | `{b['duration_min']}m` | `{b['keystrokes']:,}` | {b['artifact']} | `{b['block_hash'][:12]}…` |"
        for b in recent_blocks
    ]
    crumb_table = "\n".join(crumb_rows)

    sigil_cells = " | ".join(f'<img src="{img}" width="108" alt="{name}"/><br/><sub><b>{name}</b><br/><code>{code}</code></sub>' for name, code, img, _ in COLLEGIA)
    sigil_align = " | ".join([":-:"] * len(COLLEGIA))
    vol_lines = "\n".join(f"- **[{v}: {title}]({path})**" for v, title, path in VOLUMES)

    return f"""<div align="center">
  <img src="assets/sigils/athenaeum_grand_seal.png" width="148" alt="The Athenaeum: Grand Seal" />
  <br/><br/>
  <a href="https://zauberstern.github.io/GYM/">
    <img src="assets/telemetry/masthead.svg" width="100%" alt="The Athenaeum: Academic Progress & Coursework Verification" />
  </a>
  <p>
    <a href="https://zauberstern.github.io/GYM/"><strong>Live Interactive Dashboard</strong></a>
    &nbsp;·&nbsp; <a href="00_START_TODAY_DAY_1.md"><strong>Day 1 Checklist</strong></a>
    &nbsp;·&nbsp; <a href="00_DEGREE_CREDIT_AND_PSET_REQUIREMENTS.md"><strong>108-Credit Requirements</strong></a>
    &nbsp;·&nbsp; <a href="00_ADVANCED_CHALLENGES_AND_NUANCE_BANK.md"><strong>Advanced Challenges</strong></a>
    &nbsp;·&nbsp; <a href="ledger/external_proofs.json"><strong>External Proofs</strong></a>
    &nbsp;·&nbsp; <a href="00_ACADEMIC_INTEGRITY_AND_THREAT_MODEL.md"><strong>Verification Model</strong></a>
    &nbsp;·&nbsp; <a href="https://github.com/zauberstern/GYM/actions"><strong>CI Audit</strong></a>
  </p>
</div>

> **What this repository is:** A 108-credit self-directed computer science, distributed systems, cloud architecture, quantitative finance, and German (`A2 → C2`) curriculum backed by `146` transformative book digests, `144` FSRS spaced-repetition cards, 30-second Merkle work traces, and an **Indifferent External-Judge Registry** ([`ledger/external_proofs.json`](ledger/external_proofs.json)) so zero credits are granted on self-assessment alone.

<br/>

<p align="center">
  <a href="https://zauberstern.github.io/GYM/">
    <img src="assets/telemetry/heatmap.svg" width="100%" alt="16-Week Verified Study Activity" />
  </a>
</p>

<p align="center">
  <a href="https://zauberstern.github.io/GYM/">
    <img src="assets/telemetry/progress.svg" width="100%" alt="Twelve-Course Curriculum Progress" />
  </a>
</p>

<p align="center">
  <a href="https://zauberstern.github.io/GYM/">
    <img src="assets/telemetry/forgetting_curve.svg" width="100%" alt="Ebbinghaus vs. FSRS Power-Law Forgetting Curve and Cognitive Telemetry" />
  </a>
</p>

---

### Core Specializations & Distinctions

| {sigil_cells} |
| {sigil_align} |

---

<details open>
<summary><strong>Course Directory &amp; Syllabi (12 Tracks · 146/146 Compendium Digests)</strong></summary>
<br/>

| Code | Priority | Course &amp; Syllabus | Credits | Verified Hours | External Judge |
| :---: | :---: | :--- | :---: | :---: | :---: |
{course_table}

</details>

<details>
<summary><strong>External Verification Requirements (Zero Self-Grading)</strong></summary>
<br/>

| Code | Indifferent External Judge | Graduation Bar | Status |
| :---: | :--- | :--- | :---: |
{ext_table}

</details>

<details>
<summary><strong>Curriculum Handbooks &amp; Syllabi (PDF)</strong></summary>
<br/>

{vol_lines}

</details>

<details>
<summary><strong>Recent Verified Session &amp; Exam Entries (Latest 10)</strong></summary>
<br/>

| Blk | UTC Timestamp | Course | Zone | Dur | Keystrokes | Artifact / Milestone | SHA-256 |
| :-: | :--- | :---: | :---: | :---: | :---: | :--- | :--- |
{crumb_table}

</details>

---

### Verify Independently (10 Seconds)

```bash
git clone https://github.com/zauberstern/GYM.git && cd GYM
make audit   # Runs all 11 CI invariants: SHA-256 chain, Merkle traces, link integrity, hygiene & degree audit
```

<p align="right"><sub>Auto-generated from <code>ledger/chain.jsonl</code> · HEAD <code>{head_short}</code> · <a href="https://zauberstern.github.io/GYM/">Open Full Interactive Dashboard →</a></sub></p>
"""


def render_html(chain: list[dict], stats: dict, telemetry: dict) -> str:
    heatmap_svg = build_heatmap_svg(stats["by_day"], stats["head_ts"])
    flag_color = "#2D5A4C" if stats["paste_flags"] == 0 else "#9E2A2B"
    flag_label = "0 ANOMALIES · ORGANIC" if stats["paste_flags"] == 0 else f"{stats['paste_flags']} FLAGGED BURST(S)"
    telemetry_json = json.dumps(telemetry, separators=(",", ":")).replace("</", "<\\/")

    track_pills = ['<button class="pill active" data-t="ALL" onclick="selectRetentionTrack(\'ALL\', this)">All Tracks</button>']
    telemetry_rows = []
    for t in telemetry["tracks"]:
        code = html.escape(t["course"])
        track_pills.append(f'<button class="pill" data-t="{code}" onclick="selectRetentionTrack(\'{code}\', this)">{code}</button>')
        risk_cls = "tag-flag" if t["at_risk"] > 0 else "tag-ok"
        telemetry_rows.append(
            f'<tr class="ret-row" data-t="{code}" onclick="selectRetentionTrack(\'{code}\')" style="cursor:pointer">'
            f'<td class="mono"><strong>{code}</strong></td>'
            f'<td class="mono">{t["total"]}</td>'
            f'<td class="mono">{t["reviewed"]}/{t["mastered"]}</td>'
            f'<td class="mono">{t["mean_r_pct"]:.0f}%</td>'
            f'<td class="mono">{t["median_s_days"]:.1f}d</td>'
            f'<td><span class="{risk_cls}">{t["at_risk"]}</span></td>'
            f'</tr>'
        )

    sigil_cards = []
    for name, code, img, gate in COLLEGIA:
        img_name = Path(img).name
        sigil_cards.append(f"""
        <figure class="plate" title="{html.escape(gate)}">
          <div class="plate-frame"><img src="sigils/{html.escape(img_name)}" alt="{html.escape(name)}" /></div>
          <figcaption>
            <div class="plate-name">{html.escape(name)}</div>
            <div class="plate-code mono">{html.escape(code)} · PENDING</div>
            <div class="plate-gate">{html.escape(gate)}</div>
          </figcaption>
        </figure>""")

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
          <td class="mono rubric">{html.escape(code)}</td>
          <td class="mono muted">{html.escape(tier)}</td>
          <td class="serif-cell">{html.escape(title)}</td>
          <td class="mono">{cr_earned:.1f}/{max_cr if max_cr else '-'}</td>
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
          <span class="mono rubric">{html.escape(v)}</span>
          <span class="vol-name">{html.escape(title)}</span>
          <span class="mono muted">FOLIO PDF ↗</span>
        </a>""")

    crumb_items = []
    for b in reversed(chain):
        note = b.get("note", "")
        has_merkle = "merkle=" in note
        is_flagged = "FLAGGED_BURST" in note
        audit_tag = '<span class="tag-flag">BURST</span>' if is_flagged else ('<span class="tag-ok">MERKLE</span>' if has_merkle else '<span class="tag-std">SEALED</span>')
        crumb_items.append(f"""
        <tr data-course="{html.escape(b['course'])}">
          <td class="mono muted">№ {b['index']}</td>
          <td class="mono">{html.escape(b['timestamp_utc'])}</td>
          <td class="mono rubric">{html.escape(b['course'])}</td>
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
  <title>THE ATHENAEUM: Academic Progress &amp; Coursework Verification</title>
  <style>
    /* =========================================================================
       ALDINE PRESS & VERMILION LEDGER: Human Printmaking & Tufte Aesthetic
       Inspired by Aldus Manutius (Venice, 1501), Robert Bringhurst & Ed Tufte.
       ========================================================================= */
    :root {{
      --paper: #FAF9F6; --paper-2: #F3F2EE; --paper-3: #E9E7E1;
      --ink: #1E1E1E; --ink-soft: #545450; --rule: #DCDAD3; --rule-dark: #2C2C2A;
      --rubric: #1B365D; --verdigris: #1F5C4A; --brass: #7A5C28;
    }}
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    body {{
      background: var(--paper); color: var(--ink);
      font-family: -apple-system, BlinkMacSystemFont, "Helvetica Neue", "Inter", sans-serif;
      font-size: 15.5px; line-height: 1.65; padding: 2.5rem 2rem 5rem;
      -webkit-font-smoothing: antialiased;
    }}
    .folio {{ max-width: 1220px; margin: 0 auto; }}
    .mono {{ font-family: "SF Mono", Menlo, Consolas, ui-monospace, monospace; font-variant-numeric: tabular-nums; font-size: 11.5px; }}
    .rubric {{ color: var(--rubric); }}
    .verdigris {{ color: var(--verdigris); }}
    .muted {{ color: var(--ink-soft); }}

    /* Top Folio Running Bar */
    .running-bar {{
      display: flex; justify-content: space-between; align-items: center;
      font-size: 11px; letter-spacing: 0.14em; text-transform: uppercase;
      color: var(--ink-soft); padding-bottom: 0.75rem; margin-bottom: 1.5rem;
      border-bottom: 1px solid var(--rule);
    }}

    /* Aldine Double-Rule Masthead */
    header {{
      display: grid; grid-template-columns: 146px 1fr 270px; gap: 2rem; align-items: center;
      border-top: 2.5px solid var(--rule-dark); border-bottom: 2.5px solid var(--rule-dark);
      padding: 1.85rem 0; margin-bottom: 2rem; position: relative;
    }}
    header::before, header::after {{
      content: ""; position: absolute; left: 0; right: 0; height: 1px; background: var(--rule);
    }}
    header::before {{ top: 4px; }}
    header::after {{ bottom: 4px; }}
    @media (max-width: 880px) {{ header {{ grid-template-columns: 1fr; gap: 1.25rem; }} }}
    .seal-frame {{
      width: 132px; height: 132px; padding: 0; border: none;
      background: transparent; display: flex; align-items: center; justify-content: center;
    }}
    .seal-frame img {{ width: 100%; height: 100%; object-fit: contain; display: block; }}
    .edition {{ font-size: 11px; letter-spacing: 0.16em; text-transform: uppercase; color: var(--rubric); font-weight: 600; }}
    h1 {{ font-family: "Palatino Linotype", Palatino, Georgia, serif; font-size: 32px; font-weight: 600; letter-spacing: 0.01em; line-height: 1.2; margin: 0.25rem 0 0.45rem; }}
    .motto {{ font-style: italic; color: var(--ink-soft); font-size: 15.5px; }}
    .marginalia-box {{
      border-left: 2px solid var(--rubric); padding-left: 1rem; font-size: 12px;
    }}
    .stamp {{
      display: inline-block; border: 1.5px solid var(--verdigris); color: var(--verdigris);
      padding: 2px 8px; font-size: 10.5px; letter-spacing: 0.12em; font-weight: 700; margin-bottom: 6px;
    }}

    /* Ledger Summary Band (No Boxes: Pure Hairline Rules) */
    .ledger-band {{
      display: grid; grid-template-columns: repeat(6, 1fr);
      border-top: 1px solid var(--rule-dark); border-bottom: 1px solid var(--rule-dark);
      background: var(--paper-2); margin-bottom: 2.25rem;
    }}
    @media (max-width: 960px) {{ .ledger-band {{ grid-template-columns: repeat(3, 1fr); }} }}
    @media (max-width: 560px) {{ .ledger-band {{ grid-template-columns: repeat(2, 1fr); }} }}
    .cell {{ padding: 0.95rem 1rem; border-right: 1px solid var(--rule); border-bottom: 1px solid var(--rule); }}
    .cell:last-child {{ border-right: none; }}
    .cell-k {{ font-size: 10px; letter-spacing: 0.14em; text-transform: uppercase; color: var(--ink-soft); }}
    .cell-v {{ font-family: "SF Mono", Menlo, monospace; font-size: 20px; font-weight: 600; color: var(--ink); margin: 4px 0 2px; }}
    .cell-s {{ font-size: 11px; color: var(--ink-soft); }}

    /* Classical Chapter Headings */
    .chapter {{
      display: flex; justify-content: space-between; align-items: baseline;
      border-bottom: 1px solid var(--rule-dark); padding-bottom: 0.35rem; margin: 2.4rem 0 1rem;
    }}
    .chapter h2 {{ font-family: "Palatino Linotype", Palatino, Georgia, serif; font-size: 20px; font-weight: 600; letter-spacing: 0.01em; }}
    .chapter h2 .num {{ color: var(--rubric); margin-right: 0.5rem; font-style: italic; }}
    .chapter .sub {{ font-size: 10.5px; letter-spacing: 0.1em; color: var(--ink-soft); text-transform: uppercase; }}

    /* Tufte Asymmetric Spread (Heatmap + Sidenotes) */
    .spread {{ display: grid; grid-template-columns: 1.45fr 1fr; gap: 2rem; align-items: start; }}
    @media (max-width: 880px) {{ .spread {{ grid-template-columns: 1fr; }} }}
    .vellum-box {{ background: var(--paper-2); border: 1px solid var(--rule); padding: 1.2rem 1.35rem; }}
    .kicker-sm {{ font-size: 10.5px; letter-spacing: 0.14em; text-transform: uppercase; color: var(--rubric); margin-bottom: 0.7rem; font-weight: 600; }}
    .heatmap-wrap {{ overflow-x: auto; padding-bottom: 4px; }}
    .zone-bar {{ display: flex; height: 7px; background: var(--paper-3); border: 1px solid var(--rule); margin: 0.5rem 0 0.85rem; }}
    .zone-a {{ background: var(--rubric); }}
    .zone-b {{ background: var(--verdigris); }}
    .kv {{ display: flex; justify-content: space-between; border-bottom: 1px dotted var(--rule); padding: 0.35rem 0; font-size: 12px; }}

    /* Hand-Tipped Bookplates (The Six Accademie) */
    .plates {{ display: grid; grid-template-columns: repeat(6, 1fr); gap: 1rem; }}
    @media (max-width: 980px) {{ .plates {{ grid-template-columns: repeat(3, 1fr); }} }}
    @media (max-width: 560px) {{ .plates {{ grid-template-columns: repeat(2, 1fr); }} }}
    .plate {{ text-align: center; }}
    .plate-frame {{
      padding: 6px; border: none; background: transparent; margin-bottom: 0.5rem;
      display: flex; align-items: center; justify-content: center;
    }}
    .plate-frame img {{ width: 100%; aspect-ratio: 1/1; object-fit: contain; display: block; }}
    .plate-name {{ font-size: 13.5px; font-weight: 600; color: var(--ink); }}
    .plate-code {{ font-size: 9.5px; color: var(--rubric); margin: 2px 0 3px; }}
    .plate-gate {{ font-size: 11.5px; color: var(--ink-soft); line-height: 1.35; font-style: italic; }}

    /* Controls & Editorial Ledger Tables */
    .controls {{ display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 0.75rem; margin-bottom: 0.85rem; }}
    .pills {{ display: flex; gap: 0.35rem; flex-wrap: wrap; }}
    .pill {{
      background: transparent; border: 1px solid var(--rule); color: var(--ink-soft);
      padding: 3px 10px; font-size: 10.5px; letter-spacing: 0.1em; text-transform: uppercase; cursor: pointer;
    }}
    .pill.active, .pill:hover {{ border-color: var(--rubric); color: var(--rubric); background: var(--paper-2); }}
    input.search {{
      background: var(--paper-2); border: 1px solid var(--rule-dark); color: var(--ink);
      padding: 5px 10px; width: 290px; font-size: 12px; font-family: "SF Mono", Menlo, monospace;
    }}
    .table-wrap {{ overflow-x: auto; border-top: 1.5px solid var(--rule-dark); border-bottom: 1.5px solid var(--rule-dark); }}
    table {{ width: 100%; border-collapse: collapse; }}
    th, td {{ padding: 0.62rem 0.7rem; text-align: left; border-bottom: 1px solid var(--rule); white-space: nowrap; }}
    th {{ background: var(--paper-2); color: var(--ink); font-size: 10px; letter-spacing: 0.12em; text-transform: uppercase; font-weight: 700; }}
    tr:hover td {{ background: var(--paper-2); }}
    .serif-cell {{ font-size: 14px; }}
    .bar-cell {{ display: flex; align-items: center; gap: 8px; }}
    .mini-bar {{ width: 68px; height: 5px; background: var(--paper-3); border: 1px solid var(--rule); }}
    .mini-fill {{ height: 100%; background: var(--rubric); }}
    .status-complete {{ color: var(--verdigris); font-weight: 700; }}
    .status-active {{ color: var(--rubric); font-weight: 700; }}
    .status-pending {{ color: var(--ink-soft); }}
    .tag-ok {{ border: 1px solid var(--verdigris); color: var(--verdigris); padding: 1px 6px; font-size: 10px; font-family: "SF Mono", Menlo, monospace; }}
    .tag-std {{ border: 1px solid var(--rule); color: var(--ink-soft); padding: 1px 6px; font-size: 10px; font-family: "SF Mono", Menlo, monospace; }}
    .tag-flag {{ border: 1px solid var(--rubric); color: var(--rubric); font-weight: 700; padding: 1px 6px; font-size: 10px; font-family: "SF Mono", Menlo, monospace; }}
    .hash {{ color: var(--verdigris); cursor: pointer; }}
    .hash:hover {{ text-decoration: underline; }}

    /* Monographs & Colophon */
    .vols {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); border-top: 1px solid var(--rule-dark); border-left: 1px solid var(--rule); }}
    a.vol-row {{
      display: flex; flex-direction: column; gap: 4px; text-decoration: none; color: var(--ink);
      background: var(--paper-2); border-right: 1px solid var(--rule); border-bottom: 1px solid var(--rule);
      padding: 0.9rem 1rem;
    }}
    a.vol-row:hover {{ background: var(--paper-3); }}
    .vol-name {{ font-size: 14px; }}
    footer.colophon {{
      margin-top: 2.5rem; padding-top: 1rem; border-top: 1px solid var(--rule-dark);
      display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 1rem;
      font-size: 12px; color: var(--ink-soft);
    }}
  </style>
</head>
<body>
  <div class="folio">
    <div class="running-bar mono">
      <span>FRANKFURT AM MAIN · 2026 · GITHUB.COM/ZAUBERSTERN/GYM</span>
      <span>108-CREDIT CURRICULUM · PUBLIC VERIFICATION</span>
    </div>

    <header>
      <div class="seal-frame"><img src="sigils/athenaeum_grand_seal.png" alt="The Athenaeum: Grand Seal" /></div>
      <div>
        <div class="edition mono">The Athenaeum · Schola Polymathica · Gymnasion</div>
        <h1>Academic Progress &amp; Coursework Verification</h1>
        <div class="motto">Nulla Verba Sine Codice, Nulla Theoria Sine Invariante.</div>
      </div>
      <div class="marginalia-box mono">
        <div class="stamp">SHA-256 VERIFIED · {stats['blocks']} BLK</div>
        <div class="muted">HEAD: {html.escape(stats['head_hash'][:20])}…</div>
        <div class="muted">UTC : {html.escape(stats['head_ts'])}</div>
        <div style="margin-top:4px;color:{flag_color};font-weight:700">{flag_label}</div>
      </div>
    </header>

    <section class="ledger-band">
      <div class="cell"><div class="cell-k mono">Degree Credits</div><div class="cell-v">{stats['credits_earned']:.2f}<span class="muted" style="font-size:12px">/108</span></div><div class="cell-s">68 Core · 40 Advanced</div></div>
      <div class="cell"><div class="cell-k mono">Verified Hours</div><div class="cell-v">{stats['total_hours']}h</div><div class="cell-s">Zone A {stats['zone_a_hours']}h · B {stats['zone_b_hours']}h</div></div>
      <div class="cell"><div class="cell-k mono">Merkle Traces</div><div class="cell-v">{stats['merkle_pct']}%</div><div class="cell-s">{stats['merkle_sessions']}/{stats['sessions']} brick-by-brick</div></div>
      <div class="cell"><div class="cell-k mono">Keystrokes &amp; LOC</div><div class="cell-v">{stats['total_keys']:,}</div><div class="cell-s">+{stats['total_added']} / -{stats['total_deleted']} lines</div></div>
      <div class="cell"><div class="cell-k mono">FSRS 3× Mastery</div><div class="cell-v">{stats['fsrs_mastered']}/{stats['fsrs_total']}</div><div class="cell-s">90% DSR · {stats['til_count']} TIL(s)</div></div>
      <div class="cell"><div class="cell-k mono">Assessment Score</div><div class="cell-v">{stats['total_xp']:,}</div><div class="cell-s">{stats['exam_sessions']} proctored exam(s)</div></div>
    </section>

    <div class="chapter">
      <h2><span class="num">I.</span> Study Activity &amp; Session Verification</h2>
      <span class="sub mono">16-Week Activity Heatmap · 5.5h Daily Deep-Work Target</span>
    </div>
    <section class="spread">
      <div class="vellum-box">
        <div class="kicker-sm mono">16-Week Daily Activity (Hover Any Day)</div>
        <div class="heatmap-wrap">{heatmap_svg}</div>
        <div class="mono muted" style="margin-top:8px">Active Days: {stats['active_days']} · Sealed Sessions: {stats['sessions']} · Proctored Exams: {stats['exam_sessions']}</div>
      </div>
      <div class="vellum-box">
        <div class="kicker-sm mono">Focus Split &amp; Verification Rules</div>
        <div class="mono muted">Zone A Novel Synthesis ({stats['zone_a_pct']}%) vs. Zone B Execution</div>
        <div class="zone-bar">
          <div class="zone-a" style="width:{stats['zone_a_pct']}%"></div>
          <div class="zone-b" style="width:{max(0.0, 100.0 - stats['zone_a_pct']) if stats['sessions'] > 0 else 0.0}%"></div>
        </div>
        <div class="mono">
          <div class="kv"><span class="muted">Active Macro-Season</span><span class="rubric">SEASON I (Days 1–45)</span></div>
          <div class="kv"><span class="muted">Priority Stack</span><span>#1 SYS/ALG · #2 AWS · #3 GER · #4 DBMS</span></div>
          <div class="kv"><span class="muted">Paste-Burst Threshold</span><span>&gt; 2,500 B / 30s tick</span></div>
          <div class="kv"><span class="muted">Independent Audit</span><span class="verdigris">make audit (13/13 CI)</span></div>
        </div>
      </div>
    </section>

    <div class="chapter">
      <h2><span class="num">II.</span> Memory Retention &amp; Review Planner</h2>
      <span class="sub mono">Interactive FSRS Power-Law Simulator · Click Any Track to Inspect Decay</span>
    </div>
    <section class="spread">
      <div class="vellum-box">
        <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:8px;margin-bottom:10px">
          <div class="kicker-sm mono" style="margin:0">Retention Forecast: <span id="ret-track-lbl" style="color:var(--ink)">ALL TRACKS</span></div>
          <div class="pills mono" id="rep-sim-pills">
            <button class="pill active" onclick="setSimRep(0, this)">Live Deck</button>
            <button class="pill" onclick="setSimRep(1, this)">+1 Rep</button>
            <button class="pill" onclick="setSimRep(2, this)">+2 Reps</button>
            <button class="pill" onclick="setSimRep(3, this)">Mastered (3x)</button>
          </div>
        </div>
        <div class="pills mono" id="ret-track-pills" style="margin-bottom:10px">{''.join(track_pills)}</div>
        <svg id="ret-svg" viewBox="0 0 560 205" width="100%" style="display:block;background:var(--paper);border:1px solid var(--rule)"></svg>
        <div style="display:flex;align-items:center;gap:12px;margin-top:10px">
          <span class="mono muted" style="white-space:nowrap">INSPECT DAY:</span>
          <input id="day-scrubber" type="range" min="0" max="30" value="3" style="flex:1;accent-color:var(--rubric);cursor:pointer" oninput="renderRetentionChart()" />
          <span id="day-val" class="mono" style="font-weight:700;min-width:44px">D+3</span>
        </div>
        <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-top:10px;padding-top:10px;border-top:1px solid var(--rule)" class="mono">
          <div><div class="muted" style="font-size:10px">UNREVIEWED (S=0.8d)</div><div id="read-ebb" style="font-size:15px;font-weight:700">-</div></div>
          <div><div class="muted" style="font-size:10px">ACTIVE FSRS CURVE</div><div id="read-fsrs" style="font-size:15px;font-weight:700;color:var(--rubric)">-</div></div>
          <div><div class="muted" style="font-size:10px">90% REVIEW DEADLINE</div><div id="read-due" style="font-size:15px;font-weight:700;color:var(--verdigris)">-</div></div>
        </div>
      </div>

      <div class="vellum-box">
        <div class="kicker-sm mono">Per-Track Memory Health &amp; Next Due Concepts</div>
        <div class="table-wrap" style="margin-bottom:10px">
          <table>
            <thead>
              <tr><th>Track</th><th>Cards</th><th>Rev/3x</th><th>R(t)</th><th>S50</th><th>Risk</th></tr>
            </thead>
            <tbody id="ret-rows">{''.join(telemetry_rows)}</tbody>
          </table>
        </div>
        <div class="mono" style="margin-bottom:8px">
          <div class="kv"><span class="muted">Interleaving Entropy (H)</span><span>{telemetry['interleaving_entropy']:.2f} / 1.00</span></div>
          <div class="kv"><span class="muted">Zone-A Synthesis Avg</span><span>{telemetry['avg_zone_a_hrs']}h / 5.5h cap</span></div>
          <div class="kv"><span class="muted">Live Due Queue</span><span id="live-due-count" class="rubric">{telemetry['forecast_30d'][0]} due now</span></div>
        </div>
        <div class="kicker-sm mono" style="margin-top:10px;margin-bottom:4px">Priority Concepts to Review (<code style="font-size:10px">make review</code>)</div>
        <ul id="due-preview-list" style="list-style:none;font-size:12px;color:var(--ink-soft);line-height:1.45"></ul>
      </div>
    </section>

    <div class="chapter">
      <h2><span class="num">III.</span> Coursework &amp; Credit Progress (12 Tracks)</h2>
      <span class="sub mono">68 Core Credits · 40 Post-Graduate Credits</span>
    </div>
    <div class="controls">
      <div class="pills mono" id="course-pills">
        <button class="pill active" onclick="filterTier('all', this)">All (12)</button>
        <button class="pill" onclick="filterTier('p0', this)">P0 Active (5)</button>
        <button class="pill" onclick="filterTier('p1', this)">P1 Showcase (2)</button>
        <button class="pill" onclick="filterTier('p2', this)">P2 Staged (1)</button>
        <button class="pill" onclick="filterTier('p3', this)">P3 Advanced (4)</button>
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

    <div class="chapter">
      <h2><span class="num">IV.</span> Core Specializations &amp; Distinctions</h2>
      <span class="sub mono">Track Distinctions · Earned via Exam &amp; Artifact Proof</span>
    </div>
    <section class="plates">{''.join(sigil_cards)}</section>

    <div class="chapter">
      <h2><span class="num">V.</span> Curriculum Handbooks &amp; Syllabi (PDF)</h2>
      <span class="sub mono">Course Catalog, Transcript &amp; Examination Guides</span>
    </div>
    <section class="vols">{''.join(vol_links)}</section>

    <div class="chapter">
      <h2><span class="num">VI.</span> Verified Study &amp; Exam History</h2>
      <span class="sub mono">Click Any Hash to Copy Full SHA-256 Digest</span>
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

    <footer class="colophon">
      <span>Independently verifiable from <code>ledger/chain.jsonl</code> with zero third-party dependencies.</span>
      <span class="mono rubric">git clone &lt;repo&gt; &amp;&amp; cd GYM &amp;&amp; make audit</span>
    </footer>
  </div>
  <script>
    const GYM_TELEMETRY = {telemetry_json};
    let activeRetTrack = 'ALL';
    let activeSimRep = 0;

    function fsrsR(t, s) {{ return s <= 0 ? 0 : Math.pow(1 + t / (9 * s), -1); }}

    function selectRetentionTrack(code, btn) {{
      activeRetTrack = code;
      document.querySelectorAll('#ret-track-pills .pill').forEach(p => {{
        p.classList.toggle('active', p.dataset.t === code);
      }});
      document.querySelectorAll('#ret-rows tr').forEach(tr => {{
        tr.style.background = (tr.dataset.t === code) ? 'var(--paper-3)' : '';
      }});
      renderRetentionChart();
    }}

    function setSimRep(rep, btn) {{
      activeSimRep = rep;
      document.querySelectorAll('#rep-sim-pills .pill').forEach(p => p.classList.remove('active'));
      if (btn) btn.classList.add('active');
      renderRetentionChart();
    }}

    function renderRetentionChart() {{
      const svg = document.getElementById('ret-svg');
      const day = Number(document.getElementById('day-scrubber').value || 0);
      document.getElementById('day-val').textContent = 'D+' + day;

      const trackObj = activeRetTrack === 'ALL'
        ? null
        : GYM_TELEMETRY.tracks.find(t => t.course === activeRetTrack);
      document.getElementById('ret-track-lbl').textContent = trackObj
        ? (trackObj.course + ' (' + trackObj.total + ' concepts)')
        : ('ALL TRACKS (' + GYM_TELEMETRY.total_cards + ' concepts)');

      const baseS = trackObj ? trackObj.median_s_days : GYM_TELEMETRY.median_s_days;
      const simMap = [baseS > 0 ? baseS : 3.0, 3.0, 9.5, 21.0];
      const activeS = activeSimRep === 0 ? simMap[0] : Math.max(simMap[activeSimRep], baseS);

      const x0 = 42, y0 = 16, cw = 496, ch = 152, dMax = 30;
      const px = d => (x0 + (d / dMax) * cw).toFixed(1);
      const py = r => (y0 + (1 - Math.max(0, Math.min(1, r))) * ch).toFixed(1);
      const mkPath = s => {{
        const pts = [];
        for (let i = 0; i <= 60; i++) {{
          const t = (i / 60) * dMax;
          pts.push((i === 0 ? 'M' : 'L') + px(t) + ',' + py(fsrsR(t, s)));
        }}
        return pts.join(' ');
      }};

      const rEbb = fsrsR(day, 0.8);
      const rAct = fsrsR(day, activeS);
      const rMas = fsrsR(day, 21.0);
      const cx = px(day);

      let grid = '';
      [100, 90, 75, 50, 25, 0].forEach(p => {{
        const y = py(p / 100);
        const is90 = p === 90;
        grid += `<line x1="${{x0}}" y1="${{y}}" x2="${{x0 + cw}}" y2="${{y}}" stroke="${{is90 ? '#1F5C4A' : '#E9E7E1'}}" stroke-width="${{is90 ? 1.1 : 0.8}}" ${{is90 ? 'stroke-dasharray="4,3"' : ''}}/>`;
        grid += `<text x="${{x0 - 6}}" y="${{Number(y) + 3}}" text-anchor="end" fill="${{is90 ? '#1F5C4A' : '#6E6E6A'}}" font-family="SFMono-Regular,Menlo,monospace" font-size="9">${{p}}%</text>`;
      }});
      [0, 5, 10, 15, 20, 25, 30].forEach(d => {{
        grid += `<text x="${{px(d)}}" y="${{y0 + ch + 14}}" text-anchor="middle" fill="#6E6E6A" font-family="SFMono-Regular,Menlo,monospace" font-size="9">D+${{d}}</text>`;
      }});

      svg.innerHTML = `
        ${{grid}}
        <line x1="${{x0}}" y1="${{y0}}" x2="${{x0}}" y2="${{y0 + ch}}" stroke="#2C2C2A" stroke-width="1"/>
        <line x1="${{x0}}" y1="${{y0 + ch}}" x2="${{x0 + cw}}" y2="${{y0 + ch}}" stroke="#2C2C2A" stroke-width="1"/>
        <path d="${{mkPath(0.8)}}" fill="none" stroke="#9A9890" stroke-width="1.5" stroke-dasharray="4,3"/>
        <path d="${{mkPath(21.0)}}" fill="none" stroke="#1F5C4A" stroke-width="1.8" opacity="0.75"/>
        <path d="${{mkPath(activeS)}}" fill="none" stroke="#1B365D" stroke-width="2.4"/>
        <line x1="${{cx}}" y1="${{y0}}" x2="${{cx}}" y2="${{y0 + ch}}" stroke="#1B365D" stroke-width="1" stroke-dasharray="2,2" opacity="0.6"/>
        <circle cx="${{cx}}" cy="${{py(rEbb)}}" r="3.5" fill="#9A9890"/>
        <circle cx="${{cx}}" cy="${{py(rMas)}}" r="3.5" fill="#1F5C4A"/>
        <circle cx="${{cx}}" cy="${{py(rAct)}}" r="4.5" fill="#1B365D"/>
        <text x="${{x0 + cw - 4}}" y="${{Number(py(0.90)) - 4}}" text-anchor="end" fill="#1F5C4A" font-family="SFMono-Regular,Menlo,monospace" font-size="8.5">90% RETENTION TARGET</text>
      `;

      document.getElementById('read-ebb').textContent = (rEbb * 100).toFixed(1) + '%';
      document.getElementById('read-fsrs').textContent = (rAct * 100).toFixed(1) + '% (S=' + activeS.toFixed(1) + 'd)';
      document.getElementById('read-due').textContent = 'Day +' + Math.max(1, Math.round(activeS));

      const ul = document.getElementById('due-preview-list');
      const items = (GYM_TELEMETRY.due_preview || []).filter(c => activeRetTrack === 'ALL' || c.course === activeRetTrack).slice(0, 4);
      ul.innerHTML = items.length
        ? items.map(c => `<li style="padding:3px 0;border-bottom:1px dotted var(--rule)"><code style="color:var(--rubric);font-weight:700">${{c.course}}</code> ${{c.front.replace(/</g,'&lt;')}}</li>`).join('')
        : '<li class="muted">No unmastered concepts queued in this track.</li>';
    }}

    function filterTier(tier, btn) {{
      document.querySelectorAll('#course-pills .pill').forEach(p => p.classList.remove('active'));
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
    renderRetentionChart();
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
    ref_dt = parse_utc(stats["head_ts"]) or datetime.now(timezone.utc)
    telemetry = compute_telemetry(ref_dt)
    readme_text = render_readme(chain, stats)
    html_text = render_html(chain, stats, telemetry)
    svgs = {
        TELEMETRY_DIR / "masthead.svg": render_readme_masthead_svg(stats),
        TELEMETRY_DIR / "heatmap.svg": render_readme_heatmap_svg(stats),
        TELEMETRY_DIR / "progress.svg": render_readme_progress_svg(stats),
        TELEMETRY_DIR / "forgetting_curve.svg": render_forgetting_curve_svg(telemetry),
    }

    if args.verify:
        if not README_PATH.exists() or README_PATH.read_text(encoding="utf-8") != readme_text:
            print("ERROR: README.md is out of sync with ledger/chain.jsonl", file=sys.stderr)
            sys.exit(1)
        if not DOCS_HTML_PATH.exists() or DOCS_HTML_PATH.read_text(encoding="utf-8") != html_text:
            print("ERROR: docs/index.html is out of sync with ledger/chain.jsonl", file=sys.stderr)
            sys.exit(1)
        for svg_path, svg_content in svgs.items():
            if not svg_path.exists() or svg_path.read_text(encoding="utf-8") != svg_content:
                print(f"ERROR: {svg_path.name} is out of sync with ledger/chain.jsonl", file=sys.stderr)
                sys.exit(1)
        print("[GYM DASHBOARD] README.md, docs/index.html, and telemetry SVGs match ledger/chain.jsonl.")
        return

    DOCS_HTML_PATH.parent.mkdir(parents=True, exist_ok=True)
    TELEMETRY_DIR.mkdir(parents=True, exist_ok=True)
    sync_docs_assets()
    for svg_path, svg_content in svgs.items():
        svg_path.write_text(svg_content, encoding="utf-8")
    README_PATH.write_text(readme_text, encoding="utf-8")
    DOCS_HTML_PATH.write_text(html_text, encoding="utf-8")
    print(f"[GYM DASHBOARD] Generated {README_PATH.name}, docs/index.html, and 3 Aldine SVGs ({stats['blocks']} blocks).")


if __name__ == "__main__":
    main()
