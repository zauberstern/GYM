#!/usr/bin/env python3
"""
Progress statistics for the study program, computed from the ledger files only.

Reported in order of how much each number can be trusted:
  1. outside results (`ledger/external_proofs.json`) and the units they earn
  2. mock-exam and practice scores logged with `gym_tracker.py score`
  3. measured recall on spaced cards, compared with what the scheduler predicted
  4. logged hours, split by how they were recorded (traced, timed, self-reported)

Usage:
  python3 scripts/gym_telemetry.py          # text report
  python3 scripts/gym_telemetry.py --week   # this week's hours against the plan
  python3 scripts/gym_telemetry.py --json
"""

from __future__ import annotations

import argparse
import json
import math
from collections import defaultdict
from datetime import datetime, timedelta, timezone
from pathlib import Path

import gym_anchor

ROOT = Path(__file__).resolve().parent.parent
LEDGER_PATH = ROOT / "ledger" / "chain.jsonl"
CARDS_PATH = ROOT / "ledger" / "fsrs_cards.jsonl"
REVIEWS_PATH = ROOT / "ledger" / "reviews.jsonl"
RESULTS_PATH = ROOT / "ledger" / "external_proofs.json"
PROGRAM_PATH = ROOT / "program.json"

EVIDENCE = ("traced", "timed", "self_reported")
MIN_REVIEWS_FOR_CALIBRATION = 30


def parse_utc(ts: str | None) -> datetime | None:
    if not ts:
        return None
    try:
        return datetime.fromisoformat(str(ts).replace("Z", "+00:00"))
    except Exception:
        return None


def _jsonl(path: Path) -> list[dict]:
    if not path.exists():
        return []
    return [json.loads(ln) for ln in path.read_text(encoding="utf-8").splitlines() if ln.strip()]


def units_for(hours: float, hours_per_unit: float) -> float:
    return round(hours / hours_per_unit * 2) / 2


def load_results() -> dict[str, dict]:
    if not RESULTS_PATH.exists():
        return {}
    return json.loads(RESULTS_PATH.read_text(encoding="utf-8")).get("courses", {})


def is_passed(result: dict | None) -> bool:
    return bool(result) and result.get("status") == "passed" and bool(result.get("proof_urls"))


def calibration(reviews: list[dict]) -> dict:
    """Predicted against measured recall on reviews where the scheduler made a prediction."""
    scored = [r for r in reviews if r.get("predicted_recall") is not None]
    n = len(scored)
    if n == 0:
        return {"n": 0, "enough": False, "predicted_pct": None, "measured_pct": None, "gap_pts": None, "bins": []}
    measured = sum(1 for r in scored if r.get("recalled")) / n
    predicted = sum(float(r["predicted_recall"]) for r in scored) / n
    bins = []
    for lo, hi in ((0.0, 0.7), (0.7, 0.8), (0.8, 0.9), (0.9, 1.0001)):
        grp = [r for r in scored if lo <= float(r["predicted_recall"]) < hi]
        if grp:
            bins.append({
                "range": f"{int(lo * 100)}-{min(100, int(hi * 100))}%",
                "n": len(grp),
                "predicted_pct": round(100 * sum(float(r["predicted_recall"]) for r in grp) / len(grp), 1),
                "measured_pct": round(100 * sum(1 for r in grp if r.get("recalled")) / len(grp), 1),
            })
    return {
        "n": n,
        "enough": n >= MIN_REVIEWS_FOR_CALIBRATION,
        "predicted_pct": round(100 * predicted, 1),
        "measured_pct": round(100 * measured, 1),
        "gap_pts": round(100 * (measured - predicted), 1),
        "bins": bins,
    }


def spread(hours_by_course: dict[str, float]) -> float:
    """How evenly hours are spread across courses: 0 = one course only, 1 = perfectly even."""
    vals = [h for h in hours_by_course.values() if h > 0]
    total = sum(vals)
    if total <= 0 or len(vals) < 2:
        return 0.0
    probs = [v / total for v in vals]
    return round(-sum(p * math.log2(p) for p in probs) / math.log2(len(probs)), 2)


def week_key(day: str) -> str:
    """ISO year and week of a YYYY-MM-DD date, for example 2027-W03."""
    y, w, _ = datetime.strptime(day, "%Y-%m-%d").isocalendar()
    return f"{y}-W{w:02d}"


def effective_evidence(b: dict) -> str:
    """A session counts as timed or traced only if outside clocks bracket it; otherwise it is self-reported."""
    ev = b.get("evidence") if b.get("evidence") in EVIDENCE else "self_reported"
    if ev != "self_reported" and not gym_anchor.is_anchored("chain", b):
        return "self_reported"
    return ev


def compute_standing(program: dict, events: list[dict], per: dict[str, dict], reviews: list[dict], total_hours: float, reading: dict | None = None) -> dict:
    """XP, level, rank and honours. Everything here is derived from the ledger; none of it is evidence."""
    cfg = program["standing"]
    xp_cfg = cfg["xp"]
    cap = program["workload_rule"]["weekly_hours_cap"]

    week_hours: dict[str, float] = defaultdict(float)
    week_days: dict[str, set] = defaultdict(set)
    xp_hours = 0.0
    first_session = first_mock = ""
    clocked_h = 0.0
    clocked_date = hundred_date = thousand_date = ""
    running = 0.0
    timed_mocks = notes = 0
    for b in events:
        if b.get("course") not in per:
            continue
        day = str(b.get("timestamp_utc", ""))[:10]
        hrs = float(b.get("duration_min", 0.0)) / 60.0
        ev = effective_evidence(b)
        if hrs > 0:
            wk = week_key(day)
            counted = max(0.0, min(hrs, cap - week_hours[wk]))
            week_hours[wk] += hrs
            week_days[wk].add(day)
            xp_hours += counted * xp_cfg["per_hour"][ev]
            first_session = first_session or day
            running += hrs
            if ev in ("traced", "timed"):
                clocked_h += hrs
                if clocked_h >= 10 and not clocked_date:
                    clocked_date = day
            if running >= 100 and not hundred_date:
                hundred_date = day
            if running >= 1000 and not thousand_date:
                thousand_date = day
        if b.get("kind") == "score" and b.get("timed"):
            timed_mocks += 1
            first_mock = first_mock or day
        if b.get("kind") == "note":
            notes += 1

    passed = [p for p in per.values() if is_passed(p["result"])]
    units_earned = sum(p["units"] for p in passed)
    parts = {
        "hours": round(xp_hours),
        "card_reviews": len(reviews) * xp_cfg["per_card_review"],
        "timed_mocks": timed_mocks * xp_cfg["per_timed_mock"],
        "notes": notes * xp_cfg["per_note"],
        "outside_results": round(units_earned * xp_cfg["per_unit_earned"]),
    }
    rd = reading or {}
    # Reading earns XP for verified sittings only: never for pages, and never for a sitting typed in afterwards.
    parts["reading"] = (rd.get("passed_verified", 0) * xp_cfg.get("per_unit_passed", 0) + rd.get("retained_verified", 0) * xp_cfg.get("per_unit_retained", 0)
                        + rd.get("mixed_passed", 0) * xp_cfg.get("per_mixed_set", 0))
    xp = sum(parts.values())

    rank_i = 0
    for i, r in enumerate(cfg["ranks"]):
        if xp >= r["min_xp"] and len(passed) >= r["min_results"]:
            rank_i = i
        else:
            break
    rank = cfg["ranks"][rank_i]
    nxt = cfg["ranks"][rank_i + 1] if rank_i + 1 < len(cfg["ranks"]) else None
    need = None
    if nxt:
        need = {
            "name": nxt["name"],
            "xp": max(0, nxt["min_xp"] - xp),
            "results": max(0, nxt["min_results"] - len(passed)),
        }

    # kept weeks: 5 or more study days and no more hours than the cap
    kept = sorted(w for w in week_hours if len(week_days[w]) >= 5 and week_hours[w] <= cap)
    best = run = 0
    prev = None
    run_end = {}
    for w in sorted(week_hours):
        if w in kept and prev is not None and _next_week(prev) == w:
            run += 1
        elif w in kept:
            run = 1
        else:
            run = 0
        prev = w if w in kept else None
        best = max(best, run)
        run_end[w] = run
    current = run_end[sorted(week_hours)[-1]] if week_hours else 0

    def first_week_with_run(n: int) -> str:
        return next((w for w in sorted(run_end) if run_end[w] >= n), "")

    cal = calibration(reviews)
    core_codes = [p for p in per.values() if p["group"] == "core"]
    result_dates = sorted(p["result"].get("date", "") for p in passed)
    earned = {
        "first_light": first_session,
        "on_the_clock": clocked_date,
        "kept_week": first_week_with_run(1),
        "four_square": first_week_with_run(4),
        "full_quarter": first_week_with_run(12),
        "under_exam": first_mock,
        "true_aim": "yes" if cal["n"] >= 100 and abs(cal["gap_pts"]) <= 5 else "",
        "hundred_hours": hundred_date,
        "thousand_hours": thousand_date,
        "examined": result_dates[0] if result_dates else "",
        "core_complete": result_dates[-1] if core_codes and all(is_passed(p["result"]) for p in core_codes) else "",
        "platform_complete": max((p["result"].get("date", "") for p in per.values() if p["group"] == "platform"), default="")
        if any(p["group"] == "platform" for p in per.values()) and all(is_passed(p["result"]) for p in per.values() if p["group"] == "platform") else "",
        "all_twelve": result_dates[-1] if len(passed) == len(per) else "",
        "closed_book": rd.get("first_pass", ""),
        "came_back": rd.get("first_retained", ""),
        "mixed_bag": rd.get("first_mixed", ""),
        "well_judged": "yes" if (rd.get("calibration") or {}).get("n", 0) >= 20 and (rd["calibration"]["abs_gap_pts"] or 99) <= 10 else "",
        "cover_to_cover": "yes" if rd.get("source_complete") else "",
        "full_shelf": "yes" if rd.get("course_complete") else "",
    }
    honours = [{**h, "earned": bool(earned.get(h["id"])), "when": earned.get(h["id"], "")} for h in cfg["honours"]]

    return {
        "xp": xp,
        "xp_parts": parts,
        "level": xp // cfg["xp_per_level"] + 1,
        "level_progress": (xp % cfg["xp_per_level"]) / cfg["xp_per_level"],
        "rank": rank["name"],
        "rank_index": rank_i,
        "pips": rank["pips"],
        "next_rank": need,
        "ranks": cfg["ranks"],
        "kept_weeks": len(kept),
        "kept_run": current,
        "kept_run_best": best,
        "honours": honours,
        "honours_earned": sum(1 for h in honours if h["earned"]),
        "rule": cfg["rule"],
    }


def _next_week(wk: str) -> str:
    y, w = wk.split("-W")
    d = datetime.fromisocalendar(int(y), int(w), 1) + timedelta(days=7)
    yy, ww, _ = d.isocalendar()
    return f"{yy}-W{ww:02d}"


def scale(program: dict, per: dict) -> dict:
    """How large the program is next to a degree, how its hours are evidenced, and every failure on record."""
    import gym_commit

    b = program.get("benchmark") or {}
    planned = sum(p["hours"] for p in per.values())
    degree_h = b.get("reference_degree_units", 180) * program["unit_rule"]["hours_per_unit"]
    by_tier: dict[str, int] = {}
    for p in per.values():
        by_tier[p["tier"]] = by_tier.get(p["tier"], 0) + p["hours"]
    lines = gym_commit.read_register()
    sittings = gym_commit.attempts_summary(lines)
    return {
        "planned_hours": planned,
        "degree_hours": degree_h,
        "degree_pct": round(100 * planned / degree_h),
        "reference": b.get("reference", ""),
        "tier_hours": by_tier,
        "tier_pct": {t: round(100 * h / planned) for t, h in sorted(by_tier.items())},
        "sittings": {k: sum(s[k] for s in sittings.values()) for k in ("booked", "passed", "failed", "open", "other")},
        "defences": gym_commit.defence_summary(lines),
        "report": b.get("report", ""),
        "score": b.get("score_as_designed"),
        "score_out_of": b.get("score_out_of", 10),
        "score_date": b.get("date", ""),
    }


def compute_stats() -> dict:
    program = json.loads(PROGRAM_PATH.read_text(encoding="utf-8"))
    hpu = program["unit_rule"]["hours_per_unit"]
    caps = program["workload_rule"]
    chain = _jsonl(LEDGER_PATH)
    cards = _jsonl(CARDS_PATH)
    reviews = _jsonl(REVIEWS_PATH)
    results = load_results()

    events = [b for b in chain if b.get("course") != "GENESIS"]
    timed_events = [b for b in events if float(b.get("duration_min", 0.0)) > 0]
    head = chain[-1] if chain else {}
    first_dt = parse_utc(timed_events[0]["timestamp_utc"]) if timed_events else None
    last_dt = parse_utc(timed_events[-1]["timestamp_utc"]) if timed_events else None

    per: dict[str, dict] = {}
    for c in program["courses"]:
        per[c["code"]] = {
            **c,
            "units": units_for(c["hours"], hpu),
            "logged_h": 0.0,
            "by_evidence": {e: 0.0 for e in EVIDENCE},
            "sessions": 0,
            "last_date": "",
            "scores": [],
            "cards": 0, "cards_reviewed": 0, "cards_retained": 0,
            "result": results.get(c["code"], {"status": "pending", "proof_urls": []}),
        }

    by_day: dict[str, float] = defaultdict(float)
    deep_by_day: dict[str, float] = defaultdict(float)
    by_evidence = {e: 0.0 for e in EVIDENCE}
    review_flags = 0
    notes = 0
    for b in events:
        code = b.get("course")
        if code not in per:
            continue
        hrs = float(b.get("duration_min", 0.0)) / 60.0
        ev = effective_evidence(b)
        day = str(b.get("timestamp_utc", ""))[:10]
        p = per[code]
        p["logged_h"] += hrs
        p["by_evidence"][ev] += hrs
        by_evidence[ev] += hrs
        if hrs > 0:
            p["sessions"] += 1
            p["last_date"] = day
            by_day[day] += hrs
            if b.get("block") == "deep":
                deep_by_day[day] += hrs
        if b.get("kind") == "score" and b.get("max_score"):
            p["scores"].append({
                "date": day,
                "pct": round(100.0 * float(b["score"]) / float(b["max_score"]), 1),
                "source": b.get("artifact", ""),
                "timed": bool(b.get("timed")),
            })
        if b.get("kind") == "note":
            notes += 1
        review_flags += int(b.get("review_flags", 0) or 0)

    for card in cards:
        p = per.get(card.get("course", ""))
        if not p:
            continue
        p["cards"] += 1
        if int(card.get("reps", 0)) > 0:
            p["cards_reviewed"] += 1
        if card.get("mastered"):
            p["cards_retained"] += 1

    def group_totals(group: str) -> dict:
        cs = [p for p in per.values() if p["group"] == group]
        return {
            "units": sum(p["units"] for p in cs),
            "units_earned": sum(p["units"] for p in cs if is_passed(p["result"])),
            "hours": sum(p["hours"] for p in cs),
            "logged_h": round(sum(p["logged_h"] for p in cs), 1),
            "courses": len(cs),
            "passed": sum(1 for p in cs if is_passed(p["result"])),
        }

    import gym_commit
    import gym_reading
    reading = gym_reading.overview(program, chain, gym_commit.read_register())
    for p in per.values():
        p["reading"] = {k: v for k, v in reading["courses"].get(p["code"], {}).items()} or {"sources": [], "core": 0, "reference": 0, "out": 0, "units": 0, "hours": 0, "passed": 0, "retained": 0, "complete": False}

    core, adv, found, plat = group_totals("core"), group_totals("advanced"), group_totals("foundation"), group_totals("platform")
    total_h = sum(by_evidence.values())

    # week of the plan, counted from the first logged session
    week_no = quarter = None
    week_hours: dict[str, float] = {}
    week_plan: dict[str, float] = {}
    if first_dt and last_dt:
        week_no = (last_dt.date() - first_dt.date()).days // 7 + 1
        quarter = (week_no - 1) // caps["quarter_weeks"] + 1
        wk_start = first_dt.date() + timedelta(days=7 * (week_no - 1))
        for b in events:
            d = parse_utc(b.get("timestamp_utc"))
            if d and wk_start <= d.date() < wk_start + timedelta(days=7) and b.get("course") in per:
                week_hours[b["course"]] = week_hours.get(b["course"], 0.0) + float(b.get("duration_min", 0.0)) / 60.0
        week_plan = {p["code"]: float(p["quarters"].get(f"Q{quarter}", 0)) for p in per.values() if p["quarters"].get(f"Q{quarter}")}

    for p in per.values():
        p["logged_h"] = round(p["logged_h"], 1)
        p["by_evidence"] = {k: round(v, 1) for k, v in p["by_evidence"].items()}
        p["passed"] = is_passed(p["result"])

    return {
        "program": {k: program[k] for k in ("name", "short_name", "kind", "disclaimer", "student", "city", "repo_url", "site_url", "motto", "motto_english", "founded")},
        "faculties": program["faculties"],
        "standing": compute_standing(program, events, per, reviews, total_h, reading),
        "reading": reading,
        "unit_rule": program["unit_rule"],
        "caps": caps,
        "evidence_tiers": program["evidence_tiers"],
        "courses": list(per.values()),
        "core": core,
        "advanced": adv,
        "foundation": found,
        "platform": plat,
        "spoken": group_totals("spoken"),
        "scale": scale(program, per),
        "units_total": sum(p["units"] for p in per.values()),
        "units_earned": sum(p["units"] for p in per.values() if p["passed"]),
        "results_passed": sum(1 for p in per.values() if p["passed"]),
        "hours": {
            "total": round(total_h, 1),
            "by_evidence": {k: round(v, 1) for k, v in by_evidence.items()},
            "active_days": len(by_day),
            "by_day": {k: round(v, 2) for k, v in sorted(by_day.items())},
            "deep_avg_per_day": round(sum(deep_by_day.values()) / len(deep_by_day), 1) if deep_by_day else 0.0,
            "days_over_deep_cap": sum(1 for h in deep_by_day.values() if h > caps["deep_work_hours_per_day_cap"]),
        },
        "week": {
            "number": week_no, "quarter": quarter,
            "logged": {k: round(v, 1) for k, v in week_hours.items()},
            "plan": week_plan,
            "logged_total": round(sum(week_hours.values()), 1),
            "plan_total": round(sum(week_plan.values()), 2),
            "spread": spread(week_hours),
        },
        "cards": {
            "total": len(cards),
            "reviewed": sum(1 for c in cards if int(c.get("reps", 0)) > 0),
            "retained": sum(1 for c in cards if c.get("mastered")),
            "due": sum(1 for c in cards if not c.get("mastered") and str(c.get("due_utc", "")) <= str(head.get("timestamp_utc", ""))),
        },
        "reviews": {"count": len(reviews), "calibration": calibration(reviews)},
        "scores_count": sum(len(p["scores"]) for p in per.values()),
        "notes_count": notes,
        "review_flags": review_flags,
        "log": {
            "lines": len(chain),
            "sessions": len(timed_events),
            "head_hash": head.get("block_hash", "0" * 64),
            "head_ts": head.get("timestamp_utc", ""),
            "first_session": first_dt.strftime("%Y-%m-%d") if first_dt else "",
            "last_session": last_dt.strftime("%Y-%m-%d") if last_dt else "",
        },
        "recent": list(reversed(events[-10:])),
    }


def reading_this_week(s: dict) -> list[dict]:
    """Units the reading plan places in the current quarter up to the current week that have no passing sitting yet."""
    import gym_reading
    w = s["week"]
    if w["number"] is None:
        return []
    program = json.loads(PROGRAM_PATH.read_text(encoding="utf-8"))
    week_in_q = (w["number"] - 1) % s["caps"]["quarter_weeks"] + 1
    states = s["reading"]["states"]
    return [r for r in gym_reading.plan(gym_reading.L.load_all(program), program)
            if r["quarter"] == f"Q{w['quarter']}" and r["week"] <= week_in_q and states[r["key"]]["state"] in ("new", "attempted")]


def print_week(s: dict) -> None:
    w = s["week"]
    if w["number"] is None:
        print("No sessions logged yet. Quarter 1, week 1 starts with the first logged session.")
        return
    print(f"Quarter {w['quarter']}, week {w['number']} (cap {s['caps']['weekly_hours_cap']} h)")
    print(f"  {'course':<9} {'planned':>8} {'logged':>8}")
    for code in sorted(set(w["plan"]) | set(w["logged"])):
        print(f"  {code:<9} {w['plan'].get(code, 0):>7.2f}h {w['logged'].get(code, 0):>7.1f}h")
    print(f"  {'total':<9} {w['plan_total']:>7.2f}h {w['logged_total']:>7.1f}h   spread across courses: {w['spread']:.2f}")
    if w["logged_total"] > s["caps"]["weekly_hours_cap"]:
        print("  Over the weekly cap. Take the rest day.")
    rows = reading_this_week(s)
    if rows:
        print("  Reading planned up to this week and not yet passed:")
        for r in rows[:12]:
            print(f"    {r['key']:<32} week {r['week']:<2} {r['hours']:g} h  {r['title']}")
    if s["reading"]["due"]:
        print(f"  Second sittings now due: {s['reading']['due']} (make reading)")


def print_report(s: dict) -> None:
    print(f"{s['program']['name']} ({s['program']['kind'].lower()})")
    st = s["standing"]
    nxt = st["next_rank"]
    to_go = f"; {nxt['name']} needs {nxt['xp']} more XP and {nxt['results']} more outside result(s)" if nxt else ""
    print(f"Rank: {st['rank']}, level {st['level']}, {st['xp']} XP, {st['honours_earned']} of {len(st['honours'])} honours{to_go}")
    print(f"Units earned: {s['units_earned']:g} of {s['units_total']:g}   outside results: {s['results_passed']} of {len(s['courses'])}")
    h = s["hours"]
    print(f"Logged hours: {h['total']} (traced {h['by_evidence']['traced']}, timed {h['by_evidence']['timed']}, self-reported {h['by_evidence']['self_reported']}) over {h['active_days']} day(s)")
    cal = s["reviews"]["calibration"]
    if cal["n"] == 0:
        print(f"Cards: {s['cards']['reviewed']} of {s['cards']['total']} reviewed. No spaced reviews yet, so recall is unmeasured.")
    else:
        tail = "" if cal["enough"] else f" (only {cal['n']} reviews; too few to judge)"
        print(f"Cards: {s['cards']['reviewed']} of {s['cards']['total']} reviewed, {s['cards']['retained']} retained. Recall predicted {cal['predicted_pct']}%, measured {cal['measured_pct']}%{tail}")
    rd = s["reading"]
    print(f"Reading: {rd['passed']} of {rd['units']} units passed closed-book, {rd['retained']} retained a week later, {rd['due']} due for a second sitting ({rd['core']} core sources of {rd['sources']} listed)")
    print()
    print_week(s)


def main() -> None:
    ap = argparse.ArgumentParser(description="Progress statistics from the ledger")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--week", action="store_true")
    args = ap.parse_args()
    s = compute_stats()
    if args.json:
        print(json.dumps(s, indent=2, sort_keys=True))
    elif args.week:
        print_week(s)
    else:
        print_report(s)


if __name__ == "__main__":
    main()
