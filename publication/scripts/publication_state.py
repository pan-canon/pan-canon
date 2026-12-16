"""Manifest validation and the edition, acceptance and release contracts."""
from __future__ import annotations

import hashlib
import json
import os
import posixpath
import re
import shutil
import tempfile
import warnings
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[2]
PUBLICATION = ROOT / "publication"
PRIVATE = ROOT / ".beruf/private"
DRAFT = ROOT / ".beruf/draft"
RELEASE = PUBLICATION / "releases"
MANIFEST = PUBLICATION / "manifest.json"
NEWS = PUBLICATION / "content/news.json"
APPROVED = PUBLICATION / "overrides/recommendations/approved.json"
ACCEPTANCES = PUBLICATION / "overrides/acceptance/records.json"
ARTIFACT_INDEX = "edition.json"
SAFE_SEGMENT = re.compile(r"[A-Za-z0-9][A-Za-z0-9_.-]*\Z")
VERSION = re.compile(r"[0-9]+\.[0-9]+\.[0-9]+\Z")
SHA256 = re.compile(r"[0-9a-f]{64}\Z")
CLOSED_REFERENCE = re.compile(
    r"(?i)(?:docs|drive)\.google\.com|(?:https?://)?t\.me/(?:c/|joinchat/|\+)|mailto:")


class PublicationError(Exception):
    pass


def canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")


def digest(value):
    return hashlib.sha256(canonical(value)).hexdigest()


def hash_file(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def hash_text(path):
    return hashlib.sha256(path.read_text(encoding="utf-8-sig").encode("utf-8")).hexdigest()


def read_json(path):
    with path.open(encoding="utf-8-sig") as stream:
        return json.load(stream)


def validate_public_text(text, name):
    if CLOSED_REFERENCE.search(text):
        raise PublicationError(f"Closed source address in {name}; use an approved public citation.")


def write_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile("w", dir=path.parent, encoding="utf-8", newline="\n", delete=False) as stream:
        tmp = Path(stream.name)
        json.dump(data, stream, ensure_ascii=False, indent=2)
        stream.write("\n")
    try:
        tmp.replace(path)
    finally:
        tmp.unlink(missing_ok=True)


def utc_now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def valid_path(value):
    return isinstance(value, str) and all(SAFE_SEGMENT.fullmatch(part) for part in value.split("/"))


def file_from(base, filename):
    if not valid_path(filename):
        raise PublicationError(f"Invalid relative path in edition: {filename!r}.")
    path = (base / filename).resolve()
    if not path.is_relative_to(base.resolve()):
        raise PublicationError(f"Edition path escapes its root: {filename}.")
    return path


def eligible(document):
    return document["publicationStatus"] == "ready-for-acceptance" and document["rightsStatus"] == "approved"


def document_url(manifest, document, *, draft_from=None):
    route = document["publicPath"]
    if draft_from is not None:
        return posixpath.relpath(route, posixpath.dirname(draft_from["publicPath"]))
    release_dir = RELEASE.relative_to(ROOT).as_posix()
    return f"{manifest['repositoryUrl']}/blob/{manifest['releaseRef']}/{release_dir}/{route}"


def edition_metadata(manifest):
    return {key: manifest[key] for key in ("editionVersion", "profileUrl", "repositoryUrl", "releaseRef", "baselineCommit")}


def load_manifest():
    data = read_json(MANIFEST)
    if data["schemaVersion"] != 1 or data["defaultLocale"] not in data["supportedLocales"]:
        raise PublicationError("Unsupported publication schema or default locale.")
    expected_contexts = set(data["contextIds"])
    if (data["profileUrl"] != "https://github.com/pan-canon"
            or data["repositoryUrl"] != "https://github.com/pan-canon/pan-canon" or data["releaseRef"] != "main"):
        raise PublicationError("The public author profile, repository and release ref must identify Canon Beruf.")
    preview = urlsplit(data["pagesPreview"]["url"])
    if (preview.scheme != "https" or preview.netloc != "pan-canon.github.io" or preview.path != "/pan-canon/"
            or preview.query or preview.fragment or data["pagesPreview"]["status"] not in {"suspended", "active"}):
        raise PublicationError("The optional Pages preview must identify the Canon Beruf project site and its status.")
    if not VERSION.fullmatch(data["editionVersion"]) or not re.fullmatch(r"[a-f0-9]{40}", data["baselineCommit"]):
        raise PublicationError("An edition requires a version and an immutable baseline commit.")
    records = data["governance"]
    required_records = {"amendment", "rightsClearance"}
    if (set(records) not in (required_records, required_records | {"editorialApproval"})
            or len(set(records.values())) != len(records)
            or any(not valid_path(path) or not path.startswith("governance/") or not path.endswith(".json")
                   for path in records.values())):
        raise PublicationError("The edition requires separate governance decision records.")
    labels = data["evidenceContextLabels"]
    if set(labels) != expected_contexts or any(not isinstance(label, str) or not label.strip() for label in labels.values()):
        raise PublicationError("Every evidence context requires its public label.")
    if not re.fullmatch(r"[a-f0-9]{40}", data["pipeline"]["commit"]):
        raise PublicationError("The publisher must be pinned to a full ZG Journal Template Git commit.")
    main_locales = set()
    identities = set()
    routes = set()
    statuses = {"ready-for-acceptance", "pending-publication-approval"}
    rights = {"approved", "pending-publication-approval"}
    supported = set(data["supportedLocales"])
    for entry in data["documents"]:
        key, route, locale = entry["documentId"], entry["publicPath"], entry["routeLocale"]
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", key) or key in identities or route in routes:
            raise PublicationError("Document identifiers and public routes must be stable and unique.")
        if not valid_path(route) or locale not in supported or entry["locale"] not in supported or not route.startswith(f"{locale}/") or not route.endswith(".pdf"):
            raise PublicationError(f"Invalid language or PDF route for {key}.")
        if entry["publicationStatus"] not in statuses or entry["rightsStatus"] not in rights:
            raise PublicationError(f"Invalid publication or rights status for {key}.")
        if entry["acceptanceStatus"] != "pending" or entry["sha256"] is not None:
            raise PublicationError("Acceptance status and final PDF SHA-256 are generated in the release manifest.")
        if not set(entry["careerContextIds"]) <= expected_contexts or not entry["sourceProvenance"] or not entry["title"]:
            raise PublicationError(f"Incomplete provenance or unknown career context for {key}.")
        if not isinstance(entry.get("abstract"), str) or not entry["abstract"].strip():
            raise PublicationError(f"The upstream builder requires a non-empty abstract for {key}.")
        if entry["documentVersion"] != data["editionVersion"]:
            raise PublicationError(f"Document {key} must use the configured edition version.")
        if entry["documentType"] == "main":
            if route != f"{locale}/beruf.pdf" or locale != entry["locale"] or locale in main_locales:
                raise PublicationError(f"Invalid route for main document {key}.")
            main_locales.add(locale)
        else:
            year = entry["historicalPeriod"]["start"][:4]
            if not re.fullmatch(r"\d{4}", year) or route != f"{locale}/evidence/{year}/{key}.pdf" or not entry["indexAnchor"]:
                raise PublicationError(f"Evidence routes must use the first year of their career context ({key}).")
        if not file_from(ROOT, entry["source"]).is_file() or not entry["source"].endswith(".md"):
            raise PublicationError(f"Missing Markdown source for {key}.")
        identities.add(key)
        routes.add(route)
    if data["defaultLocale"] not in main_locales:
        raise PublicationError("The default locale needs a main document.")
    for entry in data["documents"]:
        if entry["routeLocale"] not in main_locales:
            raise PublicationError("Every archive route needs a corresponding BERUF edition.")
    source = data["brand"]
    brand = file_from(ROOT, source["profile"]).read_text(encoding="utf-8-sig")
    if re.findall(r"(?m)^zg_brand_url:[ \t]*(.*)$", brand) != [json.dumps(data["profileUrl"])]:
        raise PublicationError("The journal brand URL must identify the public author profile.")
    if hash_file(file_from(ROOT, source["original"])) != source["originalSha256"]:
        raise PublicationError("The original supplied brand image differs from the recorded SHA-256.")
    return data


def edition_inputs(manifest):
    image_paths = {manifest["map"], *(manifest["brand"][item] for item in ("original", "logo", "favicon", "socialImage"))}
    sources = {entry["source"] for entry in manifest["documents"]}
    for entry in manifest["documents"]:
        image_paths.update(entry.get("images", []))
    files = {
        "publication/manifest.json", manifest["brand"]["profile"], "RIGHTS.md", "LICENSE",
        "LICENSE.md", "LICENSING-OVERRIDES.md", NEWS.relative_to(ROOT).as_posix(), *sources,
    }
    files.update({"AGENTS.md", "governance/adoption-candidate.json", "governance/SOURCES.json", "governance/acts.json",
                  "governance/PROFILE.md", "governance/README.md", "governance/OVERRIDES.md", "governance/LICENSE.md",
                  "governance/legislation/PUBLISHING.md", "manifest/dependencies.json", "manifest/rule-checks.json"})
    files.update(manifest["governance"].values())
    for folder, extension in (
        ("publication/scripts", "*.py"),
        ("publication/scripts", "*.ps1"),
        ("publication/overrides/typography", "*.tex"),
        ("publication/overrides/typography", "*.sty"),
        ("publication/overrides/recommendations", "*.json"),
        ("site/assets", "*.css"),
    ):
        files.update(path.relative_to(ROOT).as_posix() for path in (ROOT / folder).glob(extension))
    source_hash = digest({name: hash_text(file_from(ROOT, name)) for name in sorted(files)})
    return {
        "sourceSha256": source_hash,
        "imageSha256": {
            name: (hash_text if name.endswith(".svg") else hash_file)(file_from(ROOT, name))
            for name in sorted(image_paths)
        },
        "recommendationSnapshotSha256": hash_text(APPROVED),
        "publicationChronicleSha256": hash_text(NEWS),
        "pipelineCommit": manifest["pipeline"]["commit"],
    }


def release_documents(manifest):
    entries = [entry for entry in manifest["documents"] if eligible(entry)]
    locales = {entry["routeLocale"] for entry in entries if entry["documentType"] == "main"}
    if manifest["defaultLocale"] not in locales:
        raise PublicationError("The primary BERUF edition requires documented publication rights before acceptance or release.")
    if any(entry["routeLocale"] not in locales for entry in entries):
        raise PublicationError("An evidence document is cleared for a locale whose main edition is still pending.")
    return entries


def read_index(directory, kind):
    index_path = directory / ARTIFACT_INDEX
    if not index_path.is_file():
        raise PublicationError(f"Missing {kind.lower()} edition index. Build that edition locally.")
    index = read_json(index_path)
    if index["schemaVersion"] != 1 or index["mode"] != kind or index["mapFormat"] not in {"vector", "raster"}:
        raise PublicationError(f"Invalid {kind.lower()} edition index.")
    return index


def verified_pdfs(directory, index, manifest, documents):
    rows = index["documents"]
    if (len(rows) != len(documents) or index["inputs"] != edition_inputs(manifest)
            or any(index.get(key) != value for key, value in edition_metadata(manifest).items())):
        raise PublicationError("Edition files or publication inputs changed. Rebuild the draft and review the current sources.")
    for row, document in zip(rows, documents, strict=True):
        if any(row[key] != document[key] for key in ("documentId", "documentVersion", "publicPath")):
            raise PublicationError(f"Unexpected edition record for {document['documentId']}.")
        if index["mode"] == "Release" and row.get("publicUrl") != document_url(manifest, document):
            raise PublicationError(f"Incorrect repository PDF URL for {document['documentId']}.")
        path = file_from(directory, document["publicPath"])
        if not path.is_file() or not SHA256.fullmatch(row["sha256"]) or hash_file(path) != row["sha256"]:
            raise PublicationError(f"PDF is missing or failed the SHA-256 check: {document['publicPath']}.")
        with path.open("rb") as pdf:
            if pdf.read(5) != b"%PDF-":
                raise PublicationError(f"Output is not a PDF: {document['publicPath']}.")
    return rows


def acceptance_payload(manifest, index):
    documents = release_documents(manifest)
    rows = verified_pdfs(DRAFT, index, manifest, manifest["documents"])
    cleared = {entry["documentId"] for entry in documents}
    return {
        "schemaVersion": 1,
        "inputs": index["inputs"],
        "mapFormat": index["mapFormat"],
        "toolVersions": index["toolVersions"],
        "documents": [
            {"documentId": row["documentId"], "documentVersion": row["documentVersion"],
             "reviewedDraftSha256": row["sha256"]}
            for row in rows if row["documentId"] in cleared
        ],
    }


def verify_acceptance(record, manifest, documents, inputs):
    if record.get("schemaVersion") != 1 or record.get("result") != "PASS" or record.get("acceptedBy") != manifest["author"]:
        raise PublicationError("The release requires explicit manual acceptance by the author.")
    date = datetime.fromisoformat(record["acceptedAt"])
    if date.tzinfo is None or date > datetime.now(timezone.utc):
        raise PublicationError("The manual acceptance date is invalid.")
    if record.get("inputs") != inputs or record.get("mapFormat") not in {"vector", "raster"}:
        raise PublicationError("The recorded PASS belongs to different sources or build inputs. Review a fresh draft.")
    if set(record.get("toolVersions", {})) != {"pandoc", "xelatex", "inkscape", "pandoc-crossref", "pwsh"}:
        raise PublicationError("The accepted edition lacks its build tool versions.")
    expected = [(entry["documentId"], entry["documentVersion"]) for entry in documents]
    actual = [(entry["documentId"], entry["documentVersion"]) for entry in record["documents"]]
    if actual != expected or any(not SHA256.fullmatch(entry.get("reviewedDraftSha256", "")) for entry in record["documents"]):
        raise PublicationError("The recorded PASS does not cover exactly the current document set.")
    return record


def load_acceptance(manifest, documents, inputs):
    if not ACCEPTANCES.is_file():
        raise PublicationError("Manual PASS is required. Review the draft and run Accept-Beruf.ps1 first.")
    return verify_acceptance(read_json(ACCEPTANCES), manifest, documents, inputs)


def replace_directory(staged, target):
    """Install a complete edition and preserve both copies if rollback fails."""
    target.parent.mkdir(parents=True, exist_ok=True)
    if not target.exists():
        staged.rename(target)
        return
    backup_root = Path(tempfile.mkdtemp(prefix=".previous-edition-", dir=target.parent))
    backup = backup_root / "edition"
    try:
        target.rename(backup)
    except OSError as error:
        backup_root.rmdir()
        raise PublicationError(
            f"Could not move the verified output at {target}. Close PDF viewers using this directory and retry. "
            f"The completed build is at {staged}. {error}"
        ) from error
    try:
        staged.rename(target)
    except OSError as error:
        try:
            backup.rename(target)
        except OSError as restore_error:
            raise PublicationError(
                f"Could not install or restore the edition. Previous output: {backup}. "
                f"Completed build: {staged}. {restore_error}"
            ) from error
        backup_root.rmdir()
        raise
    try:
        shutil.rmtree(backup_root)
    except OSError as error:
        warnings.warn(f"The new edition was installed. The previous output remains at {backup_root}: {error}", stacklevel=2)


def tool_environment():
    env = os.environ.copy()
    env.pop("LINKEDIN_ACCESS_TOKEN", None)
    return env
