import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
import zipfile
from copy import deepcopy
from pathlib import Path
from unittest.mock import patch
from xml.etree import ElementTree as ET

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import publication_state as state
import recommendations as rec
import render
from site_pages import generate_site
from projection import ReadmeParser, elements, NATIVE_LINK, parse_readme, plain_text, tree_lines, tree_units


class SourceTests(unittest.TestCase):
    def test_baseline_anchors_links_and_license(self):
        root = state.ROOT
        current = (root / "README.md").read_text(encoding="utf-8")
        manifest = state.load_manifest()
        previous = subprocess.check_output(
            ["git", "show", manifest["baselineCommit"] + ":README.md"], cwd=root, encoding="utf-8",
        )
        preceding = list(elements(ReadmeParser().parse(previous)))
        current_nodes = list(elements(ReadmeParser().parse(current)))
        self.assertLessEqual({node.attrs["id"] for node in preceding if "id" in node.attrs} - {"record-literary-submission"}, render.validate_readme(current))
        def html_links(nodes):
            return {(node.attrs["href"], plain_text(node)) for node in nodes if "href" in node.attrs}
        # Labels change with the editorial model; stable link targets remain.
        removed = {href for href, _ in html_links(preceding) if "belprost.ru" in href or "provereno.media" in href or href == "#record-literary-submission"}
        self.assertLessEqual({href for href, _ in html_links(preceding)} - removed,
                             {href for href, _ in html_links(current_nodes)})
        old_links = {target for _, target in NATIVE_LINK.findall(previous)} if NATIVE_LINK.groups == 2 else set(NATIVE_LINK.findall(previous))
        new_links = {target for _, target in NATIVE_LINK.findall(current)} if NATIVE_LINK.groups == 2 else set(NATIVE_LINK.findall(current))
        self.assertLessEqual(old_links - {x for x in old_links if "record-literary-submission" in str(x) or "provereno.media" in str(x) or "belprost.ru" in str(x)}, new_links)
        license_bytes = subprocess.check_output(["git", "show", manifest["baselineCommit"] + ":LICENSE"], cwd=root)
        self.assertEqual(license_bytes, (root / "LICENSE").read_bytes().replace(b"\r\n", b"\n"))

    def test_both_maps_show_current_historical_and_institutional_contexts(self):
        manifest = state.load_manifest()
        svg = ET.parse(state.ROOT / manifest["map"]).getroot()
        text = " ".join("".join(element.itertext()) for element in svg)
        source = (state.ROOT / "README.md").read_text(encoding="utf-8")
        _, _, disclosure = parse_readme(source)
        mermaid = "".join(next(x for x in elements(disclosure) if x.tag == "fence").children)
        for value in ("C1", "C1.1", "C1.2", "C2", "C2.1", "C2.1.1", "C2.1.2", "2021", "2022", "IRONCREED", "Evidence"):
            self.assertIn(value, text)
            self.assertIn(value, mermaid)
        for doc in manifest["documents"][1:]:
            self.assertTrue(any(node.get("id") == "evidence-" + doc["documentId"] for node in svg.iter()))
        self.assertIn('SC -."editorial-team continuity".-> FR', mermaid)
        self.assertIn("F --- FI", mermaid)
        self.assertIn("FI --- FOP", mermaid)
        self.assertIn("F --- FR", mermaid)
        self.assertNotIn("F --- FOP", mermaid)
        self.assertNotIn("CLOSE[", mermaid)
        self.assertIn("2021–2026", text)
        self.assertIn("Institutional", text)
        self.assertNotIn("Russian Federation", text)
        self.assertNotIn("Middle Full-Stack", text)
        roles = {node.get("id"): node for node in svg.iter() if node.get("id")}
        self.assertEqual(roles["role-2021-middle-full-stack"].get("y"), roles["role-2022-middle-full-stack"].get("y"))
        self.assertLess(float(roles["role-2021-middle-full-stack"].get("x")), float(roles["role-2022-middle-full-stack"].get("x")))
        self.assertNotIn("business-end-2022", roles)
        self.assertNotIn("independent-activity-end", roles)

    def test_readme_projection_retains_disclosures_and_links(self):
        manifest = state.load_manifest()
        docs = manifest["documents"]
        source = (state.ROOT / "README.md").read_text(encoding="utf-8")
        pdf = render.pdf_body(source, docs[0], manifest, {"recommendations": []}, docs, "beruf-map.pdf", True)
        self.assertNotIn("<details>", pdf)
        nodes = list(elements(ReadmeParser().parse(source)))
        units = 0
        for node in (item for item in nodes if item.tag == "pre"):
            source_lines = tree_lines(node)
            chunks = list(tree_units(source_lines))
            self.assertEqual([line for lines, _, _ in chunks for line in lines], source_lines)
            units += len(chunks)
        self.assertNotIn("BerufTreeUnit", pdf)
        self.assertEqual(pdf.count(r"\begin{BerufTree}") + pdf.count("```text\n"), units)
        self.assertNotIn("Mermaid Source", pdf)
        self.assertNotIn("Mermaid Map", pdf)
        self.assertNotIn("```mermaid", pdf)
        self.assertNotIn("Mermaid source", pdf)
        self.assertIn("beruf-map.pdf", pdf)
        self.assertIn("docu", pdf.lower())
        self.assertIn("それは君のもの、ああ、わが天使よ。永遠に君のものだ。", pdf)
        self.assertNotIn("provereno.media", pdf)
        self.assertNotIn("Belskie Prostory", pdf)
        for node in nodes:
            if "href" in node.attrs:
                self.assertIn(f"(<{node.attrs['href']}>)", pdf)
        for doc in docs[1:]:
            self.assertIn(doc["publicPath"].removeprefix("en/"), pdf)
            self.assertIn(doc["linkTitle"], pdf)
            if doc["title"] != doc["linkTitle"]:
                self.assertNotIn(doc["title"], pdf)
        release = render.pdf_body(source, docs[0], manifest, {"recommendations": []}, docs[:1], "beruf-map.pdf", False)
        self.assertNotIn("ucoz-ulearn.pdf", release)

    def test_original_and_no_private_documents_in_public_sources(self):
        manifest = state.load_manifest()
        inputs = state.edition_inputs(manifest)
        logo = manifest["brand"]["original"]
        self.assertEqual(inputs["imageSha256"][logo], manifest["brand"]["originalSha256"])
        for entry in manifest["documents"]:
            source = (state.ROOT / entry["source"]).read_text(encoding="utf-8")
            self.assertNotRegex(source, r"(?i)(?:docs|drive)\.google\.com/(?:document|drive|file)/")
            self.assertNotIn("ЮКОН", source)

    def test_text_input_digest_is_line_ending_independent(self):
        with tempfile.TemporaryDirectory() as folder:
            example = Path(folder) / "source.md"
            example.write_bytes(b"heading\ntext\n")
            expected = state.hash_text(example)
            example.write_bytes(b"heading\r\ntext\r\n")
            self.assertEqual(expected, state.hash_text(example))
            example.write_bytes(b"heading\r\nchanged\r\n")
            self.assertNotEqual(expected, state.hash_text(example))


class RecommendationTests(unittest.TestCase):
    def test_official_export_shape_preserves_original_csv_text(self):
        original = "Вихідний текст, із комою.\r\nLine two."
        csv_bytes = (
            'First Name,Last Name,Company,Job Title,Text,Creation Date,Status\r\n'
            f'Example,Author,Example Org,Engineer,"{original}",2026-12-12,VISIBLE\r\n'
        ).encode("utf-8-sig")
        with tempfile.TemporaryDirectory() as folder:
            package = Path(folder) / "official.zip"
            with zipfile.ZipFile(package, "w") as archive:
                archive.writestr("Recommendations_Received.csv", csv_bytes)
                archive.writestr("Recommendations_Given.csv", b"Excluded.")
            row, = rec.archive_rows(package)
        result = rec.normalize(row, "Example Recipient", "Archive", "2026-12-13T12:00:00Z")
        self.assertEqual(result["originalText"], original)
        self.assertEqual(result["recipient"], "Example Recipient")
        self.assertEqual(result["publicationPermission"], "pending-publication-approval")
        self.assertEqual(result["sourceCreatedAt"], "2026-12-12")
        self.assertIsNone(result["publicationDate"])
        self.assertEqual(len(result["contentSha256"]), 64)

    def test_api_unavailable_and_offline_snapshot(self):
        with self.assertRaisesRegex(state.PublicationError, "Use Archive"):
            rec.api_rows(None, "Example Recipient")
        self.assertIsInstance(rec.validate_approved(state.read_json(state.APPROVED))["recommendations"], list)

    def test_snapshot_pagination_and_received_direction(self):
        follow = "/rest/memberSnapshotData?q=criteria&domain=RECOMMENDATIONS&start=1"
        example = {"name": "Example Author", "description": "Sample", "direction": "Received"}
        staged = iter([
            {"elements": [{"snapshotDomain": rec.DOMAIN, "snapshotData": [{"direction": "Given"}]}],
             "paging": {"links": [{"href": follow, "rel": "next"}]}},
            {"elements": [{"snapshotDomain": rec.DOMAIN, "snapshotData": [example]}]},
        ])
        addresses = []
        def fixture(address, _token):
            addresses.append(address)
            return next(staged)
        self.assertEqual(rec.api_rows("fixture", "Example Recipient", fixture), [example])
        self.assertTrue(addresses[1].endswith("&start=1"))
        with self.assertRaisesRegex(state.PublicationError, "identify the direction"):
            rec.api_rows("fixture", "Example Recipient", lambda *_: {
                "elements": [{"snapshotDomain": rec.DOMAIN, "snapshotData": [{"name": "Example"}]}],
            })

    def test_rights_attribution_and_snapshot_consistency(self):
        mapping = {
            "example": {
                "reviewId": "example", "author": "Example Author", "recipient": "Example Recipient",
                "executor": "Example Recipient", "attribution": "personal", "clientId": "example",
                "projectIds": ["example-project"], "careerContextIds": ["freelance"],
                "relationshipStart": None, "periodNote": "Example period.",
                "projectContribution": "Example project work.",
                "contractualContext": "Example contractual context.",
            }
        }
        record = rec.normalize({"name": "Example Author", "description": "Example."},
                               "Example Recipient", "Archive", "2026-12-13T12:00:00Z")
        selected = {"reviewId": "example", "contentSha256": record["contentSha256"]}
        with self.assertRaisesRegex(state.PublicationError, "not approved"):
            rec.public_record(record, selected, mapping)
        selected["publicationPermission"] = "approved"
        with self.assertRaisesRegex(state.PublicationError, "recipient differs"):
            rec.public_record({**record, "recipient": "Example Other"}, {
                **selected, "contentSha256": state.digest({key: "Example Other" if key == "recipient"
                                                           else record[key] for key in rec.SOURCE_FIELDS}),
            }, mapping)
        approved = rec.public_record(record, selected, mapping)
        with patch.object(rec, "load_mapping", return_value=mapping):
            result = {"schemaVersion": 1, "recommendations": [approved]}
            self.assertEqual(rec.validate_approved(result), result)
            approved["originalText"] = "Changed."
            with self.assertRaisesRegex(state.PublicationError, "content hash"):
                rec.validate_approved(result)


class ReleaseTests(unittest.TestCase):
    def setUp(self):
        self.manifest = state.load_manifest()
        self.doc = dict(self.manifest["documents"][0], rightsStatus="approved")
        self.inputs = state.edition_inputs(self.manifest)

    def test_missing_rights_and_missing_acceptance_are_independent(self):
        withheld = deepcopy(self.manifest)
        withheld["documents"][0]["rightsStatus"] = "pending-publication-approval"
        with self.assertRaisesRegex(state.PublicationError, "publication rights"):
            state.release_documents(withheld)
        with tempfile.TemporaryDirectory() as folder:
            with patch.object(state, "ACCEPTANCES", Path(folder) / "absent.json"):
                with self.assertRaisesRegex(state.PublicationError, "Manual PASS is required"):
                    state.load_acceptance(self.manifest, [self.doc], self.inputs)

    def test_stale_review_rejected_without_writing_an_acceptance(self):
        # Reader fixture only: no author identity, no interactive call, no PASS file.
        author = {**self.manifest, "author": "Example Reviewer"}
        attested = {
            "schemaVersion": 1, "acceptedBy": "Example Reviewer", "result": "PASS",
            "acceptedAt": "2025-01-01T00:00:00Z", "inputs": self.inputs, "mapFormat": "vector",
            "toolVersions": {"pandoc": "fixture", "xelatex": "fixture", "inkscape": "fixture",
                             "pandoc-crossref": "fixture", "pwsh": "fixture"},
            "documents": [{"documentId": self.doc["documentId"], "documentVersion": self.doc["documentVersion"],
                           "reviewedDraftSha256": "0" * 64}],
        }
        self.assertEqual(state.verify_acceptance(attested, author, [self.doc], self.inputs), attested)
        for key in ("sourceSha256", "imageSha256", "recommendationSnapshotSha256", "pipelineCommit"):
            changed = {**self.inputs, key: "changed"}
            with self.subTest(key=key):
                with self.assertRaisesRegex(state.PublicationError, "different sources"):
                    state.verify_acceptance(attested, author, [self.doc], changed)

    def test_pdf_hash_and_site_projection(self):
        with tempfile.TemporaryDirectory() as folder:
            parent = Path(folder)
            pdf = parent / "release" / self.doc["publicPath"]
            pdf.parent.mkdir(parents=True)
            pdf.write_bytes(b"%PDF-1.5\nfixture")
            expected = hashlib.sha256(pdf.read_bytes()).hexdigest()
            row = {key: self.doc[key] for key in ("documentId", "documentVersion", "publicPath")}
            row["publicUrl"] = state.document_url(self.manifest, self.doc)
            index = {"mode": "Release", **state.edition_metadata(self.manifest),
                     "documents": [{**row, "sha256": expected}], "inputs": self.inputs}
            state.verified_pdfs(parent / "release", index, self.manifest, [self.doc])
            target = parent / "site"
            target.mkdir()
            preview = {**self.manifest, "siteUrl": self.manifest["pagesPreview"]["url"]}
            generate_site(target, preview, [self.doc], index, {"acceptedAt": "2025-01-01T00:00:00Z"}, parent / "release")
            front = (target / "index.html").read_text(encoding="utf-8")
            for marker in ('lang="en"', 'rel="canonical"', 'og:image', 'twitter:card', 'name="keywords"',
                           '/pan-canon/en/beruf.pdf', 'download', 'application/pdf'):
                self.assertIn(marker, front)
            self.assertNotIn("hreflang", front)
            self.assertNotIn("evidence/", (target / "sitemap.xml").read_text(encoding="utf-8"))
            public, = json.loads((target / "manifest.json").read_text(encoding="utf-8"))["documents"]
            self.assertEqual(state.hash_file(target / public["publicPath"]), public["sha256"])
            pdf.write_bytes(b"%PDF-1.5\nchanged")
            with self.assertRaisesRegex(state.PublicationError, "SHA-256"):
                state.verified_pdfs(parent / "release", index, self.manifest, [self.doc])


if __name__ == "__main__":
    unittest.main()
