"""Release-specific regression contracts for the generated public projections."""
from copy import deepcopy
from datetime import date, timedelta
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import chronicle
from managed_readme import (
    CHRONICLE, EVIDENCE, HEADER, RECOMMENDATIONS, RECOMMENDATION_MARKER,
    project_readme, readme_projection, replace_region,
)
import publication_state as state
from projection import TreeLine, related_boundaries
from recommendations import recommendation_documents
from render import edition_line, pdf_body, prepare_article


def confirmed(number):
    when = (date(2026, 1, 1) + timedelta(days=number)).isoformat()
    return {
        "id": f"entry-{number:02}", "publishedAt": when, "title": "Same test title", "language": "en",
        "category": "engineering", "publishingIdentity": "Sam Starling", "publicationStatus": "published",
        "publicProjection": "approved", "links": [{"id": f"fixture-{number:02}", "platform": "telegram",
                                                      "publishedAt": when, "url": f"https://t.me/fixture_blog/{number + 1}"}],
    }


EMPTY_README = (
    '<!-- BEGIN GENERATED: PUBLICATION HEADER -->\n<!-- END GENERATED: PUBLICATION HEADER -->\n\n'
    '<h2 id="documentary-archive">Documentary Evidence</h2>\n\n'
    '<!-- BEGIN GENERATED: DOCUMENTARY EVIDENCE -->\n<!-- END GENERATED: DOCUMENTARY EVIDENCE -->\n\n'
    '<h3 id="professional-recommendations">Professional Recommendations</h3>\n\n'
    'Author paragraph.\n\n<!-- BEGIN GENERATED: PROFESSIONAL RECOMMENDATIONS -->\n'
    f'{RECOMMENDATION_MARKER}\n<!-- END GENERATED: PROFESSIONAL RECOMMENDATIONS -->\n\n'
    '<h2 id="publication-chronicle">Publication Chronicle</h2>\n\n'
    '<!-- BEGIN GENERATED: PUBLICATION CHRONICLE -->\n<!-- END GENERATED: PUBLICATION CHRONICLE -->\n'
)


class ChronicleTests(unittest.TestCase):
    def test_only_the_latest_twenty_and_stable_ties(self):
        entries = [confirmed(n) for n in reversed(range(25))]
        for row in entries[:2]:
            row["links"][0]["publishedAt"] = row["publishedAt"] = "2026-01-25"
        news = chronicle.validate_news({"schemaVersion": 1, "entries": entries}, [])
        self.assertEqual([r["id"] for r in chronicle.latest(news)],
                         ["entry-23", "entry-24", *(f"entry-{n:02}" for n in reversed(range(5, 23)))])
        self.assertEqual(len(list(chronicle.chronicle_lines(news))), 20)

    def test_explicit_instances_share_one_row_and_dates_follow_the_source(self):
        a, b = confirmed(1), confirmed(2)
        a["links"].append({"id": "fb-fixture", "platform": "facebook", "publishedAt": "2026-01-05",
                           "url": "https://www.facebook.com/share/p/Fixture123/"})
        news = chronicle.validate_news({"schemaVersion": 1, "entries": [a, b]}, [])
        lines = list(chronicle.chronicle_lines(news))
        self.assertEqual(len(lines), 2)
        self.assertIn("2026-01-02", lines[1])
        self.assertIn(" · [Facebook]", lines[1])
        self.assertNotIn("[Facebook]", lines[0])
        b["links"][0]["url"] = a["links"][0]["url"]
        with self.assertRaisesRegex(state.PublicationError, "only one Chronicle entry"):
            chronicle.validate_news(news, [])

    def test_plans_and_private_locators_cannot_enter_snapshot(self):
        for status in ("draft", "APPROVED", "HOLD", "SKIP"):
            with self.subTest(status=status), self.assertRaisesRegex(state.PublicationError, "confirmed, cleared"):
                chronicle.validate_news({"schemaVersion": 1, "entries": [dict(confirmed(1), publicationStatus=status)]}, [])
        for url in ("https://t.me/+fixture", "https://t.me/c/123/1", "https://drive.google.com/drive/folders/example"):
            row = confirmed(1)
            row["links"][0]["url"] = url
            with self.subTest(url=url), self.assertRaisesRegex(state.PublicationError, "specific public"):
                chronicle.validate_news({"schemaVersion": 1, "entries": [row]}, [])

    def test_snapshot_rejects_extra_fields_and_unknown_context(self):
        news = {"schemaVersion": 1, "entries": [dict(confirmed(1), workingNotes="Private fixture")]}
        with self.assertRaisesRegex(state.PublicationError, "extra fields"):
            chronicle.validate_news(news, [])
        news["entries"] = [dict(confirmed(1), careerContextIds=["fixture"])]
        with self.assertRaisesRegex(state.PublicationError, "career context"):
            chronicle.validate_news(news, ["ironcreed"])

    def test_projection_preserves_crlf_and_author_text_and_is_idempotent(self):
        manifest = state.load_manifest()
        staged = EMPTY_README.replace("\n", "\r\n")
        news = {"schemaVersion": 1, "entries": [confirmed(1)]}
        with TemporaryDirectory() as dest:
            readme = Path(dest) / "README.md"
            readme.write_bytes(staged.encode())
            with self.assertRaisesRegex(state.PublicationError, "README is stale"):
                readme_projection(readme, news, manifest)
            readme_projection(readme, news, manifest, update=True)
            after = readme.read_bytes()
            cleared = after.decode()
            for name in (HEADER, EVIDENCE, CHRONICLE):
                cleared = replace_region(cleared, name, ())
            self.assertEqual(cleared, staged)
            self.assertEqual(readme.stat().st_size, len(after))
            readme_projection(readme, news, manifest, update=True)
            self.assertEqual(readme.read_bytes(), after)
        authorial = staged.replace("<!-- END GENERATED: " + CHRONICLE, "Keep this text.\r\n<!-- END GENERATED: " + CHRONICLE)
        with self.assertRaisesRegex(state.PublicationError, "unrecognized authorial text"):
            replace_region(authorial, CHRONICLE, ())
        with self.assertRaisesRegex(state.PublicationError, "one ordered marker pair"):
            replace_region(staged + "\n<!-- BEGIN GENERATED: " + RECOMMENDATIONS + " -->\n", RECOMMENDATIONS, ())

    def test_live_readme_and_article_have_the_same_chronicle(self):
        manifest = state.load_manifest()
        source = (state.ROOT / "README.md").read_text(encoding="utf-8")
        news = chronicle.load_news(manifest)
        self.assertEqual(project_readme(source, news, manifest), source)
        body = pdf_body(source, manifest["documents"][0], manifest, {"recommendations": []}, manifest["documents"], "map.pdf", True)
        lines = list(chronicle.chronicle_lines(news))
        self.assertEqual([line for line in source.splitlines() if line in lines], lines)
        formatted = [chronicle.journal_platform_labels(line) for line in lines]
        self.assertEqual([line for line in body.splitlines() if line in formatted], formatted)
        self.assertIn("# Publication Chronicle {#publication-chronicle}", body)
        profile_link = "https://www.linkedin.com/in/pan-canon/details/recommendations/"
        self.assertIn(profile_link, source)
        self.assertIn(profile_link, body)
        self.assertIn("```mermaid", source)
        self.assertNotIn("```mermaid", body)

    def test_snapshot_manifest_or_owner_decision_invalidates_the_reviewed_inputs(self):
        manifest = state.load_manifest()
        original = state.edition_inputs(manifest)
        same_hash = state.hash_text
        decisions = [state.ROOT / name for name in manifest["governance"].values()]
        for change in (state.NEWS, state.APPROVED, state.MANIFEST, *decisions):
            with patch.object(state, "hash_text", side_effect=lambda path: "9" * 64 if path == change else same_hash(path)):
                updated = state.edition_inputs(manifest)
            self.assertNotEqual(original, updated)
            record = {"inputs": original, "schemaVersion": 1, "result": "PASS", "acceptedBy": manifest["author"],
                      "acceptedAt": "2000-01-01T00:00:00+00:00", "mapFormat": "vector"}
            with self.assertRaisesRegex(state.PublicationError, "different sources or build inputs"):
                state.verify_acceptance(record, manifest, manifest["documents"], updated)


class DocumentaryProjectionTests(unittest.TestCase):
    def test_approved_recommendation_produces_a_standalone_record_and_index(self):
        manifest = state.load_manifest()
        row = {
            "reviewId": "fixture-recommendation", "author": "Fixture Reviewer", "recipient": "Fixture Recipient",
            "executor": "Fixture Recipient", "originalText": "Fixture original text.\nSecond line.",
            "language": "en", "publicationDate": "2026-07-19", "sourceCreatedAt": None,
            "relationshipStart": "2024-08-03", "sourceLink": "https://www.linkedin.com/in/fixture/details/recommendations/",
            "careerContextIds": ["ironcreed"], "projectIds": ["fixture-project"], "periodNote": "Fixture period.",
            "projectContribution": "Fixture work.", "contractualContext": "Fixture contract",
        }
        snapshot = {"recommendations": [row]}
        documents = recommendation_documents(manifest, snapshot)
        doc = documents[-1]
        self.assertEqual(doc["publicPath"], "en/evidence/2024/fixture-recommendation.pdf")
        self.assertIsNone(doc["publicSource"])
        source = (state.ROOT / "README.md").read_text(encoding="utf-8")
        readme = project_readme(source, chronicle.load_news(manifest), {**manifest, "documents": documents})
        body = pdf_body(readme, documents[0], manifest, snapshot, documents, "map.pdf", True)
        release_projection = pdf_body(readme, documents[0], manifest, snapshot, documents, "map.pdf", False)
        original = pdf_body("", doc, manifest, snapshot, documents, "map.pdf", True)
        self.assertEqual(readme.count(state.document_url(manifest, doc)), 1)
        self.assertEqual(body.count("](" + doc["publicPath"].removeprefix("en/") + ")"), 1)
        self.assertEqual(release_projection.count(state.document_url(manifest, doc)), 1)
        self.assertIn("(../../beruf.pdf)", edition_line(doc, manifest, True))
        self.assertIn("Original recipient — Fixture Recipient", original)
        self.assertIn("Fixture original text.", original)
        self.assertIn("https://github.com/pan-canon/pan-canon#ironcreed", original)
        self.assertNotIn("Fixture original text.", body)
        self.assertNotIn("fixture-recommendation.pdf", pdf_body(source, documents[0], manifest, {"recommendations": []},
                                                               manifest["documents"], "map.pdf", True))

    def test_documentary_media_is_staged_in_the_article_directory(self):
        manifest = state.load_manifest()
        doc = deepcopy(manifest["documents"][1])
        image = manifest["brand"]["logo"]
        doc["images"] = [image]
        with TemporaryDirectory() as dest:
            issue = prepare_article(doc, manifest, {"recommendations": []}, manifest["documents"], None, Path(dest), "map.pdf")
            self.assertEqual((issue / image).read_bytes(), (state.ROOT / image).read_bytes())

    def test_closed_source_urls_are_rejected_in_editorial_sources(self):
        with self.assertRaisesRegex(state.PublicationError, "Closed source address"):
            state.validate_public_text("See https://docs.google.com/document/d/private-fixture/edit", "fixture")

    def test_section_and_note_boundaries_are_kept_inside_breakable_trees(self):
        text = ["└── STACK", "    ├── first leaf", "    │", "    └── NOTE → preliminary work", "               pending confirmation"]
        lines = [TreeLine(visible=line) for line in text]
        self.assertIn(0, related_boundaries(lines))
        self.assertIn(3, related_boundaries(lines))


if __name__ == "__main__":
    unittest.main()
