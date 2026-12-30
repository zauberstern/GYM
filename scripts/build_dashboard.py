#!/usr/bin/env python3
"""
Builds `README.md`, `docs/index.html`, the status images in `assets/status/` and the arms, seal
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
    found = [c["passed"] for c in stats["courses"] if c["group"] == "foundation"]
    plat = [c["passed"] for c in stats["courses"] if c["group"] == "platform"]
    return H.seal_svg(p["name"], p["city"], p["founded"], [c["passed"] for c in core], [c["passed"] for c in adv],
                      study_days(stats), prefix=prefix, size=size, hub_lit=bool(found) and all(found), platform_lit=plat)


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
    for group, heading in (("core", "CORE PROGRAM"), ("platform", "PLATFORM TRACK"), ("foundation", "MATHEMATICS FOUNDATION"), ("advanced", "ADVANCED ELECTIVES")):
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
    """One ribbon bar per honour, in colour once earned."""
    t = H.Glyphs("h")
    hs = stats["standing"]["honours"]
    body = []
    for i, hn in enumerate(hs):
        col, row = i % 3, i // 3
        x, y = 28 + col * 306, 66 + row * 44
        body.append(H.svg_shapes(H.ribbon_shapes(i, hn["earned"], x, y - 12, 46, 14)))
        body.append(t.text(hn["name"], x + 58, y - 3, "display", 15, INK if hn["earned"] else SOFT))
        body.append(t.text(hn["when"] if hn["earned"] else "not yet", x + 58, y + 12, "mono", 9.5, PASS if hn["earned"] else SOFT))
    height = 66 + ((len(hs) - 1) // 3) * 44 + 34
    head = t.text(f"HONOURS, {stats['standing']['honours_earned']} OF {len(hs)}", 28, 30, "mono", 11, SOFT, tracking=2)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 {height}" width="100%" role="img" '
            f'aria-label="Honours earned: {stats["standing"]["honours_earned"]} of {len(hs)}">{t.defs()}'
            f'<rect width="960" height="{height}" rx="12" fill="{PAPER}"/>{head}{"".join(body)}</svg>\n')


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

<p align="center"><em>{p['motto']}</em><br /><sub>{p['motto_english']}</sub></p>

{p['kind']} in computing, platform engineering, mathematics, finance, German and music, run from {p['city']}. {p['disclaimer']}

**Status on {stats['log']['head_ts'][:10]}:** {state_sentence(stats)}

[Dashboard]({p['site_url']}) · [Start here](00_START_HERE.md) · [Requirements](00_REQUIREMENTS.md) · [Schedule](00_SCHEDULE.md) · [Methods](00_METHODS.md) · [Honor code and verification](00_VERIFICATION.md) · [Identity, ranks and honours](00_IDENTITY.md) · [Study record](00_STUDY_RECORD.md)

<img src="assets/status/status.svg" width="100%" alt="Standing: {e(standing_sentence(stats))} {e(state_sentence(stats))}" />

## The seal

<img src="assets/status/seal.svg" width="300" align="right" alt="The seal of {p['name']}, drawn from the study record" />

The seal is drawn from the record every time the ledger changes. Nothing on it can be set by hand.

- **Eight points, eight core courses.** A point turns gold when its course has an outside result with a public link. Until then it is an outline.
- **Four small stars, four electives.** Same rule.
- **Four bolts on the inner ring, four platform courses.** Same rule. They are the bedrock the star is fixed to.
- **The centre is the mathematics foundation.** It turns gold when that course has its result.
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

| Code | Course | Units | Hours logged / planned | Latest mock score | Result decided by (tier) | Outside result |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- |
{table('foundation')}

### Advanced electives ({g(stats['advanced']['units'])} units, {stats['advanced']['hours']:,} hours)

Scheduled in quarters 6 to 9, after the foundation. See the [schedule](00_SCHEDULE.md).

| Code | Course | Units | Hours logged / planned | Latest mock score | Result decided by (tier) | Outside result |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- |
{table('advanced')}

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


# ----------------------------------------------------------------------------- site

# The site's own voice. The README stays plain; these lines are for a visitor who has never heard of the place.
# Every claim here must agree with the course's pass bar in program.json, which the record section prints in full.
COURSE_LINES = {
    "ALG-601": "Twenty rated contests, a good many of them against teenagers. The target is Expert.",
    "SYS-601": "Keep a small service alive in public for ninety days, and break it every week on purpose.",
    "CLD-502": "Both AWS architect exams, sat at a test centre. Half the art is knowing what to leave out.",
    "GER-402": "From ordering lunch to enjoying Thomas Mann and arguing with the tax office.",
    "DBS-701": "Write a storage engine, then keep pulling the plug on it. Whatever it promised to remember, it must.",
    "FIN-501": "A blank sheet, a running clock and a camera. By the end, everything balances.",
    "MUS-101": "Forty-five hours at the piano, then a recital in one take. The wrong notes stay in.",
    "FIN-502": "Three hundred hours of preparation for a few hours in a very quiet room.",
    "MTH-501": "Probability, linear algebra and proof. The electives wait until this one is done.",
    "PLT-501": "Raise a cluster across three zones from code alone, sabotage it five times and time the recovery.",
    "LNX-601": "Down where software meets metal, looking for the slowest request in ten thousand.",
    "SEC-701": "Eight scripted burglaries against one's own cluster. All must fail, and the alarm must ring.",
    "ACC-801": "One GPU kernel written by hand, two rented machines and a network told to misbehave.",
    "SIL-701": "An operating system, a compiler and a network stack, all marked by other people's tests.",
    "THY-801": "Twelve sets of proofs, and a program that can prove it knows a secret while keeping it.",
    "QNT-801": "Reproduce a published result, then finish in the top fifth of a public competition.",
    "RES-901": "One paper, written to be checked, and ninety minutes on camera defending a figure drawn by lot.",
}
TIER_LINES = {
    "A1": "A test centre, a proctor and a government ID. The strongest proof on offer.",
    "A1R": "An outside proctor watching by webcam, ID held up to the camera. The room is the student's own, so a recorded defence is required as well.",
    "A2": "A public contest rating. It belongs to an account and cannot show whose hands were on the keyboard, so it needs a recorded defence too.",
    "B": "Work that anyone can run, watch or read, then defended on camera on material drawn by a public lottery. The pass mark is published first.",
    "C": "The student's own log of hours, notes and practice scores. Good for planning. As proof it counts for nothing.",
}
BOOK_LINES = {
    "01_program_guide.pdf": "The whole plan: courses, units, calendar and house rules",
    "02_study_record.pdf": "A record sheet to print, fill in and keep",
    "03_assessment_guide.pdf": "Assessment weeks, mock exams and how a defence is marked",
    "04_methods_and_verification.pdf": "How to study, with sources, and what a log can honestly show",
    "05_advanced_courses.pdf": "The platform track, the mathematics and the four electives",
    "06_problem_sets.pdf": "Questions for every reading unit, to be met with the book shut",
    "07_answer_keys.pdf": "The answers. Best opened second",
}


def in_words(n: int) -> str:
    """Small counts read better spelled out; anything else stays a figure."""
    words = ("no one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty").split()
    return words[n] if 0 <= n < len(words) else str(n)


def site_lights(stats: dict) -> str:
    lit, total, days = stats["results_passed"], in_words(len(stats["courses"])), sum(study_days(stats))
    gold = f"{in_words(lit).capitalize()} of the {total} lights {'is' if lit == 1 else 'are'} gold" if lit else f"None of the {total} lights is gold yet"
    return gold + (f", and {n_of(days, 'day')} of the last 364 have been put to use." if days else ", and the rim is waiting for its first day.")


def site_kept(stats: dict) -> str:
    st = stats["standing"]
    head = (f"{n_of(st['kept_weeks'], 'kept week')} so far. The present run is {st['kept_run']} and the best is {st['kept_run_best']}." if st["kept_weeks"]
            else "No kept weeks yet.")
    return f"{head} A kept week has at least five days of study and no more than {stats['caps']['weekly_hours_cap']} hours. Exhaustion earns no ribbon."


def site_state(stats: dict) -> str:
    if stats["log"]["sessions"] == 0:
        return "The plan is drawn up, the crests are painted, and the first page of the record is still blank."
    return (f"{g(stats['units_earned'])} of {g(stats['units_total'])} units earned, on the strength of "
            f"{n_of(stats['results_passed'], 'outside result')} and {g(stats['hours']['total'])} hours at the desk.")


def site_next_rank(stats: dict) -> str:
    nxt = stats["standing"]["next_rank"]
    if not nxt:
        return "There is no higher rank. The view is said to be excellent."
    needs = ([f"{nxt['xp']:,} more XP"] if nxt["xp"] else []) + ([n_of(nxt["results"], "more outside result")] if nxt["results"] else [])
    return f"Next comes {nxt['name']}" + (f", {' and '.join(needs)} from here." if needs else ".")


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
h1, h2, h3, .state, .rank { font-family: var(--display); font-weight: 400; }
.chip, button, input, .code { font-family: var(--mono); }
.num { font-variant-numeric: tabular-nums; }
a { color: var(--link); text-underline-offset: 3px; }
a:focus-visible, input:focus-visible { outline: 2px solid var(--gold); outline-offset: 2px; }
.mast { background: var(--night); color: #F5F0E6; border-bottom: 3px solid var(--gold); }
.mast .inner { max-width: 1080px; margin: 0 auto; padding: 44px 24px 36px; display: flex; gap: 28px; align-items: center; }
.mast svg { flex: none; }
.mast h1 { font-size: 44px; line-height: 1.08; margin: 0 0 6px; letter-spacing: 0.005em; }
.motto { font-family: var(--display); font-style: italic; color: var(--gold); font-size: 20px; margin: 0 0 12px; }
.motto span { font-style: normal; font-family: var(--text); font-size: 16px; color: var(--mist); margin-left: 10px; }
.lede { max-width: 62ch; margin: 0; color: #E6E1D5; font-size: 18px; line-height: 1.55; }
.lede + .lede { margin-top: 10px; color: var(--mist); font-size: 16px; }
.state { font-size: 28px; line-height: 1.28; max-width: 36ch; margin: 44px 0 10px; }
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
.eyebrow { font-size: 15px; color: var(--soft); display: block; }
.standing { display: grid; grid-template-columns: minmax(240px, 360px) 1fr; gap: 40px; align-items: center; margin-top: 20px; }
.standing .seal svg { width: 100%; height: auto; display: block; }
.rank { font-size: 46px; line-height: 1.1; margin: 4px 0 8px; }
.level { height: 6px; background: var(--track); border-radius: 3px; max-width: 320px; margin: 14px 0 6px; }
.level i { display: block; height: 100%; background: var(--gold); border-radius: 3px; }
.keys { list-style: none; padding: 0; margin: 18px 0 0; font-size: 15.5px; max-width: 60ch; }
.keys li { padding: 7px 0; border-top: 1px solid var(--rule); }
.honours { display: grid; grid-template-columns: repeat(auto-fill, minmax(230px, 1fr)); gap: 4px 28px; margin-top: 14px; }
.honour { display: flex; gap: 12px; align-items: center; padding: 10px 0; border-bottom: 1px solid var(--rule); }
.honour svg { flex: none; }
.honour b { font-family: var(--display); font-weight: 400; font-size: 16.5px; display: block; line-height: 1.2; }
.honour.off b { color: var(--soft); }
.wall { display: grid; grid-template-columns: repeat(4, 1fr); gap: 40px 28px; margin-top: 22px; }
@media (max-width: 900px) { .wall { grid-template-columns: repeat(3, 1fr); } }
@media (max-width: 560px) { .wall { grid-template-columns: repeat(2, 1fr); gap: 32px 18px; } }
.crest { text-align: center; text-decoration: none; color: inherit; display: flex; flex-direction: column; align-items: center; }
.crest .chip { margin-top: auto; }
.crest svg { width: 92px; height: auto; transition: transform .2s ease; }
.crest:hover svg { transform: translateY(-3px); }
@media (prefers-reduced-motion: reduce) { .crest svg { transition: none; } .crest:hover svg { transform: none; } }
.crest .code { display: block; font-size: 12px; letter-spacing: 0.08em; margin-top: 8px; }
.crest .line { display: block; color: var(--soft); font-size: 15px; line-height: 1.4; margin: 4px 0 6px; }
.crest .title { display: block; font-family: var(--display); font-size: 18px; line-height: 1.25; margin: 2px 0 4px; }
.crest .bar { margin: 6px auto 4px; }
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
@media (max-width: 720px) { body { font-size: 16px; } .mast .inner { flex-direction: column; align-items: flex-start; padding: 32px 20px 28px; } .mast h1 { font-size: 33px; }
  .state { font-size: 23px; } .standing { grid-template-columns: 1fr; gap: 20px; } .standing .seal { max-width: 300px; } .rank { font-size: 36px; }
  .scroll table { min-width: 720px; } }
"""


def render_html(stats: dict) -> str:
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
            <td><a href="{blob}{e(c['dir'])}/README.md">{e(c['title'])}</a><details><summary>What it takes</summary><p>{e(c['pass_bar'])}.</p></details></td>
            <td class="num">{g(c['units'])}</td>
            <td class="num">{g(c['logged_h'])} of {c['hours']} h<div class="bar{' done' if c['passed'] else ''}"><i style="width:{frac:.1f}%"></i></div></td>
            <td>{score_cell}</td>
            <td>{res}<span class="small">{e(c['examiner'])} (tier {e(c['tier'])})</span></td>
          </tr>""")
        return "".join(out)

    sc = stats["scale"]
    tier_note = "Share of planned hours settled at a test centre, tier A1. The rest: " + ", ".join(f"{pct}% tier {t}" for t, pct in sc["tier_pct"].items() if t != "A1") + "."
    head_row = '<tr><th>Code</th><th>Course</th><th class="num">Units</th><th class="num">Hours logged</th><th>Latest mock</th><th>Result</th></tr>'

    def wall_card(c: dict) -> str:
        col = colour_of(stats, c)
        chip = '<span class="chip pass">passed</span>' if c["passed"] else f'<span class="chip">{g(c["logged_h"])} of {c["hours"]} h</span>'
        return (f'<a class="crest" href="{blob}{e(c["dir"])}/README.md">{H.crest_svg(c["code"], c["title"], col, c["passed"]).strip()}'
                f'<span class="code" style="color:{col}">{e(c["code"])}</span><span class="title">{e(c["title"])}</span><span class="line">{e(COURSE_LINES.get(c["code"], ""))}</span>{chip}</a>')

    wall = "".join(wall_card(c) for c in stats["courses"])

    def honour_card(i: int, hn: dict) -> str:
        ribbon = H.svg_doc(H.ribbon_shapes(i, hn["earned"], 1, 1, 46, 14), 48, 16, "", size=48).strip()
        when = ". Earned " + e(hn["when"]) if hn["earned"] and hn["when"] != "yes" else ""
        cls = "honour" if hn["earned"] else "honour off"
        return f'<div class="{cls}">{ribbon}<div><b>{e(hn["name"])}</b><span class="small">{e(hn["for"])}{when}</span></div></div>'

    honours = "".join(honour_card(i, hn) for i, hn in enumerate(st["honours"]))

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
        week_block = '<p class="empty">The calendar is clear, which will not last. Quarter 1 begins with the first logged session, and <a href="' + blob + '00_START_HERE.md">the first week is already planned</a>.</p>'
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

    heat_note = ("Each square is a day, and so far they are all pale. They darken with the hours." if not h["active_days"] else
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
<title>{e(p['name'])}: study record</title>
<meta name="description" content="A university with one student, {len(stats['courses'])} courses and a record anyone can check. {e(state_sentence(stats))}">
<link rel="icon" type="image/svg+xml" href="arms.svg">
<style>{CSS}</style>
</head>
<body>
<div class="mast"><div class="inner">
  {H.arms_svg(104, p['name']).strip()}
  <div>
    <h1>{e(p['name'])}</h1>
    <p class="motto">{e(p['motto'])}<span>{e(p['motto_english'])}</span></p>
    <p class="lede">A university with one student. It has {in_words(len(stats['courses']))} courses in computing, mathematics, finance, German, music and research, and each of them ends in front of an examiner, a scoreboard or a camera.</p>
    <p class="lede">It is run from {e(p['city'])} by one person with a set of AI tools. It is not accredited and awards no degree, which it prefers to mention early.</p>
  </div>
</div></div>
<div class="page">
  <p class="state">{e(site_state(stats))}</p>
  <p class="asof">The record as it stood on {end.day} {end.strftime('%B %Y')}.</p>
  <nav>
    <a href="#standing">Standing</a><a href="#courses">Courses</a><a href="#record">Record</a><a href="#reading">Library</a><a href="#evidence">Evidence</a><a href="#scale">Comparison</a><a href="#week">This week</a><a href="#log">Log</a><a href="#handbook">Handbook</a><a href="#check">Check it yourself</a>
    <a href="{e(p['repo_url'])}">Source</a>
  </nav>

  <h2 id="standing">Standing</h2>
  <p>The seal keeps score. Its star has eight points for the eight core courses, and a point turns gold only when its course is passed and the proof is public. The four small stars are the electives, the four bolts are the platform courses, and mathematics sits at the centre. Around the rim run the last 364 days, with every day of study inked in.</p>
  <div class="standing">
    <div class="seal">{living_seal(stats).strip()}</div>
    <div>
      <span class="eyebrow">Present rank</span>
      <div class="rank">{e(st['rank'])}</div>
      {H.svg_doc(H.pips_shapes(st['pips'], y=11, step=26, r=10), 130, 22, f"{st['pips']} of 5 rank stars", size=130).strip()}
      <div class="level" role="img" aria-label="Progress to the next level: {st['level_progress'] * 100:.0f} percent"><i style="width:{st['level_progress'] * 100:.1f}%"></i></div>
      <span class="eyebrow">Level {st['level']}, {st['xp']:,} XP</span>
      <ul class="keys">
        <li>{e(site_next_rank(stats))}</li>
        <li>{e(site_lights(stats))}</li>
        <li>{e(site_kept(stats))}</li>
      </ul>
    </div>
  </div>
  <h3>The ranks</h3>
  <p class="aside">A long climb is more agreeable with landings, so there are {in_words(len(st['ranks']))}. They are a game and prove nothing. Even so, a diligent student working alone gets no further than Scholar: every rank above it also asks for results decided by somebody else.</p>
  <div class="scroll"><table><thead><tr><th>Insignia</th><th>Rank</th><th class="num">XP</th><th class="num">Outside results</th></tr></thead><tbody>{ladder}</tbody></table></div>
  <details><summary>How XP is counted</summary><p>{e(stats_xp_rules(stats))}</p><p>So far: {parts['hours']:,} from hours, {parts['card_reviews']:,} from card reviews, {parts['timed_mocks']:,} from timed mocks, {parts['notes']:,} from notes, {parts['reading']:,} from reading and {parts['outside_results']:,} from outside results.</p></details>
  <h3>Honours: {st['honours_earned']} of {len(st['honours'])}</h3>
  <p class="aside">Ribbons, for things worth remembering. One of them takes a single session. Another takes all {in_words(len(stats['courses']))} courses.</p>
  <div class="honours">{honours}</div>

  <h2 id="courses">Courses</h2>
  <p>Every course has a crest. The star at its head stays an outline until the course is passed, and is then gilded. No other route to the gold has been provided.</p>
  <div class="wall">{wall}</div>

  <h2 id="record">Record</h2>
  <p>What each course demands, who decides, and how far along it is. A unit stands for {stats['unit_rule']['hours_per_unit']} hours of work, as an ECTS credit does, and is earned only when the result exists and can be looked up. Until then the hours are simply hours.</p>
  <h3>Core program: {g(stats['core']['units_earned'])} of {g(stats['core']['units'])} units</h3>
  <p class="aside">Eight courses, from contest algorithms to the piano. German is the long one.</p>
  <div class="scroll"><table><thead>{head_row}</thead><tbody>{course_rows('core')}</tbody></table></div>
  <h3>Platform track: {g(stats['platform']['units_earned'])} of {g(stats['platform']['units'])} units</h3>
  <p class="aside">Linux, Kubernetes, security and accelerators. Five exams, and four projects built with care and then attacked.</p>
  <div class="scroll"><table><thead>{head_row}</thead><tbody>{course_rows('platform')}</tbody></table></div>
  <h3>Mathematics foundation: {g(stats['foundation']['units_earned'])} of {g(stats['foundation']['units'])} units</h3>
  <p class="aside">One course, holding up several others.</p>
  <div class="scroll"><table><thead>{head_row}</thead><tbody>{course_rows('foundation')}</tbody></table></div>
  <h3>Advanced electives: {g(stats['advanced']['units_earned'])} of {g(stats['advanced']['units'])} units</h3>
  <p class="aside">For the later quarters, when the mathematics has settled. The last of them is a research paper.</p>
  <div class="scroll"><table><thead>{head_row}</thead><tbody>{course_rows('advanced')}</tbody></table></div>

  <h2 id="reading">Library</h2>
  <p>Buying a book is easy and opening it is only slightly harder, so neither counts. A book has been read here once every unit of it has been passed twice with the covers shut, the second time on fresh questions and at least {stats['reading']['rule']['retest_gap_days']} days later. {e(site_reading(stats))}</p>
  <div class="scroll"><table><thead><tr><th>Course</th><th class="num">Core</th><th class="num">Reference</th><th class="num">Set aside</th><th class="num">Units</th><th class="num">Hours</th><th class="num">Passed</th><th class="num">Retained</th></tr></thead><tbody>{reading_html}</tbody></table></div>
  <p class="aside">Browse <a href="{blob}reading/README.md">the shelves</a>, follow <a href="{blob}reading/PLAN.md">the reading order</a>, or see <a href="{blob}research/reading_gaps.md">what the library ought to buy next</a>.</p>
  <details><summary>How a sitting works</summary><p>A sitting is timed and marked out of {stats['reading']['sitting_max']}, and {stats['reading']['pass_points']} passes. A public random beacon picks which of two test forms is set; the second sitting uses the other one. {e(reading_sentence(stats).replace('`', ''))} Sittings are marked by the student, so they count as practice and never as an outside result.</p></details>

  <h2 id="evidence">Evidence</h2>
  <p>Anyone can keep a diary. These four figures run from the one that ought to persuade a stranger to the one that should only encourage the student.</p>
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
  <p class="aside">Some results are harder to argue with than others, so each course says which kind it has.</p>
  <div class="scroll"><table><tbody>{tiers}</tbody></table></div>

  <h2 id="scale">Comparison</h2>
  <p>In the interest of good manners, the less flattering numbers have a section to themselves.</p>
  <div class="facts">
    <div><span class="label">Size, against a bachelor's degree</span><span class="value num">{sc['degree_pct']}%</span><span class="note">{sc['planned_hours']:,} planned hours against {sc['degree_hours']:,} for {e(sc['reference'])}.</span></div>
    <div><span class="label">Examined in person</span><span class="value num">{sc['tier_pct'].get('A1', 0)}%</span><span class="note">{e(tier_note)}</span></div>
    <div><span class="label">Exams failed</span><span class="value num">{sat['failed']} of {sat['booked']}</span><span class="note">{sat_note}</span></div>
    <div><span class="label">Defences lost</span><span class="value num">{dfd['failed'] + dfd['abandoned']} of {dfd['opened']}</span><span class="note">{dfd_note}</span></div>
  </div>
  <p class="aside" style="margin-top:20px">On {judged.day} {judged.strftime('%B %Y')} the design was set beside university and professional programmes in Russia, China, the United States and Singapore, and given {sc['score']} out of {sc['score_out_of']}. That is a judgement from published evidence, and it came before the changes it provoked. <a href="{blob}{e(sc['report'])}">Read the full verdict</a>.</p>

  <h2 id="week">This week</h2>
  {week_block}

  <h2 id="log">Log</h2>
  <p>Every session is entered here, chained to the one before it and stamped by two outside clocks, so no entry can be improved afterwards without leaving a mark. The log can show when a thing was written down. Whether the hour was well spent is between the student and the desk.</p>
  {log_block}
  <details><summary>How the log is sealed</summary><p>{e(evidence_note(stats))}</p></details>

  <h2 id="handbook">Handbook</h2>
  <p>{in_words(len(HANDBOOK)).capitalize()} volumes, typeset properly and free to read.</p>
  <div class="scroll"><table><tbody>{books}</tbody></table></div>

  <h2 id="check">Check it yourself</h2>
  <p>Doubt is welcome here. With Python 3.11 or later and <code>openssl</code>, two lines will test the tools, verify the log and its timestamps, and check every number and picture on this page against the ledger.</p>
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
        DOCS_HTML_PATH: render_html(stats),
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
        print("[dashboard] README.md, docs/index.html, the seal, the crests and the status images match the ledger.")
        return

    sync_handbook()
    for path, text in outputs.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    print(f"[dashboard] Rebuilt README.md, docs/index.html and {len(outputs) - 2} images.")


if __name__ == "__main__":
    main()
