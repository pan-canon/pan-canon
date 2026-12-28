"""Update only the declared generated bodies in the canonical README."""
from __future__ import annotations

from pathlib import Path
import re
import stat
import tempfile

from chronicle import chronicle_lines, inline, journal_platform_labels
from publication_state import PublicationError, document_url, eligible

HEADER = "PUBLICATION HEADER"
EVIDENCE = "DOCUMENTARY EVIDENCE"
CHRONICLE = "PUBLICATION CHRONICLE"
RECOMMENDATIONS = "PROFESSIONAL RECOMMENDATIONS"
RECOMMENDATION_MARKER = "<!-- canon-beruf:recommendations -->"
MARKER_HEADINGS = {
    CHRONICLE: "publication-chronicle", EVIDENCE: "documentary-archive",
    RECOMMENDATIONS: "professional-recommendations",
}
HEADING = re.compile(r'^<h[234] id="([a-z0-9-]+)">.*</h[234]>$')
GITHUB_PDF = r"https://github\.com/[^/()\s]+/[^/()\s]+/blob/[^/()\s]+/publication/releases/[^()\s]+\.pdf"
SUBTITLE = re.compile(r"\[.+\]\(https://github\.com/[^/()\s]+\) — .+")
DOWNLOAD = re.compile(r"\*\*Edition [0-9.]+ · [A-Za-z]+ edition(?: · Editorial candidate)?\*\* · \*\*\[(?:Download PDF|Previous accepted PDF)\]\(" + GITHUB_PDF + r"\)\*\*")
RECOMMENDATION_ROW = re.compile(r"- \[.+\]\(" + GITHUB_PDF + r"\) — \d{4}-\d{2}-\d{2}(?: — \[LinkedIn source\]\(https://[^()\s]+\))?")
EVIDENCE_COLUMNS = ("| Career context | Documentary record | PDF Edition |", "| ------------- | ----------------- | ------ |")
EVIDENCE_GROUPS = (
    ("Professional & Project Records", {"reference-readiness", "documentary-record"}),
    ("Historical Feedback", {"historical-team-feedback"}),
)
REFERENCES = "Professional Recommendations & References"
EVIDENCE_ROW = re.compile(r"\| .*? \| \[.+\]\(#[a-z0-9-]+\) \| (?:\[PDF\]\(" + GITHUB_PDF
                          + r"\)|Pending clearance|—) \|")
EVIDENCE_HEADINGS = {f"| **{heading}** |  |  |" for heading, _ in EVIDENCE_GROUPS} | {f"| **{REFERENCES}** |  |  |"}
LANGUAGES = {"en": "English", "uk": "Ukrainian", "ru": "Russian", "be": "Belarusian"}


def opening(region):
    return f"<!-- BEGIN GENERATED: {region} -->"


def region(source, name):
    lines = source.splitlines(keepends=True)
    first, last = opening(name), f"<!-- END GENERATED: {name} -->"
    boundaries = [(i, line.rstrip("\r\n")) for i, line in enumerate(lines)
                  if line.rstrip("\r\n") in {first, last}]
    if len(boundaries) != 2 or [marker for _, marker in boundaries] != [first, last]:
        raise PublicationError(f"Expected one ordered marker pair for {name}.")
    start, end = boundaries[0][0], boundaries[1][0]
    headings = [match[1] for line in lines[:start] if (match := HEADING.fullmatch(line.rstrip("\r\n")))]
    body = [row.rstrip("\r\n") for row in lines[start + 1:end] if row.strip()]
    if name == HEADER:
        valid = start == 0 and (not body or (
            len(body) == 3 and body[0].startswith("# ") and SUBTITLE.fullmatch(body[1])
            and DOWNLOAD.fullmatch(body[2])))
    else:
        valid = bool(headings) and headings[-1] == MARKER_HEADINGS[name] and valid_body(name, body)
    if not valid:
        raise PublicationError(f"The generated {name} boundary contains unrecognized authorial text or has moved.")
    return lines, start, end


def valid_body(name, body):
    if name == CHRONICLE:
        return all(re.fullmatch(r"- \d{4}-\d{2}-\d{2} — .+", row) for row in body)
    if name == RECOMMENDATIONS:
        return body[:1] == [RECOMMENDATION_MARKER] and all(RECOMMENDATION_ROW.fullmatch(row) for row in body[1:])
    return not body or (tuple(body[:2]) == EVIDENCE_COLUMNS and all(
        row in EVIDENCE_HEADINGS or EVIDENCE_ROW.fullmatch(row) for row in body[2:]))


def replace_region(source, name, content):
    lines, start, end = region(source, name)
    newline = "\r\n" if lines[start].endswith("\r\n") else "\n"
    return "".join((*lines[:start + 1], *(row + newline for row in content), *lines[end:]))


def project_journal_chronicle(source):
    lines, start, end = region(source, CHRONICLE)
    lines[start + 1:end] = [journal_platform_labels(line) for line in lines[start + 1:end]]
    return "".join(lines)


def publication_header(manifest):
    locale = manifest["defaultLocale"]
    main = next(doc for doc in manifest["documents"] if doc["documentType"] == "main" and doc["locale"] == locale)
    author = manifest["author"]
    subtitle = manifest["subtitle"].removeprefix(author + " — ")
    candidate = not eligible(main)
    pdf_label = "Previous accepted PDF" if candidate else "Download PDF"
    status = " · Editorial candidate" if candidate else ""
    return (
        f"# {manifest['title']}", "", f"[{author}]({manifest['profileUrl']}) — {subtitle}", "",
        f"**Edition {manifest['editionVersion']} · {LANGUAGES[locale]} edition{status}** · "
        f"**[{pdf_label}]({document_url(manifest, main)})**",
    )


def context_links(manifest, context_ids):
    return " · ".join(f"[{inline(manifest['evidenceContextLabels'][key])}](#{key})" for key in context_ids)


def evidence_lines(manifest, documents, draft_from=None):
    yield from EVIDENCE_COLUMNS
    for heading, kinds in EVIDENCE_GROUPS:
        records = [doc for doc in documents if doc["documentType"] in kinds]
        if not records:
            continue
        yield f"| **{heading}** |  |  |"
        for doc in records:
            context = context_links(manifest, doc["careerContextIds"])
            title = inline(doc.get("linkTitle", doc["title"]))
            pdf = (f"[PDF]({document_url(manifest, doc, draft_from=draft_from)})"
                   if draft_from is not None or eligible(doc) else "Pending clearance")
            yield f"| {context} | [{title}](#{doc['indexAnchor']}) | {pdf} |"
    yield f"| **{REFERENCES}** |  |  |"
    context = context_links(manifest, ("freelance", "fop-oksana-dubinetska", "ironcreed"))
    yield f"| {context} | [Recommendations and reference readiness](#professional-recommendations) | — |"


def recommendation_lines(manifest, documents, draft_from=None):
    yield RECOMMENDATION_MARKER
    for doc in documents:
        if doc["documentType"] != "personal-recommendation" or not eligible(doc):
            continue
        path = document_url(manifest, doc, draft_from=draft_from)
        line = f"- [{inline(doc['linkTitle'])}]({path}) — {doc['recommendationDate']}"
        if doc.get("publicSource"):
            line += f" — [LinkedIn source]({doc['publicSource']})"
        yield line


def project_readme(source, news, manifest):
    docs = [doc for doc in manifest["documents"] if doc["routeLocale"] == manifest["defaultLocale"]]
    projected = replace_region(source, HEADER, publication_header(manifest))
    projected = replace_region(projected, EVIDENCE, evidence_lines(manifest, docs))
    projected = replace_region(projected, CHRONICLE, chronicle_lines(news))
    return replace_region(projected, RECOMMENDATIONS, recommendation_lines(manifest, docs))


def project_journal_readme(source, manifest, doc, documents, draft):
    lines, start, end = region(source, HEADER)
    projected = "".join((*lines[:start], *lines[end + 1:]))
    same_locale = [item for item in documents if item["routeLocale"] == doc["routeLocale"]]
    from_document = doc if draft else None
    projected = replace_region(projected, EVIDENCE, evidence_lines(manifest, same_locale, from_document))
    projected = replace_region(projected, RECOMMENDATIONS, recommendation_lines(manifest, same_locale, from_document))
    return project_journal_chronicle(projected)


def readme_projection(path, news, manifest, update=False):
    original = path.read_bytes()
    projected = project_readme(original.decode("utf-8"), news, manifest).encode("utf-8")
    if projected == original:
        return
    if not update:
        raise PublicationError("The generated README is stale. Run Build-Beruf.ps1 -Mode Draft.")
    temp = None
    try:
        with tempfile.NamedTemporaryFile("wb", dir=path.parent, prefix=".beruf-readme-", delete=False) as stream:
            temp = Path(stream.name)
            stream.write(projected)
        temp.chmod(stat.S_IMODE(path.stat().st_mode))
        if path.read_bytes() != original:
            raise PublicationError("README changed during generation. Retry against the updated source.")
        temp.replace(path)
    finally:
        if temp is not None:
            temp.unlink(missing_ok=True)
