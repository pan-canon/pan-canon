# Synchronization of Canon Beruf sources

Use the CORTEX `control-plane/project-context-router.yaml` from its canonical repository and the current publishing registry architecture. In a conversation with Drive access, use the closed registers for Sam Starling on LinkedIn and Facebook, Systems Thinking Log, and Adaptations. Use the Documentary Archive and Reviews & References — Master Registry for documentary material. Obtain project relations from `sales-department/portfolio/client-base.json` and validate them against the review-source policy. Keep closed URLs and source exports in the originating workspace or `.beruf/private/`.

## Chronicle

1. Update the proper register after the original publication has occurred. Record the observed date and public permalink for the particular instance. Confirm publication with the author or the recorded source evidence. Content plan dates support scheduling.
2. Use the same public `id` for the same work. Add each verified platform instance with its own stable `id`, `platform`, `publishedAt` and `url`. Merge instances when the authoritative ID or Adaptations confirms their relationship. Cross-references may also connect separate works.
3. Add the eligible work to `content/news.json` with the first verified publication date, title in its original language, `language`, `category`, `publishingIdentity`, optional `careerContextIds`, and `links`. Set `publicationStatus` to `published` and `publicProjection` to `approved` once the record meets these conditions. For organization-authored work, verify both the professional connection and the permission to include it. Store only these public fields.
4. If Codex lacks access to a register, provide a reviewed export containing the same public fields and the approved Adaptations mapping. The offline build uses the approved snapshot exclusively. A partial export can be applied alongside previously verified rows by their IDs.

Only published posts with specific permalinks belong in the snapshot. Keep plans, draft text, internal comments, profile homepages, raw screenshots and private links in their source registers. A plan marked APPROVED still needs confirmation of publication.

## Documentary Evidence and recommendations

Use `publication/content/evidence/` for Markdown articles cleared for the intended review or release. `publication/manifest.json` supplies the YAML title, abstract, language, route, historical context and rights status. Add only verified public source links and list the cleared image files in the document's `images`. Use PDF, PNG or JPEG files for XeLaTeX media. Give archive records stable IDs and keep permission and source evidence in the private workspace. The compile step stages each image alongside its article.

Use the LinkedIn Member Snapshot API or official Recommendations Received export as available. The raw record and proof of consent belong in `.beruf/private/`. Verify the received direction, author, original recipient, original wording and language, source date and career context before approval. Match the record to `publication/overrides/recommendations/context-mapping.json` and apply the hash-bound selection with `Import-Recommendations.ps1 -Mode PreparePublication`. When the official export omits verified fields, the private selection accepts `publicationDate` and `originalLanguage`. Keep the original text exact. A permission to give a reference on request covers a separate use.

Each approved personal recommendation produces a document at `en/evidence/<first documented year>/<reviewId>.pdf`. The Chronicle and recommendation index are updated on the next `Build-Beruf.ps1 -Mode Draft` run. Review the README diff and each draft PDF, including original attribution, platform links and documentary file destinations. `Test-Beruf.ps1 -Mode Sources` reports stale generated README content. Input hashes cover both snapshots. Follow the manual acceptance procedure for the resulting edition.

For the English edition, translate non-English publication titles in the public snapshot while preserving the source language in `language`, the original date, identifiers and permalinks. The closed registers retain the original titles.
