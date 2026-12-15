"""Update only the declared generated bodies in the canonical README."""
from __future__ import annotations

import posixpath
from pathlib import Path
import re
import stat
import tempfile

from chronicle import chronicle_lines, inline, journal_platform_labels
from publication_state import PublicationError

CHRONICLE = "PUBLICATION CHRONICLE"
RECOMMENDATIONS = "PROFESSIONAL RECOMMENDATIONS"
RECOMMENDATION_MARKER = "<!-- canon-beruf:recommendations -->"
MARKER_HEADINGS = {CHRONICLE: "publication-chronicle", RECOMMENDATIONS: "professional-recommendations"}
HEADING = re.compile(r'^<h[234] id="([a-z0-9-]+)">.*</h[234]>$')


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
    outside = lines[start + 1:end]
    pattern = (r"- \d{4}-\d{2}-\d{2} — .+" if name == CHRONICLE else r"- \[.+\]\(https://pan-canon\.github\.io/pan-canon/.+\.pdf\).*")
    if (not headings or headings[-1] != MARKER_HEADINGS[name]
            or any(row.strip() and row.strip() != RECOMMENDATION_MARKER
                   and not re.fullmatch(pattern, row.rstrip("\r\n")) for row in outside)):
        raise PublicationError(f"The generated {name} boundary contains unrecognized authorial text or has moved.")
    if name == RECOMMENDATIONS and sum(row.strip() == RECOMMENDATION_MARKER for row in outside) != 1:
        raise PublicationError("Expected the existing recommendation anchor inside its generated region.")
    return lines, start, end


def replace_region(source, name, content):
    lines, start, end = region(source, name)
    newline = "\r\n" if lines[start].endswith("\r\n") else "\n"
    return "".join((*lines[:start + 1], *(row + newline for row in content), *lines[end:]))


def project_journal_chronicle(source):
    lines, start, end = region(source, CHRONICLE)
    lines[start + 1:end] = [journal_platform_labels(line) for line in lines[start + 1:end]]
    return "".join(lines)


def recommendation_lines(documents, site_url, main_path=None):
    for doc in documents:
        if doc["documentType"] != "personal-recommendation":
            continue
        path = (posixpath.relpath(doc["publicPath"], posixpath.dirname(main_path)) if main_path
                else site_url + doc["publicPath"])
        line = f"- [{inline(doc['linkTitle'])}]({path}) — {doc['recommendationDate']}"
        if doc.get("publicSource"):
            line += f" — [LinkedIn source]({doc['publicSource']})"
        yield line


def project_readme(source, news, documents, site_url):
    projected = replace_region(source, CHRONICLE, chronicle_lines(news))
    return replace_region(projected, RECOMMENDATIONS,
                          (RECOMMENDATION_MARKER, *recommendation_lines(documents, site_url)))


def readme_projection(path, news, documents, site_url, update=False):
    original = path.read_bytes()
    projected = project_readme(original.decode("utf-8"), news, documents, site_url).encode("utf-8")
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
