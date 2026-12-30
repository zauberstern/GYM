#!/usr/bin/env python3
"""
The commitment register (`ledger/commitments.jsonl`).

Targets, outside accounts, deliverables and exam bookings are written here before their
outcome is known, and each line is timestamped by outside authorities. A reader can then
check that the list of attempts is complete: a pass that was never announced does not
count, and a booking with no recorded outcome fails the audit. It works like registering a
trial before running it.

What it cannot show: an exam that was never registered here. Exam bodies do not publish a
candidate's attempt history.

  python3 scripts/gym_commit.py init
  python3 scripts/gym_commit.py account --platform codeforces --handle somebody
  python3 scripts/gym_commit.py target --course ALG-601 --bar "..." --reason "..."
  python3 scripts/gym_commit.py deliverable --course DBS-701 --what "Lab 2: write-ahead log"
  python3 scripts/gym_commit.py booking --course CLD-502 --what "AWS SAA-C03, Pearson VUE test centre" --due 2027-03-14
  python3 scripts/gym_commit.py outcome --index 14 --result passed --score "742 of 1000"
  python3 scripts/gym_commit.py defence-open --course SYS-601
  python3 scripts/gym_commit.py defence-open --course GER-402 --part speaking
  python3 scripts/gym_commit.py defence-open --course DBS-701 --part exam
  python3 scripts/gym_commit.py defence-close --index 20 --recording ~/Movies/defence.mp4 --verdict pass --score "11 of 14 checklist items"
  python3 scripts/gym_commit.py comprehensive-open
  python3 scripts/gym_commit.py defence-publish --index 21 --url https://...
  python3 scripts/gym_commit.py syllabus
  python3 scripts/gym_commit.py list

`syllabus` registers the hash of every reading unit's problem set and answer key (`literature/`),
so a sitting can be shown to have been marked against a key that existed before it.

A recorded defence is the solo replacement for an oral exam. `defence-open` fetches a public
random value that did not exist a minute earlier and uses it to pick the material. The student
records one take, with an AI model asking follow-up questions, and `defence-close` hashes the
file and has the hash timestamped. The two outside clocks bracket the recording: the material
could not have been known before it, and the file existed within the time limit after it.

Every recording is closed with a verdict against the pass mark published in `program.json`
(`defence_rule.pass_criteria`) and a score a viewer can recount. A failed defence stays in the
register and is counted on the public record.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

import gym_anchor
from gym_tracker import canonical_hash, course_codes, load_program, utc_now_iso

ROOT = Path(__file__).resolve().parent.parent
REGISTER_PATH = ROOT / "ledger" / "commitments.jsonl"
KINDS = ("genesis", "account", "target", "deliverable", "booking", "outcome", "defence_open", "defence_close", "defence_url", "syllabus")
REAL_REGISTER = REGISTER_PATH
BANK_PATH = ROOT / "ledger" / "defence_bank.json"
BANK_VERSIONS = ROOT / "ledger" / "bank_versions"
OPEN_FRESH = timedelta(seconds=180)   # a defence's random value must be this new when the defence is opened
PROBLEMS_PATH = ROOT / "00_ADVANCED_PROBLEMS.md"
DEFENCE_TIERS = ("A1R", "A2", "B")
RESULTS = ("passed", "failed", "withdrawn", "no_show")
ALL = "ALL"  # the course field of a comprehensive defence
GENERAL = "general"  # name in program.json for a defence with no part
OVERDUE_DAYS = 30


def read_register() -> list[dict]:
    if not REGISTER_PATH.exists():
        return []
    return [json.loads(ln) for ln in REGISTER_PATH.read_text(encoding="utf-8").splitlines() if ln.strip()]


def append(kind: str, **fields) -> dict:
    if kind not in KINDS:
        raise ValueError(f"Unknown kind '{kind}'")
    course = fields.get("course")
    if course and course != ALL and course not in course_codes():
        raise ValueError(f"Unknown course '{course}'. Valid: {sorted(course_codes())}")
    lines = read_register()
    entry = {
        "index": len(lines),
        "timestamp_utc": utc_now_iso(),
        "prev_hash": lines[-1]["block_hash"] if lines else "0" * 64,
        "kind": kind,
        "beacon": fields.pop("beacon", None) or gym_anchor.beacon(),
        **fields,
    }
    entry["block_hash"] = canonical_hash(entry)
    REGISTER_PATH.parent.mkdir(parents=True, exist_ok=True)
    with REGISTER_PATH.open("a", encoding="utf-8") as f:
        f.write(json.dumps(entry, sort_keys=True, ensure_ascii=False) + "\n")
    if REGISTER_PATH == ROOT / "ledger" / "commitments.jsonl":
        stamped = gym_anchor.stamp(entry["block_hash"], f"commit_{entry['index']:06d}")
        if stamped:
            print(f"Outside timestamp: {', '.join(stamped)}.")
        elif gym_anchor.enabled():
            print("WARNING: no timestamp authority answered. Run `make anchor` within ten minutes. Without an outside "
                  "timestamp this line does not count as registered in advance; if that passes, register it again.", file=sys.stderr)
    return entry


def fresh_beacon() -> dict:
    """The newest beacon value, refused if it is not new: an old round is public and its pick could be chosen."""
    beacon = gym_anchor.beacon()
    if not beacon:
        raise SystemExit("A defence needs the public beacon. Connect to the network and try again.")
    age = datetime.now(timezone.utc) - gym_anchor.round_time(beacon["round"])
    if abs(age) > OPEN_FRESH - timedelta(seconds=60):
        raise SystemExit(f"The beacon value received is {age.total_seconds():.0f} s away from this machine's clock. Check the clock and try again.")
    return beacon


def verify_register() -> tuple[bool, str]:
    """Same chain rules as the session log: index, link, hash and time order."""
    prev, prev_ts = "0" * 64, ""
    lines = read_register()
    for i, b in enumerate(lines):
        if b.get("index") != i:
            return False, f"commitments.jsonl: index mismatch at line {i}"
        if b.get("prev_hash") != prev:
            return False, f"commitments.jsonl: broken hash link at line {i}"
        if b.get("block_hash") != canonical_hash(b):
            return False, f"commitments.jsonl: edited line {i}"
        if prev_ts and b.get("timestamp_utc", "") < prev_ts:
            return False, f"commitments.jsonl: time runs backwards at line {i}"
        prev, prev_ts = b["block_hash"], b.get("timestamp_utc", "")
    return True, f"{len(lines)} commitment(s) intact"


def current_targets(lines: list[dict]) -> dict[str, str]:
    out: dict[str, str] = {}
    for b in lines:
        if b["kind"] == "target":
            out[b["course"]] = b["bar"]
    return out


def open_bookings(lines: list[dict]) -> list[dict]:
    closed = {b["booking_index"] for b in lines if b["kind"] == "outcome"}
    return [b for b in lines if b["kind"] == "booking" and b["index"] not in closed]


def _strict() -> bool:
    """Rules that need the outside tokens apply to the real register, not to the temporary ones the tests write."""
    return REGISTER_PATH == REAL_REGISTER


def check(program: dict, results: dict, today: str | None = None, token_time=None) -> list[str]:
    """Audit rules for the register. `today` defaults to the real date, so an open booking goes overdue
    even if nothing is ever written again. `token_time(line)` gives the time an outside authority signed
    a line; by default the stored tokens are used for the real register."""
    if token_time is None and _strict() and gym_anchor.shutil.which("openssl"):
        token_time = lambda line: gym_anchor.first_token_time("commit", line)  # noqa: E731
    lines = read_register()
    problems: list[str] = []
    if not lines:
        return ["commitments.jsonl is missing. Run `python3 scripts/gym_commit.py init`."]
    targets = current_targets(lines)
    for c in program["courses"]:
        if targets.get(c["code"]) != c["pass_bar"]:
            problems.append(f"{c['code']}: the pass bar in program.json is not the one last registered. Register the change with `gym_commit.py target`.")
    if today is None:
        today = max(datetime.now(timezone.utc).strftime("%Y-%m-%d"), max(b["timestamp_utc"] for b in lines)[:10])
    now = datetime.strptime(today, "%Y-%m-%d")
    for b in open_bookings(lines):
        if now - datetime.strptime(b["due"], "%Y-%m-%d") > timedelta(days=OVERDUE_DAYS):
            problems.append(f"Booking #{b['index']} ({b['course']}: {b['what']}, due {b['due']}) has no recorded outcome after {OVERDUE_DAYS} days.")
    bookings = {b["index"]: b for b in lines if b["kind"] == "booking"}
    outcomes = {b["booking_index"]: b for b in lines if b["kind"] == "outcome"}
    tier = {c["code"]: c.get("tier") for c in program["courses"]}
    for code, r in results.items():
        if r.get("status") != "passed":
            continue
        if tier.get(code) == "B":
            continue  # no sitting to announce; a tier B course needs a recorded defence instead
        def in_time(b: dict) -> bool:
            # The line's own date is the student's word. The outside token is what shows the booking came first.
            if b["timestamp_utc"][:10] > r.get("date", ""):
                return False
            if token_time is None:
                return True
            signed = token_time(b)
            return signed is not None and signed.strftime("%Y-%m-%d") <= r.get("date", "")

        announced = [b for b in bookings.values() if b["course"] == code and in_time(b)
                     and outcomes.get(b["index"], {}).get("result") == "passed"]
        if not announced:
            problems.append(f"{code}: marked passed, but no booking for it was registered and timestamped by an outside authority before {r.get('date', 'the result date')} with a passed outcome.")
        listed = {a.get("commitment_index") for a in r.get("attempts", [])}
        missing = [b["index"] for b in bookings.values() if b["course"] == code and b["index"] in outcomes and b["index"] not in listed]
        if missing:
            problems.append(f"{code}: attempts in external_proofs.json leave out registered booking(s) {missing}. Every sitting is listed, passed or not.")
    return problems + check_defences(program, results)


def load_bank(sha: str | None = None) -> dict | None:
    """The question bank: the current one, or the kept copy whose SHA-256 is `sha`. None if that version is not on file."""
    if sha is None or sha == bank_hash():
        return json.loads(BANK_PATH.read_text(encoding="utf-8")) if BANK_PATH.exists() else {}
    kept = BANK_VERSIONS / f"{sha}.json"
    if re.fullmatch(r"[0-9a-f]{64}", sha or "") and kept.exists() and hashlib.sha256(kept.read_bytes()).hexdigest() == sha:
        return json.loads(kept.read_text(encoding="utf-8"))
    return None


def keep_bank_version() -> str:
    """Store a copy of the bank under its own hash, so a defence can still be checked after the bank changes."""
    sha = bank_hash()
    if sha and REGISTER_PATH == REAL_REGISTER:
        BANK_VERSIONS.mkdir(parents=True, exist_ok=True)
        kept = BANK_VERSIONS / f"{sha}.json"
        if not kept.exists():
            kept.write_bytes(BANK_PATH.read_bytes())
    return sha


def bank_parts(course: str, bank: dict | None = None) -> list[str]:
    """The named parts a course has in the bank, for example the four German skills or `exam`."""
    bank = load_bank() if bank is None else bank
    return sorted(bank[course]) if isinstance(bank.get(course), dict) else []


def required_parts(program: dict, course: str) -> dict[str, int]:
    """How many passed defences a course needs, per part. The part "" is a general defence."""
    req = (program.get("defence_rule") or {}).get("required", {}).get(course)
    if req:
        return {("" if k == GENERAL else k): n for k, n in req.items()}
    tier = next((c.get("tier") for c in program["courses"] if c["code"] == course), None)
    return {"": 1} if tier in DEFENCE_TIERS else {}


def defence_pool(course: str, lines: list[dict], part: str = "", bank: dict | None = None) -> dict[str, list[str]]:
    """What a defence can be about: the named bank part, or with no part the course's deliverables and advanced problems."""
    bank = load_bank() if bank is None else bank
    if part:
        return {part: bank[course][part]} if isinstance(bank.get(course), dict) and part in bank[course] else {}
    pool: dict[str, list[str]] = {}
    done = [b["what"] for b in lines if b["kind"] == "deliverable" and b.get("course") == course]
    if done:
        pool["deliverable"] = done
    if PROBLEMS_PATH.exists():
        prefix = "### " + course.split("-")[0] + "-ADV-"
        probs = [ln[4:].strip() for ln in PROBLEMS_PATH.read_text(encoding="utf-8").splitlines() if ln.startswith(prefix)]
        if probs:
            pool["problem"] = probs
    return pool


def defence_picks(randomness: str, course: str, pool: dict[str, list[str]]) -> dict[str, str]:
    """Deterministic: anyone can recompute the picks from the beacon value and the bank."""
    picks = {}
    for part in sorted(pool):
        n = int(hashlib.sha256(f"{randomness}|{course}|{part}".encode()).hexdigest(), 16)
        picks[part] = pool[part][n % len(pool[part])]
    return picks


def comprehensive_picks(randomness: str, passed: list[str], lines: list[dict], n: int, bank: dict | None = None) -> dict[str, str]:
    """The beacon value orders the passed courses, takes the first n, and picks one task from each."""
    def h(text: str) -> str:
        return hashlib.sha256(f"{randomness}|{text}".encode()).hexdigest()
    picks = {}
    for code in sorted(passed, key=h):
        pool = dict(defence_pool(code, lines, bank=bank))
        for part in bank_parts(code, bank):
            pool.update(defence_pool(code, lines, part, bank))
        items = [f"{part}: {x}" for part in sorted(pool) for x in pool[part]]
        if items and len(picks) < n:
            picks[code] = items[int(h(code + "|comprehensive"), 16) % len(items)]
    return picks


def defences(lines: list[dict]) -> list[dict]:
    """Every opened defence with how it ended: recorded, abandoned or still open."""
    closes = {b["open_index"]: b for b in lines if b["kind"] == "defence_close"}
    urls = {b["close_index"]: b["url"] for b in lines if b["kind"] == "defence_url"}
    out = []
    for b in lines:
        if b["kind"] != "defence_open":
            continue
        c = closes.get(b["index"])
        out.append({"index": b["index"], "course": b["course"], "part": b.get("part", ""), "opened": b["timestamp_utc"], "picks": b["picks"],
                    "result": c["result"] if c else "open", "minutes": c.get("minutes") if c else None,
                    "verdict": c.get("verdict", "") if c else "", "score": c.get("score", "") if c else "",
                    "sha256": c.get("sha256", "") if c else "", "url": urls.get(c["index"], "") if c else ""})
    return out


def check_defences(program: dict, results: dict, now_utc: str | None = None) -> list[str]:
    lines = read_register()
    rule = program.get("defence_rule") or {}
    abandon = rule.get("abandon_after_hours", 24)
    comp = program.get("comprehensive_rule") or {}

    def limit_for(opened: dict) -> float:
        if opened["course"] == ALL:
            return comp.get("limit_minutes", 150)
        return rule.get("limit_minutes_exam", 240) if opened.get("part") == "exam" else rule.get("limit_minutes", 120)

    now = datetime.strptime(now_utc or max([b["timestamp_utc"] for b in lines] + [utc_now_iso()]), "%Y-%m-%dT%H:%M:%SZ")
    problems = []
    by_index = {b["index"]: b for b in lines}
    for b in lines:
        if b["kind"] == "defence_open":
            rnd, before = (b.get("beacon") or {}).get("randomness", ""), lines[:b["index"]]
            bank = load_bank(b.get("bank_sha256"))
            if bank is None:
                # Without the bank as it was, the pick cannot be recomputed, and an unchecked pick is no pick.
                problems.append(f"Defence #{b['index']} ({b['course']}): the question bank version it names ({str(b.get('bank_sha256'))[:12]}) is not on file in ledger/bank_versions/.")
            else:
                if b["course"] == ALL:
                    expected = comprehensive_picks(rnd, b.get("passed", []), before, comp.get("courses", 3), bank)
                else:
                    expected = defence_picks(rnd, b["course"], defence_pool(b["course"], before, b.get("part", ""), bank))
                if expected != b["picks"]:
                    problems.append(f"Defence #{b['index']} ({b['course']}): the recorded picks are not the ones its beacon value selects.")
            if not b.get("beacon"):
                problems.append(f"Defence #{b['index']} ({b['course']}) was opened without a beacon value.")
            elif _strict():
                # An old round is public, so its pick could be chosen. The value must be the newest one at opening.
                age = datetime.strptime(b["timestamp_utc"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc) - gym_anchor.round_time(b["beacon"]["round"])
                if age > OPEN_FRESH:
                    problems.append(f"Defence #{b['index']} ({b['course']}): its beacon value was {age.total_seconds():.0f} s old when the defence was opened; it must be the newest one.")
        if b["kind"] == "defence_close" and b["result"] == "recorded":
            opened = by_index[b["open_index"]]
            if _minutes(opened, b) > limit_for(opened):
                problems.append(f"Defence #{b['open_index']}: the recording was registered {_minutes(opened, b):g} minutes after the material was picked, over the {limit_for(opened):g}-minute limit.")
            if b.get("verdict") not in ("pass", "fail") or not str(b.get("score", "")).strip():
                problems.append(f"Defence #{b['open_index']}: a recording needs a verdict (pass or fail) and a score against the published pass mark.")
    for d in defences(lines):
        age_h = (now - datetime.strptime(d["opened"], "%Y-%m-%dT%H:%M:%SZ")).total_seconds() / 3600
        if d["result"] == "open" and age_h > abandon:
            problems.append(f"Defence #{d['index']} ({d['course']}) was opened and never closed. Close it with `gym_commit.py defence-close --index {d['index']} --abandon`; it stays in the register.")
    tier = {c["code"]: c.get("tier") for c in program["courses"]}
    good: dict[tuple[str, str], int] = {}
    for d in defences(lines):
        if d["result"] == "recorded" and d["verdict"] == "pass" and d["url"].startswith("https://"):
            good[(d["course"], d["part"])] = good.get((d["course"], d["part"]), 0) + 1
    for code, r in results.items():
        if r.get("status") != "passed":
            continue
        for part, need in required_parts(program, code).items():
            have = good.get((code, part), 0)
            if have < need:
                what = f"{need} passed and published recorded defence(s)" + (f" in {part}" if part else "")
                problems.append(f"{code}: needs {what} before it counts as passed; the register has {have}.")
    return problems


def defence_summary(lines: list[dict] | None = None) -> dict[str, int]:
    """Counts for the public record: every defence ever opened and how it ended."""
    out = {"opened": 0, "passed": 0, "failed": 0, "abandoned": 0, "open": 0}
    for d in defences(read_register() if lines is None else lines):
        out["opened"] += 1
        key = "open" if d["result"] == "open" else "abandoned" if d["result"] == "abandoned" else "passed" if d["verdict"] == "pass" else "failed"
        out[key] += 1
    return out


def _minutes(a: dict, b: dict) -> float:
    fmt = "%Y-%m-%dT%H:%M:%SZ"
    return round((datetime.strptime(b["timestamp_utc"], fmt) - datetime.strptime(a["timestamp_utc"], fmt)).total_seconds() / 60, 1)


def bank_hash() -> str:
    return hashlib.sha256(BANK_PATH.read_bytes()).hexdigest() if BANK_PATH.exists() else ""


def attempts_summary(lines: list[dict] | None = None) -> dict[str, dict]:
    """Per course: how many sittings were registered, and how they ended."""
    lines = read_register() if lines is None else lines
    outcomes = {b["booking_index"]: b["result"] for b in lines if b["kind"] == "outcome"}
    out: dict[str, dict] = {}
    for b in lines:
        if b["kind"] != "booking":
            continue
        s = out.setdefault(b["course"], {"booked": 0, "passed": 0, "failed": 0, "open": 0, "other": 0})
        s["booked"] += 1
        res = outcomes.get(b["index"])
        s["passed" if res == "passed" else "failed" if res == "failed" else "open" if res is None else "other"] += 1
    return out


def cmd_init(_a) -> None:
    if read_register():
        print(f"The register already has {len(read_register())} line(s).")
        return
    program = load_program()
    append("genesis", what=f"{program['name']} commitment register opened")
    for c in program["courses"]:
        append("target", course=c["code"], bar=c["pass_bar"], reason="Pass bar as first registered")
    print(f"Opened the register with the pass bars of {len(program['courses'])} courses.")


def cmd_list(_a) -> None:
    for b in read_register():
        body = {k: v for k, v in b.items() if k not in ("index", "timestamp_utc", "prev_hash", "block_hash", "beacon", "kind")}
        print(f"#{b['index']:<3} {b['timestamp_utc']}  {b['kind']:<11} {json.dumps(body, ensure_ascii=False)}")


def keep_syllabus_version(units: dict[str, str], sha: str) -> None:
    """Store the unit hashes under the bank hash, so an old sitting can still be matched after a set changes."""
    out = ROOT / "ledger" / "syllabus_versions"
    out.mkdir(parents=True, exist_ok=True)
    (out / f"{sha}.json").write_text(json.dumps(units, sort_keys=True, indent=1) + "\n", encoding="utf-8")


def cmd_syllabus(_a) -> None:
    import gym_literature as L
    program = load_program()
    problems = L.check_all(program)
    if problems:
        raise SystemExit("The source register has problems; fix them first:\n  " + "\n  ".join(problems[:10]))
    lit = L.load_all(program)
    units = {L.unit_key(c, s, u): L.unit_hash(u) for c, s, u in L.iter_units(lit)}
    sha = L.bank_hash(lit)
    if any(b["kind"] == "syllabus" and b.get("bank_sha256") == sha for b in read_register()):
        print(f"These problem sets are already registered ({sha[:16]}).")
        return
    if REGISTER_PATH == REAL_REGISTER:
        keep_syllabus_version(units, sha)
    e = append("syllabus", bank_sha256=sha, units=len(units), what="Problem sets and answer keys of every reading unit")
    print(f"Registered #{e['index']}: {len(units)} units, hash {sha[:16]}. Sittings from now on are marked against keys on record.")


def main() -> None:
    ap = argparse.ArgumentParser(description="Commitment register: announce before the outcome is known")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("init")
    sub.add_parser("list")
    a = sub.add_parser("account", help="An outside identity that will be used, registered before first use")
    a.add_argument("--platform", required=True)
    a.add_argument("--handle", required=True)
    t = sub.add_parser("target", help="A pass bar, or a change to one")
    t.add_argument("--course", required=True)
    t.add_argument("--bar", required=True)
    t.add_argument("--reason", required=True)
    d = sub.add_parser("deliverable", help="A named piece of work, registered before it starts")
    d.add_argument("--course", required=True)
    d.add_argument("--what", required=True)
    b = sub.add_parser("booking", help="An exam, contest or review that has been booked or entered")
    b.add_argument("--course", required=True)
    b.add_argument("--what", required=True)
    b.add_argument("--due", required=True, help="Date of the sitting, YYYY-MM-DD")
    do = sub.add_parser("defence-open", help="Start a recorded defence: the public beacon picks the material now")
    do.add_argument("--course", required=True)
    do.add_argument("--part", default="", help="For courses defended part by part, for example German: reading, listening, writing or speaking")
    dc = sub.add_parser("defence-close", help="Register the finished recording, or abandon the defence")
    dc.add_argument("--index", type=int, required=True, help="The defence-open line number")
    dc.add_argument("--recording", help="Path to the unedited recording file")
    dc.add_argument("--abandon", action="store_true")
    dc.add_argument("--verdict", choices=("pass", "fail"), help="Against the pass mark in program.json (defence_rule.pass_criteria)")
    dc.add_argument("--score", default="", help="The count behind the verdict, for example '11 of 14 checklist items' or '74%%'")
    sub.add_parser("comprehensive-open", help="Start the comprehensive defence: the beacon picks passed courses and one task from each")
    dp = sub.add_parser("defence-publish", help="Add the public link of a registered recording")
    dp.add_argument("--index", type=int, required=True, help="The defence-close line number")
    dp.add_argument("--url", required=True)
    sub.add_parser("syllabus", help="Register the current problem sets and answer keys of every reading unit")
    o = sub.add_parser("outcome", help="How a booking ended. Failures are recorded too")
    o.add_argument("--index", type=int, required=True, help="The booking's line number")
    o.add_argument("--result", required=True, choices=RESULTS)
    o.add_argument("--score", default="")
    args = ap.parse_args()

    if args.cmd == "init":
        return cmd_init(args)
    if args.cmd == "list":
        return cmd_list(args)
    if args.cmd == "syllabus":
        return cmd_syllabus(args)
    if args.cmd == "defence-open":
        lines = read_register()
        parts, need = bank_parts(args.course), required_parts(load_program(), args.course)
        if args.part and args.part not in parts:
            raise SystemExit(f"{args.course} has no part '{args.part}'" + (f". Its parts: {', '.join(parts)}" if parts else ""))
        if not args.part and need and "" not in need:
            raise SystemExit(f"{args.course} is defended part by part. Use --part with one of: {', '.join(parts)}")
        pool = defence_pool(args.course, lines, args.part)
        if not pool:
            raise SystemExit(f"{args.course} has nothing to defend yet. Register a deliverable first.")
        if any(d["result"] == "open" for d in defences(lines)):
            raise SystemExit("Another defence is still open. Close or abandon it first.")
        beacon = fresh_beacon()
        picks = defence_picks(beacon["randomness"], args.course, pool)
        e = append("defence_open", beacon=beacon, course=args.course, part=args.part, picks=picks, bank_sha256=keep_bank_version())
        print(f"Defence #{e['index']} for {args.course}, beacon round {beacon['round']}. Start recording now and read this out:")
        print(f"  round {beacon['round']}, value {beacon['randomness'][:16]}")
        for part, what in picks.items():
            print(f"  {part}: {what}")
        return
    if args.cmd == "comprehensive-open":
        lines, program = read_register(), load_program()
        rule = program.get("comprehensive_rule") or {}
        results = json.loads((ROOT / "ledger" / "external_proofs.json").read_text(encoding="utf-8"))["courses"]
        passed = sorted(c for c, r in results.items() if r.get("status") == "passed")
        if len(passed) < rule.get("courses", 3):
            raise SystemExit(f"The comprehensive defence needs {rule.get('courses', 3)} passed courses; the record has {len(passed)}.")
        if any(d["result"] == "open" for d in defences(lines)):
            raise SystemExit("Another defence is still open. Close or abandon it first.")
        beacon = fresh_beacon()
        picks = comprehensive_picks(beacon["randomness"], passed, lines, rule.get("courses", 3))
        e = append("defence_open", beacon=beacon, course=ALL, part="comprehensive", passed=passed, picks=picks, bank_sha256=keep_bank_version())
        print(f"Comprehensive defence #{e['index']}, beacon round {beacon['round']}. Start recording now and read this out:")
        print(f"  round {beacon['round']}, value {beacon['randomness'][:16]}")
        for code, what in picks.items():
            print(f"  {code}: {what}")
        return
    if args.cmd == "defence-close":
        lines = read_register()
        if args.index >= len(lines) or lines[args.index]["kind"] != "defence_open":
            raise SystemExit(f"Line {args.index} is not an opened defence")
        if any(x["kind"] == "defence_close" and x["open_index"] == args.index for x in lines):
            raise SystemExit(f"Defence {args.index} is already closed")
        opened = datetime.strptime(lines[args.index]["timestamp_utc"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
        minutes = round((datetime.now(timezone.utc) - opened).total_seconds() / 60, 1)
        if args.abandon:
            e = append("defence_close", open_index=args.index, course=lines[args.index]["course"], result="abandoned", minutes=minutes)
        else:
            path = Path(args.recording or "").expanduser()
            if not path.is_file():
                raise SystemExit("Give the recording file with --recording, or use --abandon")
            if not args.verdict or not args.score.strip():
                raise SystemExit("A recording needs --verdict pass or fail and a --score against the published pass mark. A failed defence is registered too.")
            h = hashlib.sha256()
            with path.open("rb") as f:
                for chunk in iter(lambda: f.read(1 << 20), b""):
                    h.update(chunk)
            e = append("defence_close", open_index=args.index, course=lines[args.index]["course"], result="recorded",
                       minutes=minutes, sha256=h.hexdigest(), bytes=path.stat().st_size, verdict=args.verdict, score=args.score.strip())
            print("Publish the file unedited, then run defence-publish with its link.")
    elif args.cmd == "defence-publish":
        lines = read_register()
        if args.index >= len(lines) or lines[args.index]["kind"] != "defence_close" or lines[args.index]["result"] != "recorded":
            raise SystemExit(f"Line {args.index} is not a registered recording")
        if not args.url.startswith("https://"):
            raise SystemExit("--url must be an https link")
        e = append("defence_url", close_index=args.index, course=lines[args.index]["course"], url=args.url)
    elif args.cmd == "account":
        e = append("account", platform=args.platform.lower(), handle=args.handle)
    elif args.cmd == "target":
        e = append("target", course=args.course, bar=args.bar, reason=args.reason)
        print("Now set the same pass bar in program.json, then run `make audit`.")
    elif args.cmd == "deliverable":
        e = append("deliverable", course=args.course, what=args.what)
    elif args.cmd == "booking":
        try:
            if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", args.due):
                raise ValueError
            datetime.strptime(args.due, "%Y-%m-%d")
        except ValueError:
            raise SystemExit("--due must be a real date written YYYY-MM-DD")
        n = sum(1 for x in read_register() if x["kind"] == "booking" and x["course"] == args.course) + 1
        e = append("booking", course=args.course, what=args.what, due=args.due, attempt=n)
    else:
        lines = read_register()
        if args.index >= len(lines) or lines[args.index]["kind"] != "booking":
            raise SystemExit(f"Line {args.index} is not a booking")
        if any(x["kind"] == "outcome" and x["booking_index"] == args.index for x in lines):
            raise SystemExit(f"Booking {args.index} already has an outcome")
        e = append("outcome", booking_index=args.index, course=lines[args.index]["course"], result=args.result, score=args.score)
    print(f"Registered #{e['index']} ({e['kind']}). Hash {e['block_hash'][:16]}.")


if __name__ == "__main__":
    main()
