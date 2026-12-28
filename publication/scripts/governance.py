"""Verify the pinned Canon Beruf governance corpus and its adoption record."""
from __future__ import annotations

import hashlib
import json
from datetime import date, datetime
import re
import subprocess
from pathlib import Path

from managed_readme import HEADER, publication_header, replace_region
from publication_state import (
    PublicationError, canonical, eligible, file_from, hash_file, hash_text, read_json, tool_environment,
)

FOUNDATION = "governance/adoption-candidate.json"
ACTS = "governance/acts.json"
PROPOSAL = "governance/proposals/repository-first-0.2.1.md"
AMENDMENT = "cb-amend-repository-first-001"
RIGHTS = "cb-rights-continuity-0.2.1"
INTEGRATION_OBSERVATION = "governance/observations/repository-first-0.2.1.md"
EDITION_METADATA = {"publication/manifest.json", "governance/README.md", "RIGHTS.md"}
PAGES_WORKFLOW = ".github/workflows/canon-beruf-pages.yml"
ARCHIVED_WORKFLOW = "publication/suspended-pages/canon-beruf-pages.yml"
BOUND_CORPUS = {
    "AGENTS.md", "governance/README.md", "governance/SOURCES.json", ACTS,
    "governance/OVERRIDES.md", "governance/LICENSE.md", "manifest/dependencies.json",
    "manifest/rule-checks.json", "LICENSE", "LICENSE.md", "LICENSING-OVERRIDES.md", "RIGHTS.md",
}



# Edition-specific owner decision, bound to the reviewed candidate of 2026-12-28.
# A later edition requires its own continuation record and validator review.
CONTINUATION_023 = {
    "previousCommit": "32e663d84c92a43202c8be2daea792982ea4b4ca",
    "previousTree": "779b1ba76dfb1f1e7e9c18c83e28ba9491eb1bb0",
    "reviewedTree": "e0e17adf196a6d75197f4fafe11e543ddb7bc981",
    "date": "2026-12-28",
    "readmeSha256": "fc9c770c4bf8e36196e2fc7aae827cfb059ea1c154700abff23d97ada68e75aa",
    "candidateManifestSha256": "7043e8d093c17a6b962660519d5bd957a0fe50c0ed960cbed7a8ccbe1a0895a1",
    "mapSha256": "7a5319585b70475d3879a3a689780c261981dc2713812d8c48aee0764dbeefbc",
    "contextMappingSha256": "f173da23a92b3d22ad502b636950626dcc359331ae4ad0ee07eecb0874a51b60",
}


def git(cwd, *args):
    result = subprocess.run(["git", *args], cwd=cwd, env=tool_environment(), capture_output=True)
    if result.returncode:
        raise PublicationError(f"Governance Git check failed in {cwd.name}: {' '.join(args)}.")
    return result.stdout


def check_pin(root, key, source):
    path = source["gitlink"]
    revision = source["revision"]
    mode, staged_revision, stage, staged_path = git(root, "ls-files", "--stage", "--", path).decode().split()
    if (mode, staged_revision, stage, staged_path) != ("160000", revision, "0", path):
        raise PublicationError(f"{key} gitlink does not match its declared revision.")
    url = git(root, "config", "-f", ".gitmodules", "--get", f"submodule.{path}.url").decode().strip()
    module_path = git(root, "config", "-f", ".gitmodules", "--get", f"submodule.{path}.path").decode().strip()
    if url != source["repository"] or module_path != path:
        raise PublicationError(f"{key} .gitmodules declaration differs from the source registry.")
    checkout = root / path
    if not (checkout / ".git").exists():
        raise PublicationError(f"Initialize {path} with git submodule update --init -- {path}.")
    if git(checkout, "rev-parse", "HEAD").decode().strip() != revision or git(checkout, "status", "--porcelain", "--untracked-files=no", "--ignore-submodules=all"):
        raise PublicationError(f"{key} must be a clean checkout at the declared revision.")
    return checkout


def check_blob(checkout, path, sha256):
    data = git(checkout, "show", "HEAD:" + path)
    if hashlib.sha256(data).hexdigest() != sha256:
        raise PublicationError(f"The pinned source's SHA-256 changed: {checkout.name}/{path}.")


def normalized_text(data):
    return data.decode("utf-8-sig").replace("\r\n", "\n").replace("\r", "\n")


def text_sha256(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def check_acts(read_text, status, locale, revision, act_ids):
    registry = json.loads(read_text(ACTS))
    if registry["schemaVersion"] != "1.1.0":
        raise PublicationError("Unexpected governance acts registry version.")
    entries = {}
    for act in registry["acts"]:
        act_id = act["id"]
        document = read_text(act["path"])
        if (not re.fullmatch(r"cb-[a-z-]+-\d{3}", act_id) or act_id in entries
                or act["status"] != status or act["language"] != locale or act["revision"] != revision
                or any(term not in document for term in (act_id, act["revision"], act["status"]))):
            raise PublicationError(f"Inconsistent local act: {act_id}.")
        entries[act_id] = act["path"]
    if set(entries) != set(act_ids) or len(entries) != len(act_ids):
        raise PublicationError("The decision and applicable acts disagree.")
    profile = read_text(entries["cb-profile-001"])
    if re.findall(r"(?m)^## (P\d{2})\.", profile) != [f"P{number:02d}" for number in range(1, 19)]:
        raise PublicationError("The founding profile must contain each P01–P18 field once in order.")
    return set(entries.values())


def check_bindings(expected, required, hash_source):
    if not required <= expected.keys():
        raise PublicationError("The governance receipt does not bind every applicable source.")
    for name, digest in expected.items():
        if hash_source(name) != digest:
            raise PublicationError(f"Governance text changed since the recorded edition: {name}.")


def check_candidate(root, sources, baseline):
    def read_baseline(name):
        return normalized_text(git(root, "show", f"{baseline}:{name}"))

    candidate = read_json(root / FOUNDATION)
    if candidate != json.loads(read_baseline(FOUNDATION)):
        raise PublicationError("The P10 ratification receipt differs from the immutable baseline.")
    locale = candidate["normativeLocale"]
    revision = candidate["candidateRevision"]
    if candidate["constitutionRevision"] != sources["constitution"]["revision"]:
        raise PublicationError("The adoption record must name the exact pinned universal source.")
    receipt = candidate["ratification"]
    if (candidate["status"] != "ratified" or locale != "en" or revision.endswith("-draft")
            or not isinstance(receipt, dict) or receipt.get("ratifier") != candidate["proposedRatifier"]
            or receipt.get("ratifier") != "Sam Starling" or receipt.get("decision") != "adopt"
            or receipt.get("quorum") != 1 or receipt.get("threshold") != 1 or receipt.get("weight") != 1
            or receipt.get("edition") != revision or receipt.get("actIds") != candidate["actIds"]
            or receipt.get("roles") != ["founder", "editor", "sole ratifier", "transition owner"]
            or not isinstance(receipt.get("basis"), str) or not receipt["basis"].strip()
            or not isinstance(receipt.get("decisionDate"), str)
            or receipt.get("recordedAt") != candidate["effectiveAt"]
            or receipt.get("publicationAuthority") != "separate" or candidate.get("transitionStatus") != "ratified"):
        raise PublicationError("Incomplete or inconsistent P10 ratification record.")
    try:
        stamp = datetime.fromisoformat(receipt["recordedAt"])
        if stamp.utcoffset() is None or stamp.date().isoformat() != receipt["decisionDate"]:
            raise ValueError("missing offset or decision date mismatch")
    except (TypeError, ValueError, KeyError) as exc:
        raise PublicationError("Invalid P10 attestation time.") from exc
    acts = check_acts(read_baseline, "ratified", locale, revision, candidate["actIds"])
    check_bindings(candidate["fileSha256"], BOUND_CORPUS | acts, lambda name: text_sha256(read_baseline(name)))
    return candidate


def check_day(value):
    try:
        if date.fromisoformat(value).isoformat() != value:
            raise ValueError("expected an ISO calendar day")
    except (ValueError, TypeError) as exc:
        raise PublicationError("A date-precision decision requires a YYYY-MM-DD day.") from exc


def cleared_documents(manifest):
    fields = ("documentId", "documentType", "locale", "source", "publicPath", "sourceProvenance")
    return [{**{key: doc[key] for key in fields}, "images": doc.get("images", [])}
            for doc in manifest["documents"] if eligible(doc)]


def material_paths(manifest, documents):
    return {
        manifest["map"], *(manifest["brand"][key] for key in ("original", "logo", "favicon", "socialImage")),
        *(doc["source"] for doc in documents if doc["documentType"] != "main"),
        *(image for doc in documents for image in doc["images"]),
    }


def quotation_sha256(readme):
    match = re.search(r'(?ms)^<h3 id="hel-symbol">.*?(?=^<h[234] id=|\Z)', readme)
    if not match:
        raise PublicationError("The attributed Hel quotation section is missing.")
    return text_sha256(match[0])


def check_rights(root, manifest, foundation, supersedes, *, historical_quote_commit=None):
    baseline = supersedes["commit"]
    clearance = read_json(file_from(root, manifest["governance"]["rightsClearance"]))
    decision = clearance["decision"]
    check_day(decision["date"])
    expected = {
        "owner": foundation["ratification"]["ratifier"], "result": "approved", "date": decision["date"],
        "precision": "day", "scope": "continuity-only", "additionalReproductionRights": False,
        "thirdPartyPermissionsIndependentlyVerified": False, "publicationAuthority": "separate",
    }
    if (clearance["schemaVersion"] != 1 or clearance["id"] != RIGHTS
            or clearance["edition"] != manifest["editionVersion"] or canonical(decision) != canonical(expected)
            or clearance["basis"] != {"edition": supersedes["edition"], "commit": baseline, "path": "RIGHTS.md"}):
        raise PublicationError("The rights clearance must preserve the 0.2.0 scope and its limitations.")
    previous = json.loads(git(root, "show", f"{baseline}:publication/manifest.json"))
    documents = cleared_documents(manifest)
    old_documents = cleared_documents(previous)
    paths = material_paths(manifest, documents)
    if (documents != old_documents or clearance["documentIds"] != [doc["documentId"] for doc in documents]
            or paths != material_paths(previous, old_documents) or paths != clearance["materialSha256"].keys()):
        raise PublicationError("The documentary scope differs from the owner-cleared baseline.")
    for name, expected_hash in clearance["materialSha256"].items():
        path = file_from(root, name)
        old = git(root, "show", f"{baseline}:{name}")
        if path.suffix in {".md", ".svg"}:
            historic_hash, current_hash = text_sha256(normalized_text(old)), hash_text(path)
        else:
            historic_hash, current_hash = hashlib.sha256(old).hexdigest(), hash_file(path)
        if expected_hash != historic_hash or expected_hash != current_hash:
            raise PublicationError(f"Cleared documentary material changed: {name}.")
    old_readme = normalized_text(git(root, "show", f"{baseline}:README.md"))
    # For a separately cleared continuation, verify the historical P11 quote
    # at its immutable integrated reference; the live quote is checked against
    # the new decision below. Default callers retain the original strict gate.
    current_readme = (normalized_text(git(root, "show", f"{historical_quote_commit}:README.md"))
                      if historical_quote_commit else file_from(root, "README.md").read_text(encoding="utf-8-sig"))
    original_quote = quotation_sha256(old_readme)
    if (clearance["quotation"] != {"source": "README.md", "anchor": "hel-symbol", "sha256": original_quote}
            or quotation_sha256(current_readme) != original_quote):
        raise PublicationError("The attributed Hel quotation differs from the cleared baseline.")


def check_amendment(root, manifest, foundation, *, integrated_commit=None, historical_quote=False):
    records = manifest["governance"]
    amendment = read_json(file_from(root, records["amendment"]))
    edition = manifest["editionVersion"]
    baseline = manifest["baselineCommit"]
    supersedes = {"edition": foundation["candidateRevision"], "commit": baseline,
                  "tree": git(root, "rev-parse", baseline + "^{tree}").decode().strip()}
    decision = amendment["decision"]
    check_day(decision["date"])
    ratification = foundation["ratification"]
    expected = {
        "ratifier": ratification["ratifier"], "result": "approved", "date": decision["date"], "precision": "day",
        "weight": ratification["weight"], "quorum": {"present": 1, "required": ratification["quorum"]},
        "threshold": {"inFavor": 1, "required": ratification["threshold"]}, "scope": "all-proposed-provisions",
    }
    if (amendment["schemaVersion"] != 1 or amendment["id"] != AMENDMENT or amendment["edition"] != edition
            or amendment["normativeLocale"] != foundation["normativeLocale"]
            or amendment["constitutionRevision"] != foundation["constitutionRevision"]
            or amendment["proposal"] != PROPOSAL or amendment["actIds"] != foundation["actIds"]
            or amendment["supersedes"] != supersedes or amendment["rightsClearance"] != records["rightsClearance"]
            or amendment["publicationAuthority"] != "separate"
            or canonical(decision) != canonical(expected)):
        raise PublicationError("Incomplete or inconsistent P11 amendment approval.")
    pending = {
        "event": "integration-of-accepted-edition", "edition": edition, "ref": "refs/heads/main",
        "status": "pending", "observedCommit": None, "observedAt": None,
    }
    if amendment["entryIntoForce"] != pending or amendment.get("effectiveAt") is not None:
        raise PublicationError("The P11 decision requires integration into main and records no observed entry into force.")
    if (amendment["pagesStatus"] != "suspended" or manifest["pagesPreview"]["status"] != "suspended"
            or (root / PAGES_WORKFLOW).exists()):
        raise PublicationError("GitHub Pages is suspended for the repository-first edition.")
    old_workflow = normalized_text(git(root, "show", f"{baseline}:{PAGES_WORKFLOW}"))
    if hash_text(file_from(root, ARCHIVED_WORKFLOW)) != text_sha256(old_workflow):
        raise PublicationError("The archived Pages workflow differs from the baseline.")
    acts = check_acts(lambda name: file_from(root, name).read_text(encoding="utf-8-sig"),
                      "approved", amendment["normativeLocale"], edition, amendment["actIds"])
    required = BOUND_CORPUS | acts | {PROPOSAL, FOUNDATION, "publication/manifest.json", records["rightsClearance"]}

    def amendment_hash(name):
        # These edition-specific records advance after integration. The act
        # texts and the other P11 bindings still apply to the live checkout.
        if integrated_commit and name in EDITION_METADATA:
            return text_sha256(normalized_text(git(root, "show", f"{integrated_commit}:{name}")))
        return hash_text(file_from(root, name))

    check_bindings(amendment["fileSha256"], required, amendment_hash)
    check_rights(root, manifest, foundation, supersedes,
                 historical_quote_commit=integrated_commit if historical_quote else None)
    if integrated_commit and canonical(amendment) != canonical(
            json.loads(git(root, "show", f"{integrated_commit}:{records['amendment']}"))):
        raise PublicationError("The original P11 approval differs from the integrated edition.")


def check_entry_observation(root, previous, foundation_commit, entry):
    merge = previous["commit"]
    parents = git(root, "show", "-s", "--format=%P", merge).decode().split()
    text = file_from(root, INTEGRATION_OBSERVATION).read_text(encoding="utf-8-sig")
    evidence = {
        "amendment": AMENDMENT,
        "source": INTEGRATION_OBSERVATION,
        "ref": "refs/heads/main",
        "pullRequest": 2,
        "mergeCommit": merge,
        "mergedTree": previous["tree"],
        "acceptedReleaseCommit": entry["acceptedReleaseCommit"],
        "observedAt": entry["observedAt"],
    }
    expected_fields = (
        f"| Accepted release commit | `{entry['acceptedReleaseCommit']}` |",
        f"| Merge commit | `{merge}` |",
        f"| Integrated tree | `{previous['tree']}` |",
        f"| Integration time | {entry['observedAt']}, reported by GitHub for PR #2 |",
    )
    if (entry != evidence or parents != [foundation_commit, entry["acceptedReleaseCommit"]]
            or git(root, "rev-parse", parents[1] + "^{tree}").decode().strip() != previous["tree"]
            or not re.fullmatch(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z", entry["observedAt"])
            or any(line not in text for line in expected_fields)):
        raise PublicationError("The P11 entry-into-force observation differs from the integrated evidence.")
    datetime.fromisoformat(entry["observedAt"])


def check_edition_clearance(root, manifest, integrated, foundation):
    records = manifest["governance"]
    edition = manifest["editionVersion"]
    editor = foundation["ratification"]["ratifier"]
    baseline = manifest["baselineCommit"]
    editorial = read_json(file_from(root, records["editorialApproval"]))
    decision = editorial["decision"]
    check_day(decision["date"])
    previous = {
        "edition": integrated["editionVersion"], "commit": baseline,
        "tree": git(root, "rev-parse", baseline + "^{tree}").decode().strip(),
    }
    expected_decision = {"editor": editor, "result": "approved", "date": decision["date"],
                         "precision": "day", "scope": "reviewed-editorial-tree"}
    if (editorial["schemaVersion"] != 1 or editorial["id"] != f"cb-editorial-approval-{edition}"
            or editorial["edition"] != edition or decision != expected_decision
            or editorial["previousAcceptedEdition"] != previous
            or not re.fullmatch(r"[a-f0-9]{40}", editorial["reviewedEditorialTree"])
            or editorial["rightsClearance"] != records["rightsClearance"]):
        raise PublicationError("The editorial approval must identify the exact reviewed edition and tree.")
    check_entry_observation(root, previous, integrated["baselineCommit"], editorial["entryIntoForce"])
    current_readme = file_from(root, "README.md").read_text(encoding="utf-8-sig")
    reviewed_readme = replace_region(current_readme, HEADER, publication_header(integrated))
    if (editorial["reviewedReadmeSha256"] != text_sha256(reviewed_readme)
            or editorial["biographicalSource"] != {
                "source": "README.md", "anchor": "development-2018-2019",
                "provenance": "author-supplied", "independentlyVerified": False,
            }):
        raise PublicationError("The approved editorial text or biographical provenance changed.")

    clearance = read_json(file_from(root, records["rightsClearance"]))
    inherited = integrated["governance"]["rightsClearance"]
    expected_rights = {
        "owner": editor, "result": "approved", "date": decision["date"], "precision": "day",
        "scope": "reviewed-editorial-content-and-inherited-materials",
        "additionalReproductionRights": False, "thirdPartyPermissionsIndependentlyVerified": False,
        "publicationAuthority": "separate",
    }
    if (clearance["schemaVersion"] != 1 or clearance["id"] != f"cb-edition-rights-{edition}"
            or clearance["edition"] != edition or clearance["decision"] != expected_rights
            or clearance["basis"] != {"edition": previous["edition"], "commit": baseline, "path": inherited}
            or clearance["editorialApproval"] != records["editorialApproval"]
            or clearance["reviewedEditorialTree"] != editorial["reviewedEditorialTree"]):
        raise PublicationError("The edition rights clearance must preserve the inherited scope and its limitations.")
    prior_documents = integrated["documents"]
    if (manifest["documents"] != [{**doc, "documentVersion": edition} for doc in prior_documents]
            or clearance["documentIds"] != [doc["documentId"] for doc in prior_documents]):
        raise PublicationError("The documentary scope differs from the owner-cleared edition.")
    readme = {"source": "README.md", "sha256": text_sha256(current_readme)}
    if clearance["authoredMaterial"] != readme:
        raise PublicationError("The authored material differs from the edition rights clearance.")
    prior_rights = normalized_text(git(root, "show", f"{baseline}:RIGHTS.md"))
    if not (root / "RIGHTS.md").read_text(encoding="utf-8-sig").startswith(prior_rights):
        raise PublicationError("The established rights notices must be preserved.")
    required = EDITION_METADATA | {
        "README.md", "publication/scripts/projection.py", "publication/content/news.json",
        "publication/overrides/recommendations/approved.json", INTEGRATION_OBSERVATION,
        records["amendment"], inherited, records["rightsClearance"],
    }
    check_bindings(editorial["fileSha256"], required, lambda name: hash_text(file_from(root, name)))



def check_continuation_023(root, manifest, integrated, foundation):
    """Check the expressly approved 0.2.3 continuation of the P11 model."""
    pin = CONTINUATION_023
    edition = "0.2.3"
    baseline = pin["previousCommit"]
    records = manifest["governance"]
    previous = {"edition": "0.2.2", "commit": baseline, "tree": pin["previousTree"]}

    def historical(name):
        return normalized_text(git(root, "show", f"{baseline}:{name}"))

    prior = json.loads(historical("publication/manifest.json"))
    if (prior["editionVersion"] != previous["edition"]
            or prior["baselineCommit"] != manifest["baselineCommit"]
            or git(root, "rev-parse", baseline + "^{tree}").decode().strip() != previous["tree"]
            or git(root, "show", "-s", "--format=%P", baseline).decode().split()[0] != manifest["baselineCommit"]):
        raise PublicationError("The previous accepted edition differs from the 0.2.2 integration.")
    prior_editorial, inherited = (prior["governance"][key] for key in ("editorialApproval", "rightsClearance"))
    for name in (prior_editorial, inherited):
        if hash_text(file_from(root, name)) != text_sha256(historical(name)):
            raise PublicationError("The previous accepted edition decision changed.")
    prior_approval = json.loads(historical(prior_editorial))
    check_bindings(prior_approval["fileSha256"], EDITION_METADATA | {inherited},
                   lambda name: text_sha256(historical(name)))
    p11_commit = manifest["baselineCommit"]
    p11_previous = {"edition": integrated["editionVersion"], "commit": p11_commit,
                    "tree": git(root, "rev-parse", p11_commit + "^{tree}").decode().strip()}
    editorial = read_json(file_from(root, records["editorialApproval"]))
    decision = editorial["decision"]
    check_day(decision["date"])
    editor = foundation["ratification"]["ratifier"]
    expected = {"editor": editor, "result": "approved", "date": pin["date"],
                "precision": "day", "scope": "reviewed-editorial-tree"}
    if (editorial["schemaVersion"] != 1 or editorial["id"] != f"cb-editorial-approval-{edition}"
            or editorial["edition"] != edition or decision != expected
            or editorial["previousAcceptedEdition"] != previous
            or editorial["reviewedEditorialTree"] != pin["reviewedTree"]
            or editorial["rightsClearance"] != records["rightsClearance"]):
        raise PublicationError("The editorial approval must identify the exact reviewed edition and tree.")
    check_entry_observation(root, p11_previous, integrated["baselineCommit"], editorial["entryIntoForce"])
    # The only candidate-to-cleared editorial changes are the two status fields
    # and their generated README header. Verify the original reviewed content.
    candidate = json.loads(json.dumps(manifest))
    candidate["documents"][0].update(rightsStatus="pending-publication-approval",
                                     publicationStatus="pending-publication-approval")
    if manifest["documents"] != [{**doc, "documentVersion": edition} for doc in prior["documents"]]:
        raise PublicationError("The documentary scope differs from the owner-cleared edition.")
    if hashlib.sha256(canonical(candidate)).hexdigest() != pin["candidateManifestSha256"]:
        raise PublicationError("The approved candidate manifest changed.")
    current_readme = file_from(root, "README.md").read_text(encoding="utf-8-sig")
    reviewed_readme = replace_region(current_readme, HEADER, publication_header(candidate))
    if (editorial["reviewedReadmeSha256"] != pin["readmeSha256"]
            or text_sha256(reviewed_readme) != pin["readmeSha256"]
            or editorial["biographicalSource"] != prior_approval["biographicalSource"]):
        raise PublicationError("The approved editorial text or biographical provenance changed.")
    if (hash_text(file_from(root, manifest["map"])) != pin["mapSha256"]
            or hash_text(file_from(root, "publication/overrides/recommendations/context-mapping.json")) != pin["contextMappingSha256"]):
        raise PublicationError("The approved candidate map or context mapping changed.")
    clearance = read_json(file_from(root, records["rightsClearance"]))
    expected_rights = {"owner": editor, "result": "approved", "date": pin["date"],
                       "precision": "day", "scope": "reviewed-editorial-content-and-inherited-materials",
                       "additionalReproductionRights": False,
                       "thirdPartyPermissionsIndependentlyVerified": False, "publicationAuthority": "separate"}
    check_day(clearance["decision"]["date"])
    if (clearance["schemaVersion"] != 1 or clearance["id"] != f"cb-edition-rights-{edition}"
            or clearance["edition"] != edition or clearance["decision"] != expected_rights
            or clearance["basis"] != {"edition": previous["edition"], "commit": baseline, "path": inherited}
            or clearance["editorialApproval"] != records["editorialApproval"]
            or clearance["reviewedEditorialTree"] != pin["reviewedTree"]
            or clearance["documentIds"] != [doc["documentId"] for doc in prior["documents"]]):
        raise PublicationError("The edition rights clearance must preserve the inherited scope and its limitations.")
    if clearance["authoredMaterial"] != {"source": "README.md", "sha256": text_sha256(current_readme)}:
        raise PublicationError("The authored material differs from the edition rights clearance.")
    original = quotation_sha256(normalized_text(git(root, "show", f"{p11_commit}:README.md")))
    previous_quote = quotation_sha256(historical("README.md"))
    current_quote = quotation_sha256(current_readme)
    if (previous_quote != original or clearance["quotationTransition"] != {
            "source": "README.md", "anchor": "hel-symbol", "previousSha256": previous_quote,
            "sha256": current_quote, "scope": "attributed-contextual-translation-only"}):
        raise PublicationError("The attributed Hel quotation differs from the separately cleared transition.")
    if not (root / "RIGHTS.md").read_text(encoding="utf-8-sig").startswith(historical("RIGHTS.md")):
        raise PublicationError("The established rights notices must be preserved.")
    required = EDITION_METADATA | {
        "README.md", manifest["map"], "publication/scripts/projection.py",
        "publication/content/news.json", "publication/overrides/recommendations/approved.json",
        "publication/overrides/recommendations/context-mapping.json", INTEGRATION_OBSERVATION,
        records["amendment"], prior_editorial, inherited, integrated["governance"]["rightsClearance"],
        records["rightsClearance"], "publication/scripts/governance.py",
        "publication/scripts/managed_readme.py",
    }
    check_bindings(editorial["fileSha256"], required, lambda name: hash_text(file_from(root, name)))


def require_ratification(root: Path, manifest):
    sources = read_json(root / "governance/SOURCES.json")
    if "editorialApproval" not in manifest["governance"]:
        foundation = check_candidate(root, sources, manifest["baselineCommit"])
        check_amendment(root, manifest, foundation)
        return
    baseline = manifest["baselineCommit"]
    integrated = json.loads(git(root, "show", f"{baseline}:publication/manifest.json"))
    if (integrated["editionVersion"] != "0.2.1"
            or manifest["governance"]["amendment"] != integrated["governance"]["amendment"]
            or manifest["pagesPreview"]["status"] != "suspended"):
        raise PublicationError("This edition requires the integrated repository-first publishing model.")
    foundation = check_candidate(root, sources, integrated["baselineCommit"])
    if manifest["editionVersion"] == "0.2.3":
        # The historical P11 material (including its original quote) remains
        # bound; the separately approved live quotation is checked below.
        check_amendment(root, integrated, foundation, integrated_commit=baseline, historical_quote=True)
        check_continuation_023(root, manifest, integrated, foundation)
    else:
        check_amendment(root, integrated, foundation, integrated_commit=baseline)
        check_edition_clearance(root, manifest, integrated, foundation)


def verify_governance(root: Path, manifest):
    sources = read_json(root / "governance/SOURCES.json")
    dependencies = read_json(root / "manifest/dependencies.json")
    if sources["schemaVersion"] != 1 or dependencies["schema_version"] != 1 or dependencies["source_registry"] != "governance/SOURCES.json":
        raise PublicationError("Unsupported governance source or dependency registry.")
    refs = {entry["source_key"]: entry for entry in dependencies["dependencies"]}
    if set(refs) != {"constitution", "licensingPolicy", "publisher"} or len(refs) != len(dependencies["dependencies"]):
        raise PublicationError("Each canonical dependency requires one unambiguous registration.")
    if any(sources["publisher"][key] != manifest["pipeline"][other]
           for key, other in (("revision", "commit"), ("repository", "repository"))):
        raise PublicationError("Governance and publication manifests disagree on the journal template.")
    for key in ("constitution", "licensingPolicy"):
        source, entry = sources[key], refs[key]
        if entry["path"] != source["gitlink"] or entry["kind"] != "gitlink":
            raise PublicationError(f"Conflicting path for {key}.")
        checkout = check_pin(root, key, source)
        if key == "constitution":
            norm = source["normativePath"].removeprefix(source["gitlink"] + "/")
            if source["normativeLocale"] != "ru" or norm != "locales/ru/CONSTITUTION_CODE.md":
                raise PublicationError("The universal corpus uses the pinned Russian normative edition.")
            check_blob(checkout, norm, source["normativeSha256"])
            nested = dependencies["indirect_references"][0]
            if (nested["path"], nested["parent_source_key"]) != (".code-constitution/.licensing-policy", "constitution"):
                raise PublicationError("Invalid inherited licensing policy reference.")
            mode, kind, revision, path = git(checkout, "ls-tree", "HEAD", "--", ".licensing-policy").decode().split()
            if (mode, kind, revision, path) != ("160000", "commit", nested["revision"], ".licensing-policy"):
                raise PublicationError("The referenced upstream policy gitlink has drifted.")
        else:
            check_blob(checkout, source["policyPath"].removeprefix(source["gitlink"] + "/"), source["policySha256"])
            if git(checkout, "show", "HEAD:POLICY_VERSION").decode().strip() != source["version"]:
                raise PublicationError("The pinned licensing policy version differs from its registry.")

    require_ratification(root, manifest)
    overrides = (root / "governance/OVERRIDES.md").read_text(encoding="utf-8")
    ids = re.findall(r"(?m)^\| (CB-PUB-\d{3}) \|", overrides)
    rules = read_json(root / "manifest/rule-checks.json")
    if rules["schemaVersion"] != "1.0.0" or len(ids) != len(set(ids)) or ids != [rule["ruleId"] for rule in rules["rules"]]:
        raise PublicationError("The inheritance register and its rule-to-check map disagree.")
    for rule in rules["rules"]:
        for invariant in rule["invariants"]:
            if invariant["mechanism"] == "automated" and invariant["command"] and invariant["evidence"]:
                break
        else:
            raise PublicationError(f"{rule['ruleId']} has no reproducible automated check.")
    return len(ids)
