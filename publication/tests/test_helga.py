"""Regression checks for portable Python and Windows build-tool preflight."""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPTS))

import render
from publication_state import PublicationError


class HelgaCompatibilityTests(unittest.TestCase):
    def test_isolated_cli_from_unrelated_directory(self):
        with tempfile.TemporaryDirectory() as folder:
            result = subprocess.run(
                [sys.executable, "-I", "-S", "-X", "utf8", str(SCRIPTS / "beruf.py"), "--help"],
                cwd=folder, capture_output=True, encoding="utf-8", timeout=30,
            )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("recommendations", result.stdout)

    def test_powershell_invocations_explicitly_enable_utf8(self):
        calls = []
        for path in SCRIPTS.glob("*.ps1"):
            for line in path.read_text(encoding="utf-8").splitlines():
                if "& $BerufPython.Source" in line:
                    calls.append(line)
                    self.assertIn("& $BerufPython.Source -X utf8 ", line, path.name)
        self.assertEqual(len(calls), 6)

    def test_helga_tool_versions_preserve_exact_banners(self):
        banners = {
            "pandoc": "pandoc 3.8.3",
            "xelatex": "MiKTeX-XeTeX 4.16 (MiKTeX 25.12)",
            "inkscape": "Inkscape 1.2.2",
            "pandoc-crossref": "pandoc-crossref v0.3.16.0",
            "pwsh": "PowerShell 7.6.11",
        }
        with patch.object(render.shutil, "which", side_effect=lambda name: name), \
                patch.object(render, "execute", side_effect=lambda args, *a, **kw: banners[args[0]]):
            self.assertEqual(render.tool_versions(), banners)

    def test_xelatex_distribution_boundaries(self):
        for value in ("XeTeX 0.999996 (TeX Live 2024)",
                      "MiKTeX-XeTeX 4.16 (MiKTeX 25.12)",
                      "MiKTeX-XeTeX 4.17 (MiKTeX 26.1)"):
            with self.subTest(value=value):
                render.validate_xelatex_version(value)
        for value in ("XeTeX 0.999995 (TeX Live 2023)",
                      "MiKTeX-XeTeX 4.15 (MiKTeX 25.11)", "unknown XeTeX 99.99"):
            with self.subTest(value=value), self.assertRaises(PublicationError):
                render.validate_xelatex_version(value)

    def test_missing_or_empty_tool_still_rejected(self):
        with patch.object(render.shutil, "which", return_value=None):
            with self.assertRaisesRegex(PublicationError, "Missing dependency: pandoc"):
                render.tool_versions()
        with patch.object(render.shutil, "which", side_effect=lambda name: name), \
                patch.object(render, "execute", return_value=""):
            with self.assertRaisesRegex(PublicationError, "No version output from pandoc"):
                render.tool_versions()


if __name__ == "__main__":
    unittest.main()
