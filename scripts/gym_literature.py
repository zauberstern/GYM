#!/usr/bin/env python3
"""
The source register (`literature/<COURSE>.json`): every book, paper and public course a
course names, with a tier, and for each core source its units, problem sets and answer keys.

This module only reads and checks the register. `gym_reading.py` records sittings against it
and `build_reading.py` writes the reading guides, the problem sheets and the handbook volumes
from it, so a problem is typed in once.

  python3 scripts/gym_literature.py check              # every course
  python3 scripts/gym_literature.py check DBS-701      # one course
  python3 scripts/gym_literature.py summary

Text fields are plain text. Mathematics goes between dollar signs in TeX ($O(n \\log n)$) and
code between backticks; both render on GitHub and in the PDFs.
"""

from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LIT_DIR = ROOT / "literature"
PROGRAM_PATH = ROOT / "program.json"

TIERS = ("core", "reference", "out")
KINDS = ("book", "paper", "course", "standard", "score", "audio")
CHECKED = ("toc_local", "toc_web", "memory")
FEEDS = ("outside", "exam", "general", "artifact", "readiness", "problems", "reading", "listening", "writing", "speaking")
SLUG = re.compile(r"[a-z0-9][a-z0-9_]{1,31}")
UNIT_ID = re.compile(r"u\d{2}")
FORBIDDEN = ("z-library", "z_library", "1lib", "z-lib", "copyright act", "all rights reserved")
# Characters allowed outside mathematics: ASCII, Latin-1 letters, German quotation marks and pinyin tone marks.
ALLOWED_EXTRA = set("äöüÄÖÜØßéèêàáâçñóòôíîúûëïæøåÉÈÀÇ„“”’°§€£·×" "āǎēěīǐìōǒūǔùǖǘǚǜ")  # the second string is pinyin
DIGEST_DIRS = {
    "CLD-502": "02_aws_solutions_architect/references/summaries",
    "GER-402": "03_deutsch_c2/01_readings/digests",
    "SYS-601": "05_system_design_and_eng/01_readings/digests",
    "DBS-701": "06_dbms_and_oss_creator/01_readings/digests",
    "ALG-601": "07_algorithmic_thinker/01_readings/digests",
    "SIL-701": "08_os_compilers_and_silicon/01_readings/digests",
    "FIN-501": "excel-portfolio/docs/resources",
}
DIGEST_SKIP = ("00_INDEX.md", "00-INDEX.md")


def load_program() -> dict:
    return json.loads(PROGRAM_PATH.read_text(encoding="utf-8"))


def rule(program: dict | None = None) -> dict:
    return (program or load_program())["literature_rule"]


def load_course(code: str) -> dict | None:
    p = LIT_DIR / f"{code}.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else None


def load_all(program: dict | None = None) -> dict[str, dict]:
    """Every course's register, in program order. A course with no file is left out; `check_all` reports it."""
    program = program or load_program()
    out = {}
    for c in program["courses"]:
        data = load_course(c["code"])
        if data is not None:
            out[c["code"]] = data
    return out


def core_sources(data: dict) -> list[dict]:
    return [s for s in data.get("sources", []) if s.get("tier") == "core"]


def unit_key(code: str, source: dict, unit: dict) -> str:
    """The name a sitting is logged under, for example DBS-701/petrov/u03."""
    return f"{code}/{source['id']}/{unit['id']}"


def iter_units(lit: dict[str, dict]):
    """Yield (course code, source, unit) for every unit of every core source."""
    for code, data in lit.items():
        for s in core_sources(data):
            for u in s.get("units", []):
                yield code, s, u


def find_unit(lit: dict[str, dict], key: str) -> tuple[str, dict, dict] | None:
    for code, s, u in iter_units(lit):
        if unit_key(code, s, u) == key:
            return code, s, u
    return None


def unit_hash(unit: dict) -> str:
    """SHA-256 of a unit's questions and answers. Stored in each sitting, so a later change to the set shows."""
    body = {k: unit.get(k) for k in ("pre", "worked", "faded", "form_a", "form_b", "explain")}
    return hashlib.sha256(json.dumps(body, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")).hexdigest()


def bank_hash(lit: dict[str, dict] | None = None) -> str:
    """One hash over every unit of every course: the value registered in the commitment register."""
    lit = load_all() if lit is None else lit
    lines = sorted(f"{unit_key(c, s, u)}:{unit_hash(u)}" for c, s, u in iter_units(lit))
    return hashlib.sha256("\n".join(lines).encode("utf-8")).hexdigest()


def sitting_max(r: dict) -> int:
    return r["problems_per_form"] * r["points_per_problem"] + r["explain_points"]


def pass_points(r: dict) -> int:
    """Fewest points that reach the pass mark (integer arithmetic, so 80% of 15 is 12)."""
    m = sitting_max(r)
    return -(-m * r["pass_pct"] // 100)


# ----------------------------------------------------------------------------- checks

def _text_problems(where: str, s: object, min_len: int = 1) -> list[str]:
    if not isinstance(s, str) or len(s.strip()) < min_len:
        return [f"{where}: missing or too short"]
    out = []
    low = s.lower()
    for tok in FORBIDDEN:
        if tok in low:
            out.append(f"{where}: forbidden token '{tok}'")
    if s.count("$") % 2:
        out.append(f"{where}: unbalanced $ (mathematics must sit between two dollar signs)")
    if s.count("`") % 2:
        out.append(f"{where}: unbalanced backtick")
    if "\n" in s or "\t" in s:
        out.append(f"{where}: line breaks and tabs are not allowed in a text field")
    outside = "".join(part for i, part in enumerate(s.split("$")) if i % 2 == 0)
    bad = sorted({ch for ch in outside if ord(ch) > 126 and ch not in ALLOWED_EXTRA})
    if bad:
        out.append(f"{where}: character(s) {' '.join(repr(b) for b in bad)} outside mathematics; use ASCII or TeX between dollar signs")
    inside = "".join(part for i, part in enumerate(s.split("$")) if i % 2 == 1)
    if any(ord(ch) > 126 for ch in inside):
        out.append(f"{where}: non-ASCII character inside mathematics; use a TeX command")
    plain = re.sub(r"`[^`]*`", "", outside)
    if re.search(r"[{}\\]", plain):
        out.append(f"{where}: brace or backslash outside mathematics and code")
    if re.search(r"\\(begin|end|text|label|ref|input|include|def|newcommand|href|url)\b", inside):
        out.append(f"{where}: TeX command not allowed in mathematics here (no environments, \\text or macros)")
    return out


def _qa_problems(where: str, item: object, points: int | None = None) -> list[str]:
    if not isinstance(item, dict):
        return [f"{where}: must be an object"]
    out = _text_problems(f"{where}.q", item.get("q"), 20) + _text_problems(f"{where}.a", item.get("a"), 1)
    if points is not None and item.get("points") != points:
        out.append(f"{where}: points must be {points}")
    return out


def check_unit(where: str, u: dict, r: dict) -> list[str]:
    out = []
    if not UNIT_ID.fullmatch(str(u.get("id", ""))):
        out.append(f"{where}: unit id must look like u01")
    out += _text_problems(f"{where}.title", u.get("title"), 4)
    out += _text_problems(f"{where}.pointer", u.get("pointer"), 4)
    if "book_exercises" in u and u["book_exercises"]:
        out += _text_problems(f"{where}.book_exercises", u["book_exercises"])
    if not isinstance(u.get("hours"), (int, float)) or u["hours"] <= 0:
        out.append(f"{where}: hours must be a positive number")
    pre = u.get("pre") or []
    if len(pre) != 2:
        out.append(f"{where}: needs exactly 2 questions to attempt before reading (pre)")
    for i, x in enumerate(pre):
        out += _qa_problems(f"{where}.pre[{i}]", x)
    w = u.get("worked") or {}
    out += _text_problems(f"{where}.worked.q", w.get("q"), 20) + _text_problems(f"{where}.worked.answer", w.get("answer"))
    if len(w.get("steps") or []) < 2:
        out.append(f"{where}.worked: a worked example needs at least 2 steps")
    for i, x in enumerate(w.get("steps") or []):
        out += _text_problems(f"{where}.worked.steps[{i}]", x)
    f = u.get("faded") or {}
    out += _text_problems(f"{where}.faded.q", f.get("q"), 20) + _text_problems(f"{where}.faded.answer", f.get("answer"))
    if not f.get("given") or not f.get("todo"):
        out.append(f"{where}.faded: needs at least one given step and one step left to do")
    for name in ("given", "todo"):
        for i, x in enumerate(f.get(name) or []):
            out += _text_problems(f"{where}.faded.{name}[{i}]", x)
    for form in ("form_a", "form_b"):
        items = u.get(form) or []
        if len(items) != r["problems_per_form"]:
            out.append(f"{where}.{form}: needs exactly {r['problems_per_form']} problems")
        for i, x in enumerate(items):
            out += _qa_problems(f"{where}.{form}[{i}]", x, r["points_per_problem"])
    ex = u.get("explain") or {}
    out += _text_problems(f"{where}.explain.prompt", ex.get("prompt"), 20)
    kp = ex.get("key_points") or []
    if len(kp) != r["explain_points"]:
        out.append(f"{where}.explain: needs exactly {r['explain_points']} key points, one mark each")
    for i, x in enumerate(kp):
        out += _text_problems(f"{where}.explain.key_points[{i}]", x)
    asked = [str(x.get("q", "")).strip().lower() for x in (u.get("form_a") or []) + (u.get("form_b") or []) if isinstance(x, dict)]
    if len(set(asked)) != len(asked):
        out.append(f"{where}: the two test forms share a problem; a second sitting must be on problems not seen before")
    return out


def check_course(code: str, data: dict | None, program: dict) -> list[str]:
    """Every rule a course's register must meet. An empty list means the course is complete."""
    r = rule(program)
    course = next((c for c in program["courses"] if c["code"] == code), None)
    if course is None:
        return [f"{code}: not a course in program.json"]
    if data is None:
        return [f"{code}: no source register (literature/{code}.json)"]
    out = []
    if data.get("course") != code:
        out.append(f"{code}: the file's course field says {data.get('course')!r}")
    out += _text_problems(f"{code}.note", data.get("note"), 20)
    sources = data.get("sources") or []
    ids = [s.get("id") for s in sources]
    for dup in sorted({i for i in ids if ids.count(i) > 1}, key=str):
        out.append(f"{code}: source id {dup!r} is used twice")
    quarters = set(course.get("quarters") or {})
    parts = set((program["defence_rule"].get("required") or {}).get(code, {})) | {"outside", "artifact", "readiness"}
    if course.get("tier") in ("A1R", "A2", "B"):
        parts.add("general")
    hours = 0.0
    seen_q: dict[str, str] = {}
    guides: list[str] = []
    for s in sources:
        w = f"{code}/{s.get('id')}"
        if not SLUG.fullmatch(str(s.get("id", ""))):
            out.append(f"{w}: source id must be lower-case letters, digits and underscores")
        for field, n in (("title", 3), ("authors", 2), ("why", 10)):
            out += _text_problems(f"{w}.{field}", s.get(field), n)
        if s.get("tier") not in TIERS:
            out.append(f"{w}: tier must be one of {', '.join(TIERS)}")
        if s.get("kind") not in KINDS:
            out.append(f"{w}: kind must be one of {', '.join(KINDS)}")
        if s.get("guide"):
            guides.append(s["guide"])
            if not (ROOT / s["guide"]).exists():
                out.append(f"{w}: guide {s['guide']} does not exist")
        if s.get("tier") != "core":
            if s.get("units"):
                out.append(f"{w}: only a core source has units; a {s.get('tier')} source claims no mastery")
            continue
        out += _text_problems(f"{w}.edition", s.get("edition"), 4) + _text_problems(f"{w}.access", s.get("access"), 4)
        if s.get("checked") not in CHECKED:
            out.append(f"{w}: checked must be one of {', '.join(CHECKED)} (how the chapter pointers were checked)")
        if s.get("quarter") not in quarters:
            out.append(f"{w}: quarter {s.get('quarter')!r} is not one the course is scheduled in ({', '.join(sorted(quarters))})")
        feeds = s.get("feeds") or []
        if not feeds or any(f not in FEEDS for f in feeds):
            out.append(f"{w}: feeds must name at least one of {', '.join(FEEDS)}")
        for f in feeds:
            if f in FEEDS and f not in parts:
                out.append(f"{w}: feeds '{f}', which is not part of how {code} is assessed ({', '.join(sorted(parts))})")
        units = s.get("units") or []
        if not units:
            out.append(f"{w}: a core source needs at least one unit with a problem set and a mastery test")
        uids = [u.get("id") for u in units]
        if uids != [f"u{i:02d}" for i in range(1, len(units) + 1)]:
            out.append(f"{w}: unit ids must run u01, u02, ... in order")
        for u in units:
            uw = f"{w}/{u.get('id')}"
            out += check_unit(uw, u, r)
            hours += float(u.get("hours") or 0)
            for group in ("pre", "form_a", "form_b"):
                for x in u.get(group) or []:
                    q = " ".join(str(x.get("q", "")).lower().split())
                    if q in seen_q:
                        out.append(f"{uw}: question repeated from {seen_q[q]}: {q[:60]}")
                    seen_q[q] = uw
    per_q: dict[str, float] = {}
    for s in core_sources(data):
        per_q[s.get("quarter")] = per_q.get(s.get("quarter"), 0.0) + sum(float(u.get("hours") or 0) for u in s.get("units") or [])
    study_weeks = program["workload_rule"]["quarter_weeks"] - 1
    for q, h in sorted(per_q.items(), key=str):
        room = float((course.get("quarters") or {}).get(q, 0)) * study_weeks
        if q in quarters and h > room + 1e-9:
            out.append(f"{code}: {h:g} reading hours are placed in {q}, which has only {room:g} course hours ({study_weeks} study weeks)")
    if not core_sources(data):
        out.append(f"{code}: no core source. Every course needs at least one source it works through with exercises")
    want = r["reading_hours"].get(code)
    if want is None:
        out.append(f"{code}: no reading_hours in program.json literature_rule")
    elif abs(hours - want) > 1e-6:
        out.append(f"{code}: unit hours add up to {hours:g}, but program.json plans {want} reading hours")
    if want is not None and want > r["max_share_of_course_hours"] * course["hours"] + 1e-9:
        out.append(f"{code}: {want} reading hours is more than {r['max_share_of_course_hours']:.0%} of the course's {course['hours']} hours")
    covered = {f for s in core_sources(data) for f in (s.get("feeds") or [])}
    for part in sorted(set((program["defence_rule"].get("required") or {}).get(code, {})) - covered):
        out.append(f"{code}: no core source feeds the '{part}' defence this course needs")
    ddir = DIGEST_DIRS.get(code)
    if ddir and (ROOT / ddir).exists():
        have = {f"{ddir}/{p.name}" for p in (ROOT / ddir).glob("*.md") if p.name not in DIGEST_SKIP}
        for missing in sorted(have - set(guides)):
            out.append(f"{code}: reading guide {missing} belongs to no source in the register (give it a tier)")
        for dup in sorted({g for g in guides if guides.count(g) > 1}):
            out.append(f"{code}: reading guide {dup} is claimed by two sources")
    return out


def check_all(program: dict | None = None) -> list[str]:
    program = program or load_program()
    out = []
    for c in program["courses"]:
        out += check_course(c["code"], load_course(c["code"]), program)
    for p in sorted(LIT_DIR.glob("*.json")):
        if p.stem not in {c["code"] for c in program["courses"]}:
            out.append(f"literature/{p.name}: not a course in program.json")
    return out


def summary(program: dict | None = None) -> dict:
    program = program or load_program()
    lit = load_all(program)
    per = {}
    for code, data in lit.items():
        src = data.get("sources", [])
        core = core_sources(data)
        per[code] = {
            "sources": len(src),
            "core": len(core),
            "reference": sum(1 for s in src if s.get("tier") == "reference"),
            "out": sum(1 for s in src if s.get("tier") == "out"),
            "units": sum(len(s.get("units", [])) for s in core),
            "hours": sum(u["hours"] for s in core for u in s.get("units", [])),
        }
    return {"courses": per, "units": sum(p["units"] for p in per.values()), "sources": sum(p["sources"] for p in per.values()),
            "core": sum(p["core"] for p in per.values()), "hours": sum(p["hours"] for p in per.values())}


def main() -> None:
    args = sys.argv[1:]
    cmd = args[0] if args else "check"
    program = load_program()
    if cmd == "summary":
        s = summary(program)
        print(f"{'Course':<9} {'Sources':>7} {'Core':>5} {'Ref':>4} {'Out':>4} {'Units':>6} {'Hours':>6}")
        for code, p in s["courses"].items():
            print(f"{code:<9} {p['sources']:>7} {p['core']:>5} {p['reference']:>4} {p['out']:>4} {p['units']:>6} {p['hours']:>6g}")
        print(f"{'Total':<9} {s['sources']:>7} {s['core']:>5} {'':>4} {'':>4} {s['units']:>6} {s['hours']:>6g}")
        return
    codes = args[1:] or [c["code"] for c in program["courses"]]
    problems = []
    for code in codes:
        problems += check_course(code, load_course(code), program)
    for p in problems:
        print(p)
    print(f"{len(problems)} problem(s) in {len(codes)} course(s).")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
