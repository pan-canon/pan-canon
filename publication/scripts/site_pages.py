"""Static, script-free PDF viewers from a verified release."""
from __future__ import annotations

from html import escape
from pathlib import Path, PurePosixPath
from shutil import copyfile
from urllib.parse import urlsplit
from xml.etree import ElementTree as ET

from publication_state import ROOT, RELEASE, file_from, write_json


def page_path(doc):
    pdf = PurePosixPath(doc["publicPath"])
    return str(pdf.with_name("index.html") if doc["documentType"] == "main" else pdf.with_suffix(".html"))


def viewer(doc, manifest, alternates):
    address = manifest["siteUrl"]
    prefix = urlsplit(address).path
    url = address + page_path(doc).removesuffix("index.html")
    title = manifest["siteTitle"] if doc["documentType"] == "main" else f"{doc['title']} | {manifest['title']}"
    heading = manifest["title"] if doc["documentType"] == "main" else doc["title"]
    language = doc["locale"]
    description = doc.get("description", doc["sourceProvenance"])
    direct_pdf = prefix + doc["publicPath"]
    languages = "".join(
        f'\n  <link rel="alternate" hreflang="{escape(key)}" href="{escape(href)}">'
        for key, href in alternates.items()
    )
    labels = {
        "en": ("Open PDF", "Download PDF", "View PDF"),
        "ru": ("Открыть PDF", "Скачать PDF", "Просмотреть PDF"),
        "uk": ("Відкрити PDF", "Завантажити PDF", "Переглянути PDF"),
        "be": ("Адкрыць PDF", "Спампаваць PDF", "Праглядзець PDF"),
    }
    opened, download, fallback = labels.get(language, labels["en"])
    image = address + "assets/social-card.png"
    archives = ""
    if doc["documentType"] != "main":
        archives = f'<a href="{escape(prefix + doc["routeLocale"] + "/")}">BERUF</a>'
    return f"""<!doctype html>
<html lang="{escape(language)}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{escape(title)}</title>
  <meta name="description" content="{escape(description)}">
  <meta name="keywords" content="{escape(', '.join(manifest['keywords']))}">
  <link rel="canonical" href="{escape(url)}">{languages}
  <link rel="icon" href="{escape(prefix)}favicon.ico">
  <link rel="stylesheet" href="{escape(prefix)}assets/viewer.css">
  <meta property="og:type" content="website">
  <meta property="og:title" content="{escape(title)}">
  <meta property="og:description" content="{escape(description)}">
  <meta property="og:url" content="{escape(url)}">
  <meta property="og:image" content="{escape(image)}">
  <meta property="og:image:alt" content="Canon Beruf · Oksana Dubinetska as Hel">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{escape(title)}">
  <meta name="twitter:description" content="{escape(description)}">
  <meta name="twitter:image" content="{escape(image)}">
</head>
<body>
  <main>
    <header>
      <div>
        <h1>{escape(heading)}</h1>
        <p>{escape(description)}</p>
      </div>
      <nav aria-label="PDF">
        {archives}
        <a href="{escape(direct_pdf)}" target="_blank" rel="noopener">{opened}</a>
        <a href="{escape(direct_pdf)}" download>{download}</a>
      </nav>
    </header>
    <object data="{escape(direct_pdf)}" type="application/pdf" aria-label="{escape(doc['title'])}">
      <p><a href="{escape(direct_pdf)}">{fallback}</a></p>
    </object>
  </main>
</body>
</html>"""


def generate_site(target, manifest, documents, index, agreement, release=RELEASE):
    address = manifest["siteUrl"]
    routes = {
        doc["locale"]: address + page_path(doc).removesuffix("index.html")
        for doc in documents if doc["documentType"] == "main"
    }
    alternates = routes if len(routes) > 1 else {}
    public_rows = []
    sitemap = ET.Element("urlset", xmlns="http://www.sitemaps.org/schemas/sitemap/0.9")
    for doc, output in zip(documents, index["documents"], strict=True):
        page = file_from(target, page_path(doc))
        page.parent.mkdir(parents=True, exist_ok=True)
        pdf = file_from(target, doc["publicPath"])
        copyfile(file_from(release, doc["publicPath"]), pdf)
        main = doc["documentType"] == "main"
        page.write_text(viewer(doc, manifest, alternates if main else {}), encoding="utf-8")
        if main and doc["locale"] == manifest["defaultLocale"]:
            (target / "index.html").write_text(viewer(doc, manifest, alternates), encoding="utf-8")
        location = ET.SubElement(sitemap, "url")
        ET.SubElement(location, "loc").text = address + page_path(doc).removesuffix("index.html")
        ET.SubElement(location, "lastmod").text = agreement["acceptedAt"][:10]
        row = {key: doc[key] for key in ("documentId", "documentType", "title", "locale", "careerContextIds",
                                       "historicalPeriod", "documentVersion", "sourceProvenance", "publicPath")}
        row.update(publicationStatus="published", acceptanceStatus="PASS", rightsStatus="approved",
                   sha256=output["sha256"], acceptedAt=agreement["acceptedAt"])
        public_rows.append(row)
    ET.indent(sitemap)
    ET.ElementTree(sitemap).write(target / "sitemap.xml", encoding="utf-8", xml_declaration=True)
    (target / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {address}sitemap.xml\n", encoding="utf-8")
    (target / ".nojekyll").touch()
    assets = target / "assets"
    assets.mkdir()
    for origin, dest in (
        (manifest["brand"]["favicon"], target / "favicon.ico"),
        (manifest["brand"]["socialImage"], assets / "social-card.png"),
        ("site/assets/viewer.css", assets / "viewer.css"),
    ):
        copyfile(file_from(ROOT, origin), dest)
    write_json(target / "manifest.json", {"schemaVersion": 1, "documents": public_rows})
