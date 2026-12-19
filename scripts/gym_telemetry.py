#!/usr/bin/env python3
"""
THE ATHENAEUM (GYM): Granular Cognitive Telemetry & Memory-Decay Analytics Engine.

Computes scientifically grounded learning metrics directly from `ledger/fsrs_cards.jsonl`
and `ledger/chain.jsonl` with zero third-party dependencies:
  1. Granular Ebbinghaus / FSRS Power-Law Forgetting Curve: R(t, S) = (1 + t / (9 * S)) ^ (-1)
  2. Per-Track Memory Health: Mean Retrievability R, Median Stability S50, Mean Difficulty D, At-Risk (<85%)
  3. 30-Day Review Load Forecast (upcoming due cards per day)
  4. Interleaving Diversity (Normalized Shannon Entropy H across tracks over active sessions)
  5. Ericsson Zone-A Cognitive Utilization (novel synthesis hours vs. 5.5h/day ceiling)

Usage:
  python3 scripts/gym_telemetry.py           # Live terminal report (uses current UTC clock)
  python3 scripts/gym_telemetry.py --json    # Machine-readable JSON snapshot
"""

from __future__ import annotations

import argparse
import html
import json
import math
from collections import defaultdict
from datetime import datetime, timedelta, timezone
from pathlib import Path
from statistics import median

from gym_fsrs import retrievability

ROOT = Path(__file__).resolve().parent.parent
LEDGER_PATH = ROOT / "ledger" / "chain.jsonl"
CARDS_PATH = ROOT / "ledger" / "fsrs_cards.jsonl"

ERICSSON_ZONE_A_CAP_HRS = 5.5


def parse_utc(ts: str | None) -> datetime | None:
    if not ts:
        return None
    try:
        return datetime.fromisoformat(str(ts).replace("Z", "+00:00"))
    except Exception:
        return None


def compute_telemetry(ref_dt: datetime | None = None) -> dict:
    chain = []
    if LEDGER_PATH.exists():
        chain = [json.loads(ln) for ln in LEDGER_PATH.read_text(encoding="utf-8").splitlines() if ln.strip()]
    sessions = [b for b in chain if b.get("course") != "GENESIS"]

    if ref_dt is None:
        ref_dt = datetime.now(timezone.utc)

    cards = []
    if CARDS_PATH.exists():
        cards = [json.loads(ln) for ln in CARDS_PATH.read_text(encoding="utf-8").splitlines() if ln.strip()]

    # 1. Per-track granular memory metrics
    by_track_raw: dict[str, list[dict]] = defaultdict(list)
    all_stabilities: list[float] = []
    all_retrievabilities: list[float] = []
    all_difficulties: list[float] = []
    at_risk_cards: list[dict] = []
    forecast_30d = [0] * 30

    for c in cards:
        course = c.get("course", "GENERAL")
        reps = int(c.get("reps", 0))
        s = float(c.get("stability", 0.0))
        d = float(c.get("difficulty", 5.0))
        mastered = bool(c.get("mastered", False))

        last_dt = parse_utc(c.get("last_review_utc")) or parse_utc(c.get("created_utc")) or ref_dt
        elapsed_days = max(0.0, (ref_dt - last_dt).total_seconds() / 86400.0)
        eff_s = s if s > 0 else 0.0
        r_now = retrievability(elapsed_days, eff_s) if reps > 0 else 0.0

        rec = {
            "id": c.get("id", ""),
            "course": course,
            "front": c.get("front", ""),
            "reps": reps,
            "stability": eff_s,
            "difficulty": d,
            "retrievability": r_now,
            "mastered": mastered,
            "elapsed_days": round(elapsed_days, 2),
        }
        by_track_raw[course].append(rec)

        if reps > 0:
            all_stabilities.append(eff_s)
            all_retrievabilities.append(r_now)
            all_difficulties.append(d)
            if r_now < 0.85 and not mastered:
                at_risk_cards.append(rec)

        # 30-day review load forecast
        due_dt = parse_utc(c.get("due_utc"))
        if due_dt is not None and not mastered:
            delta = (due_dt.date() - ref_dt.date()).days
            if delta <= 0:
                forecast_30d[0] += 1
            elif delta < 30:
                forecast_30d[delta] += 1

    track_summary = []
    for course in sorted(by_track_raw.keys()):
        items = by_track_raw[course]
        rev = [x for x in items if x["reps"] > 0]
        mastered_cnt = sum(1 for x in items if x["mastered"])
        risk_cnt = sum(1 for x in rev if x["retrievability"] < 0.85 and not x["mastered"])
        mean_r = round((sum(x["retrievability"] for x in rev) / len(rev)) * 100.0, 1) if rev else 0.0
        med_s = round(median(x["stability"] for x in rev), 2) if rev else 0.0
        mean_d = round(sum(x["difficulty"] for x in items) / len(items), 2) if items else 5.0
        track_summary.append({
            "course": course,
            "total": len(items),
            "reviewed": len(rev),
            "unseen": len(items) - len(rev),
            "mastered": mastered_cnt,
            "at_risk": risk_cnt,
            "mean_r_pct": mean_r,
            "median_s_days": med_s,
            "mean_difficulty": mean_d,
        })

    # 2. Interleaving Shannon Entropy (normalized 0.0 - 1.0 across active tracks)
    course_mins: dict[str, float] = defaultdict(float)
    zone_a_by_day: dict[str, float] = defaultdict(float)
    for b in sessions:
        mins = float(b.get("duration_min", 0.0))
        if mins <= 0:
            continue
        course_mins[b.get("course", "OTHER")] += mins
        if b.get("zone") == "A":
            day_key = str(b.get("timestamp_utc", ""))[:10]
            if day_key:
                zone_a_by_day[day_key] += mins / 60.0

    total_mins = sum(course_mins.values())
    if total_mins > 0 and len(course_mins) > 1:
        probs = [m / total_mins for m in course_mins.values() if m > 0]
        entropy = -sum(p * math.log2(p) for p in probs)
        norm_entropy = round(entropy / math.log2(len(probs)), 3)
    else:
        norm_entropy = 0.0

    # 3. Ericsson Zone-A Cognitive Ceiling Utilization
    if zone_a_by_day:
        avg_zone_a = round(sum(zone_a_by_day.values()) / len(zone_a_by_day), 2)
        over_cap_days = sum(1 for h in zone_a_by_day.values() if h > ERICSSON_ZONE_A_CAP_HRS)
    else:
        avg_zone_a = 0.0
        over_cap_days = 0

    median_s_global = round(median(all_stabilities), 2) if all_stabilities else 0.0
    p75_s_global = round(sorted(all_stabilities)[int(0.75 * (len(all_stabilities) - 1))], 2) if all_stabilities else 0.0
    mean_r_global = round((sum(all_retrievabilities) / len(all_retrievabilities)) * 100.0, 1) if all_retrievabilities else 0.0
    mean_d_global = round(sum(all_difficulties) / len(all_difficulties), 2) if all_difficulties else 5.0

    return {
        "ref_utc": ref_dt.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "total_cards": len(cards),
        "reviewed_cards": len(all_stabilities),
        "unseen_cards": len(cards) - len(all_stabilities),
        "mastered_cards": sum(1 for c in cards if c.get("mastered")),
        "at_risk_count": len(at_risk_cards),
        "at_risk_top": sorted(at_risk_cards, key=lambda x: x["retrievability"])[:5],
        "due_preview": [
            {
                "course": c.get("course", "GENERAL"),
                "front": str(c.get("front", ""))[:96],
                "reps": int(c.get("reps", 0)),
                "stability": float(c.get("stability", 0.0)),
                "last_review_utc": c.get("last_review_utc") or c.get("created_utc") or "",
            }
            for c in cards
            if not c.get("mastered")
        ][:12],
        "mean_r_pct": mean_r_global,
        "median_s_days": median_s_global,
        "p75_s_days": p75_s_global,
        "mean_difficulty": mean_d_global,
        "interleaving_entropy": norm_entropy,
        "avg_zone_a_hrs": avg_zone_a,
        "zone_a_over_cap_days": over_cap_days,
        "forecast_30d": forecast_30d,
        "tracks": track_summary,
    }


def render_forgetting_curve_svg(metrics: dict) -> str:
    """Render a publication-grade Tufte SVG: Ebbinghaus vs. FSRS Power-Law Decay + 30-Day Review Load."""
    # Chart 1 (Left): 0..30 day Retention Curves
    x0, y0, cw, ch = 64, 46, 420, 168
    days_max = 30.0

    def pt(day: float, ret: float) -> tuple[float, float]:
        px = x0 + (day / days_max) * cw
        py = y0 + (1.0 - max(0.0, min(1.0, ret))) * ch
        return round(px, 1), round(py, 1)

    def curve_path(stability: float) -> str:
        pts = []
        for step in range(0, 61):
            t = (step / 60.0) * days_max
            r = retrievability(t, stability)
            px, py = pt(t, r)
            pts.append(f"{'M' if step == 0 else 'L'}{px},{py}")
        return " ".join(pts)

    # Curves: Unreviewed Ebbinghaus baseline (S=0.8d), First-Good FSRS (S=3.0d), Current Deck Median (or S=7.5d target), Mastered (S=21.0d)
    p_ebbinghaus = curve_path(0.8)
    p_mastered = curve_path(21.0)
    active_s = metrics["median_s_days"] if metrics["median_s_days"] > 0 else 3.0
    active_lbl = f"Current Deck Median (S = {active_s}d)" if metrics["median_s_days"] > 0 else "First-Pass FSRS Target (S = 3.0d)"
    p_active = curve_path(active_s)

    y_90 = pt(0, 0.90)[1]
    y_50 = pt(0, 0.50)[1]

    # Grid lines & ticks
    y_ticks = []
    for pct in (100, 90, 75, 50, 25, 0):
        _, ty = pt(0, pct / 100.0)
        stroke = "#1F5C4A" if pct == 90 else "#E9E7E1"
        dash = ' stroke-dasharray="4,3"' if pct == 90 else ""
        y_ticks.append(
            f'<line x1="{x0}" y1="{ty}" x2="{x0 + cw}" y2="{ty}" stroke="{stroke}" stroke-width="{"1.1" if pct == 90 else "0.8"}"{dash}/>'
            f'<text x="{x0 - 8}" y="{ty + 3}" text-anchor="end" fill="{"#1F5C4A" if pct == 90 else "#6E6E6A"}" font-family="SFMono-Regular, Menlo, Consolas, monospace" font-size="9">{pct}%</text>'
        )

    x_ticks = []
    for d in (0, 5, 10, 15, 20, 25, 30):
        tx, _ = pt(d, 0)
        x_ticks.append(
            f'<text x="{tx}" y="{y0 + ch + 15}" text-anchor="middle" fill="#6E6E6A" font-family="SFMono-Regular, Menlo, Consolas, monospace" font-size="9">D+{d}</text>'
        )

    # Chart 2 (Right): Per-Track Concept Inventory & 30-Day Due Forecast Summary
    rx0 = 534
    rw = 396
    forecast = metrics["forecast_30d"]
    max_due = max(max(forecast), 1)
    bar_w = rw / 30.0
    f_bars = []
    fy0, fh = 150, 64
    for i, cnt in enumerate(forecast):
        bh = round((cnt / max_due) * fh, 1) if cnt > 0 else 1.5
        bx = round(rx0 + i * bar_w + 1, 1)
        by = round(fy0 + fh - bh, 1)
        fill = "#1B365D" if i == 0 else "#8BA9C7"
        f_bars.append(f'<rect x="{bx}" y="{by}" width="{max(2.0, bar_w - 2.5):.1f}" height="{bh}" rx="1" fill="{fill}"/>')

    due_today = forecast[0]
    due_7d = sum(forecast[:7])

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 270" width="100%" role="img" aria-label="Ebbinghaus Forgetting Curve and FSRS Retention Analytics">
  <rect width="960" height="270" rx="3" fill="#FAF9F6" stroke="#DCDAD3" stroke-width="1"/>
  <text x="30" y="28" fill="#1B365D" font-family="SFMono-Regular, Menlo, Consolas, monospace" font-size="10.5" letter-spacing="1.5">MEMORY RETENTION MODEL (EBBINGHAUS VS. FSRS)</text>
  <text x="{rx0}" y="28" fill="#545450" font-family="SFMono-Regular, Menlo, Consolas, monospace" font-size="10.5" letter-spacing="1.5">COGNITIVE TELEMETRY &amp; 30-DAY REVIEW FORECAST</text>
  <line x1="508" y1="20" x2="508" y2="252" stroke="#DCDAD3" stroke-width="1"/>

  {''.join(y_ticks)}
  {''.join(x_ticks)}
  <line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y0 + ch}" stroke="#2C2C2A" stroke-width="1"/>
  <line x1="{x0}" y1="{y0 + ch}" x2="{x0 + cw}" y2="{y0 + ch}" stroke="#2C2C2A" stroke-width="1"/>

  <path d="{p_ebbinghaus}" fill="none" stroke="#9A9890" stroke-width="1.5" stroke-dasharray="4,3"/>
  <path d="{p_active}" fill="none" stroke="#1B365D" stroke-width="2.2"/>
  <path d="{p_mastered}" fill="none" stroke="#1F5C4A" stroke-width="2"/>

  <text x="{x0 + cw - 4}" y="{y_90 - 4}" text-anchor="end" fill="#1F5C4A" font-family="SFMono-Regular, Menlo, Consolas, monospace" font-size="8.5">90% TARGET RETENTION</text>

  <!-- Legend -->
  <line x1="64" y1="246" x2="80" y2="246" stroke="#9A9890" stroke-width="1.5" stroke-dasharray="3,2"/>
  <text x="85" y="249" fill="#545450" font-family="SFMono-Regular, Menlo, Consolas, monospace" font-size="9">Unreviewed (S=0.8d)</text>
  <line x1="202" y1="246" x2="218" y2="246" stroke="#1B365D" stroke-width="2.2"/>
  <text x="223" y="249" fill="#1E1E1E" font-family="SFMono-Regular, Menlo, Consolas, monospace" font-size="9">{html.escape(active_lbl)}</text>
  <line x1="380" y1="246" x2="396" y2="246" stroke="#1F5C4A" stroke-width="2"/>
  <text x="401" y="249" fill="#1F5C4A" font-family="SFMono-Regular, Menlo, Consolas, monospace" font-size="9">Mastered (S=21d)</text>

  <!-- Right Panel Metrics -->
  <text x="{rx0}" y="58" fill="#545450" font-family="SFMono-Regular, Menlo, Consolas, monospace" font-size="10.5">Deck Inventory (Reviewed / Unseen / Mastered)</text>
  <text x="{rx0 + rw}" y="58" text-anchor="end" fill="#1E1E1E" font-family="SFMono-Regular, Menlo, Consolas, monospace" font-size="10.5" font-weight="700">{metrics['reviewed_cards']} / {metrics['unseen_cards']} / {metrics['mastered_cards']} ({metrics['total_cards']} total)</text>
  <line x1="{rx0}" y1="67" x2="{rx0 + rw}" y2="67" stroke="#E9E7E1" stroke-width="1"/>

  <text x="{rx0}" y="86" fill="#545450" font-family="SFMono-Regular, Menlo, Consolas, monospace" font-size="10.5">Mean Retrievability R(t) / At-Risk (&lt;85%)</text>
  <text x="{rx0 + rw}" y="86" text-anchor="end" fill="#1B365D" font-family="SFMono-Regular, Menlo, Consolas, monospace" font-size="10.5" font-weight="700">{metrics['mean_r_pct']}% · {metrics['at_risk_count']} at-risk</text>
  <line x1="{rx0}" y1="95" x2="{rx0 + rw}" y2="95" stroke="#E9E7E1" stroke-width="1"/>

  <text x="{rx0}" y="114" fill="#545450" font-family="SFMono-Regular, Menlo, Consolas, monospace" font-size="10.5">Interleaving Entropy (H) / Zone-A Avg</text>
  <text x="{rx0 + rw}" y="114" text-anchor="end" fill="#1E1E1E" font-family="SFMono-Regular, Menlo, Consolas, monospace" font-size="10.5" font-weight="700">H={metrics['interleaving_entropy']:.2f} · {metrics['avg_zone_a_hrs']}h / 5.5h</text>
  <line x1="{rx0}" y1="123" x2="{rx0 + rw}" y2="123" stroke="#E9E7E1" stroke-width="1"/>

  <text x="{rx0}" y="142" fill="#545450" font-family="SFMono-Regular, Menlo, Consolas, monospace" font-size="9.5">30-DAY DUE FORECAST ({due_today} DUE NOW · {due_7d} NEXT 7 DAYS)</text>
  {''.join(f_bars)}
  <line x1="{rx0}" y1="{fy0 + fh}" x2="{rx0 + rw}" y2="{fy0 + fh}" stroke="#2C2C2A" stroke-width="0.9"/>
  <text x="{rx0}" y="232" fill="#6E6E6A" font-family="SFMono-Regular, Menlo, Consolas, monospace" font-size="8.5">Today</text>
  <text x="{rx0 + rw / 2:.1f}" y="232" text-anchor="middle" fill="#6E6E6A" font-family="SFMono-Regular, Menlo, Consolas, monospace" font-size="8.5">Day +15</text>
  <text x="{rx0 + rw}" y="232" text-anchor="end" fill="#6E6E6A" font-family="SFMono-Regular, Menlo, Consolas, monospace" font-size="8.5">Day +30</text>
  <text x="{rx0}" y="250" fill="#6E6E6A" font-family="SFMono-Regular, Menlo, Consolas, monospace" font-size="9">Model: FSRS Power-Law R(t, S) = (1 + t / 9S)^(-1) · 3x Criterion</text>
</svg>
"""


def main() -> None:
    parser = argparse.ArgumentParser(description="GYM Granular Cognitive Telemetry & Forgetting Curve Report")
    parser.add_argument("--json", action="store_true", help="Output raw JSON snapshot")
    args = parser.parse_args()

    m = compute_telemetry()
    if args.json:
        print(json.dumps(m, indent=2))
        return

    print("=" * 84)
    print("  THE ATHENAEUM (GYM): COGNITIVE TELEMETRY & MEMORY-DECAY REPORT")
    print("=" * 84)
    print(f"  Timestamp (UTC)      : {m['ref_utc']}")
    print(f"  FSRS Concept Deck    : {m['total_cards']} total ({m['reviewed_cards']} active, {m['unseen_cards']} unseen, {m['mastered_cards']} mastered 3x)")
    print(f"  Global Memory Health : Mean R(t) = {m['mean_r_pct']}% | Median S50 = {m['median_s_days']}d | Mean D = {m['mean_difficulty']}/10")
    print(f"  At-Risk (<85% R)     : {m['at_risk_count']} concept(s) | Due Now: {m['forecast_30d'][0]} | Due Next 7d: {sum(m['forecast_30d'][:7])}")
    print(f"  Cognitive Efficiency : Interleaving Entropy H = {m['interleaving_entropy']:.3f} | Zone-A Avg = {m['avg_zone_a_hrs']}h / 5.5h cap")
    print("-" * 84)
    print(f"  {'TRACK':<10} {'TOTAL':>6} {'ACTIVE':>7} {'MASTERED':>9} {'MEAN R':>8} {'MED S':>8} {'DIFF':>6} {'AT-RISK':>8}")
    print("-" * 84)
    for t in m["tracks"]:
        print(
            f"  {t['course']:<10} {t['total']:>6} {t['reviewed']:>7} {t['mastered']:>9} "
            f"{t['mean_r_pct']:>7.1f}% {t['median_s_days']:>7.1f}d {t['mean_difficulty']:>6.2f} {t['at_risk']:>8}"
        )
    print("=" * 84)


if __name__ == "__main__":
    main()
