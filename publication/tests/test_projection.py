"""PDF-only presentation regression tests; canonical README keeps Mermaid."""
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import render
import publication_state as state
from projection import ReadmeParser, tree_lines, tree_markdown, tree_rows, tree_units, TREE_UNIT_ROWS


FIXTURE = '''<!-- BEGIN GENERATED: PUBLICATION HEADER -->
<!-- END GENERATED: PUBLICATION HEADER -->

<h2 id="beruf-map">BERUF Map</h2>
<p align="center"><img src="map.svg"></p>

<details>
<summary><strong>Mermaid Map</strong> · text representation for compatibility</summary>
<br>

```mermaid
block-beta
```

</details>

<h3 id="stackset-registry">STACKSET Registry</h3>

| Category | Canonical bundles |
| --- | --- |
| Foundations and runtimes | <a id="stackset-support-web-v1"></a>`SUPPORT-WEB@1`<br><a id="stackset-qa-web-v1"></a>`QA-WEB@1` |
| Platforms and delivery | <a id="stackset-wordpress-web-v1"></a>`WORDPRESS-WEB@1` |

<details>
<summary><strong>STACKSET definitions</strong></summary>
<br>
<pre>
TEST
├── plain
└── branch
</pre>

<pre>
TEST
├── <a href="#stackset-qa-web-v1">QA-WEB@1</a>
└── branch
</pre>
</details>

<h2 id="contents">Contents</h2>

<a id="freelance"></a>
<a id="fop-oksana-dubinetska"></a>
<a id="ironcreed"></a>
<h2 id="documentary-archive">Documentary Evidence</h2>

<!-- BEGIN GENERATED: DOCUMENTARY EVIDENCE -->
<!-- END GENERATED: DOCUMENTARY EVIDENCE -->

<h3 id="evidence-example">Evidence</h3>

<h3 id="professional-recommendations">Professional Recommendations &amp; References</h3>

<!-- BEGIN GENERATED: PROFESSIONAL RECOMMENDATIONS -->
<!-- canon-beruf:recommendations -->
<!-- END GENERATED: PROFESSIONAL RECOMMENDATIONS -->

<h2 id="publication-chronicle">Publication Chronicle</h2>

<!-- BEGIN GENERATED: PUBLICATION CHRONICLE -->
<!-- END GENERATED: PUBLICATION CHRONICLE -->
'''
MAIN = {"documentType": "main", "routeLocale": "en", "locale": "en", "documentId": "beruf",
        "documentVersion": "0.2.1", "publicPath": "en/beruf.pdf"}
EVIDENCE = {"documentType": "documentary-record", "routeLocale": "en", "locale": "ru", "documentId": "example",
            "documentVersion": "0.2.1", "indexAnchor": "evidence-example", "publicPath": "en/evidence/2017/example.pdf",
            "title": "Пример", "linkTitle": "Example — Project Record", "careerContextIds": [],
            "publicationStatus": "ready-for-acceptance", "rightsStatus": "approved"}


def project(draft=True):
    return render.pdf_body(FIXTURE, MAIN, {**state.load_manifest(), "map": "map.svg"},
                           {"recommendations": []}, [MAIN, EVIDENCE], "beruf-map.pdf", draft)


def tree(content):
    return ReadmeParser().parse("<pre>\n" + content + "\n</pre>").children[0]


class ProjectionTests(unittest.TestCase):
    def test_mermaid_removed_only_from_pdf(self):
        result = project()
        self.assertNotIn("Mermaid", result)
        self.assertNotIn("block-beta", result)
        self.assertIn("STACKSET definitions", result)
        self.assertIn("```mermaid", FIXTURE)
        self.assertIn("Context Index {#contents}", result)

    def test_registry_rows_and_anchors(self):
        result = project()
        self.assertIn("| Foundations and runtimes | `SUPPORT-WEB@1`[]{#stackset-support-web-v1} |", result)
        self.assertIn("|  | `QA-WEB@1`[]{#stackset-qa-web-v1} |", result)
        self.assertIn("| Platforms and delivery | `WORDPRESS-WEB@1`[]{#stackset-wordpress-web-v1} |", result)
        self.assertNotIn("<br>", result)

    def test_trees_use_upstream_style_without_losing_links(self):
        result = project()
        self.assertIn("```text\nTEST\n├── plain\n└── branch\n```", result)
        self.assertIn(r"\begin{BerufTree}", result)
        self.assertIn("[QA-WEB@1](<#stackset-qa-web-v1>)", result)
        override = render.TYPOGRAPHY.read_text(encoding="utf-8")
        self.assertIn(r"\begin{Shaded}", override)
        self.assertIn(r"\zgapplycontentstyles", override)
        self.assertNotIn(r"\titleformat", override)
        self.assertNotIn(r"\renewcommand\normalsize", override)
        self.assertNotIn("minipage", override)
        self.assertNotIn("BerufTreeUnit", result)

    def test_legend_is_split_at_independent_sections(self):
        content = "LINEAGE COLOR SYSTEM\n\nC1 root #9F1239\n\nSTRUCTURAL IDS\nC1\n\nRULES\nhue = lineage\n\nOUTSIDE THE MAP\nText"
        units = list(tree_units(tree_lines(tree(content))))
        self.assertEqual([lines[0].visible for lines, _, _ in units],
                         ["LINEAGE COLOR SYSTEM", "STRUCTURAL IDS", "RULES", "OUTSIDE THE MAP"])
        self.assertTrue(all(before is None and after is None for _, before, after in units))
        self.assertEqual([line.visible for lines, _, _ in units for line in lines], content.splitlines())

    def test_editorial_splits_preserve_the_related_rows(self):
        scuba = ("SCUBA SPACE\n│\n├── PERIOD\n│   └── October 2017–September 2018\n"
                 "│\n├── STATUS\n│   └── completed / historical")
        overrides = "OVERRIDE RULES\n\nREPLACE\n│\n└── substitute\n\nNOTE\n│\n└── qualify\n    without a change"
        for source, group in (
            (scuba, ["├── STATUS", "│   └── completed / historical"]),
            (overrides, ["NOTE", "│", "└── qualify", "    without a change"]),
        ):
            with self.subTest(first_line=group[0]):
                units = list(tree_units(tree_lines(tree(source))))
                self.assertEqual([line.visible for lines, _, _ in units for line in lines], source.splitlines())
                self.assertEqual([line.visible for line in units[1][0]], group)
                self.assertEqual(tree_markdown(tree(source)).count(r"\tcbset{lines before break="), 2)

    def test_stackset_definitions_keep_each_small_tree_intact(self):
        roots = ["SUPPORT-WEB@1", "EDITORIAL-PM@1", "UNIX-OPS@1"]
        content = "\n\n".join(root + "\n│\n├── item one\n└── item two" for root in roots)
        units = list(tree_units(tree_lines(tree(content))))
        self.assertEqual([lines[0].visible for lines, _, _ in units], roots)
        self.assertTrue(all(before is None and after is None for _, before, after in units))
        self.assertEqual(tree_markdown(tree(content)).count(r"\tcbset{lines before break="), len(roots))

    def test_long_tree_carries_matched_vertical_markers_and_all_lines(self):
        lines = ["INTERDEAD", "│"]
        for i in range(14):
            lines += [f"├── BRANCH {i}", "│   ├── <a href=\"#anchor\">Linked node</a>",
                      "│   └── child", "│"]
        lines += ["└── last"]
        source = tree("\n".join(lines))
        authored = tree_lines(source)
        units = list(tree_units(authored))
        self.assertGreater(len(units), 1)
        self.assertEqual([line for chunk, _, _ in units for line in chunk], authored)
        self.assertIsNone(units[0][1])
        self.assertIsNone(units[-1][2])
        for left, right in zip(units, units[1:]):
            self.assertEqual(left[2], right[1])
            self.assertIn("│", left[2])
        self.assertTrue(all(sum(map(tree_rows, chunk)) <= TREE_UNIT_ROWS for chunk, _, _ in units))
        projected = tree_markdown(source)
        self.assertNotIn("BerufTreeUnit", projected)
        self.assertEqual(projected.count(r"\begin{BerufTree}"), len(units))
        self.assertEqual(projected.count(r"\end{BerufTree}"), len(units))
        self.assertEqual(projected.count("[Linked node](<#anchor>)"), 14)
        self.assertNotIn(r"\newpage", projected)

    @unittest.skipUnless(shutil.which("pandoc"), "Pandoc is required for citation verification")
    def test_tree_package_names_are_literal_not_citations(self):
        source = tree('EXAMPLE\n├── <a href="#anchor">Linked</a>\n└── @interdead/identity-core')
        result = tree_markdown(source)
        parsed = subprocess.run(["pandoc", "-f", "markdown", "-t", "json"], input=result,
                                capture_output=True, encoding="utf-8", check=True)
        self.assertNotRegex(parsed.stdout, r'"t"\s*:\s*"Cite"')
        self.assertIn("@interdead/identity-core", parsed.stdout)
        self.assertNotIn("BerufTreeUnit", result)

    def test_main_cover_preserves_status_not_ai_notice(self):
        brand = {"subtitle": "Professional History"}
        draft = render.front_page(MAIN, brand, None)
        self.assertIn("DRAFT / NOT ACCEPTED", draft)
        self.assertNotIn("ChatGPT", draft)
        accepted = render.front_page(MAIN, brand, {"acceptedBy": "Example Reviewer", "acceptedAt": "2026-01-01"})
        self.assertIn("Manual acceptance", accepted)
        self.assertNotIn("ChatGPT", accepted)
        self.assertIn("ChatGPT", render.front_page(EVIDENCE, state.load_manifest(), None))

    def test_evidence_link_label_is_english_in_both_modes(self):
        for draft in (True, False):
            result = project(draft)
            self.assertIn("[Example — Project Record]", result)
            self.assertNotIn("Пример", result)
            self.assertIn("evidence/2017/example.pdf", result)

    @unittest.skipUnless(shutil.which("pandoc"), "Pandoc is required for AST projection verification")
    def test_real_pandoc_keeps_table_and_code(self):
        result = subprocess.run(["pandoc", "--from", "markdown", "--to", "latex"],
                                input=project(), capture_output=True, encoding="utf-8", check=True)
        tex = result.stdout
        self.assertEqual(tex.count(r"\begin{longtable}"), 2)
        for key in ("stackset-support-web-v1", "stackset-qa-web-v1", "stackset-wordpress-web-v1"):
            self.assertIn(r"\label{" + key + "}", tex)
        self.assertIn(r"\begin{Shaded}", tex)
        self.assertIn(r"\hyperref[stackset-qa-web-v1]{QA-WEB@1}", tex)
        self.assertNotIn("block-beta", tex)

    def test_render_wires_upstream_builder_and_brand_assets(self):
        manifest = state.load_manifest()
        doc = manifest["documents"][1]
        with tempfile.TemporaryDirectory() as folder:
            working = Path(folder)
            pipeline = working / "publisher"
            output = working / "output.pdf"
            def compiled(args, cwd, **kwargs):
                (cwd / (doc["documentId"] + ".pdf")).write_bytes(b"%PDF-1.5\nfixture")
                (cwd / (doc["documentId"] + ".log")).write_text("Stable PDF destinations", encoding="utf-8")
                return ""
            with patch.object(render, "execute", side_effect=compiled) as execute:
                render.render_pdf(doc, manifest, {"recommendations": []}, manifest["documents"], None, pipeline,
                                  working, output, "beruf-map.pdf")
            args = execute.call_args.args[0]
            issue = working / doc["documentId"]
            self.assertEqual(args[0], "pwsh")
            self.assertEqual(args[args.index("-File") + 1], pipeline / render.UPSTREAM_BUILDER)
            self.assertEqual(args[args.index("-InputMd") + 1], "article.md")
            self.assertEqual(args[args.index("-IssueDir") + 1], issue)
            self.assertEqual(args[args.index("-BrandAssetsDir") + 1], working)
            self.assertEqual(args[args.index("-AuthorsConfig") + 1], issue / "authors.yml")
            self.assertIn("-KeepXeLaTeXLog", args)
            self.assertTrue((issue / "xesoul.sty").is_file())
            self.assertIn('zg_abstract:', (issue / "article.md").read_text(encoding="utf-8"))
            self.assertIn('zg_authors:', (issue / "authors.yml").read_text(encoding="utf-8"))
            self.assertTrue(output.is_file())
            self.assertEqual(execute.call_count, 1)

    def test_builder_reuses_auxiliary_files_for_cross_reference_convergence(self):
        manifest = state.load_manifest()
        doc = manifest["documents"][1]
        warning = "Label(s) may have changed. Rerun to get cross-references right."
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder)
            work = path / doc["documentId"]
            output = path / "output.pdf"
            passes = iter((warning, "stable"))

            def compile_with_native_log(args, cwd, **kwargs):
                (cwd / (doc["documentId"] + ".log")).write_text(next(passes), encoding="utf-8")
                (cwd / "build.log").write_text("native log", encoding="utf-8")
                (cwd / (doc["documentId"] + ".pdf")).write_bytes(b"%PDF-1.5\nfixture")

            with patch.object(render, "execute", side_effect=compile_with_native_log) as execute:
                render.render_pdf(doc, manifest, {"recommendations": []}, manifest["documents"], None, path,
                                  path, output, "beruf-map.pdf")
            first, second = execute.call_args_list
            self.assertEqual(first, second)
            self.assertEqual((work / "xelatex-before-convergence.log").read_text(encoding="utf-8"), warning)
            self.assertTrue(output.is_file())

    def test_readme_rules_removed_but_tree_and_page_breaks_preserved(self):
        sample = FIXTURE + "Heading\n\n---\n\n<pre>\nTREE\n---\n</pre>\n\n```text\n---\n```\n\n\\newpage\n"
        projected = render.pdf_body(sample, MAIN, {**state.load_manifest(), "map": "map.svg"},
                                   {"recommendations": []}, [MAIN], "map.pdf", True)
        self.assertNotIn("Heading\n\n---", projected)
        self.assertIn("TREE\n---", projected)
        self.assertIn("```text\n---\n```", projected)
        self.assertIn(r"\newpage", projected)

    @unittest.skipUnless(shutil.which("pandoc"), "Pandoc required for metadata verification")
    def test_native_article_yaml_parses_to_raw_header(self):
        manifest = state.load_manifest()
        doc = manifest["documents"][1]
        with tempfile.TemporaryDirectory() as folder:
            issue = render.prepare_article(doc, manifest, {"recommendations": []}, manifest["documents"], None,
                                           Path(folder), "beruf-map.pdf")
            result = subprocess.run(["pandoc", "-f", "markdown", "-t", "json", "--metadata-file", "authors.yml", "article.md"],
                                    cwd=issue, capture_output=True, encoding="utf-8", check=True)
            metadata = json.loads(result.stdout)["meta"]
            self.assertIn("zg_abstract", metadata)
            self.assertIn("zg_authors", metadata)
            header = metadata["header-includes"]["c"][0]["c"][0]
            self.assertEqual(header["t"], "RawBlock")
            self.assertIn(r"\usepackage{pdflscape}", header["c"][1])
            self.assertEqual(doc["locale"], "en")
            self.assertNotIn(r"\selectlanguage{russian}", header["c"][1])
            self.assertIn("en", str(metadata["lang"]))
            # Retain the original multilingual rendering path for future editions.
            russian = dict(doc, locale="ru")
            with tempfile.TemporaryDirectory() as other:
                ru_issue = render.prepare_article(russian, manifest, {"recommendations": []}, manifest["documents"], None,
                                                  Path(other), "beruf-map.pdf")
                self.assertIn(r"\selectlanguage{russian}", (ru_issue / "article.md").read_text(encoding="utf-8"))

    def test_native_geometry_and_header_dimensions_are_inherited(self):
        override = render.TYPOGRAPHY.read_text(encoding="utf-8")
        for token in (r"\geometry", r"\newgeometry", r"\restoregeometry",
                      r"\paperwidth", r"\paperheight", r"\textwidth",
                      r"\textheight", r"\headwidth", "a4paper"):
            self.assertNotIn(token, override)
        self.assertIn(r"\usepackage{pdflscape}", override)
        body = project()
        self.assertIn(r"\begin{landscape}", body)
        self.assertIn(r"\end{landscape}", body)
        self.assertIn("{#fig:beruf-map width=100%}", body)
        self.assertIn("![Chronology and institutional lineages of BERUF]", body)

    def test_inherited_title_composition_and_brand_rights(self):
        override = render.TYPOGRAPHY.read_text(encoding="utf-8")
        self.assertNotIn(r"\renewcommand{\titlesection}", override)
        self.assertNotIn(r"\patchcmd{\titlesection}", override)
        self.assertIn(r"\AtBeginDocument{\renewcommand{\ccbox}{}}", override)
        manifest = state.load_manifest()
        brand = (state.ROOT / manifest["brand"]["profile"]).read_text(encoding="utf-8")
        self.assertIn('zg_license_text:', brand)
        self.assertIn('zg_brand_logo: "hel.png"', brand)
        self.assertNotIn('hel.png', render.front_page(MAIN, {"subtitle": "Professional History"}, None))


if __name__ == "__main__":
    unittest.main()
