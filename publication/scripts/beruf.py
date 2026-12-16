"""Canon Beruf build, review and verification entry point."""
from __future__ import annotations

import argparse
import contextlib
import os
from pathlib import Path
import shutil
import sys
import tempfile
import zipfile

# Embedded/isolated Python may omit the entry script directory from sys.path.
# Resolve only the trusted, repository-local sibling modules.
sys.path.insert(0, str(Path(__file__).resolve().parent))

from publication_state import (
    ACCEPTANCES, APPROVED, ARTIFACT_INDEX, DRAFT, RELEASE, ROOT, PublicationError,
    acceptance_payload, canonical, digest, document_url, edition_inputs, edition_metadata, file_from, hash_file, load_acceptance,
    load_manifest, read_index, read_json, release_documents, replace_directory, utc_now,
    validate_public_text, verified_pdfs, write_json,
)
from chronicle import load_news
from governance import require_ratification, verify_governance
from managed_readme import readme_projection
from recommendations import import_snapshot, prepare_publication, recommendation_documents, validate_approved
from render import find_pipeline, render_map, render_pdf, tool_versions, validate_readme
from site_pages import generate_site


@contextlib.contextmanager
def exclusive_operation():
    lock = ROOT / ".beruf/operation.lock"
    lock.parent.mkdir(exist_ok=True)
    with lock.open("a+b") as stream:
        if stream.tell() == 0:
            stream.write(b"\0")
            stream.flush()
        stream.seek(0)
        try:
            if os.name == "nt":
                import msvcrt
                msvcrt.locking(stream.fileno(), msvcrt.LK_NBLCK, 1)
            else:
                import fcntl
                fcntl.flock(stream, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError:
            raise PublicationError("Another Canon Beruf operation has the build lock.") from None
        yield


def verify_sources(manifest):
    documents = manifest["documents"]
    validate_public_text(canonical(manifest).decode("utf-8"), "publication manifest")
    for doc in documents:
        source = file_from(ROOT, doc["source"]).read_text(encoding="utf-8-sig")
        validate_public_text(source, doc["source"])
        if manifest["pagesPreview"]["url"].removesuffix("/") in source:
            raise PublicationError(f"{doc['source']} links to the suspended Pages channel.")
        for image in doc.get("images", []):
            if not file_from(ROOT, image).is_file():
                raise PublicationError(f"Missing documentary media for {doc['documentId']}.")
        if doc["documentType"] == "main":
            anchors = [item["indexAnchor"] for item in documents
                       if item["documentType"] != "main" and item["routeLocale"] == doc["routeLocale"]]
            validate_readme(source, anchors)


def build(args, manifest, snapshot, news):
    current = edition_inputs(manifest)
    if load_news(manifest) != news or read_json(APPROVED) != snapshot:
        raise PublicationError("An approved snapshot changed during preparation. Retry the build.")
    draft = args.mode == "Draft"
    if draft:
        documents, record, target = manifest["documents"], None, DRAFT
        map_format = "raster" if args.raster_map else "vector"
    else:
        documents = release_documents(manifest)
        record = load_acceptance(manifest, documents, current)
        target, map_format = RELEASE, record["mapFormat"]
        if args.raster_map and map_format != "raster":
            raise PublicationError("The accepted draft used the vector map. Build and review a raster draft first.")
    pipeline = find_pipeline(args.pipeline, manifest["pipeline"])
    versions = tool_versions()
    if record and versions != record["toolVersions"]:
        raise PublicationError("Build tools differ from the accepted draft. Use the reviewed toolchain or review a fresh draft.")
    target.parent.mkdir(parents=True, exist_ok=True)
    evidence_root = ROOT / ".beruf/build-evidence"
    evidence_root.mkdir(parents=True, exist_ok=True)
    tmp = Path(tempfile.mkdtemp(dir=evidence_root, prefix="build-"))
    print(f"Build evidence: {tmp}", flush=True)
    try:
        stage = tmp / "edition"
        stage.mkdir()
        map_image = render_map(manifest, tmp, map_format)
        shutil.copyfile(file_from(ROOT, manifest["brand"]["logo"]), tmp / "hel.png")
        rows = []
        for doc in documents:
            output = file_from(stage, doc["publicPath"])
            render_pdf(doc, manifest, snapshot, documents, record, pipeline, tmp, output, map_image)
            row = {
                "documentId": doc["documentId"], "documentVersion": doc["documentVersion"],
                "publicPath": doc["publicPath"], "sha256": hash_file(output),
            }
            if not draft:
                row["publicUrl"] = document_url(manifest, doc)
            rows.append(row)
        index = {
            "schemaVersion": 1, "mode": args.mode, **edition_metadata(manifest), "inputs": current,
            "mapFormat": map_format, "toolVersions": versions, "documents": rows,
        }
        if record:
            index["acceptanceSha256"] = digest(record)
        verified_pdfs(stage, index, manifest, documents)
        readme_projection(ROOT / "README.md", news, manifest)
        # In addition to input hashing, detect a change to the external checkout during compilation.
        find_pipeline(pipeline, manifest["pipeline"])
        write_json(stage / ARTIFACT_INDEX, index)
        replace_directory(stage, target)
    except Exception:
        print(f"Build failed; evidence retained: {tmp}", file=sys.stderr, flush=True)
        raise
    print(f"{args.mode} edition prepared in {target.relative_to(ROOT)}.")


def acceptance_review(manifest):
    index = read_index(DRAFT, "Draft")
    payload = acceptance_payload(manifest, index)
    cleared = {row["documentId"] for row in payload["documents"]}
    return {
        "challenge": digest(payload),
        "documents": [str(file_from(DRAFT, doc["publicPath"]))
                      for doc in manifest["documents"] if doc["documentId"] in cleared],
    }


def record_acceptance(manifest, challenge):
    if os.environ.get("CI") or os.environ.get("GITHUB_ACTIONS") or sys.stdin.readline().rstrip("\r\n") != "PASS":
        raise PublicationError("Manual acceptance requires exact interactive PASS via Accept-Beruf.ps1.")
    index = read_index(DRAFT, "Draft")
    payload = acceptance_payload(manifest, index)
    if digest(payload) != challenge:
        raise PublicationError("Reviewed draft or source changed after the prompt. Review the current draft again.")
    write_json(ACCEPTANCES, {
        **payload, "result": "PASS", "acceptedBy": manifest["author"], "acceptedAt": utc_now(),
    })
    print(f"Recorded manual acceptance for {len(payload['documents'])} document(s).")


def verify(manifest, draft=False, site=False):
    if draft:
        index = read_index(DRAFT, "Draft")
        verified_pdfs(DRAFT, index, manifest, manifest["documents"])
        print(f"Verified the SHA-256 of all {len(index['documents'])} draft PDFs.")
        return
    documents = release_documents(manifest)
    agreement = load_acceptance(manifest, documents, edition_inputs(manifest))
    index = read_index(RELEASE, "Release")
    if (index.get("acceptanceSha256") != digest(agreement) or index["mapFormat"] != agreement["mapFormat"]
            or index["toolVersions"] != agreement["toolVersions"]):
        raise PublicationError("Release is bound to a different record of acceptance.")
    verified_pdfs(RELEASE, index, manifest, documents)
    if site:
        target = ROOT / "site/public"
        with tempfile.TemporaryDirectory(dir=target.parent) as tmp:
            stage = Path(tmp) / "site"
            stage.mkdir()
            preview = {**manifest, "siteUrl": manifest["pagesPreview"]["url"]}
            generate_site(stage, preview, documents, index, agreement)
            replace_directory(stage, target)
        print("Generated site/public for the verified release.")
    print(f"Verified the SHA-256 and manual acceptance of all {len(documents)} release PDFs.")


def command_line():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    build_cmd = commands.add_parser("build")
    build_cmd.add_argument("--mode", choices=("Draft", "Release"), required=True)
    build_cmd.add_argument("--pipeline")
    build_cmd.add_argument("--raster-map", action="store_true")
    commands.add_parser("review")
    record = commands.add_parser("_record-acceptance", help=argparse.SUPPRESS)
    record.add_argument("challenge")
    test = commands.add_parser("verify")
    mode = test.add_mutually_exclusive_group()
    mode.add_argument("--draft", action="store_true")
    mode.add_argument("--site", action="store_true")
    mode.add_argument("--sources", action="store_true")
    mode.add_argument("--governance", action="store_true")
    importer = commands.add_parser("recommendations")
    importer.add_argument("mode", choices=("Archive", "Api", "Offline", "PreparePublication"))
    importer.add_argument("--archive", type=Path)
    importer.add_argument("--recipient")
    importer.add_argument("--selection", type=Path)
    importer.add_argument("--snapshot", type=Path)
    return parser.parse_args()


def main():
    args = command_line()
    with exclusive_operation():
        manifest = load_manifest()
        if args.command != "recommendations" or args.mode == "Offline":
            snapshot = validate_approved(read_json(APPROVED), manifest["contextIds"])
        if args.command in {"build", "review", "_record-acceptance", "verify"}:
            news = load_news(manifest)
            manifest["documents"] = recommendation_documents(manifest, snapshot)
            if (args.command in {"review", "_record-acceptance"}
                or (args.command == "build" and args.mode == "Release")
                or (args.command == "verify" and not (args.sources or args.governance or args.draft))):
                require_ratification(ROOT, manifest)
            verify_sources(manifest)
            readme_projection(ROOT / "README.md", news, manifest, update=args.command == "build")
        if args.command == "review":
            print(canonical(acceptance_review(manifest)).decode("utf-8"))
        elif args.command == "build":
            build(args, manifest, snapshot, news)
        elif args.command == "_record-acceptance":
            record_acceptance(manifest, args.challenge)
        elif args.command == "verify":
            if args.sources:
                edition_inputs(manifest)
                print("Verified manifest, source assets, recommendation snapshot and internal BERUF links.")
                print("Publication Chronicle snapshot and generated README are current.")
            elif args.governance:
                checks = verify_governance(ROOT, manifest)
                print(f"Verified both gitlinks, P01–P18 and {checks} publishing rules.")
                print("Verified the preserved P10 corpus, P11 approval and rights continuity.")
                if "editorialApproval" in manifest["governance"]:
                    print("Verified the observed P11 integration, editorial approval and edition rights clearance.")
            else:
                verify(manifest, args.draft, args.site)
        elif args.mode == "Offline":
            print(f"Approved offline snapshot: {len(snapshot['recommendations'])} recommendations.")
        elif args.mode == "PreparePublication":
            if not args.selection:
                raise PublicationError("Provide -Selection to project explicitly cleared records.")
            prepare_publication(args.selection, args.snapshot)
        else:
            import_snapshot(args.mode, args.recipient, args.archive, os.environ.get("LINKEDIN_ACCESS_TOKEN"))


if __name__ == "__main__":
    try:
        main()
    except (PublicationError, OSError, ValueError, TypeError, KeyError, zipfile.BadZipFile) as error:
        print(f"Canon Beruf: {error}", file=sys.stderr)
        sys.exit(1)
