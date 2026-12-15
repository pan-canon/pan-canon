"""Local LinkedIn import and selection of rows cleared for external publication."""
from __future__ import annotations

import csv
import io
import re
import urllib.error
import urllib.parse
import urllib.request
import zipfile
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath

from publication_state import (
    ROOT, PRIVATE, APPROVED, PublicationError, canonical as canonical_json, digest, read_json,
    validate_public_text, write_json,
)
from chronicle import LANGUAGE, calendar_date, identifier, inline, permalink, text_label

MAPPING = ROOT / "publication/overrides/recommendations/context-mapping.json"
ENDPOINT = "https://api.linkedin.com/rest/memberSnapshotData"
DOMAIN = "RECOMMENDATIONS"
CSV_LIMIT = 32 * 1024 * 1024
ADAPTER_HELP = "Use Archive with the official Recommendations Received export, or Offline with the approved snapshot."
SOURCE_FIELDS = (
    "author", "recipient", "authorRole", "authorOrganization", "originalText",
    "language", "publicationDate", "sourceLink", "sourceId", "sourceStatus",
)


def canonical_header(value):
    return re.sub(r"[^a-z0-9]", "", str(value).casefold())


def field(row, *names, preserve=False):
    for name in names:
        value = row.get(canonical_header(name))
        if isinstance(value, str) and value.strip():
            return value if preserve else value.strip()
    return None


def same_name(first, second):
    return isinstance(first, str) and isinstance(second, str) and first.casefold() == second.casefold()


def normalize(row, recipient, method, obtained_at):
    fields = {canonical_header(key): value for key, value in row.items() if key}
    author = field(fields, "author", "publisher", "recommenderName", "name")
    if not author:
        author = " ".join(filter(None, (field(fields, "first name"), field(fields, "last name"))))
    text = field(fields, "text", "description", "recommendationText", preserve=True)
    if not author or not text:
        raise PublicationError("A received recommendation requires both an author and its unedited text.")
    recorded_recipient = field(fields, "recipient", "recommendationRecipient", "recommendeeName")
    if recorded_recipient and not same_name(recorded_recipient, recipient):
        raise PublicationError("The imported recipient differs from the specified export owner.")
    data = {
        "author": author,
        "recipient": recorded_recipient or recipient,
        "authorRole": field(fields, "job title", "position", "authorRole"),
        "authorOrganization": field(fields, "company", "organization", "authorOrganization"),
        "originalText": text,
        "language": field(fields, "language", "locale"),
        "publicationDate": field(fields, "published on", "published date", "publicationDate", "date"),
        "sourceLink": field(fields, "sourceLink", "url"),
        "sourceId": field(fields, "id", "recommendationId", "urn"),
        "sourceStatus": field(fields, "status", "state"),
    }
    contents = digest(data)
    identity = digest([recipient.casefold(), data["sourceId"]]) if data["sourceId"] else contents
    return {
        **data,
        "recordId": "linkedin-" + identity[:24],
        "sourceCreatedAt": field(fields, "creation date", "created"),
        "contentSha256": contents,
        "retrievalMethod": method,
        "retrievedAt": obtained_at,
        "projectIds": [],
        "careerContextIds": [],
        "contractualContext": None,
        "executor": None,
        "publicationPermission": "pending-publication-approval",
    }


def archive_rows(path):
    if path.suffix.casefold() == ".csv":
        if canonical_header(path.stem) != "recommendationsreceived":
            raise PublicationError("Select the official Recommendations Received CSV by its exported filename.")
        if path.stat().st_size > CSV_LIMIT:
            raise PublicationError("Recommendations Received CSV is larger than the supported limit.")
        raw = path.read_bytes()
    elif path.suffix.casefold() == ".zip":
        with zipfile.ZipFile(path) as archive:
            candidates = [
                item for item in archive.infolist() if not item.is_dir()
                and canonical_header(PurePosixPath(item.filename).stem) == "recommendationsreceived"
                and PurePosixPath(item.filename).suffix.casefold() == ".csv"
            ]
            if len(candidates) != 1 or candidates[0].file_size > CSV_LIMIT:
                raise PublicationError("The export ZIP must contain one supported Recommendations Received CSV.")
            raw = archive.read(candidates[0])
    else:
        raise PublicationError("Select the LinkedIn export ZIP or its Recommendations Received CSV.")
    reader = csv.DictReader(io.StringIO(raw.decode("utf-8-sig"), newline=""))
    headers = {canonical_header(name) for name in reader.fieldnames or []}
    if not headers & {"text", "description", "recommendationtext"}:
        raise PublicationError("Recommendations Received has an unrecognized text column.")
    return [row for row in reader if any(row.values())]


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def snapshot_page(address, token):
    request = urllib.request.Request(address, headers={
        "Authorization": "Bearer " + token,
        "Linkedin-Version": "202312",
        "X-Restli-Protocol-Version": "2.0.0",
        "Accept": "application/json",
    })
    try:
        with urllib.request.build_opener(NoRedirect).open(request, timeout=20) as response:
            import json
            raw = response.read(CSV_LIMIT + 1)
            if len(raw) > CSV_LIMIT:
                raise PublicationError("A LinkedIn snapshot page exceeds the supported size.")
            return json.loads(raw)
    except urllib.error.HTTPError as error:
        if error.code == 404 and b"no data found for this memberid" in error.read(2048).lower():
            return {"elements": [], "paging": {}}
        raise PublicationError(f"LinkedIn Snapshot API returned HTTP {error.code}. Confirm product access, scope and eligibility. {ADAPTER_HELP}") from None
    except (urllib.error.URLError, TimeoutError, ValueError):
        raise PublicationError(f"LinkedIn Snapshot API response unavailable. {ADAPTER_HELP}") from None


def api_rows(token, recipient, fetch=snapshot_page):
    if not token:
        raise PublicationError(f"LinkedIn Snapshot API requires a member OAuth token (r_dma_portability_self_serve). {ADAPTER_HELP}")
    address = f"{ENDPOINT}?q=criteria&domain={DOMAIN}"
    visited = set()
    received = []
    while address:
        if address in visited:
            raise PublicationError("LinkedIn returned a repeating pagination link.")
        visited.add(address)
        response = fetch(address, token)
        for element in response.get("elements", []):
            if element.get("snapshotDomain") != DOMAIN:
                raise PublicationError("LinkedIn returned a different Snapshot domain.")
            for row in element.get("snapshotData", []):
                fields = {canonical_header(key): value for key, value in row.items()}
                direction = canonical_header(field(fields, "direction", "type", "recommendationType") or "")
                if direction in {"given", "sent", "outgoing", "recommendationsgiven"}:
                    continue
                target = field(fields, "recipient", "recommendationRecipient", "recommendeeName")
                if direction in {"received", "incoming", "recommendationsreceived"} or same_name(target, recipient):
                    received.append(row)
                    continue
                raise PublicationError(f"LinkedIn response does not identify the direction of a recommendation. {ADAPTER_HELP}")
        following = [entry["href"] for entry in response.get("paging", {}).get("links", []) if entry.get("rel") == "next"]
        address = urllib.parse.urljoin(ENDPOINT, following[0]) if following else None
        if address:
            parts = urllib.parse.urlsplit(address)
            query = urllib.parse.parse_qs(parts.query)
            if (parts.scheme, parts.netloc, parts.path) != ("https", "api.linkedin.com", "/rest/memberSnapshotData") or query.get("domain") != [DOMAIN] or query.get("q") != ["criteria"]:
                raise PublicationError("LinkedIn pagination left the documented recommendations endpoint.")
    return received


def import_snapshot(method, recipient, path=None, token=None):
    if not recipient or not recipient.strip():
        raise PublicationError("Specify the actual owner of the LinkedIn export with -Recipient.")
    recipient = recipient.strip()
    if method == "Archive" and path is None:
        raise PublicationError("Specify the official export ZIP or CSV with -Archive.")
    rows = archive_rows(path) if method == "Archive" else api_rows(token, recipient)
    stamp = datetime.now(timezone.utc).isoformat(timespec="seconds")
    normalized = {}
    for row in rows:
        record = normalize(row, recipient, method, stamp)
        old = normalized.setdefault(record["recordId"], record)
        if old["contentSha256"] != record["contentSha256"]:
            raise PublicationError("The export contains different contents for the same recommendation ID.")
    mapping = load_mapping()
    for record in normalized.values():
        matches = [item for item in mapping.values()
                   if same_name(item["author"], record["author"])
                   and same_name(item["recipient"], record["recipient"])]
        if len(matches) == 1:
            item = matches[0]
            for key in ("projectIds", "careerContextIds", "contractualContext", "executor"):
                record[key] = item[key]
            record["candidateReviewId"] = item["reviewId"]
    snapshot = {"schemaVersion": 1, "recommendations": sorted(normalized.values(), key=lambda record: record["recordId"])}
    path = PRIVATE / "normalized-recommendations.json"
    write_json(path, snapshot)
    print(f"Imported {len(normalized)} received recommendations to {path.relative_to(ROOT)}.")
    return snapshot


def load_mapping():
    data = read_json(MAPPING)
    mapping = {item["reviewId"]: item for item in data["mappings"]}
    if data["schemaVersion"] != 1 or len(mapping) != len(data["mappings"]):
        raise PublicationError("Recommendation mapping is invalid.")
    return mapping


def public_record(row, entry, mapping):
    review_id = entry["reviewId"]
    canonical = mapping.get(review_id)
    if not canonical:
        raise PublicationError("The selected review needs a canonical career-context mapping.")
    data = {key: row.get(key) for key in SOURCE_FIELDS}
    if entry.get("publicationPermission") != "approved" or digest(data) != entry.get("contentSha256"):
        raise PublicationError("Recommendation rights or normalized contents are not approved for this selection.")
    if not same_name(data["author"], canonical["author"]) or not same_name(data["recipient"], canonical["recipient"]):
        raise PublicationError("The original recommendation author or recipient differs from the selected record.")
    if canonical["attribution"] == "personal" and not same_name(canonical["recipient"], canonical["executor"]):
        raise PublicationError("Personal recommendation attribution requires the actual recipient and performer to coincide.")
    # Only a public LinkedIn URL may pass into editorial sources.
    if data["sourceLink"]:
        url = urllib.parse.urlsplit(data["sourceLink"])
        if url.netloc not in {"linkedin.com", "www.linkedin.com"} or url.scheme != "https" or url.query or url.fragment:
            raise PublicationError("The recommendation has no usable public LinkedIn source URL. Review the source field.")
    for name, verified in (("language", entry.get("originalLanguage")), ("publicationDate", entry.get("publicationDate"))):
        if verified is None:
            continue
        if data[name] is not None and verified != data[name]:
            raise PublicationError(f"The selected {name} conflicts with the recommendation source.")
        if name == "publicationDate":
            calendar_date(verified)
        elif not isinstance(verified, str) or not LANGUAGE.fullmatch(verified):
            raise PublicationError("The original recommendation language is invalid.")
        data[name] = verified
    data["sourceId"] = None  # Private platform identifier stays in the normalized snapshot.
    return {
        **data,
        **{key: canonical[key] for key in (
            "reviewId", "clientId", "projectIds", "careerContextIds",
            "relationshipStart", "periodNote", "projectContribution", "contractualContext", "executor", "attribution",
        )},
        "sourceCreatedAt": row.get("sourceCreatedAt"),
        "retrievedAt": row["retrievedAt"],
        "retrievalMethod": row["retrievalMethod"],
        "publicationPermission": "approved",
        "normalizedSha256": entry["contentSha256"],
        "publicContentSha256": digest(data),
    }


def prepare_publication(selection_path, snapshot_path=None):
    selection = read_json(selection_path)
    snapshot = read_json(snapshot_path or PRIVATE / "normalized-recommendations.json")
    rows = {row["recordId"]: row for row in snapshot["recommendations"]}
    mapping = load_mapping()
    approved = []
    for entry in selection["selection"]:
        row = rows.get(entry["recordId"])
        if row is None:
            raise PublicationError("The selected recommendation is absent from the normalized snapshot.")
        approved.append(public_record(row, entry, mapping))
    projected = {"schemaVersion": 1, "recommendations": sorted(approved, key=lambda row: row["reviewId"])}
    validate_approved(projected)
    write_json(APPROVED, projected)
    print(f"Prepared {len(approved)} cleared recommendations for offline publication.")


def validate_approved(snapshot, context_ids=None):
    mapping = load_mapping()
    if snapshot["schemaVersion"] != 1 or not isinstance(snapshot["recommendations"], list):
        raise PublicationError("Approved recommendation snapshot has an unsupported format.")
    seen = set()
    for item in snapshot["recommendations"]:
        review_id = item["reviewId"]
        canonical = mapping.get(review_id)
        fields = {key: item.get(key) for key in SOURCE_FIELDS}
        if review_id in seen or not canonical or item.get("publicationPermission") != "approved":
            raise PublicationError("Recommendation snapshot contains a duplicate, unmapped or unapproved record.")
        consistent = all(item.get(key) == value for key, value in canonical.items() if key not in {"author", "recipient"})
        if not consistent or not same_name(item.get("author"), canonical["author"]) or not same_name(item.get("recipient"), canonical["recipient"]):
            raise PublicationError("Recommendation snapshot no longer matches the authoritative attribution.")
        if not fields["originalText"] or digest(fields) != item.get("publicContentSha256") or not re.fullmatch(r"[a-f0-9]{64}", item.get("normalizedSha256", "")):
            raise PublicationError("Recommendation snapshot content hash is stale or absent.")
        if fields["sourceId"] is not None:
            raise PublicationError("The approved recommendation retains a private platform identifier.")
        if context_ids is not None and not set(item["careerContextIds"]) <= set(context_ids):
            raise PublicationError("Recommendation snapshot refers to an unknown BERUF context.")
        seen.add(review_id)
    validate_public_text(canonical_json(snapshot).decode("utf-8"), "approved recommendation snapshot")
    return snapshot


def recommendation_documents(manifest, snapshot):
    main = next(item for item in manifest["documents"] if item["documentType"] == "main"
                and item["routeLocale"] == manifest["defaultLocale"])
    result = list(manifest["documents"])
    for row in sorted(snapshot["recommendations"], key=lambda row: row["reviewId"]):
        key = row["reviewId"]
        when = calendar_date((row.get("publicationDate") or row.get("sourceCreatedAt") or "")[:10])
        beginning = calendar_date(row["relationshipStart"]) if row.get("relationshipStart") else when
        locale = (row.get("language") or "").split("-", 1)[0].lower()
        if (not identifier(key) or beginning > when or locale not in manifest["supportedLocales"]
                or not text_label(row["author"]) or not text_label(row["recipient"])):
            raise PublicationError(f"Recommendation {key} needs a verified date, original language and attribution.")
        public_source = row.get("sourceLink")
        if public_source:
            try:
                permalink(public_source, "linkedin")
            except PublicationError:
                # Profile sections are useful private locators but cannot identify a public record.
                public_source = None
        title = f"Professional Recommendation — {row['author']}"
        result.append({
            "documentVersion": main["documentVersion"], "acceptanceStatus": "pending", "sha256": None,
            "documentId": key, "documentType": "personal-recommendation", "title": title, "locale": locale,
            "routeLocale": main["routeLocale"], "careerContextIds": row["careerContextIds"],
            "historicalPeriod": {"start": beginning.isoformat(), "end": None},
            "sourceProvenance": "LinkedIn recommendation. The approved original and attribution are recorded in the edition snapshot.",
            "publicationStatus": "ready-for-acceptance", "rightsStatus": "approved",
            "publicPath": f"{main['routeLocale']}/evidence/{beginning.year}/{key}.pdf",
            "source": APPROVED.relative_to(ROOT).as_posix(), "indexAnchor": "professional-recommendations",
            "linkTitle": row["author"], "recommendationDate": when.isoformat(), "publicSource": public_source,
            "abstract": f"Documentary record of the recommendation from {row['author']} to {row['recipient']} and its professional context.",
        })
    for name in ("documentId", "publicPath"):
        if len({doc[name] for doc in result}) != len(result):
            raise PublicationError(f"Recommendation documents collide with an existing {name}.")
    return result


def recommendation_article(doc, row):
    names = f"Author — {inline(row['author'])}\n\nOriginal recipient — {inline(row['recipient'])}"
    provenance = ", ".join(inline(row[key]) for key in ("authorRole", "authorOrganization") if row.get(key))
    if provenance:
        names += f"\n\nRecorded author affiliation — {provenance}"
    date_label = "Publication date" if row.get("publicationDate") else "Date in the source record"
    source = f"Source — LinkedIn. {date_label} — {doc['recommendationDate']}. Original language — {inline(row['language'])}."
    if doc["publicSource"]:
        source += f"\n\n[LinkedIn source]({doc['publicSource']})"
    projects = ", ".join(f"`{item}`" for item in row["projectIds"])
    contexts = ", ".join(f"[`{item}`](https://github.com/pan-canon/pan-canon#{item})" for item in row["careerContextIds"])
    work = f"{inline(row['periodNote'])}\n\n{inline(row['projectContribution'])}"
    if row.get("relationshipStart"):
        work += f"\n\nFirst documented collaboration — {row['relationshipStart']}."
    quote = "\n".join("> " + inline(line) + "  " for line in row["originalText"].splitlines())
    return (
        f"# Attribution\n\n{names}\n\nTechnical contributor — {inline(row['executor'])}\n\n{source}\n\n"
        f"# Collaboration\n\n{work}\n\nContractual or institutional context — {inline(row['contractualContext'])}.\n\n"
        f"Projects — {projects}.\n\nBERUF contexts — {contexts}.\n\n"
        f"# Original recommendation\n\n{quote}\n\n"
        "# Evidence and permission\n\nThis record documents the recommender’s attributed account of the collaboration. "
        "Contract terms and individual deliverables are established by their corresponding records.\n\n"
        "The publication snapshot records permission for this original text. The edition has a separate manual acceptance.\n"
    )
