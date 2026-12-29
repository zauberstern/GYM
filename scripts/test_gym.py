#!/usr/bin/env python3
"""
Tests for the study-record tools. Run with `make test`.

Every test that writes uses a temporary directory; the real ledger is only read.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPTS_DIR))
os.environ["GYM_OFFLINE"] = "1"  # tests never touch the network or the real anchors

import gym_anchor
import gym_audit
import gym_commit
import gym_fsrs
import gym_mnemonic
import gym_replay
import gym_telemetry
import gym_tracker
import gym_watch
import heraldry
import verify_chain


class TestGymSystem(unittest.TestCase):
    def test_chain_integrity_and_tamper_detection(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            orig_ledger = verify_chain.LEDGER_PATH
            orig_root = verify_chain.ROOT
            try:
                tmp_path = Path(tmp)
                verify_chain.ROOT = tmp_path
                verify_chain.LEDGER_PATH = tmp_path / "chain.jsonl"

                b0 = {
                    "index": 0, "timestamp_utc": "2026-12-18T10:00:00Z",
                    "prev_hash": "0" * 64, "course": "GENESIS", "kind": "genesis", "evidence": "self_reported",
                    "block": "practice", "duration_min": 0.0, "artifact": "Genesis", "note": "",
                }
                b0["block_hash"] = verify_chain.canonical_hash(b0)

                b1 = {
                    "index": 1, "timestamp_utc": "2026-12-18T11:00:00Z",
                    "prev_hash": b0["block_hash"], "course": "CLD-502", "kind": "study", "evidence": "self_reported",
                    "block": "lab", "duration_min": 60.0, "artifact": "Lab L01", "note": "clean",
                }
                b1["block_hash"] = verify_chain.canonical_hash(b1)

                verify_chain.LEDGER_PATH.write_text(
                    json.dumps(b0) + "\n" + json.dumps(b1) + "\n", encoding="utf-8"
                )
                ok, _ = verify_chain.verify()
                self.assertTrue(ok)

                # Tamper 1 field -> MUST fail
                b1_tampered = dict(b1, duration_min=600.0)
                verify_chain.LEDGER_PATH.write_text(
                    json.dumps(b0) + "\n" + json.dumps(b1_tampered) + "\n", encoding="utf-8"
                )
                ok_tampered, msg = verify_chain.verify()
                self.assertFalse(ok_tampered)
                self.assertIn("Tampered payload", msg)

                # Non-monotonic backdated timestamp -> MUST fail
                b1_back = dict(b1, timestamp_utc="2026-12-18T09:00:00Z")
                b1_back["block_hash"] = verify_chain.canonical_hash(b1_back)
                verify_chain.LEDGER_PATH.write_text(
                    json.dumps(b0) + "\n" + json.dumps(b1_back) + "\n", encoding="utf-8"
                )
                ok_back, msg_back = verify_chain.verify()
                self.assertFalse(ok_back)
                self.assertIn("Non-monotonic timestamp", msg_back)
            finally:
                verify_chain.LEDGER_PATH = orig_ledger
                verify_chain.ROOT = orig_root

    def test_merkle_trace_verification(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            orig_root = verify_chain.ROOT
            try:
                tmp_path = Path(tmp)
                verify_chain.ROOT = tmp_path
                trace_file = tmp_path / "trace.jsonl"
                ticks = []
                hashes = []
                for i in range(3):
                    e = {"tick": i, "timestamp_utc": f"2026-12-18T10:0{i}:00Z", "total_bytes": 100 * (i + 1)}
                    h = hashlib.sha256(json.dumps(e, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
                    e["tick_hash"] = h
                    ticks.append(e)
                    hashes.append(h)
                trace_file.write_text("\n".join(json.dumps(t) for t in ticks) + "\n", encoding="utf-8")
                root_hash = verify_chain.merkle_root(hashes)

                ok, _ = verify_chain.verify_trace("trace.jsonl", root_hash)
                self.assertTrue(ok)

                # A short prefix is not accepted as proof
                ok_short, _ = verify_chain.verify_trace("trace.jsonl", root_hash[:8])
                self.assertFalse(ok_short)

                # Wrong Merkle prefix -> MUST fail
                ok_bad, _ = verify_chain.verify_trace("trace.jsonl", "deadbeefdeadbeef")
                self.assertFalse(ok_bad)
            finally:
                verify_chain.ROOT = orig_root

    def test_fsrs_dsr_and_successive_relearning(self) -> None:
        card = {"reps": 0, "difficulty": 5.0, "stability": 0.0, "criterion_streak": 0, "mastered": False}
        # First Easy -> stability starts at 7.5d, streak = 1
        card = gym_fsrs.update_dsr(card, rating=4, elapsed_days=0.0)
        self.assertEqual(card["criterion_streak"], 1)
        self.assertFalse(card["mastered"])

        # Second Good after 7 days -> stability grows, streak = 2
        card = gym_fsrs.update_dsr(card, rating=3, elapsed_days=7.0)
        self.assertEqual(card["criterion_streak"], 2)
        self.assertGreater(card["stability"], 7.5)

        # Third Easy after 15 days -> streak = 3 & stability >= 21d -> MASTERED
        card = gym_fsrs.update_dsr(card, rating=4, elapsed_days=15.0)
        self.assertEqual(card["criterion_streak"], 3)
        self.assertTrue(card["mastered"])

        # Lapse (Again) -> streak resets to 0, mastered -> False
        card = gym_fsrs.update_dsr(card, rating=1, elapsed_days=20.0)
        self.assertEqual(card["criterion_streak"], 0)
        self.assertFalse(card["mastered"])

    def test_mnemonic_ignores_fenced_code_blocks(self) -> None:
        sample = """
Real note:
<!-- Q: What does SSI detect? -->
<!-- A: Dangerous rw-antidependency cycles. -->

Example inside code block (MUST be ignored):
```markdown
<!-- Q: Example prompt? -->
<!-- A: Example answer. -->
```
"""
        pairs = gym_mnemonic.extract_qa_pairs(sample)
        self.assertEqual(len(pairs), 1)
        self.assertEqual(pairs[0][0], "What does SSI detect?")

    def test_watcher_ignores_ds_store_and_pycache(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp)
            (p / "lab.rs").write_text("fn main() {}\n", encoding="utf-8")
            (p / ".DS_Store").write_bytes(b"\x00\x01junk")
            (p / "__pycache__").mkdir()
            (p / "__pycache__" / "x.pyc").write_bytes(b"pyc")
            snap = gym_watch.snapshot_targets([p])
            self.assertEqual(snap["file_count"], 1)

    def test_docs_html_has_zero_parent_escapes(self) -> None:
        docs_html = SCRIPTS_DIR.parent / "docs" / "index.html"
        if docs_html.exists():
            txt = docs_html.read_text(encoding="utf-8")
            self.assertNotIn('src="../', txt)
            self.assertNotIn('href="../', txt)

    def test_public_distribution_hygiene(self) -> None:
        root = SCRIPTS_DIR.parent
        forbidden = ("z-library", "z_library", "1lib.sk", "z-lib.", "copyright act", "all rights reserved")
        digest_dirs = [
            root / "02_aws_solutions_architect" / "references" / "summaries",
            root / "03_deutsch_c2" / "01_readings" / "digests",
            root / "05_system_design_and_eng" / "01_readings" / "digests",
            root / "06_dbms_and_oss_creator" / "01_readings" / "digests",
            root / "07_algorithmic_thinker" / "01_readings" / "digests",
            root / "08_os_compilers_and_silicon" / "01_readings" / "digests",
            root / "excel-portfolio" / "docs" / "resources",
        ]
        for d in digest_dirs:
            if not d.exists():
                continue
            for md in d.glob("*.md"):
                low_name = md.name.lower()
                low_body = md.read_text(encoding="utf-8").lower()
                for token in forbidden:
                    self.assertNotIn(token, low_name, f"Forbidden token '{token}' in filename {md}")
                    self.assertNotIn(token, low_body, f"Forbidden token '{token}' in body of {md}")

    def test_docs_html_assets_exist(self) -> None:
        docs_dir = SCRIPTS_DIR.parent / "docs"
        docs_html = docs_dir / "index.html"
        if not docs_html.exists():
            return
        txt = docs_html.read_text(encoding="utf-8")
        for attr in re.findall(r'(?:src|href)="([^"]+)"', txt):
            if attr.startswith(("http://", "https://", "mailto:", "#", "data:")):
                continue
            target = (docs_dir / attr.split("#")[0]).resolve()
            self.assertTrue(target.exists(), f"Missing GitHub Pages asset in docs/index.html: {attr}")

    def test_zero_broken_relative_markdown_links(self) -> None:
        root = SCRIPTS_DIR.parent
        tracked = subprocess.check_output(["git", "-C", str(root), "ls-files"], text=True).splitlines()
        link_re = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
        for rel in tracked:
            if not rel.endswith(".md"):
                continue
            p = root / rel
            if not p.exists():
                continue
            txt = re.sub(r"```.*?```", "", p.read_text(encoding="utf-8", errors="ignore"), flags=re.S)
            for m in link_re.finditer(txt):
                target = m.group(1).strip().split()[0]
                if target.startswith(("http://", "https://", "mailto:", "#", "file://")):
                    continue
                target_path = target.split("#")[0]
                if not target_path:
                    continue
                resolved = (p.parent / target_path).resolve()
                self.assertTrue(resolved.exists(), f"Broken markdown link in {rel}: {target}")

    def test_zero_repo_wide_privacy_or_copyright_leaks(self) -> None:
        root = SCRIPTS_DIR.parent
        tracked = subprocess.check_output(["git", "-C", str(root), "ls-files"], text=True).splitlines()
        forbidden_tokens = ("z-library", "z_library", "1lib.sk", "z-lib.", "alina", "frankfurt_date_vault")
        for rel in tracked:
            low = rel.lower()
            # Never track raw copyrighted books or private studio directories
            if low.endswith((".epub", ".zip", ".djvu", ".mobi")):
                self.fail(f"Forbidden raw archive/book tracked in Git: {rel}")
            if low.endswith(".pdf") and not (low.startswith("handbook/") or low.startswith("docs/handbook/")):
                self.fail(f"Forbidden third-party PDF tracked in Git: {rel}")
            for tok in ("youtube_studio", "date_vault", "alina", "z_library", "z-library", "1lib"):
                self.assertNotIn(tok, low, f"Forbidden tracked path: {rel}")
            if not low.endswith((".md", ".tex", ".html", ".yml", ".yaml")):
                continue
            p = root / rel
            if not p.exists():
                continue
            body = p.read_text(encoding="utf-8", errors="ignore").lower()
            for tok in forbidden_tokens:
                self.assertNotIn(tok, body, f"Forbidden token '{tok}' leaked in {rel}")

    def test_results_file_matches_program(self) -> None:
        root = SCRIPTS_DIR.parent
        program = json.loads((root / "program.json").read_text(encoding="utf-8"))
        results = gym_telemetry.load_results()
        self.assertEqual(len(program["courses"]), 13)
        self.assertEqual(gym_audit.check_results(program, results), [])
        self.assertEqual(gym_audit.check_requirements_doc(program), [])
        self.assertEqual(gym_audit.check_workload(program), [])

    def test_passed_without_proof_is_rejected(self) -> None:
        program = {"courses": [{"code": "CLD-502"}]}
        no_link = {"CLD-502": {"status": "passed", "date": "2027-03-01", "proof_urls": []}}
        self.assertTrue(gym_audit.check_results(program, no_link))
        self.assertFalse(gym_telemetry.is_passed(no_link["CLD-502"]))
        linked = {"CLD-502": {"status": "passed", "date": "2027-03-01", "proof_urls": ["https://www.credly.com/badges/example"]}}
        self.assertEqual(gym_audit.check_results(program, linked), [])
        self.assertTrue(gym_telemetry.is_passed(linked["CLD-502"]))

    def test_hours_never_earn_units(self) -> None:
        """Log 500 self-reported hours in a temporary ledger: units earned must stay at zero."""
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp) / "chain.jsonl"
            saved = (gym_tracker.LEDGER_PATH, gym_telemetry.LEDGER_PATH, verify_chain.LEDGER_PATH)
            try:
                gym_tracker.LEDGER_PATH = gym_telemetry.LEDGER_PATH = verify_chain.LEDGER_PATH = tmp_path
                gym_tracker.cmd_init(None)
                for _ in range(5):
                    gym_tracker.append_block(course="CLD-502", kind="study", evidence="self_reported", duration_min=6000, artifact="claimed")
                gym_tracker.append_block(course="CLD-502", kind="score", evidence="timed", duration_min=130, artifact="Practice set 1",
                                         block="exam", extra={"score": 47, "max_score": 65, "timed": True})
                ok, _ = verify_chain.verify()
                self.assertTrue(ok)
                s = gym_telemetry.compute_stats()
                cld = next(c for c in s["courses"] if c["code"] == "CLD-502")
                self.assertGreater(cld["logged_h"], 500)
                self.assertEqual(s["units_earned"], 0)
                self.assertEqual(len(cld["scores"]), 1)
                self.assertAlmostEqual(cld["scores"][0]["pct"], 100 * 47 / 65, places=1)
                self.assertGreater(s["hours"]["by_evidence"]["self_reported"], 0)
            finally:
                gym_tracker.LEDGER_PATH, gym_telemetry.LEDGER_PATH, verify_chain.LEDGER_PATH = saved

    def test_unknown_course_is_refused(self) -> None:
        with self.assertRaises(ValueError):
            gym_tracker.append_block(course="XYZ-999", kind="study", evidence="self_reported", duration_min=10, artifact="x")

    def test_card_course_comes_from_nearest_heading(self) -> None:
        root = SCRIPTS_DIR.parent
        text = "## `ALG-601`: Algorithms\n\ncard one\n\n## `DBS-701`: Databases\n\ncard two\n"
        path = root / "00_ADVANCED_PROBLEMS.md"
        self.assertEqual(gym_mnemonic.infer_course(path, text, text.index("card one")), "ALG-601")
        self.assertEqual(gym_mnemonic.infer_course(path, text, text.index("card two")), "DBS-701")
        self.assertEqual(gym_mnemonic.infer_course(root / "02_aws_solutions_architect" / "README.md"), "CLD-502")

    def test_recall_calibration(self) -> None:
        self.assertEqual(gym_telemetry.calibration([])["n"], 0)
        reviews = [{"predicted_recall": 0.9, "recalled": i < 8} for i in range(10)]
        cal = gym_telemetry.calibration(reviews + [{"predicted_recall": None, "recalled": True}])
        self.assertEqual(cal["n"], 10)
        self.assertEqual(cal["predicted_pct"], 90.0)
        self.assertEqual(cal["measured_pct"], 80.0)
        self.assertEqual(cal["gap_pts"], -10.0)
        self.assertFalse(cal["enough"])

    def test_logging_alone_cannot_raise_rank_past_scholar(self) -> None:
        """A year of logged hours with no outside result: XP grows, rank stops at Scholar, hours over the cap earn nothing."""
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp) / "chain.jsonl"
            saved = (gym_tracker.LEDGER_PATH, gym_telemetry.LEDGER_PATH, verify_chain.LEDGER_PATH)
            try:
                gym_tracker.LEDGER_PATH = gym_telemetry.LEDGER_PATH = verify_chain.LEDGER_PATH = tmp_path
                program = gym_tracker.load_program()
                cap = program["workload_rule"]["weekly_hours_cap"]
                rate = program["standing"]["xp"]["per_hour"]["self_reported"]
                chain, prev = [], "0" * 64
                for week in range(60):
                    for day in range(6):
                        ts = (gym_telemetry.datetime(2027, 1, 4, 9, tzinfo=gym_telemetry.timezone.utc) + gym_telemetry.timedelta(days=7 * week + day))
                        b = {"index": len(chain), "timestamp_utc": ts.strftime("%Y-%m-%dT%H:%M:%SZ"), "prev_hash": prev, "course": "CLD-502",
                             "kind": "study", "evidence": "timed", "block": "practice", "duration_min": 600.0, "artifact": "claimed", "note": ""}
                        b["block_hash"] = prev = verify_chain.canonical_hash(b)
                        chain.append(b)
                tmp_path.write_text("".join(json.dumps(b) + "\n" for b in chain), encoding="utf-8")
                st = gym_telemetry.compute_stats()["standing"]
                self.assertEqual(st["xp"], 60 * cap * rate, "60 h weeks earn XP for 45 h only, and unanchored timed hours count as self-reported")
                self.assertGreater(st["xp"], program["standing"]["ranks"][2]["min_xp"])
                self.assertEqual(st["rank"], "Scholar")
                self.assertEqual(st["kept_weeks"], 0, "weeks over the cap are not kept weeks")
            finally:
                gym_tracker.LEDGER_PATH, gym_telemetry.LEDGER_PATH, verify_chain.LEDGER_PATH = saved

    def test_outside_clock_rules(self) -> None:
        self.assertEqual(len(gym_anchor.timestamp_query("ab" * 32)), 59)
        rnd = 35247728
        born = gym_anchor.round_time(rnd)
        line = {"index": 0, "timestamp_utc": (born - gym_telemetry.timedelta(days=30)).strftime("%Y-%m-%dT%H:%M:%SZ"), "kind": "study",
                "evidence": "self_reported", "duration_min": 60.0, "beacon": {"net": "quicknet", "round": rnd, "randomness": "00"}, "block_hash": "ab" * 32}
        problems, _ = gym_anchor.check_lines("unit_test", [line])
        self.assertTrue(any("first published" in p for p in problems), "a line dated before its beacon value existed must be rejected")
        honest = dict(line, timestamp_utc=(born + gym_telemetry.timedelta(minutes=60)).strftime("%Y-%m-%dT%H:%M:%SZ"), evidence="timed")
        self.assertEqual(gym_anchor.check_lines("unit_test", [honest])[0], [])
        padded = dict(honest, duration_min=240.0)
        self.assertTrue(gym_anchor.check_lines("unit_test", [padded])[0], "a timed session cannot claim to have started before its beacon")
        ok, problems, _ = gym_anchor.verify()
        self.assertTrue(ok, f"the real ledger's outside timestamps must verify: {problems}")

    def test_commitment_register_rules(self) -> None:
        root = SCRIPTS_DIR.parent
        program = json.loads((root / "program.json").read_text(encoding="utf-8"))
        ok, msg = gym_commit.verify_register()
        self.assertTrue(ok, msg)
        self.assertEqual(gym_commit.check(program, gym_telemetry.load_results()), [])
        with tempfile.TemporaryDirectory() as tmp:
            saved = gym_commit.REGISTER_PATH
            try:
                gym_commit.REGISTER_PATH = Path(tmp) / "commitments.jsonl"
                gym_commit.cmd_init(None)
                unannounced = {"CLD-502": {"status": "passed", "date": "2099-01-01", "proof_urls": ["https://example.org/x"], "attempts": []}}
                self.assertTrue(any("no booking" in p for p in gym_commit.check(program, unannounced)))
                b = gym_commit.append("booking", course="CLD-502", what="SAA-C03", due="2020-01-01", attempt=1)
                self.assertTrue(any("no recorded outcome" in p for p in gym_commit.check(program, {})))
                gym_commit.append("outcome", booking_index=b["index"], course="CLD-502", result="failed", score="")
                self.assertEqual(gym_commit.check(program, {}), [])
                self.assertEqual(gym_commit.attempts_summary()["CLD-502"]["failed"], 1)
                moved = json.loads(json.dumps(program))
                moved["courses"][0]["pass_bar"] = "something easier"
                self.assertTrue(any("not the one last registered" in p for p in gym_commit.check(moved, {})))
            finally:
                gym_commit.REGISTER_PATH = saved

    def test_recorded_defence_rules(self) -> None:
        program = json.loads((SCRIPTS_DIR.parent / "program.json").read_text(encoding="utf-8"))
        pool = {part: gym_commit.defence_pool("GER-402", [], part)[part] for part in gym_commit.bank_parts("GER-402")}
        self.assertEqual(sorted(pool), ["listening", "reading", "speaking", "writing"], "German is defended in all four skills")
        self.assertEqual(gym_commit.required_parts(program, "GER-402"), {k: 1 for k in pool})
        self.assertEqual(gym_commit.required_parts(program, "SYS-601"), {"": 3, "exam": 1}, "three design defences and one exam paper")
        self.assertEqual(gym_commit.required_parts(program, "MUS-101"), {"": 1}, "a tier B course with no entry needs one defence")
        self.assertEqual(gym_commit.required_parts(program, "CLD-502"), {}, "a test-centre exam needs no defence")
        for code in program["defence_rule"]["required"]:
            for part in gym_commit.required_parts(program, code):
                if part:
                    self.assertGreaterEqual(len(gym_commit.defence_pool(code, [], part).get(part, [])), 3, f"{code} {part}: the beacon needs at least three papers to pick from")
        for c in program["courses"]:
            if gym_commit.required_parts(program, c["code"]):
                keys = [c["code"]] + (["exam"] if "exam" in gym_commit.required_parts(program, c["code"]) else [])
                self.assertTrue(any(k in program["defence_rule"]["pass_criteria"] for k in keys), f"{c['code']} is defended but has no published pass mark")
        self.assertEqual(gym_commit.defence_picks("aa", "GER-402", pool), gym_commit.defence_picks("aa", "GER-402", pool))
        seen = {json.dumps(gym_commit.defence_picks(format(i, "x"), "GER-402", pool), sort_keys=True) for i in range(40)}
        self.assertGreater(len(seen), 20, "different beacon values must pick different material")
        self.assertTrue(gym_commit.defence_pool("ALG-601", []), "every course without a bank falls back to its advanced problems")
        passed = {"GER-402": {"status": "passed", "date": "2099-01-01", "proof_urls": ["https://example.org/x"], "attempts": []}}
        with tempfile.TemporaryDirectory() as tmp:
            saved = gym_commit.REGISTER_PATH
            try:
                gym_commit.REGISTER_PATH = Path(tmp) / "commitments.jsonl"
                gym_commit.cmd_init(None)
                self.assertTrue(any("recorded defence" in p for p in gym_commit.check(program, passed)), "no defence, no pass")
                beacon = {"net": "quicknet", "round": 1, "randomness": "ab" * 32}
                late = ""
                for n, part in enumerate(gym_commit.bank_parts("GER-402")):
                    one = gym_commit.defence_pool("GER-402", [], part)
                    o = gym_commit.append("defence_open", beacon=beacon, course="GER-402", part=part, picks=gym_commit.defence_picks(beacon["randomness"], "GER-402", one), bank_sha256=gym_commit.bank_hash())
                    late = (gym_telemetry.datetime.strptime(o["timestamp_utc"], "%Y-%m-%dT%H:%M:%SZ") + gym_telemetry.timedelta(hours=30)).strftime("%Y-%m-%dT%H:%M:%SZ")
                    self.assertTrue(any("never closed" in p for p in gym_commit.check_defences(program, {}, now_utc=late)), "an opened defence cannot be dropped quietly")
                    f = gym_commit.append("defence_close", open_index=o["index"], course="GER-402", result="recorded", minutes=1.0, sha256="ef" * 32, bytes=1, verdict="fail", score="41%")
                    gym_commit.append("defence_url", close_index=f["index"], course="GER-402", url="https://example.org/failed")
                    self.assertTrue(any("recorded defence" in p for p in gym_commit.check(program, passed)), "a failed defence is published and does not count")
                    o = gym_commit.append("defence_open", beacon=beacon, course="GER-402", part=part, picks=gym_commit.defence_picks(beacon["randomness"], "GER-402", one), bank_sha256=gym_commit.bank_hash())
                    c = gym_commit.append("defence_close", open_index=o["index"], course="GER-402", result="recorded", minutes=1.0, sha256="cd" * 32, bytes=1, verdict="pass", score="72%")
                    self.assertTrue(any("recorded defence" in p for p in gym_commit.check(program, passed)), "an unpublished recording, or three skills of four, does not count")
                    gym_commit.append("defence_url", close_index=c["index"], course="GER-402", url="https://example.org/video")
                self.assertEqual(gym_commit.check(program, passed), [])
                self.assertEqual(gym_commit.defence_summary(), {"opened": 8, "passed": 4, "failed": 4, "abandoned": 0, "open": 0}, "failures are counted, not hidden")
                n = gym_commit.append("defence_open", beacon=beacon, course="GER-402", part="speaking", picks=gym_commit.defence_picks(beacon["randomness"], "GER-402", gym_commit.defence_pool("GER-402", [], "speaking")), bank_sha256=gym_commit.bank_hash())
                gym_commit.append("defence_close", open_index=n["index"], course="GER-402", result="recorded", minutes=1.0, sha256="aa" * 32, bytes=1)
                self.assertTrue(any("needs a verdict" in p for p in gym_commit.check_defences(program, {})), "a recording with no verdict fails the audit")
                picks = gym_commit.comprehensive_picks("ab" * 32, ["ALG-601", "SYS-601", "DBS-701", "GER-402"], [], 3)
                self.assertEqual(len(picks), 3, "the comprehensive defence covers three passed courses")
                self.assertEqual(picks, gym_commit.comprehensive_picks("ab" * 32, ["GER-402", "DBS-701", "SYS-601", "ALG-601"], [], 3), "the pick depends on the beacon, not on list order")
                bad = gym_commit.append("defence_open", beacon=beacon, course="GER-402", part="speaking", picks={"speaking": "a topic I prepared"}, bank_sha256=gym_commit.bank_hash())
                self.assertTrue(any("not the ones its beacon value selects" in p for p in gym_commit.check_defences(program, {})))
                self.assertEqual(gym_commit.defences(gym_commit.read_register())[0]["verdict"], "fail")
                self.assertEqual(bad["kind"], "defence_open")
            finally:
                gym_commit.REGISTER_PATH = saved

    def test_rules_that_close_known_bypasses(self) -> None:
        program = json.loads((SCRIPTS_DIR.parent / "program.json").read_text(encoding="utf-8"))
        day = gym_telemetry.datetime(2027, 3, 1, tzinfo=gym_anchor.timezone.utc)
        with tempfile.TemporaryDirectory() as tmp:
            saved = (gym_commit.REGISTER_PATH, gym_commit.BANK_VERSIONS)
            try:
                gym_commit.REGISTER_PATH, gym_commit.BANK_VERSIONS = Path(tmp) / "commitments.jsonl", Path(tmp) / "bank_versions"
                gym_commit.cmd_init(None)
                b = gym_commit.append("booking", course="CLD-502", what="SAA-C03", due="2027-03-01", attempt=1)
                gym_commit.append("outcome", booking_index=b["index"], course="CLD-502", result="passed", score="800")
                passed = {"CLD-502": {"status": "passed", "date": "2099-01-01", "sitting": "test_centre", "proof_urls": ["https://example.org/x"], "attempts": [{"commitment_index": b["index"]}]}}
                self.assertEqual(gym_commit.check(program, passed, token_time=lambda line: day), [])
                self.assertTrue(any("no booking" in p for p in gym_commit.check(program, passed, token_time=lambda line: None)),
                                "a booking no outside authority timestamped does not count as announced")
                late = {"CLD-502": dict(passed["CLD-502"], date="2027-02-01")}
                self.assertTrue(any("no booking" in p for p in gym_commit.check(program, late, token_time=lambda line: day)),
                                "a booking timestamped after the result date does not count as announced")
                open_booking = gym_commit.append("booking", course="FIN-502", what="CFA Level I", due="2020-01-01", attempt=1)
                self.assertTrue(any(f"Booking #{open_booking['index']}" in p for p in gym_commit.check(program, {})),
                                "an open booking goes overdue by the real date, even if the register is never written again")
                beacon = {"net": "quicknet", "round": 1, "randomness": "ab" * 32}
                gym_commit.append("defence_open", beacon=beacon, course="GER-402", part="speaking", picks={"speaking": "a topic I prepared"}, bank_sha256="00" * 32)
                self.assertTrue(any("not on file" in p for p in gym_commit.check_defences(program, {})),
                                "a defence that names an unknown bank version cannot have its pick checked, so it fails")
                self.assertIsNone(gym_commit.load_bank("00" * 32))
                self.assertEqual(gym_commit.load_bank(gym_commit.bank_hash()), gym_commit.load_bank())
            finally:
                gym_commit.REGISTER_PATH, gym_commit.BANK_VERSIONS = saved
        with tempfile.TemporaryDirectory() as tmp:
            orig = (verify_chain.ROOT, verify_chain.LEDGER_PATH)
            try:
                verify_chain.ROOT, verify_chain.LEDGER_PATH = Path(tmp), Path(tmp) / "chain.jsonl"
                line = {"index": 0, "timestamp_utc": "2027-01-01T10:00:00Z", "prev_hash": "0" * 64, "course": "DBS-701", "kind": "study", "evidence": "traced", "duration_min": 60.0}
                line["block_hash"] = verify_chain.canonical_hash(line)
                verify_chain.LEDGER_PATH.write_text(json.dumps(line) + "\n", encoding="utf-8")
                ok, msg = verify_chain.verify()
                self.assertFalse(ok, "a line labelled traced must name its trace")
                self.assertIn("names no work trace", msg)
            finally:
                verify_chain.ROOT, verify_chain.LEDGER_PATH = orig
        saved_ledger = gym_tracker.LEDGER_PATH
        with tempfile.TemporaryDirectory() as tmp:
            try:
                gym_tracker.LEDGER_PATH = Path(tmp) / "chain.jsonl"
                timed = gym_tracker.append_block(course="DBS-701", kind="study", evidence="timed", duration_min=50.0, artifact="x", beacon=None)
                self.assertIsNone(timed["beacon"], "a timed session whose start value could not be fetched must not borrow one from its end")
            finally:
                gym_tracker.LEDGER_PATH = saved_ledger

    def test_in_person_tier_needs_a_test_centre(self) -> None:
        program = {"courses": [{"code": "CLD-502", "tier": "A1"}]}
        online = {"CLD-502": {"status": "passed", "date": "2027-03-01", "proof_urls": ["https://www.credly.com/badges/x"], "sitting": "online_proctored"}}
        self.assertTrue(any("in-person" in p for p in gym_audit.check_results(program, online)))
        online["CLD-502"]["sitting"] = "test_centre"
        self.assertEqual(gym_audit.check_results(program, online), [])

    def test_identity_is_drawn_from_the_record(self) -> None:
        root = SCRIPTS_DIR.parent
        program = json.loads((root / "program.json").read_text(encoding="utf-8"))
        for c in program["courses"]:
            self.assertTrue(heraldry._charge(c["code"], "#000000"), f"{c['code']} has no crest charge")
        dark = heraldry.seal_svg("X University", "Y", 2026, [False] * 8, [False] * 4, [False] * 364)
        lit = heraldry.seal_svg("X University", "Y", 2026, [True] + [False] * 7, [False] * 4, [False] * 364)
        self.assertNotIn(heraldry.GOLD_LIGHT, dark, "no point of the seal may be gold without an outside result")
        self.assertIn(heraldry.GOLD_LIGHT, lit)
        self.assertIn(heraldry.GOLD_LIGHT, heraldry.seal_svg("X University", "Y", 2026, [False] * 8, [False] * 4, [False] * 364, hub_lit=True), "the centre lights for the foundation course")
        self.assertNotIn("<text", dark, "text in images is drawn from outlines, never from a font the viewer may lack")
        for f in ("Fraunces72pt-Regular.ttf", "SourceSerif4-Regular.otf", "JetBrainsMono-Regular.ttf", "glyphs.json", "OFL-Fraunces.txt"):
            self.assertTrue((root / "assets" / "fonts" / f).exists(), f"bundled font file missing: {f}")
        sty = (root / "handbook" / "handbook.sty").read_text(encoding="utf-8")
        self.assertIn("Path=", sty, "handbook fonts must load from files in the repository")

    def _record_replay(self, tmp: Path, beacon: dict | None = None, start: float = 1_800_000_000.0):
        """Record a short scripted session with a hand-driven clock. Returns (replay path, summary, final text)."""
        work = tmp / "work"
        work.mkdir()
        lab = work / "lab.py"
        lab.write_text("# start\n", encoding="utf-8")
        (work / ".env").write_text("TOKEN=abc", encoding="utf-8")
        (work / "blob.bin").write_bytes(b"\x00\x01\x02")
        clock = [start]
        out = tmp / "ledger" / "sessions" / f"20270115T080000Z_DBS-701{gym_replay.SUFFIX}"
        rec = gym_replay.Recorder(out, [work], "20270115T080000Z_DBS-701", "DBS-701", beacon, now=lambda: clock[0], quiet=True)
        text = "# start\n"
        for nxt in (
            text + "def f(x):\n",
            text + "def f(x):\n    return x+1\n",
            text + "def f(x):\n    return x + 1  # caf\u00e9 \U0001F600 \x7f \u2028\n",
            text + "def f(x):\n    return x + 1\n" + "X" * 1500,
            text + "def f(x):\n    return x + 1\n",
        ):
            lab.write_text(nxt, encoding="utf-8")
            clock[0] += 2
            rec.poll()
            text = nxt
        rec.checkpoint()
        clock[0] += 2
        return out, rec.close(), text

    def test_edit_replay_rebuilds_the_file_and_rejects_tampering(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            out, summary, final = self._record_replay(Path(tmp))
            ok, msg, again = gym_replay.verify_file(out)
            self.assertTrue(ok, msg)
            self.assertEqual(summary, again)
            self.assertEqual((summary["edits"], summary["chars_out"], summary["large_inserts"], summary["checkpoints"]), (6, 1516, 1, 1))
            events = gym_replay.load(out)
            states = [dict(files) for _, files in gym_replay.walk(events)]
            self.assertEqual(states[-1]["work/lab.py"], final, "replaying the edits must rebuild the file exactly")
            self.assertIsNone(states[-1]["work/blob.bin"], "a binary file is recorded by hash only")
            self.assertFalse(any(".env" in json.dumps(e) for e in events), "a credentials file must never be recorded")

            def fails(mutate, why: str) -> None:
                copy = json.loads(json.dumps(events))
                mutate(copy)
                self.assertFalse(gym_replay.verify_events(copy)[0], why)

            fails(lambda ev: ev[3].update(ins="evil"), "an edited event must be rejected")
            fails(lambda ev: ev.pop(4), "a removed event must be rejected")
            fails(lambda ev: ev.pop(), "a replay with no closing event must be rejected")
            fails(lambda ev: ev.clear(), "an empty replay must be rejected")

            def rehashed(ev: list) -> None:   # a forger who recomputes every hash still cannot change what the edits rebuild
                ev[3]["ins"] = "evil"
                prev = gym_replay.ZERO
                for e in ev:
                    e["prev"] = prev
                    e["hash"] = prev = gym_replay.event_hash(e)
            fails(rehashed, "edits that do not rebuild the recorded state must be rejected")

    def test_edit_replay_is_bound_to_its_session_log_line(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            beacon = {"net": "quicknet", "round": 1, "randomness": "00"}
            out, summary, _ = self._record_replay(tmp_path, beacon)
            closed = gym_replay.load(out)[-1]["utc"]
            line = {"index": 1, "course": "DBS-701", "beacon": beacon, "timestamp_utc": closed,
                    "replay": {"file": f"ledger/sessions/{out.name}", **summary}}
            self.assertTrue(gym_replay.verify_against_line(line, tmp_path)[0])
            for change, why in (
                ({"replay": dict(line["replay"], head="ab" * 32)}, "a different last hash"),
                ({"replay": dict(line["replay"], chars_in=5)}, "an understated count"),
                ({"beacon": {"net": "quicknet", "round": 2, "randomness": "11"}}, "a different start value"),
                ({"course": "ALG-601"}, "another course"),
                ({"timestamp_utc": "2031-01-01T00:00:00Z"}, "a line written long after the replay ended"),
                ({"replay": dict(line["replay"], file="../outside.replay.jsonl")}, "a path outside the ledger"),
            ):
                self.assertFalse(gym_replay.verify_against_line(dict(line, **change), tmp_path)[0], f"must reject {why}")

            orig = (verify_chain.ROOT, verify_chain.LEDGER_PATH)
            try:
                verify_chain.ROOT, verify_chain.LEDGER_PATH = tmp_path, tmp_path / "chain.jsonl"
                block = {"index": 0, "timestamp_utc": closed, "prev_hash": "0" * 64, "course": "DBS-701", "kind": "study", "beacon": beacon, "replay": line["replay"]}
                block["block_hash"] = verify_chain.canonical_hash(block)
                verify_chain.LEDGER_PATH.write_text(json.dumps(block) + "\n", encoding="utf-8")
                ok, msg = verify_chain.verify()
                self.assertTrue(ok, msg)
                self.assertIn("1 edit replay", msg)
                with out.open("a", encoding="utf-8") as f:
                    f.write("{}\n")
                self.assertFalse(verify_chain.verify()[0], "the session log must fail when its replay file was changed")
            finally:
                verify_chain.ROOT, verify_chain.LEDGER_PATH = orig

    def test_edit_replay_checkpoints_must_be_fresh(self) -> None:
        rnd = 35247728
        born = gym_anchor.round_time(rnd).timestamp()
        beacon = {"net": "quicknet", "round": rnd, "randomness": "00"}
        with tempfile.TemporaryDirectory() as tmp:
            out, _, _ = self._record_replay(Path(tmp), beacon, start=born + 5)
            problems, counts = gym_replay.check_checkpoints(out)
            self.assertEqual(problems, [], "a session opened seconds after its random value is honest")
            self.assertFalse(counts["pinned"], "a replay whose checkpoint has no outside timestamp is honest but not pinned")
            self.assertTrue(counts["why_not"], "the reason a replay is not pinned is stated")
            (Path(tmp) / "work" / "secret-link").symlink_to(Path(tmp) / "work" / ".env")
            rec = gym_replay.Recorder(Path(tmp) / "second.replay.jsonl", [Path(tmp) / "work"], "20270115T090000Z_DBS-701", "DBS-701", None, quiet=True)
            self.assertNotIn("work/secret-link", rec.text, "a link inside a watched folder is never followed")
            forged = gym_replay.load(out)
            mark = next(e for e in forged if e["op"] == "mark")
            mark["stamped"] = 0
            prev = gym_replay.ZERO
            for e in forged:
                e["prev"] = prev
                e["hash"] = prev = gym_replay.event_hash(e)
            self.assertFalse(gym_replay.verify_events(forged)[0], "a checkpoint may only sign the event directly before it")
        with tempfile.TemporaryDirectory() as tmp:
            out, _, _ = self._record_replay(Path(tmp), beacon, start=born - 86400)
            self.assertTrue(any("after its claimed time" in p for p in gym_replay.check_checkpoints(out)[0]), "a replay cannot predate its random value")
        with tempfile.TemporaryDirectory() as tmp:
            out, _, _ = self._record_replay(Path(tmp), beacon, start=born + 86400)
            problems, counts = gym_replay.check_checkpoints(out)
            self.assertEqual(problems, [])
            self.assertIn("older than its claimed time", counts["why_not"], "a stale random value bounds nothing, so the replay is not pinned")

    def test_replay_page_agrees_with_the_python_verifier(self) -> None:
        import shutil
        page = SCRIPTS_DIR.parent / "docs" / "replay.html"
        html = page.read_text(encoding="utf-8")
        self.assertNotIn("innerHTML", html, "the page must never write recorded text into the document as markup")
        if not shutil.which("node"):
            self.skipTest("node is not installed; the page's verifier was not run")
        harness = (
            "const fs=require('fs');const h=fs.readFileSync(process.argv[2],'utf8');"
            "const js=h.slice(h.indexOf('<script>')+8,h.lastIndexOf('</script>'));"
            "const m=new Function(js+';return {parseReplay,verifyReplay};')();"
            "(async()=>{const ev=m.parseReplay(fs.readFileSync(process.argv[3],'utf8'));const good=await m.verifyReplay(ev);"
            "ev[3].ins='evil';const bad=await m.verifyReplay(ev);console.log(JSON.stringify({good,bad:bad.ok}));})();"
        )
        with tempfile.TemporaryDirectory() as tmp:
            out, summary, _ = self._record_replay(Path(tmp))
            js = Path(tmp) / "harness.js"
            js.write_text(harness, encoding="utf-8")
            res = json.loads(subprocess.check_output(["node", str(js), str(page), str(out)], text=True, timeout=60))
            self.assertTrue(res["good"]["ok"], res["good"].get("problem"))
            self.assertEqual(res["good"]["summary"], summary, "the browser page and gym_replay.py must compute the same hashes and counts")
            self.assertFalse(res["bad"], "the page must reject a tampered replay")

    def test_every_script_parses(self) -> None:
        import ast
        for py in sorted(SCRIPTS_DIR.glob("*.py")):
            ast.parse(py.read_text(encoding="utf-8"), filename=py.name)

    def test_zero_em_dashes_repo_wide(self) -> None:
        root = SCRIPTS_DIR.parent
        tracked = subprocess.check_output(["git", "-C", str(root), "ls-files"], text=True).splitlines()
        em_dash = "\u2014"
        html_mdash = "&" + "mdash;"
        check_exts = (".md", ".tex", ".sty", ".py", ".html", ".svg", ".json", ".yml", ".yaml")
        for rel in tracked:
            if not rel.endswith(check_exts):
                continue
            p = root / rel
            if not p.exists():
                continue
            body = p.read_text(encoding="utf-8", errors="ignore")
            self.assertNotIn(em_dash, body, f"Em dash found in {rel}")
            self.assertNotIn(html_mdash, body.lower(), f"HTML em dash entity found in {rel}")
            if rel.endswith((".tex", ".sty")):
                for idx, ln in enumerate(body.splitlines(), 1):
                    if not ln.lstrip().startswith("%") and "---" in ln:
                        self.fail(f"LaTeX em dash '---' found in {rel}:{idx}")

    def test_forgetting_curve_and_built_pages(self) -> None:
        # R(0, S) = 1.0 and R(S, S) = 0.90 by construction of the power-law curve
        self.assertAlmostEqual(gym_fsrs.retrievability(0.0, 10.0), 1.0, places=6)
        self.assertAlmostEqual(gym_fsrs.retrievability(10.0, 10.0), 0.90, places=6)
        self.assertLess(gym_fsrs.retrievability(20.0, 10.0), gym_fsrs.retrievability(10.0, 10.0))

        import build_dashboard
        first = build_dashboard.build_outputs()
        second = build_dashboard.build_outputs()
        self.assertEqual(first, second, "Built pages must be deterministic")
        for path, text in first.items():
            self.assertNotIn("\u2014", text, f"Em dash in generated {path.name}")


if __name__ == "__main__":
    unittest.main(verbosity=2)
