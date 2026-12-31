# Identity, Ranks and Honours

The university keeps a small amount of ceremony on purpose. It makes a long plan feel like a place worth turning up to. Every part of it is drawn by code from [`program.json`](program.json) and the ledger, so none of it can flatter: the theatre shows the record and nothing else.

## Where the design comes from

| Source | What was taken from it |
| :--- | :--- |
| Medieval university seals (Heidelberg 1386, Bologna) | A round seal with a legend on the rim, a row of pearls and one central device. Heidelberg kept a silver seal for solemn use and a plain copy for daily use; the same split is kept here |
| Rules of heraldry, as restated for Finnish municipal arms in the twentieth century | One shield, one charge, two tinctures of which one is a metal, no letters on the shield, nothing shaded. It must be possible to redraw every crest from a one-line description |
| Renaissance printers and geometers (the Aldine anchor, Dürer's constructed letters, star charts and wind roses) | A device that is one simple silhouette, and a star built from a compass rose: four long points and four short |
| Yale, Harvard, MIT | A seal for ceremony and a simpler mark for daily use, because a seal does not survive small sizes |
| Generative identities (MIT Media Lab, Visit Nordkyn) | The identity is computed. Here the seal is drawn from the study record every time the ledger changes |
| Guild ladders, judo and go grades, contest ratings, medal ribbons | Ranks that need a demonstrated result and not just time served; honours shown as medals on striped ribbons |

What was left out on purpose: Latin and Greek, invented faculty, mottoes about excellence, gradients and glow, anything that reads as either medieval costume or science fiction.

## The arms

<img src="assets/identity/arms.svg" width="120" align="right" alt="The arms: a gold eight-point star on a midnight shield" />

A gold eight-point star on a midnight shield. *Zauberstern* means magic star. The star has four long points and four short ones, one point for each core course. Each point is split into a light and a dark facet, the way a compass rose is drawn.

Colours: midnight `#101B33`, gold `#C9A227`, paper `#F5F0E6`, ink `#14110F`.

Motto: *Stern für Stern*, star by star. On the site and the README it appears in German only, with no translation beside it.

<br clear="right" />

## The voice

One idea carries everything: **the lecture had nine hundred years. Time's up.** This is the university someone would invent tonight, and it teaches by dares.

- **The front page makes the reader feel something. The record proves it.** `docs/index.html` holds the belief, the star and the dares. Every table, rule and hash belongs on `docs/record.html`.
- **A course is introduced by its dare**, in the imperative and short enough to remember: *Build a database. Pull the plug. Lose nothing.* The title comes second. A dare must never contradict the course's pass bar.
- **Name the craft, never the certificate.** Exams, levels and vendor names are milestones. They belong in the pass bars on the record, and no course title or dare may carry one.
- **Never open with an apology, an inventory or an explanation.** Leave something for the reader to find.
- **An empty record is the opening scene.** The star is dark because the story is early.
- **Big claims need a big source.** A study earns its place on the front page by standing beside the idea it supports, in one or two plain sentences with a link. No statistics jargon there. Its limits are given in [`00_METHODS.md`](00_METHODS.md#the-case-for-learning-this-way), and a test checks that every study on the page is listed there.
- **The disclaimer is always there, in the footer, in full.** Confidence never becomes a claim to be accredited or to award a degree.


## The seal

<img src="assets/identity/seal.svg" width="220" align="right" alt="The ceremonial seal with every point lit" />

The seal sets the star inside a rim of 364 marks, one for each day of a year, with four small stars for the electives and four square bolts on the inner ring for the platform courses: the bedrock the star is fixed to. A crescent beside the star is the Mandarin course, which keeps its own orbit. The centre of the star stands for the mathematics foundation that the other courses rest on, and the ring round it for stochastic calculus, which is built on that foundation.

It exists in two forms. The **ceremonial seal**, shown here, has every point gold and is used on the handbook. The **living seal** on the README and the front page is drawn from the ledger:

- a point of the star is gold only when its core course has an outside result with a public link;
- a small star is gold only when its elective has one;
- a bolt is gold only when its platform course has one;
- the centre is gold only when the mathematics foundation has one, and the ring round it only when stochastic calculus has one;
- the crescent is gold only when Mandarin has one;
- a day on the rim is drawn in full only if a session was logged on it.

`make audit` fails if the published seal does not match the ledger, and a test checks that no point can be gold without a result.

<br clear="right" />

## Course crests

Every crest uses the same shield: a midnight band with the star, a field in the faculty colour, and one plain charge. The star in a crest is an outline until that course has its outside result; then it turns gold and so does the rim.

| Faculty | Colour | Courses and charges |
| :--- | :--- | :--- |
| Computing | blue `#1F5FA8` | `ALG-601` a branching tree, `SYS-601` three linked nodes, `CLD-502` a cloud, `DBS-701` a stack of discs, `SIL-701` a chip, `THY-801` a key |
| Finance | green `#1E6B4E` | `FIN-501` a ledger grid, `FIN-502` a balance, `QNT-801` a bell curve, `STO-601` a random path |
| Language and Music | purple `#6B3F8F` | `GER-402` a bridge, `MAN-401` a moon gate, `MUS-101` piano keys |
| Research | red `#9B2D2A` | `RES-901` a pair of dividers |

## Type

Three open typefaces, bundled in [`assets/fonts/`](assets/fonts/) under the SIL Open Font License, so the site and the PDFs look the same on every machine.

- **Fraunces** for headings and the seal's legend.
- **Source Serif 4** for reading.
- **JetBrains Mono** for course codes, labels and numbers.

Text inside the README images is drawn from stored letter outlines, because images on GitHub cannot load fonts.

## Rank and XP

Rank and XP are the game layer. They are computed by `scripts/gym_telemetry.py`; nothing is typed in. They are not evidence of anything.

**XP** rewards logged work, weighted by how it was recorded: an hour bracketed by outside clocks is worth more than an hour typed in afterwards, and a unit earned from an outside result is worth most of all. Hours beyond the weekly cap earn nothing, so the game never rewards overwork. The exact rates are in `program.json` under `standing.xp` and are printed in the README.

Reading earns XP only through tests: 15 for a unit passed closed-book, 25 more when it is passed again on the other form a week or more later, and 10 for a mixed set passed. The sitting must be timed by the tool, bracketed by outside clocks, and sat on a problem set whose hash was on the commitment register beforehand. Pages read, minutes spent and sittings typed in afterwards earn nothing, and a unit pays once however often it is sat.

**Rank** needs both XP and linked outside results. Logging alone stops at Scholar.

| Rank | XP needed | Outside results needed |
| :--- | ---: | ---: |
| Candidate | 0 | 0 |
| Scholar | 1,000 | 0 |
| Fellow | 5,000 | 1 |
| Senior Fellow | 12,000 | 3 |
| Master | 25,000 | 8 |
| Laureate | 40,000 | 19 |

**Honours** mark habits and milestones: the first logged session, a kept week, four kept weeks in a row, the first timed mock, well-calibrated recall, the first outside result, and so on. They carry service titles, from First Muster (the first logged session) to the Grand Order of the Zauberstern (a result in every course). Six belong to reading: First Sortie (first unit passed), The Counterattack (first unit retained), Combined Arms (first mixed set passed), The Scout's Eye (20 predictions within 10 points of the mark on average), Citadel Taken (every unit of one source retained) and The Marshal's Baton (every core source of one course retained). No ribbon borrows the name of a real military decoration. Each is awarded by the same script on the date the ledger first satisfies it, and shown as a medal. The full list is in `program.json` under `standing.honours`.

<img src="assets/status/honours.svg" width="100%" alt="All nineteen honours, drawn as medals on their ribbons" />

Each medal has its own ribbon and an emblem that fits its title. Its class shows in the metal: a beaded disc for service, a cut-metal rim around enamel for distinction, a star in a laurel wreath for an order, and a sunburst with a pleated rosette for the Grand Order alone. Gold bars across a ribbon mark steps up. The silk always has its colours; the metal stays dark until the honour is earned.

## How it is built

| File | What it does |
| :--- | :--- |
| [`scripts/heraldry.py`](scripts/heraldry.py) | The geometry of the star, shield, seal, crests, rank stars and medals, with one renderer for SVG and one for TikZ |
| [`scripts/build_dashboard.py`](scripts/build_dashboard.py) | Writes `assets/identity/`, `assets/status/`, `README.md`, `docs/index.html` and `docs/record.html` |
| [`scripts/build_handbook_data.py`](scripts/build_handbook_data.py) | Writes the same drawings into `handbook/courses.tex` for the PDFs |
| [`scripts/dev_build_glyphs.py`](scripts/dev_build_glyphs.py) | Run once when a typeface changes; it needs the `fonttools` package and writes `assets/fonts/glyphs.json` |

To change the name, motto, colours, ranks or honours, edit `program.json` and run `make pdfs`.
