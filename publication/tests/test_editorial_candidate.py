"""Editorial candidate: current public model and separately cleared publication gate."""
from pathlib import Path
import re
import sys
import unittest
from copy import deepcopy
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import governance
from publication_state import ROOT, PublicationError, load_manifest, read_json
from projection import ReadmeParser, elements, plain_text
from render import pdf_body


class EditorialCandidateTests(unittest.TestCase):
    def setUp(self):
        self.manifest = load_manifest()
        self.source = (ROOT / "README.md").read_text(encoding="utf-8")
        self.visible = plain_text(ReadmeParser().parse(self.source))

    def test_role_titles_and_excluded_publication(self):
        for label in (
            "Software Engineer / Systems Designer / Engineering Mentor / Co-Founder",
            "Software Engineer / Game Systems Designer / Co-Founder",
            "Software Engineer — Web Systems & Integrations",
            "Software Developer — WordPress & WooCommerce",
            "Project Manager, Copywriting Team",
            "Practice-Based Engineering Education & Independent Study",
            "UNAE — Universal Narrative & Adventure Engine",
        ):
            self.assertIn(label, self.visible)
        self.assertNotRegex(self.visible, re.compile(
            r"Russian Federation|Russian freelance|Junior Full-Stack|Middle Full-Stack|Senior Full-Stack|Belskie Prostory|Ufa State University",
            re.I,
        ))
        self.assertNotIn("provereno.media", self.source)
        self.assertNotIn("belprost.ru", self.source)
        self.assertIn("October 2025–October 2026", self.visible)
        self.assertIn("October 2026–present", self.visible)
        self.assertIn("それは君のもの、ああ、わが天使よ。永遠に君のものだ。", self.visible)

    def test_exact_approved_candidate_and_separate_acceptance(self):
        self.assertEqual(self.manifest["editionVersion"], "0.2.3")
        main = self.manifest["documents"][0]
        self.assertEqual(main["rightsStatus"], "approved")
        self.assertEqual(main["acceptanceStatus"], "pending")
        self.assertIsNone(main["sha256"])
        governance.require_ratification(ROOT, self.manifest)
        for key in ("editorialApproval", "rightsClearance"):
            path = ROOT / self.manifest["governance"][key]
            record = read_json(path)
            self.assertEqual(record["decision"]["result"], "approved")
            self.assertEqual(record["decision"]["date"], "2026-12-28")
            self.assertEqual(record["reviewedEditorialTree"], governance.CONTINUATION_023["reviewedTree"])
            invalid = deepcopy(record)
            invalid["decision"]["result"] = "pending"
            real = governance.read_json
            with patch.object(governance, "read_json", side_effect=lambda p: invalid if p == path else real(p)):
                with self.assertRaises(PublicationError):
                    governance.require_ratification(ROOT, self.manifest)
        body = pdf_body(self.source, main, self.manifest, {"recommendations": []},
                        self.manifest["documents"], "beruf-map.pdf", True)
        self.assertNotIn("Download PDF", body)

    def test_rejects_replaced_quote_receipt_and_previous_edition(self):
        for key, field, value in (
            ("rightsClearance", "quotationTransition", {"sha256": "0" * 64}),
            ("rightsClearance", "basis", {"commit": "a" * 40}),
            ("editorialApproval", "previousAcceptedEdition", {"commit": "a" * 40}),
        ):
            with self.subTest(field=field):
                path = ROOT / self.manifest["governance"][key]
                record = read_json(path)
                record[field] = value
                real = governance.read_json
                with patch.object(governance, "read_json", side_effect=lambda p: record if p == path else real(p)):
                    with self.assertRaises(PublicationError):
                        governance.require_ratification(ROOT, self.manifest)

    def test_rejects_changes_to_reviewed_map_and_candidate_manifest(self):
        real = governance.hash_text
        target = ROOT / self.manifest["map"]
        with patch.object(governance, "hash_text", side_effect=lambda p: "0" * 64 if p == target else real(p)):
            with self.assertRaisesRegex(PublicationError, "candidate map"):
                governance.require_ratification(ROOT, self.manifest)
        invalid = deepcopy(self.manifest)
        invalid["subtitle"] += " altered"
        with self.assertRaisesRegex(PublicationError, "candidate manifest"):
            governance.require_ratification(ROOT, invalid)

    def test_historical_rights_receipt_must_stay_immutable(self):
        real = governance.hash_text
        target = ROOT / "governance/rights/edition-0.2.2.json"
        with patch.object(governance, "hash_text", side_effect=lambda p: "0" * 64 if p == target else real(p)):
            with self.assertRaisesRegex(PublicationError, "previous accepted edition decision"):
                governance.require_ratification(ROOT, self.manifest)


if __name__ == "__main__":
    unittest.main()
