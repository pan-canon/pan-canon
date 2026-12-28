"""Regression checks for the correction and the staged governance contract."""
from copy import deepcopy
import json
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
import governance
from projection import ReadmeParser, parse_readme
from publication_state import ROOT, PublicationError, load_manifest, read_json, replace_directory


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
        manifest = load_manifest()
        governance.require_ratification(ROOT, manifest)
        hash_source = governance.hash_text
        act = ROOT / "governance/legislation/PUBLISHING.md"
        with patch.object(governance, "hash_text", side_effect=lambda p: "0" * 64 if p == act else hash_source(p)):
            with self.assertRaisesRegex(PublicationError, "Governance text changed"):
                governance.require_ratification(ROOT, manifest)

    def test_ratification_rejects_fabricated_receipt_and_pending_status(self):
        manifest = load_manifest()
        sources = read_json(ROOT / "governance/SOURCES.json")
        real = governance.read_json
        amendment = real(ROOT / manifest["governance"]["amendment"])
        foundation_commit = amendment["supersedes"]["commit"]
        path = ROOT / "governance/adoption-candidate.json"
        record = real(path)
        for change in ({"ratifier": "Fixture"}, {"weight": 0}, {"recordedAt": "2026-12-15"}):
            invalid = deepcopy(record)
            invalid["ratification"].update(change)
            with patch("governance.read_json", side_effect=lambda p: invalid if p == path else real(p)):
                with self.assertRaises(PublicationError):
                    governance.check_candidate(ROOT, sources, foundation_commit)
        invalid = deepcopy(record)
        invalid["status"] = "draft"
        with patch("governance.read_json", side_effect=lambda p: invalid if p == path else real(p)):
            with self.assertRaises(PublicationError):
                governance.require_ratification(ROOT, manifest)

    def test_p11_rejects_a_fabricated_time_or_incomplete_vote(self):
        manifest = load_manifest()
        record_path = ROOT / manifest["governance"]["amendment"]
        read_record = governance.read_json
        for changes in ({"date": "2026-12-15T00:00:00Z"}, {"weight": 0}, {"threshold": {"inFavor": 0, "required": 1}}):
            with self.subTest(changes=changes):
                record = read_record(record_path)
                record["decision"].update(changes)
                with patch.object(governance, "read_json", side_effect=lambda p: record if p == record_path else read_record(p)):
                    with self.assertRaises(PublicationError):
                        governance.require_ratification(ROOT, manifest)

    def test_p11_rejects_a_substituted_or_premature_effective_event(self):
        manifest = load_manifest()
        record_path = ROOT / manifest["governance"]["amendment"]
        read_record = governance.read_json
        for changes in ({"ref": "refs/heads/review"}, {"status": "observed", "observedCommit": manifest["baselineCommit"]}):
            with self.subTest(changes=changes):
                record = read_record(record_path)
                record["entryIntoForce"].update(changes)
                with patch.object(governance, "read_json", side_effect=lambda p: record if p == record_path else read_record(p)):
                    with self.assertRaisesRegex(PublicationError, "records no observed entry into force"):
                        governance.require_ratification(ROOT, manifest)

    def test_continuity_rejects_expanded_rights_and_changed_material(self):
        manifest = load_manifest()
        amendment = read_json(ROOT / manifest["governance"]["amendment"])
        foundation = read_json(ROOT / governance.FOUNDATION)
        integrated = json.loads(governance.git(ROOT, "show", f"{manifest['baselineCommit']}:publication/manifest.json"))
        rights_path = ROOT / integrated["governance"]["rightsClearance"]
        read_record = governance.read_json
        for key in ("additionalReproductionRights", "thirdPartyPermissionsIndependentlyVerified"):
            with self.subTest(key=key):
                record = read_record(rights_path)
                record["decision"][key] = True
                with patch.object(governance, "read_json", return_value=record):
                    with self.assertRaisesRegex(PublicationError, "preserve the 0.2.0 scope"):
                        governance.check_rights(ROOT, integrated, foundation, amendment["supersedes"])
        changed = deepcopy(integrated)
        changed["documents"][1]["images"].pop()
        with self.assertRaisesRegex(PublicationError, "documentary scope differs"):
            governance.check_rights(ROOT, changed, foundation, amendment["supersedes"])
        extended = deepcopy(manifest)
        extended["documents"].append({**extended["documents"][1], "documentId": "additional-record"})
        with self.assertRaisesRegex(PublicationError, "documentary scope differs"):
            governance.require_ratification(ROOT, extended)
        quote = read_record(rights_path)["quotation"]["sha256"]
        with patch.object(governance, "quotation_sha256", side_effect=(quote, "0" * 64)):
            with self.assertRaisesRegex(PublicationError, "attributed Hel quotation differs"):
                governance.check_rights(ROOT, integrated, foundation, amendment["supersedes"])

    def test_edition_requires_separate_calendar_day_approvals(self):
        manifest = load_manifest()
        for key, field, value, error in (
            ("editorialApproval", "date", "2026-12-16T09:00:00Z", "YYYY-MM-DD"),
            ("editorialApproval", "result", "pending", "editorial approval"),
            ("rightsClearance", "additionalReproductionRights", True, "rights clearance"),
            ("rightsClearance", "thirdPartyPermissionsIndependentlyVerified", True, "rights clearance"),
            ("rightsClearance", "publicationAuthority", "granted", "rights clearance"),
        ):
            with self.subTest(record=key, field=field):
                path = ROOT / manifest["governance"][key]
                record = read_json(path)
                record["decision"][field] = value
                with patch.object(governance, "read_json", side_effect=lambda p: record if p == path else read_json(p)):
                    with self.assertRaisesRegex(PublicationError, error):
                        governance.require_ratification(ROOT, manifest)

    def test_edition_rejects_a_changed_reviewed_tree_or_biographical_provenance(self):
        manifest = load_manifest()
        path = ROOT / manifest["governance"]["editorialApproval"]
        for key, value, error in (
            ("reviewedEditorialTree", "a" * 40, "editorial approval"),
            ("reviewedReadmeSha256", "0" * 64, "approved editorial text"),
            ("biographicalSource", {"independentlyVerified": True}, "biographical provenance"),
        ):
            with self.subTest(field=key):
                record = read_json(path)
                record[key] = value
                with patch.object(governance, "read_json", side_effect=lambda p: record if p == path else read_json(p)):
                    with self.assertRaisesRegex(PublicationError, error):
                        governance.require_ratification(ROOT, manifest)

    def test_edition_rejects_a_retimed_p11_integration(self):
        manifest = load_manifest()
        path = ROOT / manifest["governance"]["editorialApproval"]
        record = read_json(path)
        record["entryIntoForce"]["observedAt"] = "2026-12-15T17:42:34Z"
        with patch.object(governance, "read_json", side_effect=lambda p: record if p == path else read_json(p)):
            with self.assertRaisesRegex(PublicationError, "entry-into-force observation"):
                governance.require_ratification(ROOT, manifest)

    def test_edition_rejects_an_unapproved_document_status_change(self):
        manifest = load_manifest()
        manifest["documents"][1]["rightsStatus"] = "pending-publication-approval"
        with self.assertRaisesRegex(PublicationError, "documentary scope differs"):
            governance.require_ratification(ROOT, manifest)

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
