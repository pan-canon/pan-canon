# Canon Beruf

Canon Beruf publishes BERUF as a versioned PDF edition. The root [README](../README.md)
and its SVG remain the canonical content for the English edition. The publication
header and Documentary Evidence index use the manifest. The Chronicle and
recommendation index use the approved snapshots. The PDF
projection expands the disclosure sections, keeps internal links and adds a PDF
contents page, bookmarks and a landscape vector map. The Mermaid
text source stays exclusively in the GitHub README; the PDF contains the SVG map.

## Local prerequisites

- PowerShell 7.4 or later and Python 3.11 or later.
- Pandoc 3.1 or later, a compatible pandoc-crossref (0.3.16 or later), XeLaTeX from TeX Live 2024 or later, or MiKTeX 25.12
  or later, Inkscape 1.2 or later, and Git. Pandoc 3.1 is the pinned upstream
  compatibility branch. MiKTeX is admitted by the preflight; actual PDF
  compilation and review remain required on that distribution.
- A complete TeX installation with the ZG Journal Template dependencies. The local
  typography layer supplies the template's legacy `xesoul` package name through
  the installed TeX distribution's `soul` package.
- A clean local checkout of ZG Journal Template at
  `976d86ad35555923aa5e36c0027829b57ff30902`. Supply its path explicitly with
  `-PipelinePath`, set `ZG_JOURNAL_TEMPLATE`, or keep the checkout in a supported
  sibling location. Install the listed dependencies before building the offline edition.

Canon Beruf is a downstream consumer of the pinned `utilities/journal-builder/builder.ps1`,
following `pan-canon/TheWorldOfCanon/at-work/blog-articles`. The builder owns Pandoc,
pandoc-crossref, citeproc, the upstream Lua filter, fonts, XeLaTeX passes and glyph validation.
The Python CLI prepares each `article.md` (Markdown + YAML with a real `zg_abstract`),
`authors.yml`, staged assets and the local `header-includes`. It then calls the original
PowerShell builder with `-BrandConfig`, `-BrandAssetsDir`, `-AuthorsConfig` and
`-KeepXeLaTeXLog`. If XeLaTeX requests another pass, the CLI saves the initial logs
and calls the same builder once more with the existing auxiliary files. A repeated
convergence warning blocks the edition.
The canonical README remains the source of shared content; the generated article is
inspectable under `.beruf/build-evidence/build-*/<documentId>/`, along with the TeX,
PDF and build logs. Build evidence remains local on success and failure. The prior
verified draft/release is replaced only after all documents pass verification.
Native 156 × 234 mm page geometry, title positioning, typography, running headers,
heading rules and code boxes are inherited. The landscape map remains a local
orientation exception within the native page format. The linked tree adapter,
language compatibility and rights-icon suppression are local overrides. README-only horizontal
separators are omitted from the PDF projection. Independent tree sections and
STACKSET definitions use separate native Shaded blocks. Long trees are split at
sibling or subtree boundaries with matching vertical continuation markers.
The Scuba Space status and the standalone override note have explicit editorial
boundaries. The Glenbotal responsibility block starts at a semantic boundary
within the engagement record (CB-PUB-009). Continuations stay with a content line,
and short native blocks reserve space through the native breakable box. Heading
targets are placed on the typeset title line.
The canonical tree lines,
links and authored page-break commands are retained. Pandoc and pandoc-crossref
render the vector map as a captioned figure inside the local landscape section.
Documentary Evidence starts on a new PDF page so the current generated index
keeps its category headings with their records (CB-PUB-019).
Mermaid stays on GitHub. Evidence documents retain the AI preparation notice.
The main PDF records the acceptance status.

`Build-Beruf.ps1` validates the offline Chronicle and recommendation snapshots,
updates the four marked README blocks, and records the resulting input hashes.
The authored sections retain their original bytes. `Test-Beruf.ps1 -Mode Sources`
detects a stale projection. A snapshot change requires a fresh review. See the
[synchronization procedure](SYNCHRONIZATION.md).

Embedded/portable Python with isolated imports is supported by the CLI
bootstrap. PowerShell wrappers explicitly pass `-X utf8`. Set `BERUF_PYTHON`
to the absolute path of the intended portable executable when Inkscape's
bundled Python appears earlier in PATH. A blocked output-directory replacement
keeps the completed build and the previous edition. Close the affected PDF
viewer and retry the build.

## Build and review a draft

Run from the root of the applied checkout. Use the actual template path when
discovery is unavailable.

```powershell
.\publication\scripts\Test-Beruf.ps1 -Mode Sources
.\publication\scripts\Import-Recommendations.ps1 -Mode Offline
.\publication\scripts\Build-Beruf.ps1 -Mode Draft -PipelinePath 'D:\Persons\Sam\Projects\prod\Gamedev\Zhovten Games\zg-journal-template'
.\publication\scripts\Test-Beruf.ps1 -Mode Draft
```

Open `.beruf/draft/en/beruf.pdf`. The documentary records and any approved
personal recommendations are linked from the main draft. The draft document links
are relative to the local edition. The README opens committed PDFs in the GitHub
viewer. Until a new release is approved and integrated, those paths show the
currently committed edition. Drafts show **DRAFT / NOT ACCEPTED**. If vector export is
incompatible with the local Inkscape installation, rebuild with `-RasterMap`
and inspect the 3,630-pixel-wide projection. The selected map format is part
of the acceptance record.

## LinkedIn recommendations

The official `Recommendations Received` archive accepts the original ZIP or its
CSV. Always specify the actual account owner as `-Recipient`.

```powershell
.\publication\scripts\Import-Recommendations.ps1 -Mode Archive -Archive 'C:\Local Files\linkedin-export.zip' -Recipient 'Sam Starling'
```

The documented Member Snapshot API adapter uses the `RECOMMENDATIONS` domain,
`Linkedin-Version: 202312` and a member token with
`r_dma_portability_self_serve`. Provide the token locally in the
`LINKEDIN_ACCESS_TOKEN` environment variable. The Recommendation API is restricted
to separately approved partners. Use the archive if the account's Member Data
Portability product, OAuth permission or region prevents access. Offline builds
use the committed approved snapshot without contacting LinkedIn.

[Member Snapshot API](https://learn.microsoft.com/en-us/linkedin/dma/member-data-portability/shared/member-snapshot-api) · [Recommendation API](https://learn.microsoft.com/en-us/linkedin/shared/integrations/people/reputation-guides/recommendation) · [LinkedIn data export](https://www.linkedin.com/help/linkedin/answer/a1339364/).

The private import replaces `.beruf/private/normalized-recommendations.json`.
Keep the ZIP, raw data, credentials and consent evidence outside Git. For a
reviewed item, create a local selection JSON outside version control with
`selection` set to an array. Each entry specifies `recordId` and `contentSha256`
from the normalized snapshot, a canonical `reviewId` from
`context-mapping.json` and `publicationPermission: "approved"` after checking
the original, recipient and consent for external use.

```powershell
.\publication\scripts\Import-Recommendations.ps1 -Mode PreparePublication -Selection 'C:\Local Files\beruf-selection.json'
```

This produces only the approved projection. Supply `-Snapshot` when selecting a
previously saved normalized import. A separate recipient requires a separate
archive and a mapping checked against the canonical records. The initial public
snapshot is empty pending review of the originals and external publication
rights. The main edition links to the public Recommendations section of
Sam Starling’s LinkedIn profile. The context mapping carries the verified timing
and professional relationships of the two intended records.

## Rights, acceptance and release

Record rights clearance and the approved editorial contents before generating
the draft that will be reviewed. Document the rights decision in the [edition rights register](../RIGHTS.md)
and set the cleared documents in `manifest.json` to `rightsStatus: "approved"`
and `publicationStatus: "ready-for-acceptance"`. Leave any item awaiting
publication consent in `pending-publication-approval`. The main edition includes
direct release links to the cleared documents for its locale. Add permitted
source images by listing their repository-relative paths in the document's
`images` array and linking them from its Markdown. The approved 0.2.2
records cover the reviewed editorial text and the inherited documentary
materials. A change to their scope requires its own clearance.
[Editorial approval](../governance/editions/edition-0.2.2.json) · [Edition rights clearance](../governance/rights/edition-0.2.2.json).

Generate a new draft after any source, permission or selection change. Review
the documents listed by the acceptance script and type the exact word `PASS`
in the interactive PowerShell session once the review is complete.

```powershell
.\publication\scripts\Accept-Beruf.ps1
.\publication\scripts\Build-Beruf.ps1 -Mode Release -PipelinePath 'D:\Persons\Sam\Projects\prod\Gamedev\Zhovten Games\zg-journal-template'
.\publication\scripts\Test-Beruf.ps1 -Mode Release
```

The acceptance record binds document IDs and versions, reviewed draft SHA-256
values, substantive sources, images, the Chronicle and recommendation snapshots,
the amendment, editorial approval and rights clearance records, the pipeline commit, map format,
tool versions and acceptance time. Text hashes
normalize line endings so the same revision can be verified on Windows and in
CI. Final PDF SHA-256 values are separate from the acceptance record and are
written to `publication/releases/edition.json`. The release index also records
the author profile, repository, release ref, version and resolved PDF viewer
URL for each accepted document.

## Repository publication

The manifest distinguishes the GitHub author profile, repository and release ref.
The profile identifies the author on the PDF cover and in the README header.
Current PDF viewer URLs resolve from the repository and `main` to
`publication/releases/<publicPath>`. The README-only download header is omitted
from the PDF. Documentary Evidence appears in both formats with a single link
per document.

Commit the verified Release PDFs, their index and the corresponding acceptance
record together only after explicit owner authorisation. The Git tree for an
accepted edition retains its files, source and acceptance evidence. Use a commit
SHA instead of `main` when citing a particular accepted edition. [Accepted 0.2.0 PDF](https://github.com/pan-canon/pan-canon/blob/4f1ea1bfa40c9343c26e92764b37f62ce8b590e6/publication/releases/en/beruf.pdf) · [Accepted 0.2.1 PDF](https://github.com/pan-canon/pan-canon/blob/71d46521d01a9bcf9ee480d3b0afe59161f2db07/publication/releases/en/beruf.pdf) · [0.2.1 acceptance record](https://github.com/pan-canon/pan-canon/blob/71d46521d01a9bcf9ee480d3b0afe59161f2db07/publication/overrides/acceptance/records.json).

Sam Starling approved the amendment and confirmed continuity of the rights
clearance on 2026-12-15. The amendment took effect when the accepted 0.2.1
edition was integrated into `main`. Review each subsequent edition against
its own source inputs, rights record and interactive author acceptance.
The verifier reads the historical 0.2.1 metadata at that merge, checks
the applicable ratified texts, and checks the current editorial and
rights records against the canonical manifest and source hashes.
Public integration requires separate owner authorisation.
[P11 approval](../governance/amendments/repository-first-0.2.1.json) · [Entry into force](../governance/observations/repository-first-0.2.1.md) · [Historical rights clearance](../RIGHTS.md#edition-021--continuity-of-owner-clearance).

## Suspended GitHub Pages channel

The Pages workflow is filed under `publication/suspended-pages/`. Repository-first
publication uses the committed PDFs directly. The generator can create
`site/public` as an optional local preview from a verified Release.

```powershell
.\publication\scripts\Test-Beruf.ps1 -Mode Site
```

For an owner-approved reactivation, set the manifest’s `pagesPreview.status` to
`active`, restore the workflow to `.github/workflows/` and verify it in the
authorised branch. Regenerate and verify an accepted Release for the changed
inputs. After approval to deploy, select GitHub Actions as the Pages source and
dispatch the restored workflow on `main`. [Configuring a Pages publishing source](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site).

## Verification

```powershell
python -X utf8 -m unittest discover -s publication/tests -v
```

Review all five PDFs, including the local documentary links and return links,
against their manifest and source revision. Run `publication/tests/audit_pdf.py`
with the actual Draft directory and PyMuPDF. Review the optional preview only
when it is part of the authorised delivery. The XeLaTeX run establishes visual
and font compatibility. Rights and manual acceptance checks run separately.
