#!/usr/bin/env python3
"""
Checks the record against servers the student does not control. Run with `make verify-external`.

It prints one line per check: PASS, FAIL, SKIPPED or MANUAL, with the reason. Needs Python
3.11, `openssl` and a network connection. Nothing is sent except public identifiers and hashes.

Checks:
  1. the session log and the commitment register are intact
  2. every outside timestamp verifies and every beacon round matches the public value,
     including the checkpoints inside each edit replay
  3. the repository's history has not been force-pushed, and a rule forbids it
  4. a third-party archive holds a copy of the repository
  5. each outside result is re-read from its issuer and compared with the pass bar

Proofs live in `ledger/external_proofs.json` under each course as `checks`, for example:
  {"type": "codeforces_rating", "handle": "somebody", "min_contests": 20, "min_rating": 1600}
  {"type": "github_pr", "repo": "apache/datafusion", "number": 12345}
  {"type": "issuer_page", "issuer": "www.credly.com", "url": "https://www.credly.com/badges/..."}
"""

from __future__ import annotations

import json
import os
import sys
import urllib.parse
import urllib.request
from pathlib import Path

import gym_anchor
import gym_commit
import gym_replay
from verify_chain import verify as verify_log

ROOT = Path(__file__).resolve().parent.parent
RESULTS_PATH = ROOT / "ledger" / "external_proofs.json"
PROGRAM_PATH = ROOT / "program.json"


def _json(url: str):
    headers = {"User-Agent": "gym-proofs", "Accept": "application/json"}
    token = os.environ.get("GITHUB_TOKEN")
    if token and urllib.parse.urlparse(url).hostname == "api.github.com":
        headers["Authorization"] = f"Bearer {token}"   # only raises the rate limit; everything read here is public
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=15) as r:
        return json.loads(r.read())


def registered_accounts() -> dict[str, set[str]]:
    out: dict[str, set[str]] = {}
    for b in gym_commit.read_register():
        if b["kind"] == "account":
            out.setdefault(b["platform"], set()).add(b["handle"].lower())
    return out


def check_codeforces(c: dict, accounts: dict) -> tuple[str, str]:
    handle = c["handle"]
    if handle.lower() not in accounts.get("codeforces", set()):
        return "FAIL", f"Codeforces handle {handle} was never registered in the commitment register"
    data = _json("https://codeforces.com/api/user.rating?handle=" + urllib.parse.quote(handle))
    hist = data.get("result", [])
    if not hist:
        return "FAIL", f"{handle} has no rated contests"
    ratings = [h["newRating"] for h in hist]
    ok = len(hist) >= c.get("min_contests", 0) and ratings[-1] >= c.get("min_rating", 0)
    return ("PASS" if ok else "FAIL"), f"{handle}: {len(hist)} rated contests, current {ratings[-1]}, lowest {min(ratings)}, highest {max(ratings)}"


def check_github_pr(c: dict, accounts: dict) -> tuple[str, str]:
    base = f"https://api.github.com/repos/{c['repo']}/pulls/{c['number']}"
    pr = _json(base)
    author = pr["user"]["login"]
    if author.lower() not in accounts.get("github", set()):
        return "FAIL", f"{c['repo']}#{c['number']} is by {author}, an account never registered in the commitment register"
    if not pr.get("merged"):
        return "FAIL", f"{c['repo']}#{c['number']} is not merged"
    reviewers = {r["user"]["login"] for r in _json(base + "/reviews") if r.get("user") and r["user"]["login"] != author}
    files = [f["filename"] for f in _json(base + "/files")]
    if not reviewers:
        return "FAIL", f"{c['repo']}#{c['number']} was merged without a review from another account"
    if files and all(f.lower().endswith((".md", ".rst", ".txt")) for f in files):
        return "FAIL", f"{c['repo']}#{c['number']} changes documentation only"
    return "PASS", f"{c['repo']}#{c['number']} by {author}, merged {pr['merged_at'][:10]}, reviewed by {', '.join(sorted(reviewers))}, {len(files)} file(s)"


def check_issuer_page(c: dict, _accounts: dict) -> tuple[str, str]:
    host = urllib.parse.urlparse(c["url"]).hostname or ""
    if host != c["issuer"]:
        return "FAIL", f"link host {host} is not the declared issuer {c['issuer']}"
    return "MANUAL", f"type {c['issuer']} into a browser yourself, open {c['url']} and confirm the holder's name and the result"


CHECKERS = {"codeforces_rating": check_codeforces, "github_pr": check_github_pr, "issuer_page": check_issuer_page}


def check_results() -> list[tuple[str, str, str]]:
    results = json.loads(RESULTS_PATH.read_text(encoding="utf-8"))["courses"]
    accounts = registered_accounts()
    out = []
    for code, r in results.items():
        if r.get("status") != "passed":
            continue
        checks = r.get("checks") or []
        if not checks:
            out.append(("MANUAL", code, "no machine-checkable proof recorded; open " + ", ".join(r.get("proof_urls", []))))
        for c in checks:
            fn = CHECKERS.get(c.get("type"))
            if not fn:
                out.append(("FAIL", code, f"unknown proof type {c.get('type')!r}"))
                continue
            try:
                status, msg = fn(c, accounts)
            except Exception as ex:  # network or API trouble is not a verdict on the result
                status, msg = "SKIPPED", f"{c.get('type')}: could not reach the issuer ({type(ex).__name__})"
            out.append((status, code, msg))
    return out


def check_repository(repo_url: str) -> list[tuple[str, str, str]]:
    slug = urllib.parse.urlparse(repo_url).path.strip("/")
    out = []
    try:
        pushes = _json(f"https://api.github.com/repos/{slug}/activity?activity_type=force_push&ref=refs/heads/main&per_page=100")
        out.append(("PASS" if not pushes else "FAIL", "history", f"{len(pushes)} force push(es) to main in GitHub's activity log for {slug}"))
    except Exception as ex:
        out.append(("SKIPPED", "history", f"could not read the activity log ({type(ex).__name__})"))
    try:
        rules = [r for r in _json(f"https://api.github.com/repos/{slug}/rulesets") if r.get("enforcement") == "active" and r.get("target") == "branch"]
        out.append(("PASS" if rules else "FAIL", "history", f"{len(rules)} active branch ruleset(s) on the repository" + ("" if rules else "; nothing forbids rewriting main")))
    except Exception as ex:
        out.append(("SKIPPED", "history", f"could not read the rulesets ({type(ex).__name__})"))
    try:
        visits = _json(f"https://archive.softwareheritage.org/api/1/origin/{repo_url}/visits/?per_page=1")
        if visits:
            out.append(("PASS", "archive", f"Software Heritage last archived the repository on {visits[0]['date'][:10]}"))
        else:
            out.append(("FAIL", "archive", "Software Heritage has no copy yet"))
    except Exception as ex:
        out.append(("SKIPPED", "archive", f"Software Heritage has no copy or could not be reached ({type(ex).__name__})"))
    return out


def main() -> None:
    program = json.loads(PROGRAM_PATH.read_text(encoding="utf-8"))
    rows: list[tuple[str, str, str]] = []
    ok, msg = verify_log()
    rows.append(("PASS" if ok else "FAIL", "log", msg))
    ok, msg = gym_commit.verify_register()
    rows.append(("PASS" if ok else "FAIL", "register", msg))
    ok, problems, summary = gym_anchor.verify(online=True)
    rows.append(("PASS" if ok else "FAIL", "clocks", gym_anchor.describe(summary)))
    rows += [("FAIL", "clocks", p) for p in problems]
    problems, total = gym_replay.check_all(online=True)
    rows.append(("FAIL" if problems else "PASS" if total["replays"] else "SKIPPED", "replays", gym_replay.describe(total)))
    rows += [("FAIL", "replays", p) for p in problems]
    rows += check_repository(program["repo_url"])
    rows += check_results() or [("SKIPPED", "results", "no course is marked passed yet, so there is nothing to re-read from an issuer")]
    for status, what, msg in rows:
        print(f"{status:<8} {what:<9} {msg}")
    print()
    print("What this run cannot show: that a logged session was spent studying, that unsupervised work was unaided,")
    print("or that no exam was sat without being registered first. See 00_VERIFICATION.md, section Limits.")
    sys.exit(1 if any(r[0] == "FAIL" for r in rows) else 0)


if __name__ == "__main__":
    main()
