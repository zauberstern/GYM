#!/usr/bin/env python3
"""
GYM: Reading Guide Generator (`scripts/build_reading_guides.py`).

Generates 100% original, public-distribution-safe reading guides for all local
reading-list files (`.pdf`, `.epub`, `.zip`) without EVER scraping verbatim body prose,
verbatim textbook exercises, copyright notices, or leaking shadow-library filename tags.

Each digest includes:
  - Clean bibliographic metadata (format + page/archive size via pdfinfo/zipfile only)
  - Problem Space (what fails without this mental model/skill)
  - Solution Space (core architectural/linguistic invariants & mechanisms)
  - End-to-End Trade-Off Matrix (Pros, Cons, Blind Spots & Alternatives)
  - Clean Non-Verbatim Thematic Mastery Map
  - Adversarial Oral Defense & FSRS Active-Recall Cards (`<!-- Q: ... --><!-- A: ... -->`)
"""

from __future__ import annotations

import re
import subprocess
import unicodedata
import zipfile
from pathlib import Path

from reading_catalog_core import ALG_CATALOG, DBMS_CATALOG, SIL_CATALOG
from reading_catalog_de import DE_CATALOG
from reading_catalog_sys import SYS_CATALOG

ROOT = Path(__file__).resolve().parent.parent

# Patterns stripped from raw local filenames so zero shadow-library or noise strings ever enter Git.
CLEAN_PATTERNS = [
    re.compile(r"\(\s*z-?lib[^)]*\)", re.IGNORECASE),
    re.compile(r"\(\s*1lib[^)]*\)", re.IGNORECASE),
    re.compile(r"z-?library", re.IGNORECASE),
    re.compile(r"1lib\.sk", re.IGNORECASE),
    re.compile(r"z-?lib\.sk", re.IGNORECASE),
    re.compile(r"^\(\d{10,13}\)\s*"),
    re.compile(r"^_-\s*"),
]


def sanitize_title(raw_stem: str) -> str:
    s = unicodedata.normalize("NFC", raw_stem)
    for pat in CLEAN_PATTERNS:
        s = pat.sub("", s)
    s = re.sub(r"\s+", " ", s).strip(" -_.,;")
    return s


def slugify(name: str) -> str:
    clean = sanitize_title(name)
    # Transliterate common German umlauts cleanly for ASCII URLs
    for k, v in [("ä", "ae"), ("ö", "oe"), ("ü", "ue"), ("ß", "ss"), ("Ä", "Ae"), ("Ö", "Oe"), ("Ü", "Ue")]:
        clean = clean.replace(k, v)
    s = re.sub(r"[^a-zA-Z0-9]+", "_", clean).strip("_").lower()
    return s[:68]


def get_factual_size(path: Path) -> str:
    ext = path.suffix.lower()
    if ext == ".pdf":
        try:
            info = subprocess.check_output(["pdfinfo", str(path)], stderr=subprocess.DEVNULL, timeout=10).decode("utf-8", errors="ignore")
            m = re.search(r"Pages:\s+(\d+)", info)
            if m:
                return f"{int(m.group(1))} pages"
        except Exception:
            pass
        return "PDF volume"
    if ext == ".epub":
        try:
            with zipfile.ZipFile(path, "r") as zf:
                return f"{len(zf.namelist())} EPUB spine items"
        except Exception:
            return "EPUB volume"
    if ext == ".zip":
        try:
            with zipfile.ZipFile(path, "r") as zf:
                files = [n for n in zf.namelist() if not n.endswith("/") and "__MACOSX" not in n]
                return f"{len(files)} archive media files"
        except Exception:
            return "Audio/media archive"
    return "Reference volume"


def match_catalog(raw_stem: str, catalog: list[dict]) -> dict:
    norm = unicodedata.normalize("NFC", raw_stem).lower()
    for entry in catalog:
        tokens = [t.strip() for t in entry["match"].split("|") if t.strip()]
        if any(tok in norm for tok in tokens):
            return entry
    raise ValueError(f"No bespoke catalog entry matched local book: {raw_stem}")


def render_digest(
    *,
    clean_volume_title: str,
    entry: dict,
    course_tag: str,
    ext: str,
    size_label: str,
) -> str:
    problem_bullets = "\n".join(f"{i}. {p}" for i, p in enumerate(entry["problem"], 1))
    solution_bullets = "\n".join(f"{i}. {s}" for i, s in enumerate(entry["solution"], 1))
    tradeoff_rows = "\n".join(
        f"| **{dim}** | {pro} | {con} | {alt} |"
        for dim, pro, con, alt in entry["tradeoffs"]
    )
    unit_lines = "\n".join(f"- [ ] **{i:02d}.** {u}" for i, u in enumerate(entry["units"], 1))
    qa_blocks = "\n\n".join(f"<!-- Q: {q} -->\n<!-- A: {a} -->" for q, a in entry["qa"])

    return f"""# Reading Guide: {clean_volume_title}

- **Work:** *{entry["title"]}*: {entry["authors"]}
- **Track / Course:** `{course_tag}`
- **Why it is on the list:** {entry["role"]}
- **Format & Scope:** `{ext.lstrip('.').upper()}` · `{size_label}` (raw file locally gitignored; never tracked)
- **What this file is:** A pre-reading outline written before the book was read. It contains no text from the book and is not evidence that the book has been read. My own notes go in section 6.

---

## 1. The problem the book addresses

{problem_bullets}

---

## 2. Main ideas

{solution_bullets}

---

## 3. Trade-offs

| Choice | Works well when | Breaks down when | Alternatives |
| :--- | :--- | :--- | :--- |
{tradeoff_rows}

---

## 4. Topics to cover

*Before each topic, write two questions it should answer. Tick it off only after explaining it from memory with the book closed.*

{unit_lines}

---

## 5. Recall questions

{qa_blocks}

---

## 6. My notes
*Write notes from memory here after reading. Add `<!-- Q: ... --><!-- A: ... -->` cards and run `make sync` to schedule them.*
"""


def process_reading_list(src_dir: Path, out_dir: Path, domain: str, catalog: list[dict]) -> list[dict]:
    out_dir.mkdir(parents=True, exist_ok=True)
    # Remove stale auto-generated digests so zero legacy/dirty filenames persist
    for old_md in out_dir.glob("*.md"):
        old_md.unlink()

    raw_files = sorted(
        f for f in src_dir.rglob("*")
        if f.is_file() and f.suffix.lower() in {".pdf", ".epub", ".zip"} and "digests" not in f.parts
    )
    records = []
    for idx, f in enumerate(raw_files, 1):
        ext = f.suffix.lower()
        rel_cat = f.parent.relative_to(src_dir).as_posix() if f.parent != src_dir else "core"
        clean_vol = sanitize_title(f.stem)
        entry = match_catalog(f.stem, catalog)
        size_lbl = get_factual_size(f)
        slug = f"{idx:02d}_{slugify(f.stem)}.md"
        course_tag = f"GER-402 ({entry['level']})" if domain == "deutsch" else entry["course"]

        digest_md = render_digest(
            clean_volume_title=clean_vol,
            entry=entry,
            course_tag=course_tag,
            ext=ext,
            size_label=size_lbl,
        )
        (out_dir / slug).write_text(digest_md, encoding="utf-8")
        records.append({
            "idx": idx,
            "title": clean_vol[:82],
            "ext": ext.lstrip(".").upper(),
            "cat": rel_cat,
            "course": course_tag,
            "units": size_lbl,
            "chapters": len(entry["units"]),
            "slug": slug,
        })

    rows = "\n".join(
        f"| `{r['idx']:02d}` | `{r['course']}` | [{r['title']}]({r['slug']}) | `{r['ext']}` | `{r['units']}` | `{r['chapters']}` |"
        for r in records
    )
    index_md = f"""# 00: Reading List Synthesis Index ({domain.upper()})

- **Total Local Sources Synthesized:** `{len(records)} / {len(records)} (100.0%)`
- **What these are:** Pre-reading outlines written before the books were read. Each lists what to look for and what to be able to answer afterwards. They contain no text from the books and are not evidence that a book has been read. The source files stay out of Git.

| # | Track / Level | Reading Guide | Type | Scope | Topics |
| :-: | :--- | :--- | :---: | :---: | :-: |
{rows}
"""
    (out_dir / "00_INDEX.md").write_text(index_md, encoding="utf-8")
    return records


def main() -> None:
    sys_recs = process_reading_list(
        ROOT / "05_system_design_and_eng" / "01_readings",
        ROOT / "05_system_design_and_eng" / "01_readings" / "digests",
        "sysdesign_eng",
        SYS_CATALOG,
    )
    de_recs = process_reading_list(
        ROOT / "03_deutsch_c2" / "01_readings",
        ROOT / "03_deutsch_c2" / "01_readings" / "digests",
        "deutsch",
        DE_CATALOG,
    )
    dbms_recs = process_reading_list(
        ROOT / "06_dbms_and_oss_creator" / "01_readings",
        ROOT / "06_dbms_and_oss_creator" / "01_readings" / "digests",
        "dbms_formal_methods",
        DBMS_CATALOG,
    )
    alg_recs = process_reading_list(
        ROOT / "07_algorithmic_thinker" / "01_readings",
        ROOT / "07_algorithmic_thinker" / "01_readings" / "digests",
        "algorithms_icpc",
        ALG_CATALOG,
    )
    sil_recs = process_reading_list(
        ROOT / "08_os_compilers_and_silicon" / "01_readings",
        ROOT / "08_os_compilers_and_silicon" / "01_readings" / "digests",
        "systems_silicon_perf",
        SIL_CATALOG,
    )

    aws_raw = len([f for f in (ROOT / "02_aws_solutions_architect" / "prep material").rglob("*") if f.is_file() and f.suffix.lower() in {".pdf", ".epub"}])
    aws_sum = len([f for f in (ROOT / "02_aws_solutions_architect" / "references" / "summaries").glob("*.md")])
    xl_raw = len([f for f in (ROOT / "excel-portfolio" / "resources").rglob("*") if f.is_file() and f.suffix.lower() in {".pdf", ".epub"}])
    xl_sum = len([f for f in (ROOT / "excel-portfolio" / "docs" / "resources").glob("*.md") if f.name != "00-INDEX.md"])

    total_raw = aws_raw + xl_raw + len(sys_recs) + len(de_recs) + len(dbms_recs) + len(alg_recs) + len(sil_recs)
    total_digests = min(aws_raw, aws_sum) + min(xl_raw, xl_sum) + len(sys_recs) + len(de_recs) + len(dbms_recs) + len(alg_recs) + len(sil_recs)
    pct = (total_digests / max(total_raw, 1)) * 100.0

    print(f"[EXTRACTOR] AWS       : {aws_sum} summaries / {aws_raw} raw books")
    print(f"[EXTRACTOR] Excel/Fin : {xl_sum} digests   / {xl_raw} raw books")
    print(f"[EXTRACTOR] SysDesign : {len(sys_recs)} digests  / {len(sys_recs)} raw books")
    print(f"[EXTRACTOR] Deutsch   : {len(de_recs)} digests  / {len(de_recs)} raw books")
    print(f"[EXTRACTOR] DBMS/TLA+ : {len(dbms_recs)} digests   / {len(dbms_recs)} raw books")
    print(f"[EXTRACTOR] Alg/ICPC  : {len(alg_recs)} digests   / {len(alg_recs)} raw books")
    print(f"[EXTRACTOR] Sys/Perf  : {len(sil_recs)} digests   / {len(sil_recs)} raw books")
    print(f"[EXTRACTOR] READING GUIDES WRITTEN: {total_digests} / {total_raw} ({pct:.1f}%)")


if __name__ == "__main__":
    main()
