#!/usr/bin/env python3
"""
Audit of the study record. Run with `make audit` or `python3 scripts/gym_audit.py`.

It fails (exit 1) when:
  - the session log, one of its traces or one of its edit replays does not verify,
  - a course is marked passed without a proof link, or has an unknown status,
  - `ledger/external_proofs.json` and `program.json` list different courses,
  - `00_REQUIREMENTS.md` states units or hours that differ from `program.json`,
  - a quarter's planned weekly hours exceed the weekly cap.

Otherwise it prints the full report: results, hours by how they were recorded,
scores, and predicted against measured card recall.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import gym_anchor
import gym_commit
import gym_replay
from gym_telemetry import compute_stats, load_results, units_for
from verify_chain import verify

ROOT = Path(__file__).resolve().parent.parent
STATUSES = ("pending", "passed")


def check_results(program: dict, results: dict) -> list[str]:
    problems = []
    codes = {c["code"] for c in program["courses"]}
    if set(results) != codes:
        problems.append("external_proofs.json and program.json list different courses: " + ", ".join(sorted(set(results) ^ codes)))
    tier = {c["code"]: c.get("tier") for c in program["courses"]}
    for code, r in results.items():
        if r.get("status") == "passed" and tier.get(code) == "A1" and r.get("sitting") != "test_centre":
            problems.append(f"{code}: tier A1 needs an in-person sitting (sitting: test_centre); an online sitting is tier A2")
        if r.get("status") not in STATUSES:
            problems.append(f"{code}: unknown status {r.get('status')!r}")
        if r.get("status") == "passed":
            urls = r.get("proof_urls") or []
            if not urls or not all(str(u).startswith("https://") for u in urls):
                problems.append(f"{code}: marked passed without an https proof link")
            if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", r.get("date", "")):
                problems.append(f"{code}: marked passed without a date (YYYY-MM-DD)")
    return problems


def check_requirements_doc(program: dict) -> list[str]:
    """Every course row in 00_REQUIREMENTS.md must state the units and hours program.json gives."""
    problems = []
    text = (ROOT / "00_REQUIREMENTS.md").read_text(encoding="utf-8")
    per_unit = program["unit_rule"]["hours_per_unit"]
    for c in program["courses"]:
        m = re.search(rf"^\| `{re.escape(c['code'])}` \| \[[^\]]+\]\([^)]+\) \| ([\d.]+) \| ([\d,]+) \|", text, re.M)
        if not m:
            problems.append(f"00_REQUIREMENTS.md has no table row for {c['code']}")
            continue
        units, hours = float(m.group(1)), int(m.group(2).replace(",", ""))
        if hours != c["hours"] or abs(units - units_for(c["hours"], per_unit)) > 1e-9:
            problems.append(f"00_REQUIREMENTS.md says {c['code']} is {units:g} units / {hours} h; program.json says {units_for(c['hours'], per_unit):g} / {c['hours']}")
    return problems


def check_program_doc(program: dict) -> list[str]:
    """00_PROGRAM.md states the program's scale; the figures must be the ones program.json gives."""
    text = (ROOT / "00_PROGRAM.md").read_text(encoding="utf-8")
    planned = sum(c["hours"] for c in program["courses"])
    degree = program["benchmark"]["reference_degree_units"] * program["unit_rule"]["hours_per_unit"]
    a1 = sum(c["hours"] for c in program["courses"] if c["tier"] == "A1")
    want = [f"{planned:,} hours", f"{round(100 * planned / degree)}%", f"{round(100 * a1 / planned)}% of planned hours"]
    return [f"00_PROGRAM.md does not state '{w}', the figure program.json gives for the program's scale" for w in want if w not in text]


def check_workload(program: dict) -> list[str]:
    problems = []
    cap = program["workload_rule"]["weekly_hours_cap"]
    totals: dict[str, float] = {}
    for c in program["courses"]:
        for q, h in (c.get("quarters") or {}).items():
            totals[q] = totals.get(q, 0.0) + h
    for q, total in sorted(totals.items()):
        if total > cap:
            problems.append(f"{q} plans {total:g} h per week, over the {cap} h cap")
    return problems


def main() -> None:
    ok, msg = verify()
    print(f"Session log: {msg}")
    if not ok:
        sys.exit(1)

    ok_r, msg_r = gym_commit.verify_register()
    print(f"Commitments: {msg_r}")
    ok_a, anchor_problems, anchor_summary = gym_anchor.verify()
    print(f"Outside clocks: {gym_anchor.describe(anchor_summary)}")
    replay_problems, replay_summary = gym_replay.check_all()
    print(f"Edit replays: {gym_replay.describe(replay_summary)}")
    for line in replay_summary["not_pinned"]:
        print(f"  not pinned: {line}")

    program = json.loads((ROOT / "program.json").read_text(encoding="utf-8"))
    problems = check_results(program, load_results()) + check_requirements_doc(program) + check_workload(program)
    problems += check_program_doc(program) + ([] if ok_r else [msg_r]) + anchor_problems + replay_problems + gym_commit.check(program, load_results())

    s = compute_stats()
    h = s["hours"]
    print()
    print(f"{s['program']['name']}: {s['program']['kind'].lower()}, not accredited")
    print(f"Units earned       {s['units_earned']:g} of {s['units_total']:g} (core {s['core']['units_earned']:g} of {s['core']['units']:g}, foundation {s['foundation']['units_earned']:g} of {s['foundation']['units']:g}, advanced {s['advanced']['units_earned']:g} of {s['advanced']['units']:g})")
    sc = s["scale"]
    print(f"Scale              {sc['planned_hours']:,} planned hours, {sc['degree_pct']}% of {sc['reference']}; by evidence tier: " + ", ".join(f"{t} {v}%" for t, v in sc["tier_pct"].items()))
    print(f"Failures on record {sc['sittings']['failed']} of {sc['sittings']['booked']} registered sitting(s); {sc['defences']['failed']} failed and {sc['defences']['abandoned']} abandoned of {sc['defences']['opened']} defence(s)")
    print(f"Outside results    {s['results_passed']} of {len(s['courses'])}")
    print(f"Hours logged       {h['total']:g} (traced {h['by_evidence']['traced']:g}, timed {h['by_evidence']['timed']:g}, self-reported {h['by_evidence']['self_reported']:g}) on {h['active_days']} day(s)")
    print(f"Deep work          {h['deep_avg_per_day']:g} h per active day; over the {s['caps']['deep_work_hours_per_day_cap']} h cap on {h['days_over_deep_cap']} day(s)")
    print(f"Traced jumps       {s['review_flags']} marked for review")
    cal = s["reviews"]["calibration"]
    if cal["n"]:
        note = "" if cal["enough"] else " (too few reviews to judge)"
        print(f"Card recall        measured {cal['measured_pct']}%, predicted {cal['predicted_pct']}% over {cal['n']} reviews{note}")
        for b in cal["bins"]:
            print(f"                     predicted {b['range']}: measured {b['measured_pct']}% (n={b['n']})")
    else:
        print(f"Card recall        not measured: {s['cards']['reviewed']} of {s['cards']['total']} cards reviewed")
    print()
    print(f"{'Course':<9} {'Units':>5} {'Logged':>8} {'Plan':>6} {'Scores':>6} {'Latest':>7}  Result")
    for c in s["courses"]:
        latest = f"{c['scores'][-1]['pct']:.0f}%" if c["scores"] else "none"
        result = f"passed {c['result'].get('date', '')}" if c["passed"] else "none yet"
        print(f"{c['code']:<9} {c['units']:>5g} {c['logged_h']:>7g}h {c['hours']:>5}h {len(c['scores']):>6} {latest:>7}  {result}")

    if problems:
        print("\nAudit failed:", file=sys.stderr)
        for p in problems:
            print(f"  - {p}", file=sys.stderr)
        sys.exit(1)
    print("\nAudit passed: the record is internally consistent and its outside timestamps verify. Hours are self-logged; only linked outside results are evidence of achievement. Run `make verify-external` to re-check results with their issuers.")


if __name__ == "__main__":
    main()
