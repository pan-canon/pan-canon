"""Render the canonical README and approved documentary sources using ZG."""
from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
from datetime import datetime
from pathlib import Path

from managed_readme import LANGUAGES, project_journal_readme
from publication_state import ROOT, PublicationError, document_url, file_from, tool_environment, validate_public_text
from projection import parse_readme, publish_readme
from recommendations import recommendation_article

TYPOGRAPHY = ROOT / "publication/overrides/typography/canon-beruf.tex"
UPSTREAM_BUILDER = "utilities/journal-builder/builder.ps1"
INLINE_PATH_FILTER = "utilities/journal-builder/filters/zg-breakable-inline-paths.lua"


def execute(args, cwd, *, capture=False, source_epoch=None, tex_search=()):
    env = tool_environment()
    if source_epoch is not None:
        env["SOURCE_DATE_EPOCH"] = str(source_epoch)
        env["FORCE_SOURCE_DATE"] = "1"
    if tex_search:
        # The pinned builder prefixes Windows separators to TEXINPUTS.
        # Supply a native search tail to TeX Live without modifying upstream.
        env["TEXINPUTS"] = os.pathsep.join(("", *map(str, tex_search), env.get("TEXINPUTS", "")))
    executable = shutil.which(str(args[0])) or str(args[0])
    result = subprocess.run(
        [executable, *(str(item) for item in args[1:])], cwd=cwd, env=env,
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT, encoding="utf-8", errors="replace",
    )
    if result.returncode:
        lines = result.stdout.rstrip().splitlines()
        message = "\n".join(lines[-36:])
        raise PublicationError(f"{Path(args[0]).name} failed (exit {result.returncode}).\n{message}")
    if not capture and result.stdout.strip():
        print(result.stdout.strip())
    return result.stdout.strip()


def find_pipeline(explicit, expected):
    candidates = [
        ROOT.parent / "zg-journal-template",
        ROOT.parent / "ZG Journal Template",
        ROOT.parent.parent / "Gamedev/Zhovten Games/zg-journal-template",
    ]
    configured = os.environ.get("ZG_JOURNAL_TEMPLATE")
    root = Path(explicit or configured).expanduser().resolve() if explicit or configured else next(
        (candidate for candidate in candidates if (candidate / "ZGJournalArticle_2026.cls").is_file()), None)
    if root is None or not (root / "ZGJournalArticle_2026.cls").is_file():
        raise PublicationError("ZG Journal Template was not found. Supply -PipelinePath or set ZG_JOURNAL_TEMPLATE.")
    if execute(["git", "rev-parse", "HEAD"], root, capture=True) != expected["commit"]:
        raise PublicationError(f"ZG Journal Template must be checked out at {expected['commit']}.")
    if execute(["git", "status", "--porcelain", "--untracked-files=all"], root, capture=True):
        raise PublicationError("Use a clean checkout for the pinned ZG Journal Template.")
    for name in (
        expected["template"], "ZGCoreArticle_2026.cls", "ZGBrandLayer.sty", INLINE_PATH_FILTER, UPSTREAM_BUILDER,
        "template/Fonts/IBMPlex/IBMPlexMono-Regular.otf", "template/Fonts/Gentium/Gentium-Regular.ttf",
    ):
        if not (root / name).is_file():
            raise PublicationError(f"The pinned ZG Journal Template checkout lacks {name}.")
    return root


def validate_xelatex_version(version):
    # Distribution versions are independent. MiKTeX support is conditional on
    # the actual local build and review, not equivalent to TeX Live certification.
    texlive = re.search(r"\bTeX Live (\d{4})\b", version)
    miktex = re.search(r"\bMiKTeX-XeTeX\b.*\(MiKTeX (\d+)\.(\d+)\)", version)
    if texlive and int(texlive[1]) >= 2024:
        return
    if miktex and tuple(map(int, miktex.groups())) >= (25, 12):
        return
    raise PublicationError(
        f"Unsupported xelatex version: {version}. "
        "Minimum: TeX Live 2024 or MiKTeX 25.12 (local build validation required)."
    )


def tool_versions():
    minimum = {"pandoc": (3, 1), "xelatex": None, "inkscape": (1, 2),
               "pandoc-crossref": (0, 3, 16), "pwsh": (7, 4)}
    versions = {}
    for name, required in minimum.items():
        if not shutil.which(name):
            raise PublicationError(f"Missing dependency: {name}. Add the executable to PATH.")
        version_lines = execute([name, "-Version" if name == "pwsh" else "--version"], ROOT, capture=True).splitlines()
        if not version_lines:
            raise PublicationError(f"No version output from {name}.")
        version = version_lines[0]
        if name == "xelatex":
            validate_xelatex_version(version)
        else:
            match = re.search(r"(\d+)\.(\d+)(?:\.(\d+))?", version)
            actual = tuple(int(part or 0) for part in match.groups()) if match else ()
            if not match or actual[:len(required)] < required:
                raise PublicationError(f"Unsupported {name} version: {version}. Minimum: {'.'.join(map(str, required))}.")
        versions[name] = version
    return versions


def validate_readme(source, evidence_anchors=()):
    _, anchors, _ = parse_readme(source, evidence_anchors)
    return anchors


def pdf_body(source, doc, manifest, snapshot, documents, map_image, draft):
    if doc["documentType"] == "main":
        source = project_journal_readme(source, manifest, doc, documents, draft)
        related = [item["indexAnchor"] for item in documents
                   if item["routeLocale"] == doc["routeLocale"] and item["documentType"] != "main"]
        root, _, mermaid = parse_readme(source, related)
        return publish_readme(root, mermaid, manifest, map_image)

    if doc["documentType"] == "personal-recommendation":
        row = next(item for item in snapshot["recommendations"] if item["reviewId"] == doc["documentId"])
        return recommendation_article(doc, row, manifest["repositoryUrl"])
    return source


def render_map(manifest, working, map_format):
    filename = "beruf-map.pdf" if map_format == "vector" else "beruf-map.png"
    mapped = working / filename
    options = [] if map_format == "vector" else ["--export-width=3630", "--export-background=#ffffff"]
    execute(["inkscape", file_from(ROOT, manifest["map"]), "--export-area-page", f"--export-filename={mapped}", *options], ROOT)
    if not mapped.is_file() or mapped.stat().st_size == 0:
        raise PublicationError("Inkscape did not write the BERUF map.")
    return filename


def edition_line(doc, manifest, draft):
    line = f"`{doc['documentId']} · {doc['documentVersion']}`"
    if doc["documentType"] != "main":
        main = next(item for item in manifest["documents"]
                    if item["documentType"] == "main" and item["routeLocale"] == doc["routeLocale"])
        url = document_url(manifest, main, draft_from=doc if draft else None)
        line += f" · [BERUF · {LANGUAGES[main['locale']]} edition]({url})"
    return line


def front_page(doc, manifest, agreement):
    draft = agreement is None
    if doc["locale"] == "ru":
        disclosure = (
            "Документ подготовлен с помощью ChatGPT по запросу автора. Исходные сведения "
            "предоставлены автором либо получены из указанных источников. ChatGPT систематизировал "
            "и отредактировал материалы. Выпуск требует ручной вычитки, сверки источников "
            "и приёмки автором."
        )
        status = ("**DRAFT / NOT ACCEPTED**" if draft else
                  f"Результат ручной приёмки — **PASS**. Принял {agreement['acceptedBy']}. Дата {agreement['acceptedAt']}.")
    else:
        disclosure = (
            "ChatGPT helped assemble and edit this document at the author's request, using "
            "materials supplied by the author and the cited sources. Publication requires manual "
            "proofreading, source verification, and the author's acceptance."
        )
        status = ("**DRAFT / NOT ACCEPTED**" if draft else
                  f"Manual acceptance — **PASS**. Accepted by {agreement['acceptedBy']} on {agreement['acceptedAt']}.")
    page = [
        edition_line(doc, manifest, draft),
        status,
    ]
    if doc["documentType"] != "main":
        page.append(disclosure)
    if doc["documentType"] == "main":
        page.append('This document is a machine-readable, AI-assisted projection of my professional biography. For targeted reading, you may provide it to your AI assistant and ask questions about the experience, projects, publications or documentary evidence relevant to you. Please consult the linked original sources for verification.')
        page += ["\\clearpage", "\\tableofcontents", "\\clearpage"]
    return "\n\n".join(page) + "\n\n"


def yaml_scalar(value):
    """JSON-quoted strings and arrays are safe YAML 1.2 values."""
    return json.dumps(value, ensure_ascii=False)


def prepare_article(doc, manifest, snapshot, documents, agreement, working, map_image):
    """Produce inspectable native builder inputs without a second canonical text."""
    source = file_from(ROOT, doc["source"]).read_text(encoding="utf-8-sig")
    body = pdf_body(source, doc, manifest, snapshot, documents, map_image, agreement is None)
    validate_public_text(body, doc["documentId"])
    issue = working / doc["documentId"]
    issue.mkdir()
    for image in doc.get("images", []):
        destination = file_from(issue, image)
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(file_from(ROOT, image), destination)
    # The upstream builder runs XeLaTeX from its root. Its TEXINPUTS contains
    # IssueDir and BrandAssetsDir; the latter is the common staged asset root.
    shutil.copyfile(TYPOGRAPHY.parent / "xesoul.sty", issue / "xesoul.sty")
    header = TYPOGRAPHY.read_text(encoding="utf-8")
    language = {"ru": "russian", "uk": "ukrainian", "be": "belarusian"}.get(doc["locale"])
    if language:
        header += ("\n" + r"\AtEndPreamble{\setotherlanguage{" + language + "}}" + "\n" +
                   r"\AtBeginDocument{\selectlanguage{" + language + "}}" + "\n")
    metadata = {
        "lang": doc["locale"],
        "title": doc["title"],
        "shortertitle": manifest["title"],
        "author": manifest["author"],
        "subject": f"Canon Beruf | {doc['documentId']} | version {doc['documentVersion']}",
        "zg_abstract": doc["abstract"],
        "keywords": [*manifest["keywords"], f"version {doc['documentVersion']}"],
    }
    # A raw LaTeX block in YAML is the template's documented extension channel.
    # Avoid Markdown escaping of the TeX commands and preserve physical lines.
    lines = ["---", *(f"{key}: {yaml_scalar(value)}" for key, value in metadata.items()),
             "header-includes:", "  - |", "    ```{=latex}",
             *("    " + line for line in header.splitlines()), "    ```", "---", ""]
    (issue / "article.md").write_text("\n".join(lines) + "\n" + front_page(doc, manifest, agreement) + body,
                                      encoding="utf-8")
    authors = "zg_authors:\n  - name: " + yaml_scalar(manifest["author"]) + "\n"
    authors += "    affiliation: " + yaml_scalar(manifest["subtitle"].removeprefix(manifest["author"] + " — ")) + "\n"
    (issue / "authors.yml").write_text(authors, encoding="utf-8")
    return issue


def render_pdf(doc, manifest, snapshot, documents, agreement, pipeline, working, output, map_image):
    issue = prepare_article(doc, manifest, snapshot, documents, agreement, working, map_image)
    output.parent.mkdir(parents=True, exist_ok=True)
    print(f"Building {doc['documentId']} {doc['documentVersion']} via upstream journal-builder", flush=True)
    source_epoch = int(datetime.fromisoformat(agreement["acceptedAt"]).timestamp()) if agreement else None
    command = ["pwsh", "-NoLogo", "-NoProfile", "-NonInteractive", "-File", pipeline / UPSTREAM_BUILDER,
               "-InputMd", "article.md", "-IssueDir", issue, "-TemplateRoot", pipeline,
               "-BrandConfig", file_from(ROOT, manifest["brand"]["profile"]),
               "-BrandAssetsDir", working, "-AuthorsConfig", issue / "authors.yml",
               "-OutputName", doc["documentId"], "-KeepXeLaTeXLog"]
    tex_search = (issue, pipeline, pipeline / "template", working) if os.name != "nt" else ()
    execute(command, issue, source_epoch=source_epoch, tex_search=tex_search)
    engine_log = issue / (doc["documentId"] + ".log")
    unstable = "Label(s) may have changed. Rerun to get cross-references right."
    if unstable in engine_log.read_text(encoding="utf-8", errors="replace"):
        # A multipage contents list has a different page budget after it is populated.
        # Preserve the first run and reuse the builder with its existing auxiliary files.
        shutil.copyfile(issue / "build.log", issue / "build-before-convergence.log")
        shutil.copyfile(engine_log, issue / "xelatex-before-convergence.log")
        print("Re-running the journal-builder to stabilise contents and cross-references", flush=True)
        execute(command, issue, source_epoch=source_epoch, tex_search=tex_search)
        if unstable in engine_log.read_text(encoding="utf-8", errors="replace"):
            raise PublicationError(f"Cross-references did not converge for {doc['documentId']}.")
    generated = issue / (doc["documentId"] + ".pdf")
    if not generated.is_file() or generated.stat().st_size <= 5 or not generated.read_bytes().startswith(b"%PDF-"):
        raise PublicationError(f"Upstream builder did not generate a PDF: {generated}")
    shutil.copyfile(generated, output)
