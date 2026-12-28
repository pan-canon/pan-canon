"""Audit the rendered draft PDFs, optionally writing a page image for review."""
from __future__ import annotations

import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import sys
from unicodedata import normalize

try:
    import fitz
except ImportError:
    raise SystemExit("Install PyMuPDF for the optional rendered PDF audit.") from None

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "publication/scripts"))
from chronicle import latest, load_news
from publication_state import (
    APPROVED, PublicationError, document_url, edition_metadata, load_manifest, read_json, validate_public_text,
)
from recommendations import recommendation_documents, validate_approved

PT_PER_MM = 72 / 25.4
REVIEW_SCALE = 1.5


def white_on_dark(page, raster, samples, bounds):
    # The native Fig./Tab. caption box paints white type on a dark blue
    # backdrop. A legitimate light glyph needs contrast in the raster.
    area = fitz.Rect(bounds) * page.rotation_matrix * REVIEW_SCALE
    x0, y0 = max(0, int(area.x0)), max(0, int(area.y0))
    x1, y1 = min(raster.width, int(area.x1) + 1), min(raster.height, int(area.y1) + 1)
    area_pixels = max(0, x1 - x0) * max(0, y1 - y0)
    if not area_pixels:
        return False
    dark = bright = 0
    for y in range(y0, y1):
        offset = (y * raster.width + x0) * 3
        for index in range(offset, offset + (x1 - x0) * 3, 3):
            red, green, blue = samples[index:index + 3]
            dark += 54 * red + 183 * green + 19 * blue <= 256 * 160
            bright += min(red, green, blue) >= 210
    return dark >= area_pixels / 4 and bright > 0


def check_page(page, output):
    box = page.cropbox
    words = page.get_text("words")
    outside = [word[4] for word in words if min(word[:2]) < -1
               or word[2] > box.width + 1 or word[3] > box.height + 1]
    raster = page.get_pixmap(matrix=fitz.Matrix(REVIEW_SCALE, REVIEW_SCALE), alpha=False)
    data = raster.samples
    hidden = 0
    for span in page.get_texttrace():
        visible_chars = [char for char in span["chars"] if char[0] > 32 and not chr(char[0]).isspace()]
        if span["type"] == 3 or span["opacity"] <= 0.05:
            hidden += len(visible_chars)
        elif min(span["color"]) >= 0.99 and not white_on_dark(page, raster, data, span["bbox"]):
            hidden += len(visible_chars)
    ink = len(data) - data.count(255)
    if outside or hidden or ink < 200:
        raise ValueError(f"page {page.number + 1}: {hidden} pale or invisible glyphs, "
                         f"{outside[:5]} outside the page, {ink} painted channels")
    if output is not None:
        raster.save(output / f"{page.number + 1:03d}.png")
    return {"page": page.number + 1, "words": len(words), "inkChannels": ink,
            "unreadableGlyphs": hidden, "rotation": page.rotation}


def check_shaded_frames(page):
    # The pinned Canon Beruf palette gives native code boxes a mid-90s grey fill.
    content = [fitz.Point((x0 + x1) / 2, (y0 + y1) / 2)
               for x0, y0, x1, y1, word, *_ in page.get_text("words") if any(ch.isalnum() for ch in word)]
    frames = [drawing["rect"] for drawing in page.get_drawings()
              if (fill := drawing["fill"]) and 0.94 < min(fill) <= max(fill) < 0.98
              and drawing["rect"].width > 0.6 * page.rect.width and drawing["rect"].height > 4]
    if any(not any(frame.contains(point) for point in content) for frame in frames):
        raise ValueError(f"page {page.number + 1}: code box without a content line.")
    return len(frames)


def check_contents(document, map_page):
    entries = 0
    for page in document[1:map_page]:
        links = [link for link in page.get_links() if link["kind"] in (fitz.LINK_GOTO, fitz.LINK_NAMED)]
        for x0, y0, _, _, word, *_ in page.get_text("words"):
            if not (word.isascii() and word.isdigit() and x0 > page.rect.width * 0.83
                    and y0 > page.rect.height * 0.13):
                continue
            matching = {link["page"] + 1 for link in links if abs(link["from"].y0 - y0) < 1}
            if matching != {int(word)}:
                raise ValueError(f"page {page.number + 1}: contents number {word} disagrees with target {matching}.")
            entries += 1
    if entries != len(document.get_toc()):
        raise ValueError("The printed contents and PDF bookmarks have different coverage.")
    return entries


def check_chronicle(document, news):
    bookmarks = [page - 1 for _, title, page in document.get_toc() if title == "Publication Chronicle"]
    if len(bookmarks) != 1:
        raise ValueError("The PDF needs one navigable Publication Chronicle.")
    first = document[bookmarks[0]]
    positions = first.search_for("Publication Chronicle")
    if len(positions) != 1:
        raise ValueError("The Chronicle bookmark misses its heading.")
    # The 0.2.2+ Chronicle includes an authored research bibliography
    # before the generated social register. Audit the bounded register
    # separately; its links and dates must match the approved snapshot.
    register = [(page.number, match.y1)
                for page in document[bookmarks[0]:]
                for match in page.search_for("Chronological register")]
    if len(register) != 1:
        raise ValueError("The Chronicle needs one identifiable social register.")
    register_page, heading = register[0]
    first = document[register_page]
    pages = document[register_page:]
    urls = Counter(link["uri"] for page in pages for link in page.get_links()
                   if link["kind"] == fitz.LINK_URI and (page.number != first.number or link["from"].y0 >= heading))
    expected = latest(news)
    if urls != Counter(item["url"] for entry in expected for item in entry["links"]):
        raise ValueError("The Chronicle PDF links do not match the approved publication instances.")
    clip = fitz.Rect(0, heading, first.rect.width, first.rect.height)
    body = first.get_text(clip=clip) + "\n" + "\n".join(page.get_text() for page in pages[1:])
    dates = re.findall(r"\b\d{4}-\d{2}-\d{2}\b", body)
    if dates != [entry["publishedAt"] for entry in expected] or "Tele-\ngram" in body:
        raise ValueError("The printed Chronicle order or platform wrapping differs from the snapshot.")
    flat = " ".join(normalize("NFKC", body.replace("-\n", "")).split())
    for entry in expected:
        if normalize("NFKC", entry["title"]) not in flat:
            raise ValueError(f"Missing rendered Chronicle title for {entry['id']}.")
    return {"page": first.number + 1, "entries": len(expected), "links": sum(urls.values())}


def check_document_links(document, manifest, entry, documents, draft_path=None):
    same_locale = [doc for doc in documents if doc["routeLocale"] == entry["routeLocale"]]
    if entry["documentType"] == "main":
        related = [doc for doc in same_locale if doc["documentType"] != "main"]
    else:
        related = [doc for doc in same_locale if doc["documentType"] == "main"]
    draft_from = entry if draft_path is not None else None
    expected = Counter(document_url(manifest, doc, draft_from=draft_from) for doc in related)
    own_url = document_url(manifest, entry)
    root = own_url.removesuffix(entry["publicPath"])
    pages_address = manifest["pagesPreview"]["url"].removesuffix("/")
    observed = []
    for page in document:
        for link in page.get_links():
            address = link.get("uri", "")
            if pages_address in address or address == own_url:
                raise ValueError(f"{entry['documentId']}: a PDF points to its own viewer or to suspended Pages.")
            if address.startswith(root) or link.get("file"):
                is_file = bool(link.get("file"))
                if is_file != (draft_path is not None):
                    raise ValueError(f"{entry['documentId']}: unexpected PDF annotation type.")
                target = link["file"] if is_file else address
                if is_file and not (draft_path.parent / target).is_file():
                    raise ValueError(f"{entry['documentId']}: missing local PDF destination {target}.")
                observed.append({"page": page.number + 1, "target": target,
                                 "annotation": "relative-file" if is_file else "https-uri"})
    if Counter(link["target"] for link in observed) != expected:
        raise ValueError(f"{entry['documentId']}: missing, duplicated or incorrect documentary destination.")
    if sum(link.get("uri") == manifest["profileUrl"] for link in document[0].get_links()) != 1:
        raise ValueError(f"{entry['documentId']}: the cover must identify the public author profile.")
    if pages_address in str(document.metadata):
        raise ValueError(f"{entry['documentId']}: suspended Pages address in PDF metadata.")
    return observed


def audit(draft, output=None):
    draft = draft.resolve()
    index = json.loads((draft / "edition.json").read_text(encoding="utf-8"))
    if index["mode"] != "Draft":
        raise ValueError("Select a draft edition.")
    manifest = load_manifest()
    if any(index.get(key) != value for key, value in edition_metadata(manifest).items()):
        raise ValueError("Draft index does not identify the configured edition.")
    snapshot = validate_approved(read_json(APPROVED), manifest["contextIds"])
    declared = {item["documentId"]: item for item in recommendation_documents(manifest, snapshot)}
    news = load_news(manifest)
    if set(declared) != {row["documentId"] for row in index["documents"]}:
        raise ValueError("Draft files must cover the declared document set.")
    report = {}
    for row in index["documents"]:
        key = row["documentId"]
        expected = declared[key]
        path = (draft / row["publicPath"]).resolve()
        if not path.is_relative_to(draft) or row["publicPath"] != expected["publicPath"]:
            raise ValueError(f"{key}: unexpected document path.")
        if hashlib.sha256(path.read_bytes()).hexdigest() != row["sha256"]:
            raise ValueError(f"{key}: draft file SHA-256 mismatch.")
        page_folder = output / key if output else None
        if page_folder:
            page_folder.mkdir(parents=True, exist_ok=True)
        with fitz.open(path) as document:
            first = document[0].get_text()
            language = document.xref_get_key(document.pdf_catalog(), "Lang")[1]
            if (document.metadata["author"] != manifest["author"] or document.metadata["title"] != expected["title"]
                    or language != expected["locale"] or "DRAFT / NOT ACCEPTED" not in first
                    or f"version {expected['documentVersion']}" not in document.metadata["subject"]
                    or "ISSN:" in first or "DOI:" in first):
                raise ValueError(f"{key}: inconsistent publisher, language or draft metadata.")
            if not document[0].get_images() or document[0].get_xobjects():
                raise ValueError(f"{key}: expected the raster Hel logo and no journal licence graphic on the cover.")
            for page in document:
                width, height = page.mediabox_size
                if abs(width / PT_PER_MM - 156) > .2 or abs(height / PT_PER_MM - 234) > .2:
                    raise ValueError(f"{key}: incorrect native geometry on page {page.number + 1}.")
            pages = [check_page(page, page_folder) for page in document]
            names = document.resolve_names()
            links = [link for page in document for link in page.get_links()]
            validate_public_text("\n".join(link.get("uri", "") for link in links), f"{key} PDF hyperlinks")
            local_jumps = [link for link in links if link["kind"] in (fitz.LINK_GOTO, fitz.LINK_NAMED)]
            if any(link.get("page", -1) < 0 and link.get("nameddest") not in names for link in local_jumps):
                raise ValueError(f"{key}: unresolved PDF destination.")
            evidence = check_document_links(document, manifest, expected, declared.values(), path)
            contents_count = frame_count = 0
            chronicle = None
            scuba = None
            if expected["documentType"] == "main":
                maps = [p for p in document if p.rect.width > p.rect.height]
                if len(maps) != 1:
                    raise ValueError("Expected a single landscape map.")
                contents_count = check_contents(document, maps[0].number)
                frame_count = sum(check_shaded_frames(page) for page in document if not page.rotation)
                chronicle = check_chronicle(document, news)
                vector = index["mapFormat"] == "vector"
                if vector and (maps[0].get_images() or len(maps[0].get_drawings()) < 20):
                    raise ValueError("The landscape map has lost its vector projection.")
                profile = "https://www.linkedin.com/in/pan-canon/details/recommendations/"
                if sum(link.get("uri") == profile for link in links) != 1:
                    raise ValueError("The public LinkedIn Recommendations index is missing or duplicated.")
                bookmarks = {title for _, title, _ in document.get_toc()}
                if not {"Documentary Evidence", "Professional Recommendations & References"} <= bookmarks:
                    raise ValueError("The documentary headings are missing from the PDF contents.")
                body = "\n".join(p.get_text() for p in document)
                note = [page.number + 1 for page in document if page.search_for("organization-level tooling remains omitted")
                        and page.search_for("unless supported by a historical source")]
                if len(note) != 1:
                    raise ValueError("The Scuba Space note is split from its continuation.")
                scuba_start = next((page.number for page in document[:note[0]]
                                    if page.search_for("historical organization / contract context")), None)
                if scuba_start is None:
                    raise ValueError("The Scuba Space organization record is missing.")
                status = [page.number + 1 for page in document[scuba_start:note[0]]
                          if any(0 < value.y0 - key.y0 < 30 for key in page.search_for("STATUS")
                                 for value in page.search_for("completed / historical"))]
                if len(status) != 1:
                    raise ValueError("The Scuba Space status is split from its value.")
                scuba = {"statusPage": status[0], "notePage": note[0]}
                if ("ChatGPT helped assemble" in body or "Mermaid Map" in body or "block-beta" in body
                        or "Download PDF" in body or "PDF Edition" not in body
                        or "Context Index" not in body or "@interdead/" not in body
                        or "fig. 1" not in body or "Chronology and institutional lineages" not in body):
                    raise ValueError("The main PDF leaked GitHub-only material or lost its intended content.")
            elif not ("ChatGPT" in first):
                raise ValueError(f"{key}: the evidence disclosure is missing.")
            report[key] = {"pages": pages, "bookmarks": len(document.get_toc()), "internalLinks": len(local_jumps),
                           "externalLinks": sum(1 for link in links if link["kind"] == fitz.LINK_URI),
                           "documentaryLinks": evidence, "contentsEntries": contents_count, "shadedFrames": frame_count,
                           "publicationChronicle": chronicle, "scubaPagination": scuba}
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("draft", type=Path)
    parser.add_argument("--output", type=Path, help="Write review PNGs and JSON in this directory.")
    args = parser.parse_args()
    try:
        data = audit(args.draft, args.output)
    except (PublicationError, ValueError, OSError, KeyError) as error:
        raise SystemExit(str(error)) from None
    if args.output:
        (args.output / "pdf-audit.json").write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    for key, summary in data.items():
        print(f"{key}: {len(summary['pages'])} pages, {summary['bookmarks']} bookmarks, "
              f"{summary['internalLinks']} internal and {summary['externalLinks']} external links")


if __name__ == "__main__":
    main()
