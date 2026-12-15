# Canon Beruf Publishing Domain

Identifier `cb-act-publishing-001`. Revision `0.2.0`. Status `ratified`.
Classes Z02, Z06, Z09, Z11. Foundations: Constitution I.2, II.4, III.3, IV.2,
VI.1, VI.4 and profile P04, P07, P09, P12, P15–P17. Authorised actions for the
current delivery are determined by the owner's assignment. The act follows P10.

## Canonical content and states

| Class | Carrier and purpose |
| --- | --- |
| Content sources | Authored sections of the root `README.md`, source SVG map and `publication/content/evidence/`. Each projected fact has one declared source. |
| Public snapshots | `publication/content/news.json` and `publication/overrides/recommendations/approved.json`. Snapshots contain admitted records from closed registers. |
| Configuration | `publication/manifest.json`, brand profile, registers and GitHub workflow. Rights are governed by the rights documents and corresponding manifest entries. |
| External dependencies | Constitution and licensing policy gitlinks and the separately pinned local publisher checkout. Tool versions are observed during the build. |
| Derived sources | Two marked README blocks, `article.md`, `authors.yml`, prepared media and TeX in `.beruf/build-evidence/`. These files trace to their sources and are reproducible by the build. |
| Compilation results | PDFs, contents, TeX auxiliary files, logs and hashes. Drafts reside in `.beruf/draft/`. |
| Evidence | Build logs, AST, PDF metadata, visual review sheets, verification reports, input and output Git trees. Author acceptance has a separate record. |
| Fixtures | `publication/tests/`. Examples test boundaries, retain fictional content and create no author acceptance. |
| Publication artifacts | Attested edition in `publication/releases/` and derived shell in `site/public/`. Availability is established by separate observation. |

Changes to professional facts go through the canonical carrier. Editing PDF, TeX or journal Markdown does not change the canon. If a different carrier is selected, README and PDF derive from one expressly declared edition. Mermaid remains part of the GitHub representation.

## Publication data and documentary evidence

The fact, date and address of a publication are established through the closed LinkedIn, Systems Thinking Log and Facebook registers. Stable IDs and Adaptations establish relationships between instances. The public snapshot admits confirmed instances with dates and permanent addresses. The Chronicle shows up to twenty items, newest first by the date of the first instance. The build relies on a local snapshot and can run offline.

Recommendation selection relies on Reviews & References — Master Registry, the `sales-department/portfolio/client-base.json` graph and review provenance rules. Reproduction permission is linked to the exact original, author and recipient. Consent to act as a reference applies only to direct confirmation of experience. An admitted personal recommendation receives an independent document, persistent ID and position in the Evidence chronology. A grouped historical collection retains record identifiers and scopes of applicability.

The author or authorised implementer updates the closed register after publication is confirmed and selects public fields under the synchronisation procedure. Closed addresses, private correspondence, images with unconfirmed rights and queued information remain in their source domain. The build first validates data and atomically updates the two README regions between paired markers. Authored text outside those boundaries remains byte-for-byte unchanged. The resulting edition and both snapshots enter acceptance hashes. A change to any input invalidates the applicability of a previous `PASS` to the new edition.

## Responsibility and technical contract

Canon Beruf prepares content, resolves documentary links, declares the brand, establishes rights, imports recommendations and binds publication to manual acceptance. It uses `article.md`, `authors.yml`, the brand profile and `header-includes` as handoff points. Publication uses the permanent address from the manifest.

ZG Journal Template defines the builder command surface, title and heading placement, original 156 × 234 mm geometry, font families, tables, hyperlinks, quotations, illustrations, code typesetting rules and compilation. The native builder is invoked at the pinned revision. Upstream changes are discussed and checked separately, identifying affected consumers.

The [inheritance registry](../OVERRIDES.md) describes each local deviation, reason, extension point and check. An unrecorded change to a visual or build boundary requires a record and evidence. Text trees split at semantic boundaries. Internal breaks in long blocks use the native breakable box. Nesting a breakable box in an unbreakable `minipage` for tree pagination is prohibited. Local break penalties bind a parent to its first child and lines of one note. Short blocks reserve lines under the `tcolorbox` contract. A retained fragment must fit the native page area. Large trees retain breaks at semantic boundaries.

## Delivery and verification

Verification follows the [register](../../manifest/rule-checks.json). The build confirms file provenance. Text parsing checks completeness. Page-by-page rendering checks legibility, text colour, boxes, tables, links and line breaks. HELGA is verified in a separate local run. The manual decision binds to the particular reviewed edition.

Release requires cleared materials, an approved snapshot and the author's manual `PASS`. During publication correction, the package contains drafts and evidence. GitHub Pages uses a verified release after manual initiation by the owner.

Verification runs against a reproducible tree. PowerShell invokes Python in an explicitly selected environment with local imports. File replacement errors preserve the previous output and build log. Project exceptions record basis, duration, scope, reviewer and return procedure. Permanent changes follow P11.
