#!/usr/bin/env python3
"""
Closed-book sittings of reading units, and what the session log says about each unit.

A unit of a core source (see `literature/README.md`) has two parallel forms of a short test.
A sitting is one form plus a written explanation, done closed-book and marked by the student
against the answer key. Each sitting is one line in the session log (kind `mastery`), so it is
hash-linked and timestamped like every other line. From those lines this module computes each
unit's state:

  new        no sitting yet
  attempted  sat, below the pass mark
  passed     one closed-book sitting at the pass mark
  retained   passed again on the other form after the gap in program.json (a week by default)
  reopened   retained, then a recorded defence for the course failed: sit it again

Nothing here is evidence of a result. The marks are the student's own (evidence tier C). They
order the reading, feed the review deck and the game layer, and never earn units.

  python3 scripts/gym_reading.py status [--course DBS-701]
  python3 scripts/gym_reading.py next
  python3 scripts/gym_reading.py sit DBS-701/petrov/u03          # timed; the beacon picks the form
  python3 scripts/gym_reading.py log DBS-701/petrov/u03 --form A --score 13 --minutes 40 --missed a2
  python3 scripts/gym_reading.py mixed DBS-701                    # interleaved set across passed units
  python3 scripts/gym_reading.py viva DBS-701                     # three explanations to give aloud
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

import gym_anchor
import gym_literature as L

ROOT = Path(__file__).resolve().parent.parent
FORMS = ("A", "B")
MIXED = "MIXED"
STATES = ("new", "attempted", "passed", "retained", "reopened")
SYLLABUS_DIR = ROOT / "ledger" / "syllabus_versions"


def _dt(ts: str) -> datetime:
    return datetime.strptime(ts, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)


def clocked(line: dict) -> bool:
    """A sitting counts as clocked only if the tool timed it and outside clocks bracket it."""
    return line.get("evidence") in ("timed", "traced") and gym_anchor.is_anchored("chain", line)


def sittings(chain: list[dict]) -> list[dict]:
    return [b for b in chain if b.get("kind") == "mastery" and b.get("unit")]


def pct(line: dict) -> float:
    return 100.0 * float(line.get("score", 0)) / float(line.get("max_score") or 1)


# ----------------------------------------------------------------------------- registered sets

def syllabus_versions(register: list[dict]) -> list[tuple[str, dict[str, str]]]:
    """(time registered, {unit: set hash}) for every syllabus line whose kept copy is on file and matches its hash."""
    out = []
    for b in register:
        if b.get("kind") != "syllabus":
            continue
        kept = SYLLABUS_DIR / f"{b.get('bank_sha256', '')}.json"
        if not kept.exists():
            continue
        units = json.loads(kept.read_text(encoding="utf-8"))
        lines = sorted(f"{k}:{v}" for k, v in units.items())
        if hashlib.sha256("\n".join(lines).encode("utf-8")).hexdigest() == b["bank_sha256"]:
            out.append((b["timestamp_utc"], units))
    return out


def registered(line: dict, versions: list[tuple[str, dict[str, str]]]) -> bool:
    """Was this sitting's problem set registered, with its answers, before the sitting?"""
    return any(ts <= line["timestamp_utc"] and units.get(line["unit"]) == line.get("set_hash") for ts, units in versions)


def failed_defences(register: list[dict]) -> dict[str, str]:
    """Course -> time of its latest failed recorded defence. A failed comprehensive part counts for each course picked."""
    opens = {b["index"]: b for b in register if b.get("kind") == "defence_open"}
    out: dict[str, str] = {}
    for b in register:
        if b.get("kind") != "defence_close" or b.get("verdict") != "fail":
            continue
        o = opens.get(b.get("open_index"), {})
        codes = list(o.get("picks", {})) if o.get("course") == "ALL" else [o.get("course")]
        for code in codes:
            if code:
                out[code] = max(out.get(code, ""), b["timestamp_utc"])
    return out


# ----------------------------------------------------------------------------- states

def unit_states(lit: dict[str, dict], chain: list[dict], rule: dict, register: list[dict] | None = None) -> dict[str, dict]:
    """State of every unit, from the session log alone."""
    register = register or []
    versions = syllabus_versions(register)
    reopen = failed_defences(register)
    gap = timedelta(days=rule["retest_gap_days"])
    need = rule["pass_pct"]
    by_unit: dict[str, list[dict]] = {}
    for b in sittings(chain):
        by_unit.setdefault(b["unit"], []).append(b)
    out: dict[str, dict] = {}
    for code, s, u in L.iter_units(lit):
        key = L.unit_key(code, s, u)
        st = {"key": key, "course": code, "source": s["id"], "unit": u["id"], "title": u["title"], "hours": u["hours"],
              "state": "new", "sittings": 0, "last_pct": None, "passed_on": "", "passed_form": "", "retained_on": "",
              "retest_from": "", "verified": False, "set_changed": False, "last_form": ""}
        pass_ok = keep_ok = False
        current = L.unit_hash(u)
        for b in by_unit.get(key, []):
            ok = bool(b.get("closed_book")) and pct(b) >= need
            good = clocked(b) and registered(b, versions)
            st["sittings"] += 1
            st["last_pct"] = round(pct(b), 1)
            st["last_form"] = b.get("form", "")
            if b.get("set_hash") != current:
                st["set_changed"] = True
            if st["state"] in ("new", "attempted"):
                if ok:
                    st.update(state="passed", passed_on=b["timestamp_utc"], passed_form=b.get("form", ""))
                    pass_ok = good
                else:
                    st["state"] = "attempted"
            elif st["state"] == "passed":
                late = _dt(b["timestamp_utc"]) - _dt(st["passed_on"]) >= gap
                if late and b.get("form") != st["passed_form"]:
                    if ok:
                        st.update(state="retained", retained_on=b["timestamp_utc"])
                        keep_ok = good
                    else:
                        st.update(state="attempted", passed_on="", passed_form="")
                        pass_ok = False
            elif st["state"] == "retained" and ok and b["timestamp_utc"] > reopen.get(code, "") > st["retained_on"]:
                st["retained_on"] = b["timestamp_utc"]  # sat again after a failed defence reopened it
                keep_ok = keep_ok and good
        if st["state"] == "retained" and reopen.get(code, "") > st["retained_on"]:
            st["state"] = "reopened"
        if st["state"] == "passed":
            st["retest_from"] = (_dt(st["passed_on"]) + gap).strftime("%Y-%m-%d")
        st["verified"] = (st["state"] == "passed" and pass_ok) or (st["state"] in ("retained", "reopened") and pass_ok and keep_ok)
        st["pass_verified"] = pass_ok and st["state"] in ("passed", "retained", "reopened")
        st["keep_verified"] = pass_ok and keep_ok and st["state"] in ("retained", "reopened")
        out[key] = st
    return out


def next_form(state: dict, randomness: str) -> str:
    """The form to sit: the other one after a pass or an earlier sitting, else the one the beacon picks."""
    if state["state"] == "passed" and state["passed_form"] in FORMS:
        return "B" if state["passed_form"] == "A" else "A"
    if state["last_form"] in FORMS:
        return "B" if state["last_form"] == "A" else "A"
    n = int(hashlib.sha256(f"{randomness}|{state['key']}".encode()).hexdigest(), 16)
    return FORMS[n % 2]


def due_units(states: dict[str, dict], today: str) -> list[dict]:
    """Units whose second sitting may now be taken, and units a failed defence reopened."""
    return [s for s in states.values() if s["state"] == "reopened" or (s["state"] == "passed" and s["retest_from"] <= today)]


def reading_calibration(chain: list[dict]) -> dict:
    """Predicted against actual marks over sittings where a prediction was typed in before the problems were shown."""
    rows = [b for b in sittings(chain) if b.get("predicted_pct") is not None]
    if not rows:
        return {"n": 0, "predicted_pct": None, "actual_pct": None, "gap_pts": None, "abs_gap_pts": None}
    pred = sum(float(b["predicted_pct"]) for b in rows) / len(rows)
    act = sum(pct(b) for b in rows) / len(rows)
    return {"n": len(rows), "predicted_pct": round(pred, 1), "actual_pct": round(act, 1), "gap_pts": round(pred - act, 1),
            "abs_gap_pts": round(sum(abs(float(b["predicted_pct"]) - pct(b)) for b in rows) / len(rows), 1)}


def plan(lit: dict[str, dict], program: dict) -> list[dict]:
    """Every unit placed in a quarter and a week: within a course's quarter, weeks follow cumulative hours."""
    weeks = program["workload_rule"]["quarter_weeks"] - 1
    out = []
    for code, data in lit.items():
        by_q: dict[str, list[tuple[dict, dict]]] = {}
        for s in L.core_sources(data):
            for u in s.get("units", []):
                by_q.setdefault(s.get("quarter", ""), []).append((s, u))
        for q in sorted(by_q):
            total = sum(u["hours"] for _s, u in by_q[q]) or 1
            run = 0.0
            for s, u in by_q[q]:
                run += u["hours"]
                week = max(1, min(weeks, math.ceil(run / total * weeks - 1e-9)))
                out.append({"course": code, "quarter": q, "week": week, "key": L.unit_key(code, s, u), "source": s["title"],
                            "title": u["title"], "pointer": u["pointer"], "hours": u["hours"]})
    return out


def overview(program: dict, chain: list[dict], register: list[dict] | None = None, lit: dict[str, dict] | None = None) -> dict:
    """Everything the dashboard, the audit and the game layer need about the reading, computed from the log."""
    lit = L.load_all(program) if lit is None else lit
    rule = L.rule(program)
    states = unit_states(lit, chain, rule, register)
    versions = syllabus_versions(register or [])
    per: dict[str, dict] = {}
    for code, data in lit.items():
        sources = []
        for s in data.get("sources", []):
            units = [states[L.unit_key(code, s, u)] for u in s.get("units", [])] if s.get("tier") == "core" else []
            sources.append({
                "id": s["id"], "title": s["title"], "authors": s["authors"], "tier": s["tier"], "kind": s["kind"], "quarter": s.get("quarter", ""),
                "units": len(units), "hours": sum(u["hours"] for u in units),
                "passed": sum(1 for u in units if u["state"] in ("passed", "retained", "reopened")),
                "retained": sum(1 for u in units if u["state"] == "retained"),
                "complete": bool(units) and all(u["state"] == "retained" and u["verified"] for u in units),
            })
        core = [s for s in sources if s["tier"] == "core"]
        per[code] = {
            "sources": sources, "core": len(core), "reference": sum(1 for s in sources if s["tier"] == "reference"),
            "out": sum(1 for s in sources if s["tier"] == "out"),
            "units": sum(s["units"] for s in core), "hours": sum(s["hours"] for s in core),
            "passed": sum(s["passed"] for s in core), "retained": sum(s["retained"] for s in core),
            "complete": bool(core) and all(s["complete"] for s in core),
        }
    sits = sittings(chain)
    unit_sits = [b for b in sits if not b["unit"].endswith("/" + MIXED)]
    mixed = [b for b in sits if b["unit"].endswith("/" + MIXED)]
    mixed_ok = [b for b in mixed if pct(b) >= rule["pass_pct"] and clocked(b)]
    vals = list(states.values())
    first = lambda field, pred: min((s[field] for s in vals if pred(s) and s[field]), default="")  # noqa: E731
    head = chain[-1]["timestamp_utc"][:10] if chain else ""
    return {
        "rule": rule, "pass_points": L.pass_points(rule), "sitting_max": L.sitting_max(rule),
        "courses": per, "states": states,
        "units": len(vals), "core": sum(p["core"] for p in per.values()), "sources": sum(len(p["sources"]) for p in per.values()),
        "hours": sum(p["hours"] for p in per.values()),
        "passed": sum(1 for s in vals if s["state"] in ("passed", "retained", "reopened")),
        "retained": sum(1 for s in vals if s["state"] == "retained"),
        "attempted": sum(1 for s in vals if s["state"] == "attempted"),
        "reopened": sum(1 for s in vals if s["state"] == "reopened"),
        "passed_verified": sum(1 for s in vals if s["pass_verified"]),
        "retained_verified": sum(1 for s in vals if s["keep_verified"]),
        "due": len(due_units(states, head)) if head else 0,
        "sittings": len(unit_sits), "sittings_clocked": sum(1 for b in unit_sits if clocked(b)),
        "sittings_unregistered": sum(1 for b in unit_sits if not registered(b, versions)),
        "mixed": len(mixed), "mixed_passed": len(mixed_ok),
        "first_pass": first("passed_on", lambda s: s["pass_verified"])[:10],
        "first_retained": first("retained_on", lambda s: s["keep_verified"])[:10],
        "first_mixed": min((b["timestamp_utc"][:10] for b in mixed_ok), default=""),
        "source_complete": any(s["complete"] for p in per.values() for s in p["sources"]),
        "course_complete": any(p["complete"] for p in per.values()),
        "calibration": reading_calibration(chain),
        "bank_sha256": L.bank_hash(lit), "bank_registered": any(L.bank_hash(lit) == b.get("bank_sha256") for b in (register or []) if b.get("kind") == "syllabus"),
        "set_changed": sorted(s["key"] for s in vals if s["set_changed"]),
    }


def check(program: dict, chain: list[dict], register: list[dict] | None = None, lit: dict[str, dict] | None = None) -> list[str]:
    """Audit rules for sittings. The register's own rules are in gym_literature.check_all."""
    lit = L.load_all(program) if lit is None else lit
    rule = L.rule(program)
    known = {L.unit_key(c, s, u): u for c, s, u in L.iter_units(lit)}
    kept = {h for _ts, units in syllabus_versions(register or []) for h in units.values()}
    out = []
    for b in sittings(chain):
        where = f"session log line {b['index']}"
        code, _, tail = b["unit"].partition("/")
        if b.get("course") != code:
            out.append(f"{where}: sitting of {b['unit']} is logged under {b.get('course')}")
        if float(b.get("score", -1)) < 0 or float(b.get("score", 0)) > float(b.get("max_score", 0)):
            out.append(f"{where}: score {b.get('score')} is outside 0 to {b.get('max_score')}")
        if tail == MIXED:
            continue
        if b["unit"] not in known:
            out.append(f"{where}: sitting of {b['unit']}, which is not a unit in the register. A sat unit cannot be removed or renamed")
            continue
        if b.get("form") not in FORMS:
            out.append(f"{where}: form must be A or B")
        if float(b.get("max_score", 0)) != L.sitting_max(rule):
            out.append(f"{where}: a sitting is marked out of {L.sitting_max(rule)}")
        if b.get("set_hash") != L.unit_hash(known[b["unit"]]) and b.get("set_hash") not in kept:
            out.append(f"{where}: {b['unit']} was sat on a problem set that is no longer on file. Register each version with `make syllabus` before changing a set, so the sitting can be re-marked")
    return out


# ----------------------------------------------------------------------------- recording

def _card(course: str, front: str, back: str, tag: str, source: str) -> dict:
    from gym_tracker import utc_now_iso
    return {"fingerprint": hashlib.sha256(f"{course}::{front.strip()}".encode("utf-8")).hexdigest()[:16], "course": course,
            "front": front, "back": back, "tag": tag, "source": source, "created_utc": utc_now_iso(), "due_utc": utc_now_iso(),
            "last_review_utc": "", "reps": 0, "difficulty": 5.0, "stability": 0.0, "criterion_streak": 0, "mastered": False}


def add_cards(new: list[dict]) -> int:
    """Add cards to the review deck once each, keyed by course and question."""
    import gym_fsrs
    cards = gym_fsrs.load_cards()
    have = {c.get("fingerprint") or hashlib.sha256(f"{c.get('course', '')}::{c.get('front', '').strip()}".encode("utf-8")).hexdigest()[:16] for c in cards}
    added = 0
    for c in new:
        if c["fingerprint"] in have:
            continue
        have.add(c["fingerprint"])
        cards.append({"id": len(cards) + 1, **c})
        added += 1
    if added:
        gym_fsrs.save_cards(cards)
    return added


def problems_of(unit: dict, form: str) -> list[tuple[str, dict]]:
    """(id, problem) for one form: a1, a2 or b1, b2."""
    items = unit["form_a"] if form == "A" else unit["form_b"]
    return [(f"{form.lower()}{i}", x) for i, x in enumerate(items, 1)]


def cards_for(code: str, unit_key: str, unit: dict, form: str, missed: list[str]) -> list[dict]:
    """The unit's two questions from before the reading, and every problem that lost marks."""
    out = [_card(code, x["q"], x["a"], f"{code.lower()}::reading", unit_key) for x in unit["pre"]]
    lookup = dict(problems_of(unit, form))
    for m in missed:
        if m in lookup:
            out.append(_card(code, lookup[m]["q"], lookup[m]["a"], f"{code.lower()}::miss", unit_key))
        elif m == "explain":
            out.append(_card(code, unit["explain"]["prompt"], " / ".join(unit["explain"]["key_points"]), f"{code.lower()}::miss", unit_key))
    return out


def record(key: str, form: str, score: float, minutes: float, evidence: str = "self_reported", predicted: float | None = None,
           missed: list[str] | None = None, beacon: dict | None = None, lit: dict[str, dict] | None = None, note: str = "") -> dict:
    """Write one sitting to the session log and put the unit's cards in the review deck."""
    from gym_tracker import append_block, load_program
    program = load_program()
    lit = L.load_all(program) if lit is None else lit
    rule = L.rule(program)
    found = L.find_unit(lit, key)
    if not found:
        raise ValueError(f"Unknown unit '{key}'. Run `gym_reading.py status` for the list.")
    code, _s, unit = found
    if form not in FORMS:
        raise ValueError("form must be A or B")
    top = L.sitting_max(rule)
    if not 0 <= score <= top:
        raise ValueError(f"score must be between 0 and {top}")
    missed = sorted(set(missed or []))
    extra = {"unit": key, "form": form, "score": score, "max_score": top, "closed_book": True, "set_hash": L.unit_hash(unit), "missed": missed}
    if predicted is not None:
        extra["predicted_pct"] = round(float(predicted), 1)
    blk = append_block(course=code, kind="mastery", evidence=evidence, duration_min=minutes, artifact=f"Sitting {key} form {form}",
                       block="exam", note=note, extra=extra, beacon=beacon)
    add_cards(cards_for(code, key, unit, form, missed))
    return blk


def mixed_pool(lit: dict[str, dict], states: dict[str, dict], code: str) -> list[tuple[str, dict]]:
    """Problems of every passed or retained unit of a course, both forms."""
    out = []
    for c, s, u in L.iter_units(lit):
        key = L.unit_key(c, s, u)
        if c == code and states[key]["state"] in ("passed", "retained", "reopened"):
            for form in FORMS:
                out += [(f"{key}/{pid}", x) for pid, x in problems_of(u, form)]
    return out


def mixed_pick(pool: list[tuple[str, dict]], randomness: str, n: int) -> list[tuple[str, dict]]:
    """n problems in an order fixed by the beacon value, at most one per unit until every unit has been used."""
    order = sorted(pool, key=lambda p: hashlib.sha256(f"{randomness}|{p[0]}".encode()).hexdigest())
    picked, used = [], set()
    for _round in range(4):
        for pid, x in order:
            unit = pid.rsplit("/", 1)[0]
            if len(picked) < n and (pid, x) not in picked and unit not in used:
                picked.append((pid, x))
                used.add(unit)
        used.clear()
    return picked[:n]


def record_mixed(code: str, items: list[str], score: float, top: float, minutes: float, evidence: str, beacon: dict | None,
                 missed_cards: list[dict] | None = None) -> dict:
    from gym_tracker import append_block
    blk = append_block(course=code, kind="mastery", evidence=evidence, duration_min=minutes, artifact=f"Interleaved set, {len(items)} problems",
                       block="exam", extra={"unit": f"{code}/{MIXED}", "form": "M", "score": score, "max_score": top, "closed_book": True, "items": items},
                       beacon=beacon)
    add_cards(missed_cards or [])
    return blk


# ----------------------------------------------------------------------------- commands

def _load() -> tuple[dict, dict[str, dict], list[dict], list[dict]]:
    import gym_commit
    from gym_tracker import load_program, read_chain
    program = load_program()
    return program, L.load_all(program), read_chain(), gym_commit.read_register()


def _ask_points(label: str, top: int) -> float:
    while True:
        raw = input(f"  {label}, points out of {top}: ").strip()
        try:
            v = float(raw)
        except ValueError:
            continue
        if 0 <= v <= top:
            return v


def cmd_status(args: argparse.Namespace) -> None:
    program, lit, chain, reg = _load()
    ov = overview(program, chain, reg, lit)
    print(f"Reading: {ov['units']} units in {ov['core']} core sources; {ov['passed']} passed, {ov['retained']} retained, {ov['due']} due for a second sitting.")
    if not ov["bank_registered"]:
        print("The current problem sets are not registered. Run `make syllabus` once; until then sittings earn no XP.")
    for code, p in ov["courses"].items():
        if args.course and code != args.course:
            continue
        print(f"\n{code}: {p['passed']} of {p['units']} units passed, {p['retained']} retained ({p['hours']:g} h of reading planned)")
        for s in p["sources"]:
            if s["tier"] != "core":
                continue
            print(f"  {s['id']:<18} {s['title'][:52]:<52} {s['quarter']:<3} {s['passed']}/{s['units']} passed, {s['retained']} retained")
            if args.course:
                for st in ov["states"].values():
                    if st["course"] == code and st["source"] == s["id"]:
                        extra = f", second sitting from {st['retest_from']}" if st["state"] == "passed" else ""
                        print(f"      {st['key']:<32} {st['state']:<9} {st['title'][:44]}{extra}")


def cmd_next(_args: argparse.Namespace) -> None:
    program, lit, chain, reg = _load()
    rule = L.rule(program)
    states = unit_states(lit, chain, rule, reg)
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    due = due_units(states, today)
    if due:
        print("Second sittings now due:")
        for s in due:
            print(f"  {s['key']:<32} {s['title']}")
    print("Next unread unit per course:")
    seen = set()
    for row in plan(lit, program):
        if row["course"] not in seen and states[row["key"]]["state"] in ("new", "attempted"):
            seen.add(row["course"])
            print(f"  {row['key']:<32} {row['quarter']} week {row['week']:<2} {row['title']} ({row['pointer']})")


def cmd_log(args: argparse.Namespace) -> None:
    from gym_tracker import rebuild_outputs
    blk = record(args.unit, args.form, args.score, args.minutes, "self_reported", args.predicted,
                 [m.strip() for m in args.missed.split(",") if m.strip()], note=args.note)
    print(f"Logged #{blk['index']} {args.unit} form {args.form}: {args.score:g} of {blk['max_score']} (self-reported; earns no XP).")
    rebuild_outputs()


def cmd_sit(args: argparse.Namespace) -> None:
    from gym_tracker import rebuild_outputs
    program, lit, chain, reg = _load()
    rule = L.rule(program)
    found = L.find_unit(lit, args.unit)
    if not found:
        raise SystemExit(f"Unknown unit '{args.unit}'. Run `gym_reading.py status --course CODE` for the list.")
    code, source, unit = found
    st = unit_states(lit, chain, rule, reg)[args.unit]
    if st["state"] == "passed" and st["retest_from"] > datetime.now(timezone.utc).strftime("%Y-%m-%d"):
        print(f"Note: this unit was passed on {st['passed_on'][:10]}. A sitting before {st['retest_from']} is practice and does not count as the second sitting.")
    if not any(L.bank_hash(lit) == b.get("bank_sha256") for b in reg if b.get("kind") == "syllabus"):
        print("Note: the current problem sets are not registered (`make syllabus`). This sitting will be recorded but earns no XP.")
    top, need = L.sitting_max(rule), L.pass_points(rule)
    print(f"{args.unit}: {unit['title']} ({source['title']}, {unit['pointer']}). Closed book. {top} points, {need} to pass.")
    raw = input(f"Before you see the problems: how many of the {top} points do you expect? ").strip()
    predicted = 100.0 * float(raw) / top if raw.replace(".", "", 1).isdigit() and float(raw) <= top else None
    beacon = gym_anchor.beacon()
    form = next_form(st, beacon["randomness"] if beacon else str(time.time_ns()))
    start = time.time()
    print(f"\nForm {form}. Write your answers on paper or in a file.\n")
    probs = problems_of(unit, form)
    for pid, x in probs:
        print(f"[{pid}] ({x['points']} points) {x['q']}\n")
    print(f"[explain] ({rule['explain_points']} points) {unit['explain']['prompt']}\n")
    try:
        input("Press Enter when you have finished writing. ")
    except KeyboardInterrupt:
        print("\nSitting abandoned; nothing was logged.")
        return
    print("\nAnswer key. Mark your own work as a stranger would.\n")
    missed, score = [], 0.0
    for pid, x in probs:
        print(f"[{pid}] {x['a']}")
        got = _ask_points(pid, x["points"])
        score += got
        if got < x["points"]:
            missed.append(pid)
    print("[explain] one point for each of:")
    for k in unit["explain"]["key_points"]:
        print(f"    - {k}")
    got = _ask_points("explain", rule["explain_points"])
    score += got
    if got < rule["explain_points"]:
        missed.append("explain")
    minutes = max((time.time() - start) / 60.0, 0.1)
    blk = record(args.unit, form, score, minutes, "timed", predicted, missed, beacon=beacon, lit=lit)
    verdict = "passed" if score >= need else "below the pass mark"
    print(f"\nLogged #{blk['index']}: {score:g} of {top} ({verdict}) in {minutes:.0f} min. {len(missed)} part(s) went to the review deck with the unit's two opening questions.")
    rebuild_outputs()


def cmd_mixed(args: argparse.Namespace) -> None:
    from gym_tracker import rebuild_outputs
    program, lit, chain, reg = _load()
    rule = L.rule(program)
    states = unit_states(lit, chain, rule, reg)
    pool = mixed_pool(lit, states, args.course)
    units = {pid.rsplit("/", 1)[0] for pid, _x in pool}
    if len(units) < 3:
        raise SystemExit(f"An interleaved set needs 3 passed units in {args.course}; the log has {len(units)}.")
    beacon = gym_anchor.beacon()
    picked = mixed_pick(pool, beacon["randomness"] if beacon else str(time.time_ns()), rule["mixed_set_size"])
    start = time.time()
    print(f"Interleaved set for {args.course}: {len(picked)} problems from {len(units)} passed units, in the beacon's order. Closed book.\n")
    for i, (_pid, x) in enumerate(picked, 1):
        print(f"[{i}] ({x['points']} points) {x['q']}\n")
    try:
        input("Press Enter when you have finished writing. ")
    except KeyboardInterrupt:
        print("\nSet abandoned; nothing was logged.")
        return
    score, top, cards = 0.0, 0.0, []
    for i, (pid, x) in enumerate(picked, 1):
        print(f"[{i}] from {pid}: {x['a']}")
        got = _ask_points(str(i), x["points"])
        score += got
        top += x["points"]
        if got < x["points"]:
            cards.append(_card(args.course, x["q"], x["a"], f"{args.course.lower()}::miss", pid.rsplit("/", 1)[0]))
    minutes = max((time.time() - start) / 60.0, 0.1)
    blk = record_mixed(args.course, [pid for pid, _x in picked], score, top, minutes, "timed", beacon, cards)
    print(f"\nLogged #{blk['index']}: {score:g} of {top:g} in {minutes:.0f} min. {len(cards)} missed problem(s) went to the review deck.")
    rebuild_outputs()


def cmd_viva(args: argparse.Namespace) -> None:
    program, lit, chain, reg = _load()
    states = unit_states(lit, chain, L.rule(program), reg)
    pool = [(L.unit_key(c, s, u), u) for c, s, u in L.iter_units(lit) if c == args.course and states[L.unit_key(c, s, u)]["state"] != "new"]
    if not pool:
        raise SystemExit(f"No unit of {args.course} has been sat yet.")
    beacon = gym_anchor.beacon()
    seed = beacon["randomness"] if beacon else str(time.time_ns())
    pool.sort(key=lambda p: hashlib.sha256(f"{seed}|{p[0]}".encode()).hexdigest())
    print(f"Explain each aloud for two minutes, book closed, then check the points. Log the time with `make live COURSE={args.course}`.\n")
    for key, u in pool[:3]:
        print(f"{key}: {u['explain']['prompt']}")
        for k in u["explain"]["key_points"]:
            print(f"    - {k}")
        print()


def main() -> None:
    ap = argparse.ArgumentParser(description="Closed-book sittings of reading units")
    sub = ap.add_subparsers(dest="cmd", required=True)
    st = sub.add_parser("status", help="Units passed and retained, per course and source")
    st.add_argument("--course", default="")
    sub.add_parser("next", help="Second sittings now due, and the next unread unit of each course")
    s = sub.add_parser("sit", help="Sit a unit now: timed, closed book, the beacon picks the form")
    s.add_argument("unit")
    lg = sub.add_parser("log", help="Type in a sitting done on paper (self-reported; earns no XP)")
    lg.add_argument("unit")
    lg.add_argument("--form", required=True, choices=FORMS)
    lg.add_argument("--score", type=float, required=True)
    lg.add_argument("--minutes", type=float, default=0.0)
    lg.add_argument("--predicted", type=float, default=None, help="The score you expected, in percent, written down before the sitting")
    lg.add_argument("--missed", default="", help="Parts that lost marks, for example a2,explain")
    lg.add_argument("--note", default="")
    m = sub.add_parser("mixed", help="An interleaved set across the passed units of one course")
    m.add_argument("course")
    v = sub.add_parser("viva", help="Three beacon-picked explanations to give aloud")
    v.add_argument("course")
    args = ap.parse_args()
    {"status": cmd_status, "next": cmd_next, "sit": cmd_sit, "log": cmd_log, "mixed": cmd_mixed, "viva": cmd_viva}[args.cmd](args)


if __name__ == "__main__":
    main()
