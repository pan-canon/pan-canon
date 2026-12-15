"""Verify the pinned Canon Beruf governance corpus and its adoption record."""
from __future__ import annotations

import hashlib
from datetime import datetime
import re
import subprocess
from pathlib import Path

from publication_state import PublicationError, file_from, hash_text, read_json, tool_environment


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


def check_candidate(root, sources):
    candidate = read_json(root / "governance/adoption-candidate.json")
    status = candidate["status"]
    locale = candidate["normativeLocale"]
    revision = candidate["candidateRevision"]
    if candidate["constitutionRevision"] != sources["constitution"]["revision"]:
        raise PublicationError("The adoption record must name the exact pinned universal source.")
    if status == "draft":
        if candidate["ratification"] is not None or candidate["effectiveAt"] is not None or locale not in {"en", "ru"}:
            raise PublicationError("A draft cannot assert ratification or an effective time.")
    elif status == "ratified":
        receipt = candidate["ratification"]
        if (locale != "en" or revision.endswith("-draft") or not isinstance(receipt, dict)
                or receipt.get("ratifier") != candidate["proposedRatifier"]
                or receipt.get("ratifier") != "Sam Starling" or receipt.get("decision") != "adopt"
                or receipt.get("quorum") != 1 or receipt.get("threshold") != 1 or receipt.get("weight") != 1
                or receipt.get("edition") != revision or receipt.get("actIds") != candidate["actIds"]
                or receipt.get("roles") != ["founder", "editor", "sole ratifier", "transition owner"]
                or not isinstance(receipt.get("basis"), str) or not receipt["basis"].strip()
                or not isinstance(receipt.get("decisionDate"), str)
                or receipt.get("recordedAt") != candidate["effectiveAt"]
                or receipt.get("publicationAuthority") != "separate"
                or candidate.get("transitionStatus") != "ratified"):
            raise PublicationError("Incomplete or inconsistent P10 ratification record.")
        try:
            stamp = datetime.fromisoformat(receipt["recordedAt"])
            if stamp.utcoffset() is None or stamp.date().isoformat() != receipt["decisionDate"]:
                raise ValueError("missing offset or decision date mismatch")
        except (TypeError, ValueError, KeyError) as exc:
            raise PublicationError("Invalid P10 attestation time.") from exc
    else:
        raise PublicationError("Unsupported adoption status.")

    registry = read_json(root / "governance/acts.json")
    if registry["schemaVersion"] != "1.1.0":
        raise PublicationError("Unexpected governance acts registry version.")
    entries = {}
    for act in registry["acts"]:
        act_id = act["id"]
        document = file_from(root, act["path"]).read_text(encoding="utf-8")
        if (not re.fullmatch(r"cb-[a-z-]+-\d{3}", act_id) or act_id in entries
                or act["status"] != status or act["language"] != locale or act["revision"] != revision
                or any(term not in document for term in (act_id, act["revision"], act["status"]))):
            raise PublicationError(f"Inconsistent local act: {act_id}.")
        entries[act_id] = act["path"]
    if set(entries) != set(candidate["actIds"]):
        raise PublicationError("Candidate and applicable acts disagree.")
    profile = file_from(root, entries["cb-profile-001"]).read_text(encoding="utf-8")
    if re.findall(r"(?m)^## (P\d{2})\.", profile) != [f"P{number:02d}" for number in range(1, 19)]:
        raise PublicationError("The founding profile must contain each P01–P18 field once in order.")

    required = {*entries.values(), "governance/acts.json", "governance/SOURCES.json",
                "governance/OVERRIDES.md", "manifest/dependencies.json", "manifest/rule-checks.json",
                "LICENSE", "LICENSE.md", "LICENSING-OVERRIDES.md", "RIGHTS.md"}
    if not required <= candidate["fileSha256"].keys():
        raise PublicationError("The candidate receipt does not bind every declared act and licensing source.")
    for name, expected in candidate["fileSha256"].items():
        if hash_text(file_from(root, name)) != expected:
            raise PublicationError(f"Candidate text changed since the recorded edition: {name}.")


def require_ratification(root: Path):
    sources = read_json(root / "governance/SOURCES.json")
    check_candidate(root, sources)
    if read_json(root / "governance/adoption-candidate.json")["status"] != "ratified":
        raise PublicationError("Publication requires the P10 ratification record.")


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

    check_candidate(root, sources)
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
