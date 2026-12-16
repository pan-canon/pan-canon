"""Keep chronology, lineage and reference distinct across the BERUF projections."""
import re
import sys
import unittest
from pathlib import Path
from xml.etree import ElementTree

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from projection import elements, parse_readme
from publication_state import ROOT, load_manifest
from render import pdf_body


def table_rows(section):
    lines = [line for line in section.splitlines() if line.startswith("|")]
    return [[cell.strip() for cell in line.strip("|").split("|")] for line in lines[2:]]


class ContextIndexTests(unittest.TestCase):
    def setUp(self):
        self.manifest = load_manifest()
        self.source = (ROOT / "README.md").read_text(encoding="utf-8")
        documents = self.manifest["documents"]
        self.pdf = pdf_body(self.source, documents[0], self.manifest, {"recommendations": []},
                            documents, "map.pdf", True)

    def test_professional_chronology_uses_documented_role_intervals(self):
        chronology = self.source.split('<h3 id="professional-chronology">', 1)[1].split('<h3 id="enduring-structures">', 1)[0]
        rows = table_rows(chronology)
        expected = [
            ("Aug 2026–present", "role-2026-senior-full-stack"),
            ("Oct 2025–present", "role-2025-game-systems-designer"),
            ("2022–Aug 2026", "role-2022-middle-full-stack"),
            ("Sep 2021–2022", "role-2021-middle-full-stack"),
            ("Nov 2019–Aug 2021", "role-2019-junior-full-stack"),
            ("Oct 2017–Sep 2018", "role-2017-project-manager"),
            ("Oct 2015–Sep 2017", "role-2015-software-test"),
            ("Dec 2011–Oct 2015", "role-2011-help-desk"),
        ]
        self.assertEqual([(period, role.rsplit("#", 1)[1].removesuffix(")")) for period, role, _ in rows], expected)
        self.assertIn("](#fop-oksana-dubinetska)", rows[2][2])
        self.assertNotIn("#fop-oksana-dubinetska", rows[3][2])
        self.assertIn("](#development-2018-2019)", chronology)
        for period, anchor in expected:
            with self.subTest(role=anchor):
                self.assertRegex(self.pdf, r"\| " + re.escape(period) + r" \| .+?\(#" + anchor + r"\)")
        self.assertIn("Carlsberg Ukraine", self.pdf)

    def test_enduring_structures_cover_the_same_lineages_as_both_maps(self):
        lineage = self.source.split('<h3 id="enduring-structures">', 1)[1].split('<h3 id="documentary-technical-reference">', 1)[0]
        rows = table_rows(lineage)
        ids = [row[0] for row in rows]
        svg = ElementTree.parse(ROOT / self.manifest["map"]).getroot()
        svg_ids = {node.text for node in svg.iter("{http://www.w3.org/2000/svg}text")
                   if node.text and re.fullmatch(r"C[12](?:\.\d+)*", node.text)}
        _, _, disclosure = parse_readme(self.source)
        mermaid = "".join(next(node for node in elements(disclosure) if node.tag == "fence").children)
        mermaid_ids = set(re.findall(r'\["(C[12](?:\.\d+)*)<br/>', mermaid))
        self.assertEqual(ids, ["C1", "C1.1", "C1.2", "C2", "C2.1", "C2.1.1", "C2.1.2"])
        self.assertEqual(set(ids), svg_ids)
        self.assertEqual(set(ids), mermaid_ids)
        self.assertIn("](#role-2015-marriage)", rows[0][2])
        self.assertIn("](#role-2022-middle-full-stack)", rows[3][2])
        self.assertIn("within Zhovten Games", rows[5][2])
        self.assertIn("within Zhovten Games", rows[6][2])

    def test_reference_is_navigable_in_readme_and_pdf(self):
        anchors = ("documentary-archive", "selected-work", "external-participation",
                   "stack-model", "publication-chronicle")
        for document, marker in (
            (self.source, '<h3 id="documentary-technical-reference">'),
            (self.pdf, "## Documentary & Technical Reference {#documentary-technical-reference}"),
        ):
            index = document.split(marker, 1)[1].split("BERUF :: CONTENTS", 1)[0]
            for anchor in anchors:
                with self.subTest(anchor=anchor):
                    self.assertIn(f"](#{anchor})", index)
        self.assertNotIn("Mermaid Map", self.pdf)
        participation = self.pdf.split("{#external-participation}", 1)[1]
        event, _, _ = participation.partition("2015 · uCoz uHackathon · team participation")
        self.assertIn("[]{#record-uhackathon}", event)


if __name__ == "__main__":
    unittest.main()
