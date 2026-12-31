#!/usr/bin/env python3
"""
Builds `README.md`, `docs/index.html`, `docs/record.html`, the status images in `assets/status/` and the arms, seal
and course crests in `assets/identity/` from the ledger files and `program.json`. Nothing on those pages is typed by hand.

  python3 scripts/build_dashboard.py            # rebuild
  python3 scripts/build_dashboard.py --verify   # fail if the built files are stale or hand-edited

All dates are taken from the last line of the session log, never from the clock, so the
output is the same on every machine.
"""

from __future__ import annotations

import argparse
import html
import shutil
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

import heraldry as H
from gym_telemetry import compute_stats
from verify_chain import verify

ROOT = Path(__file__).resolve().parent.parent
STATUS_DIR = ROOT / "assets" / "status"
IDENTITY_DIR = ROOT / "assets" / "identity"
README_PATH = ROOT / "README.md"
DOCS_DIR = ROOT / "docs"
DOCS_HTML_PATH = DOCS_DIR / "index.html"
HANDBOOK_DIR = ROOT / "handbook"

HANDBOOK = [
    ("01_program_guide.pdf", "Program guide", "Courses, units, schedule and rules"),
    ("02_study_record.pdf", "Study record", "Printable record sheet and exam sign-off"),
    ("03_assessment_guide.pdf", "Assessment guide", "Assessment weeks, mock exams and oral exam rubric"),
    ("04_methods_and_verification.pdf", "Methods and verification", "Study methods with sources; what the logs can show"),
    ("05_advanced_courses.pdf", "Platform track and advanced courses", "The platform track, the mathematics foundation and the four electives"),
    ("06_problem_sets.pdf", "Problem sets", "Every reading unit: questions before reading, a worked and a faded problem, two closed-book test forms"),
    ("07_answer_keys.pdf", "Answer keys", "Marking keys for both test forms of every reading unit"),
]

# One palette for every output: midnight and gold for the university, paper and ink for reading.
NIGHT, GOLD, PAPER, INK = H.MIDNIGHT, H.GOLD, "#F5F0E6", "#14110F"
SOFT, RULE, TRACK, PASS = "#5E574E", "#D8CFBE", "#E4DCCB", "#1E6B4E"
MIST = "#B9C2D6"  # soft text on midnight
HEAT = ["#E4DCCB", "#B9C2D6", "#7C8DB3", "#3D5289", "#101B33"]

e = html.escape


def n_of(count, noun: str) -> str:
    """A count with its noun: 1 session, 2 sessions."""
    return f"{count} {noun}" if count == 1 else f"{count} {noun}s"


def g(x: float) -> str:
    return f"{x:g}"


def anchor_date(stats: dict) -> datetime:
    ts = stats["log"]["head_ts"]
    try:
        return datetime.strptime(ts[:10], "%Y-%m-%d").replace(tzinfo=timezone.utc)
    except Exception:
        return datetime(2026, 12, 29, tzinfo=timezone.utc)


def state_sentence(stats: dict) -> str:
    if stats["log"]["sessions"] == 0:
        return "Not started. No sessions are logged and no results exist yet."
    return (f"{g(stats['units_earned'])} of {g(stats['units_total'])} units earned from "
            f"{n_of(stats['results_passed'], 'outside result')}; {g(stats['hours']['total'])} hours logged since {stats['log']['first_session']}.")


def standing_sentence(stats: dict) -> str:
    st = stats["standing"]
    nxt = st["next_rank"]
    line = f"{st['rank']}, level {st['level']}, {st['xp']:,} XP."
    if nxt:
        needs = []
        if nxt["xp"]:
            needs.append(f"{nxt['xp']:,} more XP")
        if nxt["results"]:
            needs.append(f"{n_of(nxt['results'], 'more outside result')}")
        line += f" {nxt['name']} needs {' and '.join(needs)}." if needs else ""
    return line


def evidence_note(stats: dict) -> str:
    """One sentence on the outside clocks, with counts read from the ledger."""
    import gym_anchor
    import gym_commit
    chain = gym_anchor.read_lines(gym_anchor.LEDGER_DIR / "chain.jsonl")
    reg = gym_commit.read_register()
    stamped = sum(1 for b in chain if gym_anchor.token_paths(f"chain_{int(b['index']):06d}"))
    reg_stamped = sum(1 for b in reg if gym_anchor.token_paths(f"commit_{int(b['index']):06d}"))
    bookings = sum(1 for b in reg if b["kind"] == "booking")
    return (f"Each line of the session log carries the hash of the line before it, a public random value from the moment it was started, "
            f"and timestamps signed by two outside authorities ({stamped} of {len(chain)} lines so far). Pass bars, outside accounts and exam bookings "
            f"are registered and timestamped before their outcome is known ({reg_stamped} of {len(reg)} register lines stamped, {n_of(bookings, 'exam booking')}).")


def latest_score(c: dict) -> str:
    if not c["scores"]:
        return ""
    return f"{c['scores'][-1]['pct']:.0f}%"


def colour_of(stats: dict, c: dict) -> str:
    return stats["faculties"][c["faculty"]]["colour"]


def core_and_electives(stats: dict) -> tuple[list[dict], list[dict]]:
    return ([c for c in stats["courses"] if c["group"] == "core"], [c for c in stats["courses"] if c["group"] == "advanced"])


# ----------------------------------------------------------------------------- images

def study_days(stats: dict) -> list[bool]:
    """The last 364 days up to the latest log line, oldest first: was a session logged that day?"""
    end = anchor_date(stats)
    by_day = stats["hours"]["by_day"]
    return [by_day.get((end - timedelta(days=363 - i)).strftime("%Y-%m-%d"), 0.0) > 0 for i in range(364)]


def living_seal(stats: dict, size: int | None = None, prefix: str = "s") -> str:
    core, adv = core_and_electives(stats)
    p = stats["program"]
    found = {c["code"]: c["passed"] for c in stats["courses"] if c["group"] == "foundation"}
    plat = [c["passed"] for c in stats["courses"] if c["group"] == "platform"]
    moon = [c["passed"] for c in stats["courses"] if c["group"] == "spoken"]
    return H.seal_svg(p["name"], p["city"], p["founded"], [c["passed"] for c in core], [c["passed"] for c in adv],
                      study_days(stats), prefix=prefix, size=size, hub_lit=found.get("MTH-501"), halo_lit=found.get("STO-601"), platform_lit=plat, moon_lit=bool(moon) and all(moon))


def scale_sentences(stats: dict) -> list[str]:
    """The program's real size and its failures, generated so they cannot be typed in flatteringly."""
    sc = stats["scale"]
    tiers = ", ".join(f"{pct}% in tier {t}" for t, pct in sc["tier_pct"].items())
    s, d = sc["sittings"], sc["defences"]
    return [
        f"All {len(stats['courses'])} courses come to {sc['planned_hours']:,} planned hours, {sc['degree_pct']}% of {sc['reference']} ({sc['degree_hours']:,} hours on the same scale).",
        f"By how the result is decided: {tiers}. Only tier A1 is sat in person under an identity check.",
        f"Failures on record: {s['failed']} of {n_of(s['booked'], 'registered exam sitting')}, and {d['failed']} failed plus {d['abandoned']} abandoned of {n_of(d['opened'], 'recorded defence')}.",
        f"An outside comparison with university and professional programmes scored the design {sc['score']} out of {sc['score_out_of']} on {sc['score_date']}, before the changes it led to.",
    ]


def ceremonial_seal(stats: dict) -> str:
    p = stats["program"]
    return H.seal_svg(p["name"], p["city"], p["founded"])


def heat_cells(stats: dict, x0: float, y0: float, cell: int, gap: int) -> str:
    end = anchor_date(stats)
    start = end - timedelta(days=111)
    by_day = stats["hours"]["by_day"]
    out = []
    for i in range(112):
        d = start + timedelta(days=i)
        key = d.strftime("%Y-%m-%d")
        h = by_day.get(key, 0.0)
        lvl = 0 if h <= 0 else (1 if h < 2 else (2 if h < 4 else (3 if h < 6 else 4)))
        x = x0 + (i // 7) * (cell + gap)
        y = y0 + (i % 7) * (cell + gap)
        out.append(f'<rect x="{x:g}" y="{y:g}" width="{cell}" height="{cell}" rx="2" fill="{HEAT[lvl]}"><title>{key}: {h:g} h</title></rect>')
    return "".join(out)


def status_svg(stats: dict) -> str:
    """The standing band: rank and XP on the left, the four numbers that matter on the right."""
    t = H.Glyphs("t")
    st, h = stats["standing"], stats["hours"]
    cal = stats["reviews"]["calibration"]
    recall = ("not measured yet", "") if cal["n"] == 0 else (f"{cal['measured_pct']:.0f}% measured", f"{cal['predicted_pct']:.0f}% predicted")
    body = [f'<rect width="960" height="176" rx="12" fill="{NIGHT}"/>', f'<rect x="5" y="5" width="950" height="166" rx="8" fill="none" stroke="{GOLD}" stroke-width="1"/>']
    body.append(t.text("RANK", 34, 40, "mono", 11, GOLD, tracking=2.2))
    body.append(t.text(st["rank"], 34, 80, "display", 34, PAPER))
    body.append(f'<g transform="translate(34 94)">{H.svg_shapes(H.pips_shapes(st["pips"], y=10, step=22, r=8))}</g>')
    body.append(f'<rect x="34" y="128" width="190" height="5" rx="2.5" fill="{H.DIM}"/>')
    body.append(f'<rect x="34" y="128" width="{190 * st["level_progress"]:.1f}" height="5" rx="2.5" fill="{GOLD}"/>')
    body.append(t.text(f"Level {st['level']}  {st['xp']:,} XP", 34, 152, "mono", 11.5, MIST))
    cols = [
        ("UNITS EARNED", f"{g(stats['units_earned'])} of {g(stats['units_total'])}", "from outside results only", ""),
        ("OUTSIDE RESULTS", f"{stats['results_passed']} of {len(stats['courses'])}", "each with a public link", ""),
        ("HOURS LOGGED", g(h["total"]), f"{g(h['by_evidence']['traced'])} traced, {g(h['by_evidence']['timed'])} timed,", f"{g(h['by_evidence']['self_reported'])} self-reported"),
        ("CARD RECALL", f"{stats['cards']['reviewed']} of {stats['cards']['total']}", recall[0], recall[1]),
    ]
    for i, (label, value, sub1, sub2) in enumerate(cols):
        x = 286 + i * 168
        body.append(f'<line x1="{x - 18}" y1="30" x2="{x - 18}" y2="148" stroke="{GOLD}" stroke-opacity="0.35"/>')
        body.append(t.text(label, x, 40, "mono", 10.5, GOLD, tracking=1.6))
        body.append(t.text(value, x, 82, "display", 30, PAPER))
        body.append(t.text(sub1, x, 112, "text", 12.5, MIST))
        if sub2:
            body.append(t.text(sub2, x, 130, "text", 12.5, MIST))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 176" width="100%" role="img" '
            f'aria-label="Standing: {e(standing_sentence(stats))} {e(state_sentence(stats))}">{t.defs()}{"".join(body)}</svg>\n')


def courses_svg(stats: dict) -> str:
    t = H.Glyphs("c")
    rows, y = [], 44
    bar_x, bar_w = 566, 170
    for group, heading in (("core", "CORE PROGRAM"), ("platform", "PLATFORM TRACK"), ("foundation", "MATHEMATICS FOUNDATION"), ("advanced", "ADVANCED ELECTIVES"), ("spoken", "SPOKEN MANDARIN")):
        rows.append(t.text(heading, 28, y, "mono", 11, SOFT, tracking=2))
        y += 10
        for c in [c for c in stats["courses"] if c["group"] == group]:
            y += 38
            frac = min(1.0, c["logged_h"] / c["hours"]) if c["hours"] else 0.0
            passed = c["passed"]
            rows.append(f'<g transform="translate(28 {y - 23}) scale(0.23)">{H.svg_shapes(H.crest(c["code"], colour_of(stats, c), passed))}</g>')
            rows.append(t.text(c["code"], 68, y, "mono", 12.5, colour_of(stats, c)))
            rows.append(t.text(c["title"], 144, y, "text", 15, INK))
            rows.append(f'<rect x="{bar_x}" y="{y - 9}" width="{bar_w}" height="7" rx="3.5" fill="{TRACK}"/>')
            if frac > 0:
                rows.append(f'<rect x="{bar_x}" y="{y - 9}" width="{max(7, frac * bar_w):.1f}" height="7" rx="3.5" fill="{PASS if passed else NIGHT}"/>')
            rows.append(t.text(f"{g(c['logged_h'])} of {c['hours']} h", bar_x + bar_w + 14, y, "mono", 11.5, SOFT))
            rows.append(t.text("passed" if passed else "no result yet", 932, y, "text", 13, PASS if passed else SOFT, anchor="end"))
        y += 40
    height = y - 12
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 {height}" width="100%" role="img" '
            f'aria-label="Logged hours against planned hours for each course, and whether an outside result exists">'
            f'{t.defs()}<rect width="960" height="{height}" rx="12" fill="{PAPER}"/>{"".join(rows)}</svg>\n')


def activity_svg(stats: dict) -> str:
    t = H.Glyphs("a")
    end = anchor_date(stats)
    start = end - timedelta(days=111)
    st = stats["standing"]
    legend = "".join(f'<rect x="{650 + i * 20}" y="122" width="14" height="14" rx="2" fill="{c}"/>' for i, c in enumerate(HEAT))
    lines = [
        f"{n_of(stats['hours']['active_days'], 'day')} with a logged session",
        f"{n_of(stats['log']['sessions'], 'session')}, {n_of(stats['scores_count'], 'score')}, {n_of(stats['reviews']['count'], 'card review')}",
        f"{n_of(st['kept_weeks'], 'kept week')}; current run {st['kept_run']}, best {st['kept_run_best']}",
    ]
    body = [t.text(f"LOGGED HOURS PER DAY, {start.strftime('%d %b %Y')} TO {end.strftime('%d %b %Y')}".upper(), 28, 30, "mono", 11, SOFT, tracking=2)]
    body.append(heat_cells(stats, 28, 44, 13, 3))
    for i, ln in enumerate(lines):
        body.append(t.text(ln, 330, 64 + i * 22, "text", 14, INK))
    body.append(t.text("Scale: none, under 2 h, 2 to 4 h, 4 to 6 h, over 6 h", 330, 134, "text", 12, SOFT))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 172" width="100%" role="img" '
            f'aria-label="Logged hours per day over the last 16 weeks">{t.defs()}<rect width="960" height="172" rx="12" fill="{PAPER}"/>'
            f'{"".join(body)}{legend}</svg>\n')


def honours_svg(stats: dict) -> str:
    """Every honour as a medal on its ribbon. The metal is gold once the honour is earned."""
    t = H.Glyphs("h")
    hs = by_grandeur(stats["standing"]["honours"])
    body, y = [], 58
    for row, scale, height in ((hs[:4], 1.12, 290), (hs[4:9], 0.9, 190), (hs[9:14], 0.9, 190), (hs[14:], 0.9, 190)):
        step = 904 / len(row)
        for k, hn in enumerate(row):
            w, h = H.MEDAL_SIZE[H.MEDALS[hn["id"]][0]]
            cx = 28 + step * (k + 0.5)
            body.append(f'<g transform="translate({cx - w * scale / 2:.1f} {y}) scale({scale})">{H.svg_shapes(H.medal_shapes(hn["id"], hn["earned"]))}</g>')
            base = y + (height - 38)
            body.append(t.text(hn["name"], cx, base, "display", 15, PAPER if hn["earned"] else MIST, anchor="middle"))
            body.append(t.text(hn["when"] if hn["earned"] else "not yet", cx, base + 16, "text", 11.5, GOLD, anchor="middle"))
        y += height
    height = y + 4
    head = t.text(f"Honours, {stats['standing']['honours_earned']} of {len(hs)}", 28, 36, "display", 20, H.GOLD_LIGHT)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 {height}" width="100%" role="img" '
            f'aria-label="Honours earned: {stats["standing"]["honours_earned"]} of {len(hs)}">{t.defs()}'
            f'<rect width="960" height="{height}" rx="12" fill="{NIGHT}"/>{head}{"".join(body)}</svg>\n')


def by_grandeur(honours: list[dict]) -> list[dict]:
    """The highest honours first; within a class, the order in program.json."""
    rank = {"grand": 0, "order": 1, "distinction": 2, "service": 3}
    return sorted(honours, key=lambda h: rank[H.MEDALS[h["id"]][0]])


# ----------------------------------------------------------------------------- README

def result_cell(c: dict) -> str:
    if c["passed"]:
        links = ", ".join(f"[link {i}]({u})" for i, u in enumerate(c["result"]["proof_urls"], 1))
        return f"Passed {c['result'].get('date', '')} ({links})"
    return "None yet"


def render_readme(stats: dict) -> str:
    p = stats["program"]
    st = stats["standing"]

    def table(group: str) -> str:
        rows = []
        for c in [c for c in stats["courses"] if c["group"] == group]:
            link = f"{c['dir']}/README.md"
            rows.append(
                f"| `{c['code']}` | [{c['title']}]({link}) | {g(c['units'])} | {g(c['logged_h'])} / {c['hours']} | "
                f"{latest_score(c) or 'none'} | {c['examiner']} ({c['tier']}) | {result_cell(c)} |"
            )
        return "\n".join(rows)

    def crest_wall() -> str:
        cells = [
            f'<td align="center" valign="top" width="16%"><a href="{c["dir"]}/README.md"><img src="assets/identity/crests/{c["code"]}.svg" width="84" alt="Crest of {e(c["title"])}" /></a><br /><sub><code>{c["code"]}</code><br />{e(c["title"])}</sub></td>'
            for c in stats["courses"]
        ]
        rows = ["<tr>" + "".join(cells[i:i + 6]) + "</tr>" for i in range(0, len(cells), 6)]
        return "<table>\n" + "\n".join(rows) + "\n</table>"

    ladder = "\n".join(
        f"| {'**' + r['name'] + '**' if r['name'] == st['rank'] else r['name']} | {r['min_xp']:,} | {r['min_results']} |" for r in st["ranks"]
    )
    scale_block = "\n".join(f"- {x}" for x in scale_sentences(stats))
    xp = stats_xp_rules(stats)
    reading_table = "\n".join(
        f"| [`{code}`](reading/{code}/README.md) | {core} | {ref} | {out} | {units} | {g(hours)} | {passed} | {kept} |"
        for code, core, ref, out, units, hours, passed, kept in reading_rows(stats)
    )

    recent = [b for b in stats["recent"]]
    if recent:
        log_rows = "\n".join(
            f"| {b['timestamp_utc'][:10]} | `{b['course']}` | {b.get('kind', 'study')} | {b.get('evidence', 'self_reported').replace('_', '-')} | "
            f"{b['duration_min']:g} min | {b['artifact']} |"
            for b in recent
        )
        log_block = f"| Date | Course | Kind | Recorded as | Length | What |\n| :--- | :--- | :--- | :--- | ---: | :--- |\n{log_rows}"
    else:
        log_block = "No sessions logged yet. The first one starts Quarter 1: see [`00_START_HERE.md`](00_START_HERE.md)."

    handbook = "\n".join(f"- [{title}](handbook/{name}): {desc.lower()}" for name, title, desc in HANDBOOK)
    tiers = "\n".join(f"| **{k}** | {v} |" for k, v in stats["evidence_tiers"].items())

    return f"""<p align="center"><img src="assets/identity/arms.svg" width="96" alt="Arms of {p['name']}: a gold eight-point star on a midnight shield" /></p>

<h1 align="center">{p['name']}</h1>

<h3 align="center">The lecture had nine hundred years. Time's up.</h3>

If the university were invented tonight, nobody would start with a lecture hall. They would start with one curious mind, a machine that never tires of a question, and a list of dares.

This is that list. There are {in_words(len(stats['courses']))}, across computing, platform engineering, mathematics, finance, languages and music. Win one and its star turns gold. The reasons are measured ones, and [the studies are listed with their doubts](00_METHODS.md#the-case-for-learning-this-way). **[Enter the university]({p['site_url']})**, or stay here and read the workings.

**Status on {stats['log']['head_ts'][:10]}:** {state_sentence(stats)}

<sub>{p['disclaimer']}</sub>

[Record]({p['site_url']}record.html) · [Start here](00_START_HERE.md) · [Requirements](00_REQUIREMENTS.md) · [Schedule](00_SCHEDULE.md) · [Methods](00_METHODS.md) · [Honor code and verification](00_VERIFICATION.md) · [Identity, ranks and honours](00_IDENTITY.md) · [Study record](00_STUDY_RECORD.md)

<img src="assets/status/status.svg" width="100%" alt="Standing: {e(standing_sentence(stats))} {e(state_sentence(stats))}" />

## The seal

<img src="assets/status/seal.svg" width="300" align="right" alt="The seal of {p['name']}, drawn from the study record" />

The seal is drawn from the record every time the ledger changes. Nothing on it can be set by hand.

- **Eight points, eight core courses.** A point turns gold when its course has an outside result with a public link. Until then it is an outline.
- **Four small stars, four electives.** Same rule.
- **Four bolts on the inner ring, four platform courses.** Same rule. They are the bedrock the star is fixed to.
- **The centre is the mathematics foundation, and the ring round it is stochastic calculus.** Each turns gold when its course has a result.
- **The crescent is Mandarin.** It is learned by ear alone and turns gold like the rest.
- **The rim is a year.** It carries 364 marks, one per day, ending on the date of the latest log line. A day with a logged session is drawn in full.

Today {stats['results_passed']} of {len(stats['courses'])} lights are lit and {sum(study_days(stats))} of the last 364 days carry a session.

<br clear="right" />

## Courses

{crest_wall()}

Each crest carries the university star above one plain charge. The star in a crest is gold only once that course has its outside result.

<img src="assets/status/courses.svg" width="100%" alt="Logged against planned hours per course" />

One unit is {stats['unit_rule']['hours_per_unit']} hours of workload, on the same scale as an ECTS credit. Units count as earned only when the outside result exists and is linked. Hours are logged by the student and are shown as workload.

### Core program ({g(stats['core']['units'])} units, {stats['core']['hours']:,} hours)

| Code | Course | Units | Hours logged / planned | Latest mock score | Result decided by (tier) | Outside result |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- |
{table('core')}

### Platform track ({g(stats['platform']['units'])} units, {stats['platform']['hours']:,} hours)

Linux, Terraform, Kubernetes, cluster security and networking, and accelerators: five remotely proctored exams and four public projects that are broken on purpose and measured. See the [track page](00_PLATFORM_TRACK.md).

| Code | Course | Units | Hours logged / planned | Latest mock score | Result decided by (tier) | Outside result |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- |
{table('platform')}

### Mathematics foundation ({g(stats['foundation']['units'])} units, {stats['foundation']['hours']:,} hours)

Probability, linear algebra and discrete mathematics in quarters 5 and 6, then stochastic calculus and the Green Book in quarter 10.

| Code | Course | Units | Hours logged / planned | Latest mock score | Result decided by (tier) | Outside result |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- |
{table('foundation')}

### Advanced electives ({g(stats['advanced']['units'])} units, {stats['advanced']['hours']:,} hours)

Scheduled in quarters 6 to 9, after the foundation. See the [schedule](00_SCHEDULE.md).

| Code | Course | Units | Hours logged / planned | Latest mock score | Result decided by (tier) | Outside result |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- |
{table('advanced')}

### Spoken Mandarin ({g(stats['spoken']['units'])} units, {stats['spoken']['hours']:,} hours)

Speaking and listening only, in quarters 7 to 9. No characters are read or written.

| Code | Course | Units | Hours logged / planned | Latest mock score | Result decided by (tier) | Outside result |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- |
{table('spoken')}

## Reading

A source counts as read here only when each of its units has been passed twice with the book closed: once on a test form the public beacon picks, and again on the other form at least {stats['reading']['rule']['retest_gap_days']} days later. A sitting is {stats['reading']['sitting_max']} points, and {stats['reading']['pass_points']} passes. {reading_sentence(stats)}

| Course | Core sources | Reference | Set aside | Units | Hours | Passed | Retained |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
{reading_table}

The sources, units and tests are in [`reading/`](reading/README.md); the order to read them in is [`reading/PLAN.md`](reading/PLAN.md). Self-marked sittings show practice; they are not an outside result.

## How this compares

{scale_block}

The full comparison, with sources, is in [`{stats['scale']['report']}`]({stats['scale']['report']}).

## Rank, XP and honours

**{standing_sentence(stats)}**

Rank and XP are the game layer. They are computed from the ledger by `scripts/gym_telemetry.py` and are not evidence of anything; the evidence is the outside results above. Rank needs both XP and linked outside results, so logging alone cannot carry anyone past Scholar.

| Rank | XP needed | Outside results needed |
| :--- | ---: | ---: |
{ladder}

{xp}

<img src="assets/status/honours.svg" width="100%" alt="Honours earned: {st['honours_earned']} of {len(st['honours'])}" />

<img src="assets/status/activity.svg" width="100%" alt="Logged hours per day over 16 weeks" />

## How to read the evidence

| Tier | Meaning |
| :---: | :--- |
{tiers}

{evidence_note(stats)} That shows the record was written when it says and was not edited afterwards. It does not show that a logged session was spent studying, or that unsupervised work was unaided, which is why hours earn no units here. What this record can and cannot show: [`00_VERIFICATION.md`](00_VERIFICATION.md).

```bash
make verify-external
```

That command re-checks the timestamps, the beacon values, the archives and each outside result against servers the student does not control.

## Latest log entries

{log_block}

## Handbook (PDF)

{handbook}

## Check it yourself

```bash
git clone {p['repo_url']}.git && cd GYM
make audit
```

`make audit` needs only Python 3.11 or later and `openssl`. It runs the tools' tests, verifies the session log, the commitment register and their outside timestamps, checks that every number and image on this page matches `program.json` and the ledger, and prints the full report.

<sub>Generated by <code>scripts/build_dashboard.py</code> from <code>program.json</code> and <code>ledger/</code>. Latest log hash <code>{stats['log']['head_hash'][:16]}</code>. Typefaces: Fraunces, Source Serif 4 and JetBrains Mono, under the SIL Open Font License.</sub>
"""


def stats_xp_rules(stats: dict) -> str:
    from gym_tracker import load_program
    x = load_program()["standing"]["xp"]
    ph = x["per_hour"]
    return (f"XP per logged hour: {ph['traced']} traced, {ph['timed']} timed, {ph['self_reported']} self-reported. "
            f"{x['per_card_review']} per card review, {x['per_timed_mock']} per timed mock, {x['per_note']} per published note, "
            f"{x['per_unit_earned']} per unit earned from an outside result. "
            f"{x['per_unit_passed']} per reading unit passed closed-book, {x['per_unit_retained']} more when it is passed again on the other form, "
            f"{x['per_mixed_set']} per mixed set passed. {x['reading_rule']} {x['over_cap']}")


def reading_sentence(stats: dict) -> str:
    r = stats["reading"]
    bank = ("The problem bank's hash is on the commitment register." if r["bank_registered"]
            else "The problem bank's hash is not on the commitment register yet, so sittings earn no XP until `make syllabus` is run.")
    return (f"{r['core']} of the {r['sources']} listed sources are core reading, split into {r['units']} units of {r['hours']:,g} hours in all. "
            f"{n_of(r['passed'], 'unit')} passed closed-book, {r['retained']} passed again on the other form at least {r['rule']['retest_gap_days']} days later, "
            f"{r['due']} due for that second sitting. {bank}")


def reading_rows(stats: dict) -> list[tuple]:
    rows = []
    for c in stats["courses"]:
        r = stats["reading"]["courses"].get(c["code"])
        if r:
            rows.append((c["code"], r["core"], r["reference"], r["out"], r["units"], r["hours"], r["passed"], r["retained"]))
    return rows


# ----------------------------------------------------------------------------- site: the front page

# The front page is the brand and nothing else: what the university believes, the dares and the star
# they light. Every table, rule and hash lives on record.html. A dare names the craft, never a certificate, and must not contradict the
# course's pass bar in program.json, which the record page prints in full.
DARES = {
    "ALG-601": "Sit down with a problem you have never seen. Get up with the answer.",
    "SYS-601": "Keep a service alive for ninety days. Attack it every week.",
    "CLD-502": "Build on other people's computers as if every one of them will fail.",
    "GER-402": "Dream in a second language. Never finish learning it.",
    "DBS-701": "Build a database. Pull the plug. Lose nothing.",
    "FIN-501": "A blank sheet, a running clock. Make it balance.",
    "MUS-101": "One piano, one take. The wrong notes stay in.",
    "FIN-502": "Know what a thing is worth before anyone tells you the price.",
    "MTH-501": "Learn to reason about luck without needing any.",
    "STO-601": "Follow a path no one can predict. Name its price.",
    "PLT-501": "Raise a platform from code. Wreck it five times. Time the recovery.",
    "LNX-601": "Hunt down the slowest request in ten thousand.",
    "SEC-701": "Burgle your own cluster eight ways. Get caught every time.",
    "ACC-801": "Write a GPU kernel by hand. Push it at the limits of the chip.",
    "SIL-701": "Open the black box. Write the kernel, the compiler and the network.",
    "THY-801": "Prove you know a secret without giving it away.",
    "QNT-801": "Enter a public competition. Beat four strangers in every five.",
    "MAN-401": "Talk your way through a city whose signs you can't read.",
    "RES-901": "Publish a paper. Defend whatever chance picks from it.",
}
HOUSES = (
    ("core", "The eight points", "The star itself."),
    ("platform", "The bedrock", "What the star is bolted to."),
    ("foundation", "The centre", "Every point runs through it."),
    ("advanced", "The four small stars", "Far out, and last to be reached."),
    ("spoken", "The moon", "It keeps its own time."),
)
LECTURE_STUDY = "https://doi.org/10.1073/pnas.1319030111"  # Freeman et al., PNAS 2014: 225 studies, 1.5 times as likely to fail
# The studies quoted on the front page. Each one is listed, with its limits, in 00_METHODS.md.
FEELING_STUDY = "https://doi.org/10.1073/pnas.1821936116"  # Deslauriers et al., PNAS 2019: 149 students, tests +0.46 SD, feeling of learning -0.56 SD
TUTOR_STUDY = "https://doi.org/10.1038/s41598-025-97652-6"  # Kestin et al., Scientific Reports 2025: 194 students, median gain over double, 49 minutes against 60
CRUTCH_STUDY = "https://doi.org/10.1073/pnas.2422633122"  # Bastani et al., PNAS 2025: nearly 1,000 pupils, exam 17% lower after a plain chatbot
ATTEMPT_STUDY = "https://doi.org/10.3102/00346543211019105"  # Sinha and Kapur, 2021: 53 studies, g = 0.36 for a problem before the teaching
MIXED_STUDY = "https://doi.org/10.1037/edu0000367"  # Rohrer et al., 2020: 54 classes, 61% against 38% a month later
RECALL_STUDY = "https://doi.org/10.1111/j.1467-9280.2006.01693.x"  # Roediger and Karpicke, 2006, experiment 2: 61% against 40% after a week
SETBACK_STUDY = "https://doi.org/10.1038/s41467-019-12189-3"  # Wang, Jones and Wang, 2019: hit papers 16.1% against 13.3%


def in_words(n: int) -> str:
    """Small counts read better spelled out; anything else stays a figure."""
    words = ("no one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty").split()
    return words[n] if 0 <= n < len(words) else str(n)


def star_chart(stats: dict) -> str:
    """The front-page star and its moon: one piece per course, each a link to its dare.

    Every piece has a dark outline and a gold layer. The gold stays only where the course has its outside result.
    """
    c = 300
    by = {k: [x for x in stats["courses"] if x["group"] == k] for k, _, _ in HOUSES}
    out = [f'<g class="chart" aria-hidden="true">{H.svg_shapes([H.circle(c, c, r, stroke=GOLD, sw=w, op=o) for r, w, o in ((292, 1, .7), (268, .8, .45), (129, .6, .3), (60, .6, .3))])}']
    days = study_days(stats)
    out.append(H.svg_shapes([H.line([H.polar(c, c, 274 if i % 7 else 270, i * 360 / 364), H.polar(c, c, 286, i * 360 / 364)], GOLD, 1.8 if on else 0.7, op=1 if on else 0.35) for i, on in enumerate(days)]) + "</g>")

    def piece(course: dict, dark: list, gold: list, order: int, hit: str = "") -> str:
        cls = "piece lit" if course["passed"] else "piece"
        return (f'<a class="{cls}" href="#{course["code"]}" style="--i:{order}" data-dare="{e(DARES[course["code"]])}" data-title="{e(course["title"])}" '
                f'aria-label="{e(course["title"])}: {"lit" if course["passed"] else "still dark"}">{hit}{H.svg_shapes(dark)}<g class="gold">{H.svg_shapes(gold)}</g></a>')

    def disc(x: float, y: float) -> str:
        return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="27" fill="transparent"/>'

    for i in range(8):
        tip, a, b = H.polar(c, c, 250 if i % 2 == 0 else 140, i * 45), H.polar(c, c, 62, i * 45 - 22.5), H.polar(c, c, 62, i * 45 + 22.5)
        out.append(piece(by["core"][H.POINT_ORDER[i]], [H.poly([(c, c), a, tip, b], fill="#18264A", stroke=GOLD, sw=1.5)],
                         [H.poly([(c, c), a, tip], fill=H.GOLD_LIGHT), H.poly([(c, c), tip, b], fill=H.GOLD_DARK)], i))
    for j, course in enumerate(by["advanced"]):
        x, y = H.polar(c, c, 188, 45 + 90 * j)
        out.append(piece(course, H.sparkle(x, y, 22, lit=False, sw=1.5), H.sparkle(x, y, 22), 13 + j, disc(x, y)))
    for j, course in enumerate(by["platform"]):
        x, y = H.polar(c, c, 243, 45 + 90 * j)
        out.append(piece(course, H.bolt(x, y, 13, 45 + 90 * j, lit=False), H.bolt(x, y, 13, 45 + 90 * j), 9 + j, disc(x, y)))
    base, ring = by["foundation"]
    out.append(piece(ring, H.halo(c, c, 43, 7, lit=False), H.halo(c, c, 43, 7), 18, f'<circle cx="{c}" cy="{c}" r="43" fill="none" stroke="transparent" stroke-width="22" pointer-events="stroke"/>'))
    out.append(piece(base, H.hub(c, c, 25, lit=False), H.hub(c, c, 25), 8, disc(c, c)))
    x, y = H.polar(c, c, 205, 22.5)
    out.append(piece(by["spoken"][0], H.moon(x, y, 22, -25, lit=False), H.moon(x, y, 22, -25), 17, disc(x, y)))
    return (f'<svg id="star" viewBox="0 0 600 600" role="group" aria-label="The star of the university: {stats["results_passed"]} of {len(stats["courses"])} lights lit">{"".join(out)}</svg>')


def tonight(stats: dict) -> tuple[str, str]:
    """The seal's caption, true for whatever the ledger says."""
    lit, total = stats["results_passed"], len(stats["courses"])
    if lit == 0:
        return "Tonight it is dark.", "That's how you know you're early."
    if lit == total:
        return "All of it, lit.", "Every light was won, and every one can be checked."
    return f"{in_words(lit).capitalize()} lit. {in_words(total - lit).capitalize()} to go.", "Every gold piece was won, and can be checked."


HOME_CSS = """
@font-face { font-family: 'Fraunces'; src: url('fonts/Fraunces72pt-Regular.ttf') format('truetype'); font-weight: 400; font-display: swap; }
@font-face { font-family: 'Fraunces'; src: url('fonts/Fraunces72pt-Italic.ttf') format('truetype'); font-weight: 400; font-style: italic; font-display: swap; }
@font-face { font-family: 'Source Serif 4'; src: url('fonts/SourceSerif4-Regular.otf.woff2') format('woff2'); font-weight: 400; font-display: swap; }
:root { color-scheme: dark; --night:#101B33; --deep:#0B1427; --gold:#C9A227; --light:#E6CB6A; --paper:#F5F0E6; --mist:#B9C2D6; --line:#2A3A60;
  --display:'Fraunces', Georgia, 'Times New Roman', serif; --text:'Source Serif 4', Georgia, 'Times New Roman', serif; }
* { box-sizing: border-box; }
html { -webkit-text-size-adjust: 100%; scroll-behavior: smooth; }
body { margin: 0; background: var(--night); color: var(--paper); font: 19px/1.55 var(--text); overflow-x: clip; }
a { color: inherit; text-underline-offset: 4px; }
a:focus-visible { outline: 2px solid var(--light); outline-offset: 5px; }
h1, h2, h3, p { margin: 0; }
h1, h2, h3, .dare, .stat { font-family: var(--display); font-weight: 400; text-wrap: balance; }
.wrap { width: min(1240px, 100% - 64px); margin-inline: auto; }
.top { display: flex; align-items: center; gap: 14px; padding: 26px 0; font-family: var(--display); font-size: 20px; }
.top .home { display: flex; align-items: center; gap: 14px; text-decoration: none; margin-right: auto; }
.top nav { display: flex; gap: 28px; font: 17px var(--text); color: var(--mist); }
.top nav a { text-decoration: none; }
.top nav a:hover { color: var(--light); }
.hero { display: grid; grid-template-columns: 1fr minmax(0, 620px); gap: 24px; align-items: center; min-height: calc(100svh - 92px); padding-bottom: 48px; }
.hero h1 { font-size: clamp(50px, 6.7vw, 104px); line-height: .98; letter-spacing: -.022em; }
.hero h1 span { display: block; margin-top: .28em; color: var(--light); }
#star { width: 100%; height: auto; display: block; overflow: visible; }
.told { min-height: 5.6em; text-align: center; margin-top: 18px; }
.told b { display: block; font: 400 25px/1.25 var(--display); text-wrap: balance; }
.told i { display: block; font-style: normal; color: var(--mist); font-size: 17px; margin-top: 4px; }
.piece { outline-offset: 0; cursor: pointer; }
.piece .gold { opacity: 0; transition: opacity .35s ease; }
.piece.lit .gold, .piece:hover .gold, .piece:focus-visible .gold { opacity: 1; }
@media (prefers-reduced-motion: no-preference) {
  .piece .gold { animation: promise 3.4s calc(.3s + var(--i) * .11s) ease-in-out backwards; }
  .piece.lit .gold { animation-name: kept; }
  @keyframes promise { 0% { opacity: 0; } 18%, 62% { opacity: 1; } 100% { opacity: 0; } }
  @keyframes kept { 0% { opacity: 0; } 22%, 100% { opacity: 1; } }
}
@media (prefers-reduced-motion: reduce) { html { scroll-behavior: auto; } .piece .gold, .medal, .medal .struck { transition: none; } .ribbons li:hover .medal { transform: none; } }
.creed { padding: 130px 0 150px; display: grid; grid-template-columns: 1.25fr 1fr; gap: 72px; align-items: end; }
.creed h2 { font-size: clamp(38px, 4.9vw, 74px); line-height: 1.04; letter-spacing: -.015em; }
.creed p { font-size: 22px; line-height: 1.5; color: var(--mist); max-width: 34ch; }
.creed p + p { margin-top: 1em; color: var(--paper); }
.old { background: var(--gold); color: var(--night); padding: 84px 0 88px; }
.old .stat { font-size: clamp(42px, 7.7vw, 118px); line-height: 1; letter-spacing: -.024em; }
.old p { margin: 40px 0 0 auto; font-size: 19px; max-width: 54ch; }
.old p + p { margin-top: 1.2em; }
.machine { background: var(--deep); padding: 130px 0 136px; }
.machine h2 { font-size: clamp(36px, 4.9vw, 74px); line-height: 1.06; letter-spacing: -.015em; max-width: 19em; }
.machine .two { display: grid; grid-template-columns: 1fr 1fr; gap: 72px; margin: 60px 0 64px; }
.machine .two p { color: var(--mist); font-size: 20px; max-width: 44ch; }
.machine .rule { font: 400 clamp(26px, 2.7vw, 38px)/1.2 var(--display); color: var(--light); }
.ways { padding: 140px 0 60px; }
.ways div { display: grid; grid-template-columns: 1.25fr 1fr; gap: 14px 72px; align-items: baseline; padding: 34px 0; border-bottom: 1px solid var(--line); }
.ways div:last-of-type { border: 0; }
.ways h2 { font-size: clamp(32px, 3.9vw, 56px); line-height: 1.08; letter-spacing: -.012em; }
.ways p { color: var(--paper); font-size: 20px; max-width: 36ch; }
.ways .proof { grid-column: 2; color: var(--mist); font-size: 17px; max-width: 46ch; }
.ways .case { margin-top: 26px; color: var(--light); }
.dares { padding: 90px 0 130px; }
.dares > h2 { font-size: clamp(50px, 7.6vw, 118px); line-height: 1; letter-spacing: -.022em; }
.house { display: flex; flex-wrap: wrap; align-items: baseline; gap: 4px 18px; margin: 84px 0 10px; padding-bottom: 14px; border-bottom: 1px solid var(--gold); }
.house h3 { font-size: 27px; color: var(--light); }
.house p { color: var(--mist); font-size: 18px; }
.set { display: grid; grid-template-columns: repeat(2, 1fr); gap: 0 56px; }
.course { display: grid; grid-template-columns: 104px 1fr; gap: 26px; align-items: center; padding: 28px 0; text-decoration: none; scroll-margin-top: 24px; }
.course svg { width: 104px; height: auto; display: block; transition: transform .25s ease; }
.course:hover svg { transform: translateY(-4px) rotate(-2deg); }
.course .dare { display: block; font-size: 27px; line-height: 1.17; text-wrap: balance; }
.course .name { display: block; color: var(--mist); font-size: 16.5px; line-height: 1.35; margin-top: 8px; }
.course:hover .name { text-decoration: underline; }
.course:target .dare { color: var(--light); }
.climb { background: var(--deep); padding: 130px 0; }
.climb .grid { display: grid; grid-template-columns: minmax(0, 500px) 1fr; gap: 88px; align-items: center; }
.climb .seal svg { width: 100%; height: auto; display: block; }
.climb h2 { font-size: clamp(42px, 5.2vw, 78px); line-height: 1.02; letter-spacing: -.018em; }
.climb .sub { font-size: 23px; color: var(--mist); margin-top: 12px; }
.ladder { list-style: none; padding: 0; margin: 46px 0 0; }
.ladder li { display: flex; align-items: center; justify-content: space-between; gap: 20px; padding: 11px 0; border-top: 1px solid var(--line); font: 24px/1.2 var(--display); color: var(--mist); }
.ladder li.here { color: var(--light); }
.ladder svg { flex: none; }
.climb .hint { color: var(--mist); margin-top: 24px; max-width: 46ch; }
.ribbons { margin-top: 120px; }
.ribbons h3 { font-size: clamp(34px, 4.2vw, 60px); line-height: 1.08; letter-spacing: -.015em; }
.ribbons ul { list-style: none; padding: 0; margin: 64px 0 0; display: flex; flex-wrap: wrap; justify-content: center; gap: 48px 0; }
.ribbons li { width: 20%; text-align: center; font: 19px/1.25 var(--display); color: var(--mist); text-wrap: balance; padding: 0 10px; }
.ribbons .front li { width: 30%; font-size: 24px; color: var(--paper); } .ribbons .grand li { width: 100%; font-size: 34px; color: var(--light); }
.ribbons li.won { color: var(--light); }
.medal { display: grid; width: 118px; margin: 0 auto 14px; transition: transform .3s ease; transform-origin: 50% 0; }
.medal.order { width: 186px; } .medal.grand { width: 312px; margin-bottom: 20px; }
.medal svg { grid-area: 1 / 1; width: 100%; height: auto; display: block; }
.medal .struck { opacity: 0; transition: opacity .35s ease; }
.ribbons li:hover .struck { opacity: 1; } .ribbons li:hover .medal { transform: rotate(-3deg); }
.end { padding: 160px 0 130px; text-align: center; }
.end h2 { font-size: clamp(50px, 8vw, 124px); line-height: 1; letter-spacing: -.024em; }
.end p { font-size: 23px; color: var(--mist); max-width: 40ch; margin: 28px auto 0; text-wrap: balance; }
.doors { display: flex; flex-wrap: wrap; justify-content: center; gap: 14px; margin-top: 44px; }
.doors a { font: 20px var(--display); text-decoration: none; padding: 13px 26px; border: 1px solid var(--gold); color: var(--light); }
.doors a:first-child { background: var(--gold); color: var(--night); }
.doors a:hover { background: var(--light); color: var(--night); }
.motto { font: italic 27px var(--display); color: var(--gold); text-align: center; padding-bottom: 64px; }
footer { border-top: 1px solid var(--line); padding: 28px 0 44px; color: var(--mist); font-size: 15.5px; }
footer p { max-width: 92ch; }
@media (max-width: 960px) {
  .wrap { width: min(680px, 100% - 44px); }
  .hero { grid-template-columns: 1fr; min-height: 0; padding: 26px 0 40px; gap: 34px; }
  .hero h1 { font-size: clamp(50px, 14.2vw, 96px); }
  .creed, .ways div, .climb .grid { grid-template-columns: 1fr; gap: 26px; }
  .machine { padding: 78px 0 84px; } .machine .two { grid-template-columns: 1fr; gap: 26px; margin: 36px 0 40px; } .ways .proof { grid-column: 1; }
  .creed { padding: 84px 0 92px; } .ways { padding: 78px 0 20px; } .ways div { gap: 10px; padding: 28px 0; }
  .dares { padding: 70px 0 80px; } .house { margin-top: 58px; } .set { grid-template-columns: 1fr; }
  .climb { padding: 84px 0; } .climb .grid { gap: 48px; } .ribbons { margin-top: 84px; } .ribbons li { width: 33.33%; } .ribbons .front li { width: 33.33%; } .ribbons .grand li { width: 100%; } .end { padding: 110px 0 90px; }
}
@media (max-width: 520px) {
  .top { font-size: 17px; gap: 10px; } .top .home { gap: 10px; } .top nav { font-size: 16px; } .top nav a:first-child { display: none; }
  .course { grid-template-columns: 76px 1fr; gap: 18px; padding: 20px 0; } .course svg { width: 76px; } .course .dare { font-size: 23px; }
  .told b { font-size: 22px; } .ladder li { font-size: 21px; } .ribbons ul { margin-top: 44px; gap: 34px 0; } .ribbons li { font-size: 16px; padding: 0 5px; } .ribbons .front li { font-size: 17px; } .ribbons .grand li { font-size: 25px; } .medal { width: 92px; } .medal.order { width: 112px; } .medal.grand { width: 232px; }
}
"""


def render_home(stats: dict) -> str:
    p, st = stats["program"], stats["standing"]
    blob = p["repo_url"] + "/blob/main/"
    total = in_words(len(stats["courses"]))

    def course(c: dict) -> str:
        return (f'<a class="course" id="{e(c["code"])}" href="{blob}{e(c["dir"])}/README.md">{H.crest_svg(c["code"], c["title"], colour_of(stats, c), c["passed"]).strip()}'
                f'<span><span class="dare">{e(DARES[c["code"]])}</span><span class="name">{e(c["title"])}{", won" if c["passed"] else ""}</span></span></a>')

    houses = "".join(
        f'<div class="house"><h3>{name}</h3><p>{line}</p></div><div class="set">{"".join(course(c) for c in stats["courses"] if c["group"] == group)}</div>'
        for group, name, line in HOUSES)
    ladder = "".join(
        f'<li{" class=here" if r["name"] == st["rank"] else ""}>{e(r["name"])}{H.svg_doc(H.pips_shapes(r["pips"], y=11, step=24, r=9), 116, 22, str(r["pips"]) + " of 5 rank stars", size=116).strip()}</li>'
        for r in reversed(st["ranks"]))
    def medal(hn: dict) -> str:
        gold = H.medal_svg(hn["id"], True, "Earned" if hn["earned"] else "").strip()
        dark = "" if hn["earned"] else H.medal_svg(hn["id"], False, "Not yet earned").strip()
        gold = gold if hn["earned"] else gold.replace("<svg ", '<svg class="struck" ', 1).replace('role="img" aria-label=""', 'aria-hidden="true"', 1)
        return f'<li{" class=won" if hn["earned"] else ""} title="{e(hn["for"])}"><span class="medal {H.MEDALS[hn["id"]][0]}">{dark}{gold}</span>{e(hn["name"])}</li>'

    medals = [medal(hn) for hn in by_grandeur(st["honours"])]
    # the Grand Order stands alone, the three orders behind it, then everyone else
    grand, orders, ranks_behind = medals[0], "".join(medals[1:4]), "".join(medals[4:])
    state, wink = tonight(stats)
    prompt, under = f"{total.capitalize()} lights.", "Touch one."
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(p['name'])}</title>
<meta name="description" content="The lecture had nine hundred years. Time's up.">
<meta name="theme-color" content="{NIGHT}">
<meta property="og:title" content="{e(p['name'])}">
<meta property="og:description" content="The lecture had nine hundred years. Time's up.">
<meta property="og:url" content="{e(p['site_url'])}">
<link rel="icon" type="image/svg+xml" href="arms.svg">
<style>{HOME_CSS}</style>
</head>
<body>
<header class="wrap top">
  <a class="home" href="#top" id="top">{H.arms_svg(38, p['name']).strip()}{e(p['name'])}</a>
  <nav><a href="#dares">The dares</a><a href="record.html">The record</a></nav>
</header>
<main>
<section class="wrap hero">
  <h1>The lecture had nine hundred years.<span>Time’s up.</span></h1>
  <div>
    {star_chart(stats)}
    <p class="told" id="told"><b>{prompt}</b><i>{under}</i></p>
  </div>
</section>
<section class="wrap creed">
  <h2>If the university were invented tonight, nobody would start with a lecture hall.</h2>
  <div>
    <p>They would start with one curious mind, and a machine that has read nearly everything and never tires of a question.</p>
    <p>They would tear up the timetable and write a list of dares.</p>
  </div>
</section>
<section class="old"><div class="wrap">
  <h2 class="stat">Lectured students were one and a half times as likely to fail.</h2>
  <p>The others were in rooms where they had to do something. It comes from the largest review of its day: 225 studies of undergraduate science, engineering and mathematics, 67 of which counted the failures. <a href="{LECTURE_STUDY}">Freeman and colleagues, 2014</a>.</p>
  <p>The lecture hides it well. At Harvard, students learned less from a polished lecture than from solving the problems themselves, and felt they had learned more. <a href="{FEELING_STUDY}">Deslauriers and colleagues, 2019</a>.</p>
</div></section>
<section class="machine"><div class="wrap">
  <h2>The right machine doubled the learning. The wrong one left students worse off than none.</h2>
  <div class="two">
    <p>Harvard physics students took one lesson in a lively, hands-on class and another from a carefully built AI tutor. With the tutor, the typical student gained more than twice as much, in less time. <a href="{TUTOR_STUDY}">Kestin and colleagues, 2025</a>.</p>
    <p>In a Turkish high school, pupils practised mathematics with an ordinary chatbot. Then it was taken away. They scored 17% lower on the exam than classmates who never had it. <a href="{CRUTCH_STUDY}">Bastani and colleagues, 2025</a>.</p>
  </div>
  <p class="rule">So here you try first. The machine speaks second.</p>
</div></section>
<section class="wrap ways">
  <div><h2>Build it, then break it.</h2><p>You find out what you understand at about the moment it catches fire.</p><p class="proof">Across 53 studies, students who wrestled with a problem before the lesson tended to beat those who had the lesson first. <a href="{ATTEMPT_STUDY}">Sinha and Kapur, 2021</a>.</p></div>
  <div><h2>Let chance ask the questions.</h2><p>The camera is running. A public lottery draws the topic. Begin.</p><p class="proof">In 54 classrooms, pupils who practised topics shuffled together scored 61% on a surprise test a month later. One topic at a time: 38%. <a href="{MIXED_STUDY}">Rohrer and colleagues, 2020</a>.</p></div>
  <div><h2>Forget it, then win it back.</h2><p>Every chapter returns a week later with new questions and the book shut.</p><p class="proof">One group read a passage fourteen times. Another read it three or four times, then kept recalling it from memory. A week later the second group remembered half as much again. <a href="{RECALL_STUDY}">Roediger and Karpicke, 2006</a>.</p></div>
  <div><h2>Keep the defeats.</h2><p>They stay on the record for good. Gold looks better beside them.</p><p class="proof">Young scientists who just missed a major grant, and stayed in the game, went on to write hit papers more often than those who just won one. <a href="{SETBACK_STUDY}">Wang, Jones and Wang, 2019</a>.</p></div>
  <div><h2>Pass the exams, then outgrow them.</h2><p>A certificate marks a day. The craft asks for the rest of your life.</p></div>
  <p class="case"><a href="handbook/04_methods_and_verification.pdf">Read the whole case, doubts included</a></p>
</section>
<section class="wrap dares" id="dares">
  <h2>{total.capitalize()} dares.</h2>
  {houses}
</section>
<section class="climb"><div class="wrap">
  <div class="grid">
    <div class="seal">{living_seal(stats).strip()}</div>
    <div>
      <h2>{e(state)}</h2>
      <p class="sub">{e(wink)}</p>
      <ol class="ladder" reversed>{ladder}</ol>
      <p class="hint">Hard work alone will make you a Scholar. To climb past that, you have to win something.</p>
    </div>
  </div>
  <div class="ribbons"><h3>And ribbons, because glory should be worn.</h3><ul class="front grand">{grand}</ul><ul class="front">{orders}</ul><ul>{ranks_behind}</ul></div>
</div></section>
<section class="wrap end">
  <h2>Admissions are closed.</h2>
  <p>There was one seat, and it is taken. The walls are glass, though. Stay and watch.</p>
  <div class="doors"><a href="record.html">Open the record</a><a href="handbook/01_program_guide.pdf">Read the handbook</a></div>
</section>
<p class="motto" lang="de">{e(p['motto'])}</p>
</main>
<footer><div class="wrap"><p>{e(p['disclaimer'])}</p></div></footer>
<script>
const told = document.getElementById('told'), [dare, name] = told.children, rest = [dare.textContent, name.textContent];
const say = (a, b) => {{ dare.textContent = a; name.textContent = b; }};
document.querySelectorAll('.piece').forEach(a => {{
  const on = () => say(a.dataset.dare, a.dataset.title), off = () => say(...rest);
  a.addEventListener('pointerenter', on); a.addEventListener('pointerleave', off);
  a.addEventListener('focus', on); a.addEventListener('blur', off);
}});
</script>
</body>
</html>
"""


# ----------------------------------------------------------------------------- site: the record

TIER_LINES = {
    "A1": "A test centre, a proctor and a government ID. The strongest proof here.",
    "A1R": "An outside proctor watching by webcam, ID held up to the camera. The room is the student's own, so a recorded defence is required as well.",
    "A2": "A public contest rating. It belongs to an account and cannot show whose hands were on the keyboard, so it needs a recorded defence too.",
    "B": "Work that anyone can run, watch or read, then defended on camera on material drawn by a public lottery. The pass mark is published first.",
    "C": "The student's own log of hours, notes and practice scores. It measures work and proves no result.",
}
BOOK_LINES = {
    "01_program_guide.pdf": "The whole plan: courses, units, calendar and house rules",
    "02_study_record.pdf": "A record sheet to print, fill in and keep",
    "03_assessment_guide.pdf": "Assessment weeks, mock exams and how a defence is marked",
    "04_methods_and_verification.pdf": "How to study, with sources, and what a log can honestly show",
    "05_advanced_courses.pdf": "The platform track, the mathematics and the four electives",
    "06_problem_sets.pdf": "Closed-book questions for every reading unit",
    "07_answer_keys.pdf": "Marking keys for both forms of every test",
}


def site_kept(stats: dict) -> str:
    st = stats["standing"]
    head = (f"{n_of(st['kept_weeks'], 'kept week')} so far. The present run is {st['kept_run']} and the best is {st['kept_run_best']}." if st["kept_weeks"]
            else "No kept weeks yet.")
    return f"{head} A kept week has at least five days of study and no more than {stats['caps']['weekly_hours_cap']} hours."


def site_state(stats: dict) -> str:
    if stats["log"]["sessions"] == 0:
        return "Nothing won yet. Nothing hidden either."
    return (f"{g(stats['units_earned'])} of {g(stats['units_total'])} units earned, on the strength of "
            f"{n_of(stats['results_passed'], 'outside result')} and {g(stats['hours']['total'])} hours logged.")


def site_reading(stats: dict) -> str:
    r = stats["reading"]
    done = ("None has been sat yet." if not r["passed"] else
            f"So far {n_of(r['passed'], 'unit')} passed once and {r['retained']} passed again, with {r['due']} due for the second sitting.")
    return (f"The shelves hold {r['sources']} sources. The {r['core']} that matter most are divided into {r['units']} units, "
            f"about {r['hours']:,.0f} hours of reading. {done}")

CSS = """
@font-face { font-family: 'Fraunces'; src: url('fonts/Fraunces72pt-Regular.ttf') format('truetype'); font-weight: 400; font-display: swap; }
@font-face { font-family: 'Fraunces'; src: url('fonts/Fraunces72pt-SemiBold.ttf') format('truetype'); font-weight: 600; font-display: swap; }
@font-face { font-family: 'Fraunces'; src: url('fonts/Fraunces72pt-Italic.ttf') format('truetype'); font-weight: 400; font-style: italic; font-display: swap; }
@font-face { font-family: 'Source Serif 4'; src: url('fonts/SourceSerif4-Regular.otf.woff2') format('woff2'); font-weight: 400; font-display: swap; }
@font-face { font-family: 'Source Serif 4'; src: url('fonts/SourceSerif4-It.otf.woff2') format('woff2'); font-weight: 400; font-style: italic; font-display: swap; }
@font-face { font-family: 'Source Serif 4'; src: url('fonts/SourceSerif4-Semibold.otf.woff2') format('woff2'); font-weight: 600; font-display: swap; }
@font-face { font-family: 'JetBrains Mono'; src: url('fonts/JetBrainsMono-Regular.woff2') format('woff2'); font-weight: 400; font-display: swap; }
@font-face { font-family: 'JetBrains Mono'; src: url('fonts/JetBrainsMono-Medium.woff2') format('woff2'); font-weight: 500; font-display: swap; }
:root { --ink:#14110F; --soft:#5E574E; --rule:#D8CFBE; --track:#E4DCCB; --link:#1F4B8F; --gold:#C9A227; --pass:#1E6B4E; --paper:#FBF8F1; --wash:#F3EDE0; --night:#101B33; --mist:#B9C2D6;
  --display: 'Fraunces', Georgia, 'Times New Roman', serif; --text: 'Source Serif 4', Georgia, 'Times New Roman', serif; --mono: 'JetBrains Mono', ui-monospace, Consolas, monospace; }
@media (prefers-color-scheme: dark) {
  :root { --ink:#EDE8DC; --soft:#A9A294; --rule:#2B3550; --track:#1C2742; --link:#9DB7EE; --pass:#6FC59F; --paper:#0A1020; --wash:#111A30; }
}
* { box-sizing: border-box; }
html { -webkit-text-size-adjust: 100%; }
body { margin: 0; background: var(--paper); color: var(--ink); font: 17px/1.6 var(--text); }
.page { max-width: 1080px; margin: 0 auto; padding: 0 24px 96px; }
h1, h2, h3 { font-family: var(--display); font-weight: 400; }
.chip, button, input, .code { font-family: var(--mono); }
.num { font-variant-numeric: tabular-nums; }
a { color: var(--link); text-underline-offset: 3px; }
a:focus-visible, input:focus-visible { outline: 2px solid var(--gold); outline-offset: 2px; }
.mast { background: var(--night); color: #F5F0E6; border-bottom: 3px solid var(--gold); }
.mast .inner { max-width: 1080px; margin: 0 auto; padding: 26px 24px 44px; }
.mast .home { display: inline-flex; align-items: center; gap: 14px; color: inherit; text-decoration: none; font: 20px var(--display); }
.mast svg { flex: none; }
.mast h1 { font-size: clamp(52px, 8vw, 96px); line-height: 1; margin: 52px 0 14px; letter-spacing: -0.02em; }
.lede { max-width: 62ch; margin: 0; color: var(--mist); font-size: 21px; line-height: 1.5; }
.asof { color: var(--soft); font-size: 15px; margin: 0 0 8px; }
nav { margin: 22px 0 0; font-size: 16px; display: flex; flex-wrap: wrap; gap: 8px 22px; }
h2 { font-size: 27px; margin: 68px 0 6px; padding-top: 20px; border-top: 1px solid var(--rule); }
h2 + p { margin-top: 0; max-width: 66ch; font-size: 18px; }
h3 { font-size: 20px; margin: 34px 0 4px; }
.aside { max-width: 66ch; margin: 4px 0 12px; }
details { max-width: 76ch; margin: 12px 0; font-size: 15px; color: var(--soft); }
summary { cursor: pointer; color: var(--link); }
summary:focus-visible { outline: 2px solid var(--gold); outline-offset: 2px; }
details p { margin: 6px 0 0; }
td details { margin: 3px 0 0; font-size: 14px; line-height: 1.45; }
.honours { display: grid; grid-template-columns: repeat(auto-fill, minmax(290px, 1fr)); gap: 4px 28px; margin-top: 14px; }
.honour { display: flex; gap: 12px; align-items: center; padding: 10px 0; border-bottom: 1px solid var(--rule); }
.honour svg { flex: none; }
.honour b { font-family: var(--display); font-weight: 400; font-size: 16.5px; display: block; line-height: 1.2; }
.honour.off b { color: var(--soft); }
.scroll { overflow-x: auto; }
table { border-collapse: collapse; width: 100%; font-size: 15.5px; }
th { text-align: left; font-weight: 400; color: var(--soft); font-size: 14px; padding: 8px 12px 8px 0; border-bottom: 1px solid var(--rule); white-space: nowrap; }
td { padding: 10px 12px 10px 0; border-bottom: 1px solid var(--rule); vertical-align: top; }
td.num, th.num { text-align: right; padding-right: 20px; white-space: nowrap; }
td.code { font-size: 13.5px; white-space: nowrap; }
tr.here td { background: var(--wash); }
.bar { width: 140px; height: 6px; background: var(--track); border-radius: 3px; margin-top: 9px; }
.bar i { display: block; height: 100%; background: var(--night); border-radius: 3px; }
@media (prefers-color-scheme: dark) { .bar i { background: var(--mist); } .code[style] { filter: brightness(1.8); } }
.bar.done i { background: var(--pass); }
.small { display: block; color: var(--soft); font-size: 13.5px; line-height: 1.4; margin-top: 2px; }
.chip { font-size: 12px; color: var(--soft); white-space: nowrap; }
.chip.pass { color: var(--pass); }
.facts { display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 0 32px; margin: 12px 0 0; }
.facts div { border-bottom: 1px solid var(--rule); padding: 14px 0; }
.facts .label { color: var(--soft); font-size: 15px; display: block; }
.facts .value { font-family: var(--display); font-size: 28px; display: block; margin: 2px 0; }
.facts .note { color: var(--soft); font-size: 13.5px; line-height: 1.4; display: block; }
.empty { background: var(--wash); padding: 18px 20px; max-width: 72ch; font-size: 16px; border-left: 3px solid var(--gold); }
.heat { display: block; margin-top: 12px; max-width: 100%; height: auto; }
input[type=search] { font-size: 14px; padding: 7px 10px; border: 1px solid var(--rule); background: var(--paper); color: var(--ink); width: min(320px, 100%); margin: 8px 0 12px; }
pre { background: var(--wash); padding: 14px 16px; overflow-x: auto; font: 14px/1.5 var(--mono); }
code { font: 0.86em var(--mono); }
footer { margin-top: 72px; color: var(--soft); font-size: 14px; border-top: 1px solid var(--rule); padding-top: 16px; }
@media (max-width: 720px) { body { font-size: 16px; } .mast .inner { padding: 22px 20px 32px; }
  .scroll table { min-width: 720px; } }
"""


def render_record(stats: dict) -> str:
    p = stats["program"]
    blob = p["repo_url"] + "/blob/main/"
    h = stats["hours"]
    cal = stats["reviews"]["calibration"]
    wk = stats["week"]
    st = stats["standing"]

    def course_rows(group: str) -> str:
        out = []
        for c in [c for c in stats["courses"] if c["group"] == group]:
            frac = min(100.0, 100.0 * c["logged_h"] / c["hours"]) if c["hours"] else 0.0
            if c["passed"]:
                links = " ".join(f'<a href="{e(u)}">proof {i}</a>' for i, u in enumerate(c["result"]["proof_urls"], 1))
                res = f'<span class="chip pass">Passed {e(c["result"].get("date", ""))}</span><span class="small">{links}</span>'
            else:
                res = '<span class="chip">Still to come</span>'
            score = latest_score(c)
            score_cell = f'{score}<span class="small">{e(c["scores"][-1]["source"])}</span>' if score else '<span class="chip">none yet</span>'
            out.append(f"""
          <tr>
            <td class="code" style="color:{colour_of(stats, c)}">{e(c['code'])}</td>
            <td><a href="{blob}{e(c['dir'])}/README.md">{e(c['title'])}</a><details><summary>What turns it gold</summary><p>{e(c['pass_bar'])}.</p></details></td>
            <td class="num">{g(c['units'])}</td>
            <td class="num">{g(c['logged_h'])} of {c['hours']} h<div class="bar{' done' if c['passed'] else ''}"><i style="width:{frac:.1f}%"></i></div></td>
            <td>{score_cell}</td>
            <td>{res}<span class="small">{e(c['examiner'])} (tier {e(c['tier'])})</span></td>
          </tr>""")
        return "".join(out)

    sc = stats["scale"]
    tier_note = "Share of planned hours settled at a test centre, tier A1. The rest: " + ", ".join(f"{pct}% tier {t}" for t, pct in sc["tier_pct"].items() if t != "A1") + "."
    head_row = '<tr><th>Code</th><th>Course</th><th class="num">Units</th><th class="num">Hours logged</th><th>Latest mock</th><th>Result</th></tr>'

    def honour_card(hn: dict) -> str:
        ribbon = H.medal_svg(hn["id"], hn["earned"], "Earned" if hn["earned"] else "Not yet earned", size={"order": 74, "grand": 92}.get(H.MEDALS[hn["id"]][0], 62)).strip()
        when = ". Earned " + e(hn["when"]) if hn["earned"] and hn["when"] != "yes" else ""
        cls = "honour" if hn["earned"] else "honour off"
        return f'<div class="{cls}">{ribbon}<div><b>{e(hn["name"])}</b><span class="small">{e(hn["for"])}{when}</span></div></div>'

    honours = "".join(honour_card(hn) for hn in by_grandeur(st["honours"]))

    def ladder_row(r: dict) -> str:
        here = r["name"] == st["rank"]
        pips = H.svg_doc(H.pips_shapes(r["pips"], y=9, step=18, r=7), 92, 18, f"{r['pips']} of 5 rank stars", size=92).strip()
        return (f'<tr{" class=here" if here else ""}><td>{pips}</td><td>{e(r["name"])}{" (current)" if here else ""}</td>'
                f'<td class="num">{r["min_xp"]:,}</td><td class="num">{r["min_results"]}</td></tr>')

    ladder = "".join(ladder_row(r) for r in st["ranks"])
    parts = st["xp_parts"]

    if cal["n"] == 0:
        recall_value, recall_note = "Untested", "No cards have come back for review yet."
    else:
        recall_value = f"{cal['measured_pct']:.0f}%"
        recall_note = f"Scheduler predicted {cal['predicted_pct']:.0f}% over {cal['n']} reviews." + ("" if cal["enough"] else " Too few reviews to judge.")

    if wk["number"] is None:
        week_block = '<p class="empty">Quarter 1 begins with the first logged session, and <a href="' + blob + '00_START_HERE.md">the first week is already planned</a>.</p>'
    else:
        rows = "".join(
            f'<tr><td class="code">{e(code)}</td><td class="num">{wk["plan"].get(code, 0):g} h</td><td class="num">{wk["logged"].get(code, 0):g} h</td></tr>'
            for code in sorted(set(wk["plan"]) | set(wk["logged"]))
        )
        week_block = (f'<p>Quarter {wk["quarter"]}, week {wk["number"]}. Logged {g(wk["logged_total"])} of {g(wk["plan_total"])} planned hours; '
                      f'the weekly cap is {stats["caps"]["weekly_hours_cap"]}.</p>'
                      f'<div class="scroll"><table><tr><th>Course</th><th class="num">Planned</th><th class="num">Logged</th></tr>{rows}</table></div>')

    log_rows = "".join(
        f'<tr data-q="{e((b["course"] + " " + b["artifact"]).lower())}"><td class="num">{e(b["timestamp_utc"][:10])}</td><td class="code">{e(b["course"])}</td>'
        f'<td>{e(b.get("kind", "study"))}</td><td>{e(b.get("evidence", "self_reported").replace("_", "-"))}</td>'
        f'<td class="num">{b["duration_min"]:g} min</td><td>{e(b["artifact"])}</td><td><code>{e(b["block_hash"][:12])}</code></td></tr>'
        for b in stats["all_events"]
    )
    if log_rows:
        log_block = ('<label class="label" for="q">Filter by course or text</label><br><input id="q" type="search" placeholder="CLD-502">'
                     '<div class="scroll"><table><thead><tr><th class="num">Date</th><th>Course</th><th>Kind</th><th>Recorded as</th><th class="num">Length</th><th>What</th><th>Hash</th></tr></thead>'
                     f'<tbody id="log">{log_rows}</tbody></table></div>')
    else:
        log_block = '<p class="empty">No entries yet. The first will appear here with its date, its length and its fingerprint.</p>'

    reading_html = "".join(
        f'<tr><td class="code"><a href="{blob}reading/{e(code)}/README.md">{e(code)}</a></td><td class="num">{core}</td><td class="num">{ref}</td><td class="num">{out}</td>'
        f'<td class="num">{units}</td><td class="num">{g(hours)}</td><td class="num">{passed}</td><td class="num">{kept}</td></tr>'
        for code, core, ref, out, units, hours, passed, kept in reading_rows(stats)
    )
    books = "".join(f'<tr><td><a href="handbook/{e(name)}">{e(title)}</a></td><td>{e(desc)}</td></tr>' for name, title, desc in [(n, t, BOOK_LINES.get(n, d)) for n, t, d in HANDBOOK] if (HANDBOOK_DIR / name).exists())
    tiers = "".join(f"<tr><td class='code'>{e(k)}</td><td>{e(TIER_LINES.get(k, v))}</td></tr>" for k, v in stats["evidence_tiers"].items())
    end = anchor_date(stats)
    heat = f'<svg class="heat" viewBox="0 0 256 112" width="512" role="img" aria-label="Logged hours per day over the last 16 weeks">{heat_cells(stats, 0, 0, 13, 3)}</svg>'

    heat_note = ("One square per day. They darken with the hours." if not h["active_days"] else
                 f"{n_of(h['active_days'], 'day')} with a session, averaging {g(h['deep_avg_per_day'])} h of deep work. The ceiling is "
                 f"{stats['caps']['deep_work_hours_per_day_cap']} h a day, broken on {n_of(h['days_over_deep_cap'], 'day')}. {n_of(stats['review_flags'], 'odd jump')} in the traces marked for review.")
    judged = datetime.strptime(sc["score_date"], "%Y-%m-%d")
    sat, dfd = sc["sittings"], sc["defences"]
    sat_note = ("None booked yet. " if not sat["booked"] else "") + "Every exam is registered before its date, and a failure stays on this page."
    dfd_note = ("None held yet. " if not dfd["opened"] else "") + "A defence that is abandoned counts the same as one that is failed."

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>The record: {e(p['name'])}</title>
<meta name="description" content="Every result, hour and defeat at {e(p['name'])}. {e(state_sentence(stats))}">
<link rel="icon" type="image/svg+xml" href="arms.svg">
<style>{CSS}</style>
</head>
<body>
<div class="mast"><div class="inner">
  <a class="home" href="index.html">{H.arms_svg(38, p['name']).strip()}{e(p['name'])}</a>
  <h1>The record</h1>
  <p class="lede">{e(site_state(stats))}</p>
</div></div>
<div class="page">
  <nav>
    <a href="#record">Courses</a><a href="#standing">Rank</a><a href="#reading">Library</a><a href="#evidence">Evidence</a><a href="#scale">Comparison</a><a href="#week">This week</a><a href="#log">Log</a><a href="#handbook">Handbook</a><a href="#check">Check it</a>
    <a href="{e(p['repo_url'])}">Source</a>
  </nav>
  <p class="asof">As it stood on {end.day} {end.strftime('%B %Y')}.</p>

  <h2 id="record">Courses</h2>
  <p>A course is won when its result exists and a stranger can look it up. Gold marks a milestone, and the craft goes on past it. One unit is {stats['unit_rule']['hours_per_unit']} hours of work, the same as an ECTS credit.</p>
  <h3>Core program: {g(stats['core']['units_earned'])} of {g(stats['core']['units'])} units</h3>
  <div class="scroll"><table><thead>{head_row}</thead><tbody>{course_rows('core')}</tbody></table></div>
  <h3>Platform track: {g(stats['platform']['units_earned'])} of {g(stats['platform']['units'])} units</h3>
  <div class="scroll"><table><thead>{head_row}</thead><tbody>{course_rows('platform')}</tbody></table></div>
  <h3>Mathematics foundation: {g(stats['foundation']['units_earned'])} of {g(stats['foundation']['units'])} units</h3>
  <div class="scroll"><table><thead>{head_row}</thead><tbody>{course_rows('foundation')}</tbody></table></div>
  <h3>Advanced electives: {g(stats['advanced']['units_earned'])} of {g(stats['advanced']['units'])} units</h3>
  <div class="scroll"><table><thead>{head_row}</thead><tbody>{course_rows('advanced')}</tbody></table></div>
  <h3>Spoken Mandarin: {g(stats['spoken']['units_earned'])} of {g(stats['spoken']['units'])} units</h3>
  <div class="scroll"><table><thead>{head_row}</thead><tbody>{course_rows('spoken')}</tbody></table></div>

  <h2 id="standing">Rank</h2>
  <p>{e(standing_sentence(stats))}</p>
  <div class="scroll"><table><thead><tr><th>Insignia</th><th>Rank</th><th class="num">XP</th><th class="num">Outside results</th></tr></thead><tbody>{ladder}</tbody></table></div>
  <p class="aside" style="margin-top:14px">{e(site_kept(stats))}</p>
  <details><summary>How XP is counted</summary><p>{e(stats_xp_rules(stats))}</p><p>So far: {parts['hours']:,} from hours, {parts['card_reviews']:,} from card reviews, {parts['timed_mocks']:,} from timed mocks, {parts['notes']:,} from notes, {parts['reading']:,} from reading and {parts['outside_results']:,} from outside results. Rank and XP are a game. The evidence is the linked results.</p></details>
  <h3>Honours: {st['honours_earned']} of {len(st['honours'])}</h3>
  <div class="honours">{honours}</div>

  <h2 id="reading">Library</h2>
  <p>A book is read once every unit has been passed twice with the covers shut, the second time on fresh questions at least {stats['reading']['rule']['retest_gap_days']} days later. {e(site_reading(stats))}</p>
  <div class="scroll"><table><thead><tr><th>Course</th><th class="num">Core</th><th class="num">Reference</th><th class="num">Set aside</th><th class="num">Units</th><th class="num">Hours</th><th class="num">Passed</th><th class="num">Retained</th></tr></thead><tbody>{reading_html}</tbody></table></div>
  <p class="aside">Browse <a href="{blob}reading/README.md">the shelves</a>, follow <a href="{blob}reading/PLAN.md">the reading order</a>, or see <a href="{blob}research/reading_gaps.md">what to add next</a>.</p>
  <details><summary>How a sitting works</summary><p>A sitting is timed and marked out of {stats['reading']['sitting_max']}, and {stats['reading']['pass_points']} passes. A public random beacon picks which of two test forms is set; the second sitting uses the other one. {e(reading_sentence(stats).replace('`', ''))} Sittings are marked by the student, so they count as practice and never as an outside result.</p></details>

  <h2 id="evidence">Evidence</h2>
  <p>Four numbers, strongest first.</p>
  <div class="facts">
    <div><span class="label">Decided by others</span><span class="value num">{stats['results_passed']} of {len(stats['courses'])}</span><span class="note">Exams, rated contests and public work defended on camera. Each comes with a link.</span></div>
    <div><span class="label">Practice scores</span><span class="value num">{stats['scores_count']}</span><span class="note">Marked by the student, unless the source marks itself.</span></div>
    <div><span class="label">Memory</span><span class="value num">{e(recall_value)}</span><span class="note">{e(recall_note)} {stats['cards']['reviewed']} of {stats['cards']['total']} cards seen, {stats['cards']['retained']} retained.</span></div>
    <div><span class="label">Hours</span><span class="value num">{g(h['total'])}</span><span class="note">{g(h['by_evidence']['traced'])} traced, {g(h['by_evidence']['timed'])} timed, {g(h['by_evidence']['self_reported'])} on the student's word. Hours earn no units.</span></div>
  </div>
  <h3>Sixteen weeks to {end.day} {end.strftime('%B %Y')}</h3>
  {heat}
  <p class="small">{heat_note}</p>
  <h3>Grades of proof</h3>
  <div class="scroll"><table><tbody>{tiers}</tbody></table></div>

  <h2 id="scale">Comparison</h2>
  <p>The unflattering numbers.</p>
  <div class="facts">
    <div><span class="label">Size, against a bachelor's degree</span><span class="value num">{sc['degree_pct']}%</span><span class="note">{sc['planned_hours']:,} planned hours against {sc['degree_hours']:,} for {e(sc['reference'])}.</span></div>
    <div><span class="label">Examined in person</span><span class="value num">{sc['tier_pct'].get('A1', 0)}%</span><span class="note">{e(tier_note)}</span></div>
    <div><span class="label">Exams failed</span><span class="value num">{sat['failed']} of {sat['booked']}</span><span class="note">{sat_note}</span></div>
    <div><span class="label">Defences lost</span><span class="value num">{dfd['failed'] + dfd['abandoned']} of {dfd['opened']}</span><span class="note">{dfd_note}</span></div>
  </div>
  <p class="aside" style="margin-top:20px">On {judged.day} {judged.strftime('%B %Y')} the design was set beside university and professional programmes in Russia, China, the United States and Singapore, and given {sc['score']} out of {sc['score_out_of']}. The score is a judgement from published evidence, made before the changes it led to. <a href="{blob}{e(sc['report'])}">Read the full verdict</a>.</p>

  <h2 id="week">This week</h2>
  {week_block}

  <h2 id="log">Log</h2>
  <p>Every session is chained to the one before it and stamped by two outside clocks, so an entry cannot be changed later without leaving a mark. The log proves when something was written down. It cannot prove the hour was well spent.</p>
  {log_block}
  <details><summary>How the log is sealed</summary><p>{e(evidence_note(stats))}</p></details>

  <h2 id="handbook">Handbook</h2>
  <p>{in_words(len(HANDBOOK)).capitalize()} volumes.</p>
  <div class="scroll"><table><tbody>{books}</tbody></table></div>

  <h2 id="check">Check it yourself</h2>
  <p>Please do. With Python 3.11 or later and <code>openssl</code>, two lines will test the tools, verify the log and its timestamps, and check every number and picture on this page against the ledger.</p>
  <pre>git clone {e(p['repo_url'])}.git &amp;&amp; cd GYM
make audit</pre>
  <p class="aside">For a second opinion, <code>make verify-external</code> puts the timestamps, the archives and each outside result to servers the student does not control.</p>

  <footer><p>{e(p['disclaimer'])}</p><p>Built by <code>scripts/build_dashboard.py</code>. Latest log hash <code>{e(stats['log']['head_hash'][:16])}</code>. Set in Fraunces, Source Serif 4 and JetBrains Mono, under the SIL Open Font License.</p></footer>
</div>
<script>
const q = document.getElementById('q');
if (q) q.addEventListener('input', () => {{
  const v = q.value.trim().toLowerCase();
  document.querySelectorAll('#log tr').forEach(tr => {{ tr.hidden = v && !tr.dataset.q.includes(v); }});
}});
</script>
</body>
</html>
"""


# ----------------------------------------------------------------------------- build

def build_outputs() -> dict[Path, str]:
    stats = compute_stats()
    from gym_tracker import read_chain
    stats["all_events"] = [b for b in reversed(read_chain()) if b.get("course") != "GENESIS"]
    return {
        IDENTITY_DIR / "arms.svg": H.arms_svg(name=stats["program"]["name"]),
        IDENTITY_DIR / "seal.svg": ceremonial_seal(stats),
        **{IDENTITY_DIR / "crests" / f"{c['code']}.svg": H.crest_svg(c["code"], c["title"], colour_of(stats, c), c["passed"]) for c in stats["courses"]},
        DOCS_DIR / "arms.svg": H.arms_svg(name=stats["program"]["name"]),
        STATUS_DIR / "seal.svg": living_seal(stats),
        STATUS_DIR / "honours.svg": honours_svg(stats),
        STATUS_DIR / "status.svg": status_svg(stats),
        STATUS_DIR / "courses.svg": courses_svg(stats),
        STATUS_DIR / "activity.svg": activity_svg(stats),
        README_PATH: render_readme(stats),
        DOCS_HTML_PATH: render_home(stats),
        DOCS_DIR / "record.html": render_record(stats),
    }


def sync_handbook() -> None:
    dst = DOCS_DIR / "handbook"
    dst.mkdir(parents=True, exist_ok=True)
    for pdf in HANDBOOK_DIR.glob("*.pdf"):
        shutil.copy2(pdf, dst / pdf.name)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--verify", action="store_true", help="Exit non-zero if the built files do not match the ledger")
    args = parser.parse_args()

    ok, msg = verify()
    if not ok:
        print(f"ERROR: {msg}", file=sys.stderr)
        sys.exit(1)

    outputs = build_outputs()
    if args.verify:
        stale = [p.relative_to(ROOT).as_posix() for p, text in outputs.items() if not p.exists() or p.read_text(encoding="utf-8") != text]
        if stale:
            print("ERROR: these files do not match the ledger and program.json: " + ", ".join(stale) + ". Run `make dashboard`.", file=sys.stderr)
            sys.exit(1)
        print("[dashboard] README.md, docs/index.html, docs/record.html, the seal, the crests and the status images match the ledger.")
        return

    sync_handbook()
    for path, text in outputs.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    print(f"[dashboard] Rebuilt README.md, docs/index.html, docs/record.html and {len(outputs) - 3} images.")


if __name__ == "__main__":
    main()
