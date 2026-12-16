"""Repository-first navigation, provenance and release-boundary regressions."""

import json
from pathlib import Path
import subprocess
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from chronicle import load_news
from managed_readme import EVIDENCE, HEADER, project_readme, replace_region
from publication_state import (
    ACCEPTANCES, ROOT, PublicationError, document_url, edition_inputs, load_manifest, read_json, verify_acceptance,
)
from render import edition_line, pdf_body, validate_readme


class RepositoryPublicationTests(unittest.TestCase):
    def setUp(self):
        self.manifest = load_manifest()
        self.source = (ROOT / "README.md").read_text(encoding="utf-8")
        self.documents = self.manifest["documents"]
        self.main = self.documents[0]
        self.snapshot = {"recommendations": []}

    def body(self, doc, draft):
        source = self.source if doc is self.main else (ROOT / doc["source"]).read_text(encoding="utf-8")
        return pdf_body(source, doc, self.manifest, self.snapshot, self.documents, "map.pdf", draft)

    def test_readme_header_is_manifest_driven_and_specific_to_github(self):
        public = "https://github.com/pan-canon/pan-canon/blob/main/publication/releases/en/beruf.pdf"
        before_map = self.source.split('<h2 id="beruf-map">', 1)[0]
        self.assertEqual(document_url(self.manifest, self.main), public)
        self.assertIn("# Canon Beruf", before_map)
        self.assertIn("[Sam Starling](https://github.com/pan-canon) — Professional History & Documentary Evidence", before_map)
        self.assertIn(f"Edition {self.manifest['editionVersion']} · English edition", before_map)
        self.assertIn(f"**[Download PDF]({public})**", before_map)
        self.assertEqual(self.source.count(public), 1)
        for draft in (True, False):
            body = self.body(self.main, draft)
            self.assertNotIn(public, body)
            self.assertNotIn("Download PDF", body)
            self.assertNotIn("# Canon Beruf", body)

    def test_index_keeps_classification_anchors_and_one_link_per_record(self):
        source = self.source
        self.assertIn('<h2 id="documentary-archive">Documentary Evidence</h2>', source)
        self.assertLessEqual({"documentary-archive", "evidence-ucoz-ulearn", "evidence-scuba-space",
                             "evidence-glenbotal", "professional-recommendations"}, validate_readme(source))
        draft, release = self.body(self.main, True), self.body(self.main, False)
        for text in (source, draft, release):
            for label in ("Professional & Project Records", "Historical Feedback",
                          "Professional Recommendations & References", "PDF Edition"):
                self.assertIn(label, text)
        self.assertEqual(self.documents[1]["documentType"], "reference-readiness")
        for doc in self.documents[1:]:
            with self.subTest(doc=doc["documentId"]):
                public = document_url(self.manifest, doc)
                relative = document_url(self.manifest, doc, draft_from=self.main)
                self.assertEqual(source.count(f"]({public})"), 1)
                self.assertEqual(release.count(f"]({public})"), 1)
                self.assertEqual(draft.count(f"]({relative})"), 1)
                self.assertNotIn(public, draft)
                for local in (True, False):
                    back = document_url(self.manifest, self.main, draft_from=doc if local else None)
                    evidence = edition_line(doc, self.manifest, local) + "\n\n" + self.body(doc, local)
                    self.assertEqual(evidence.count(f"]({back})"), 1)
                    self.assertNotIn(public, evidence)

    def test_pending_document_has_only_a_local_draft_link(self):
        doc = self.documents[1]
        doc["rightsStatus"] = "pending-publication-approval"
        readme = project_readme(self.source, load_news(self.manifest), self.manifest)
        self.assertIn("Pending clearance", readme)
        self.assertNotIn(document_url(self.manifest, doc), readme)
        self.assertIn("](evidence/2011/ucoz-ulearn.pdf)", self.body(self.main, True))

    def test_managed_boundaries_preserve_authored_text(self):
        news = load_news(self.manifest)
        self.assertEqual(project_readme(self.source, news, self.manifest), self.source)
        for name in (HEADER, EVIDENCE):
            end = f"<!-- END GENERATED: {name} -->"
            modified = self.source.replace(end, f"Keep authored text.\n{end}", 1)
            with self.subTest(name=name), self.assertRaisesRegex(PublicationError, "unrecognized authorial"):
                replace_region(modified, name, ())

    def test_pages_workflow_is_archived_and_the_channel_is_inactive_in_content(self):
        legacy = ".github/workflows/canon-beruf-pages.yml"
        self.assertFalse((ROOT / legacy).exists())
        amendment = read_json(ROOT / self.manifest["governance"]["amendment"])
        historic = subprocess.check_output(
            ["git", "show", f"{amendment['supersedes']['commit']}:{legacy}"], cwd=ROOT,
        )
        archived = ROOT / "publication/suspended-pages/canon-beruf-pages.yml"
        self.assertEqual(archived.read_bytes().replace(b"\r\n", b"\n"), historic)
        self.assertEqual(self.manifest["pagesPreview"]["status"], "suspended")
        host = "pan-canon.github.io"
        self.assertNotIn(host, self.source)
        for doc in self.documents:
            self.assertNotIn(host, self.body(doc, True))
            self.assertNotIn(host, self.body(doc, False))

    def test_accepted_baseline_record_cannot_authorise_the_new_edition(self):
        historic = subprocess.check_output(
            ["git", "show", f"{self.manifest['baselineCommit']}:{ACCEPTANCES.relative_to(ROOT).as_posix()}"], cwd=ROOT,
        )
        with self.assertRaisesRegex(PublicationError, "different sources or build inputs"):
            verify_acceptance(json.loads(historic), self.manifest, self.documents, edition_inputs(self.manifest))


if __name__ == "__main__":
    unittest.main()
