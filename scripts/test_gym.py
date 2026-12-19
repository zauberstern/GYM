#!/usr/bin/env python3
"""
GYM End-to-End Cryptographic & Learning-Science Test Suite (`scripts/test_gym.py`).
Uses isolated temporary directories: NEVER mutates the real `ledger/chain.jsonl`.
"""

from __future__ import annotations

import hashlib
import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPTS_DIR))

import gym_fsrs
import gym_mnemonic
import gym_telemetry
import gym_watch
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
                    "prev_hash": "0" * 64, "course": "GENESIS", "zone": "INIT",
                    "duration_min": 0.0, "keystrokes": 0, "artifact": "Genesis", "xp": 0, "note": "",
                }
                b0["block_hash"] = verify_chain.canonical_hash(b0)

                b1 = {
                    "index": 1, "timestamp_utc": "2026-12-18T11:00:00Z",
                    "prev_hash": b0["block_hash"], "course": "CLD-502", "zone": "A",
                    "duration_min": 60.0, "keystrokes": 3100, "artifact": "Lab L01", "xp": 150, "note": "clean",
                }
                b1["block_hash"] = verify_chain.canonical_hash(b1)

                verify_chain.LEDGER_PATH.write_text(
                    json.dumps(b0) + "\n" + json.dumps(b1) + "\n", encoding="utf-8"
                )
                ok, _ = verify_chain.verify()
                self.assertTrue(ok)

                # Tamper 1 field -> MUST fail
                b1_tampered = dict(b1, keystrokes=99999)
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

                ok, _ = verify_chain.verify_trace("trace.jsonl", root_hash[:16])
                self.assertTrue(ok)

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
            root / "03_deutsch_b2_beruf" / "01_readings" / "digests",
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
            if low.endswith(".pdf") and not (low.startswith("00_zitp_admin_latex/") or low.startswith("docs/monographs/")):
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

    def test_external_proofs_registry_integrity(self) -> None:
        root = SCRIPTS_DIR.parent
        reg_path = root / "ledger" / "external_proofs.json"
        self.assertTrue(reg_path.exists(), "Missing ledger/external_proofs.json")
        data = json.loads(reg_path.read_text(encoding="utf-8"))
        tracks = data.get("tracks", {})
        self.assertEqual(len(tracks), 11, "All 11 credit tracks must be registered in external_proofs.json")
        for code, spec in tracks.items():
            self.assertIn(spec.get("status"), ("PENDING", "VERIFIED"), f"Invalid status for {code}")
            if spec.get("status") == "VERIFIED":
                self.assertTrue(spec.get("proof_urls"), f"{code} marked VERIFIED without external proof URLs")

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

    def test_cognitive_telemetry_and_forgetting_curve(self) -> None:
        # Exact FSRS power-law calibration: R(0, S) = 1.0 and R(S, S) = 0.90
        self.assertAlmostEqual(gym_fsrs.retrievability(0.0, 10.0), 1.0, places=6)
        self.assertAlmostEqual(gym_fsrs.retrievability(10.0, 10.0), 0.90, places=6)
        self.assertLess(gym_fsrs.retrievability(20.0, 10.0), gym_fsrs.retrievability(10.0, 10.0))

        metrics = gym_telemetry.compute_telemetry()
        self.assertGreaterEqual(metrics["total_cards"], 1)
        self.assertEqual(len(metrics["forecast_30d"]), 30)
        svg = gym_telemetry.render_forgetting_curve_svg(metrics)
        self.assertIn("<svg", svg)
        self.assertNotIn("\u2014", svg)


if __name__ == "__main__":
    unittest.main(verbosity=2)
