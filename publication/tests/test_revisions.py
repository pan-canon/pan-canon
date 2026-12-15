"""Regression checks for the correction and the staged governance contract."""
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPTS))
from governance import check_candidate
from projection import ReadmeParser, parse_readme
from publication_state import ROOT, PublicationError, read_json, replace_directory


class RevisionTests(unittest.TestCase):
    def test_blocked_viewer_preserves_current_and_staged_pdfs(self):
        with tempfile.TemporaryDirectory() as folder:
            parent = Path(folder)
            staged, current = parent / "stage", parent / "draft"
            staged.mkdir()
            current.mkdir()
            (staged / "beruf.pdf").write_bytes(b"candidate")
            (current / "beruf.pdf").write_bytes(b"reviewed")
            with patch.object(Path, "rename", side_effect=PermissionError("in use")):
                with self.assertRaisesRegex(PublicationError, "Close PDF viewers"):
                    replace_directory(staged, current)
            self.assertEqual((current / "beruf.pdf").read_bytes(), b"reviewed")
            self.assertEqual((staged / "beruf.pdf").read_bytes(), b"candidate")
            self.assertEqual(sorted(p.name for p in parent.iterdir()), ["draft", "stage"])

    def test_temporary_target_failure_restores_verified_output(self):
        with tempfile.TemporaryDirectory() as folder:
            parent = Path(folder)
            staged, current = parent / "stage", parent / "draft"
            staged.mkdir()
            current.mkdir()
            (current / "beruf.pdf").write_bytes(b"reviewed")
            rename = Path.rename

            def fail_staged(path, target):
                if path == staged:
                    raise OSError("install failed")
                return rename(path, target)

            with patch.object(Path, "rename", fail_staged):
                with self.assertRaisesRegex(OSError, "install failed"):
                    replace_directory(staged, current)
            self.assertEqual((current / "beruf.pdf").read_bytes(), b"reviewed")
            self.assertTrue(staged.is_dir())

    def test_governance_record_is_ratified_and_bound_to_content(self):
        sources = read_json(ROOT / "governance/SOURCES.json")
        check_candidate(ROOT, sources)
        self.assertEqual(read_json(ROOT / "governance/adoption-candidate.json")["status"], "ratified")
        with patch("governance.hash_text", return_value="0" * 64):
            with self.assertRaisesRegex(PublicationError, "Candidate text changed"):
                check_candidate(ROOT, sources)

    def test_ratification_rejects_fabricated_receipt_and_pending_status(self):
        from copy import deepcopy
        import governance
        sources = read_json(ROOT / "governance/SOURCES.json")
        real = governance.read_json
        path = ROOT / "governance/adoption-candidate.json"
        record = real(path)
        for change in ({"ratifier": "Fixture"}, {"weight": 0}, {"recordedAt": "2026-12-15"}):
            invalid = deepcopy(record)
            invalid["ratification"].update(change)
            with patch("governance.read_json", side_effect=lambda p: invalid if p == path else real(p)):
                with self.assertRaises(PublicationError):
                    governance.check_candidate(ROOT, sources)
        invalid = deepcopy(record)
        invalid["status"] = "draft"
        with patch("governance.read_json", side_effect=lambda p: invalid if p == path else real(p)):
            with self.assertRaises(PublicationError):
                governance.require_ratification(ROOT)

    def test_unsupported_markup_and_nested_mermaid_fail_closed(self):
        with self.assertRaisesRegex(PublicationError, "Mismatched"):
            ReadmeParser().parse("<details><strong>Text</details></strong>")
        invalid = ("<details><summary>Map</summary>Other editorial content\n\n"
                   "```mermaid\nblock-beta\n```\n</details>\n"
                   "<!-- canon-beruf:recommendations -->")
        with self.assertRaisesRegex(PublicationError, "own GitHub disclosure"):
            parse_readme(invalid)

    def test_explicit_python_path_overrides_command_discovery(self):
        pwsh = os.environ.get("BERUF_TEST_PWSH")
        if not pwsh:
            self.skipTest("Set BERUF_TEST_PWSH for the PowerShell executable override probe.")
        env = {**os.environ, "BERUF_PYTHON": sys.executable, "POWERSHELL_TELEMETRY_OPTOUT": "1"}
        result = subprocess.run(
            [pwsh, "-NoProfile", "-NonInteractive", "-File", str(SCRIPTS / "Test-Beruf.ps1"), "-Mode", "Sources"],
            env=env, capture_output=True, text=True, encoding="utf-8", check=True,
        )
        self.assertIn("Verified manifest", result.stdout)

    def test_pagination_does_not_wrap_a_breakable_box(self):
        override = (ROOT / "publication/overrides/typography/canon-beruf.tex").read_text(encoding="utf-8")
        self.assertNotRegex(override, r"minipage|BerufTreeUnit|\\renewcommand\{\\href\}")
        self.assertRegex(override, r"\\begin\{Shaded\}")
        self.assertRegex(override, re.escape(r"\zgapplycontentstyles"))
