"""Validate and render the public projection of confirmed publications."""
from __future__ import annotations

from datetime import date
from html import escape
import re
from urllib.parse import urlsplit

from publication_state import NEWS, PublicationError, read_json
from projection import escape_label

PLATFORMS = {
    "linkedin": "LinkedIn",
    "telegram": "Telegram",
    "facebook": "Facebook",
}
PLATFORM_LABEL = re.compile(r"\[(?:LinkedIn|Telegram|Facebook)\]\(https://[^()\s]+\)")
IDENTITIES = {"Sam Starling", "Zhovten Games", "IRONCREED"}
IDENTIFIER = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\Z")
LANGUAGE = re.compile(r"[a-z]{2,3}(?:-[A-Za-z0-9]{2,8})*\Z")
PERMALINKS = {
    "linkedin": (
        ("www.linkedin.com", r"/(?:feed/update/urn:li:(?:activity|ugcPost|share):\d+|posts/[\w%-]+|pulse/[\w%-]+)/?"),
        ("linkedin.com", r"/(?:feed/update/urn:li:(?:activity|ugcPost|share):\d+|posts/[\w%-]+|pulse/[\w%-]+)/?"),
        ("lnkd.in", r"/p/[\w-]+/?"),
    ),
    "telegram": (("t.me", r"/(?!c/|s/)[A-Za-z][A-Za-z0-9_]{3,}/[1-9]\d*/?"),),
    "facebook": (
        ("www.facebook.com", r"/(?:share/(?:p|r|v)/[A-Za-z0-9_-]+|[\w.]+/(?:posts|videos|reels?)/[\w-]+|reel/\d+)/?"),
        ("facebook.com", r"/(?:share/(?:p|r|v)/[A-Za-z0-9_-]+|[\w.]+/(?:posts|videos|reels?)/[\w-]+|reel/\d+)/?"),
    ),
}


def permalink(url, platform):
    if not isinstance(platform, str) or platform not in PLATFORMS:
        raise PublicationError("Chronicle instances need a registered platform.")
    if not isinstance(url, str) or not url.isascii() or re.search(r"[\s<>\\()\x00-\x1f]", url):
        raise PublicationError("Publication links must be literal public HTTPS permalinks.")
    parsed = urlsplit(url)
    for host, path in PERMALINKS.get(platform, ()):
        if (parsed.scheme == "https" and parsed.netloc == host and re.fullmatch(path, parsed.path)
                and not parsed.query and not parsed.fragment):
            return host.removeprefix("www.") + parsed.path.rstrip("/")
    raise PublicationError(f"Expected a specific public {PLATFORMS.get(platform, platform)} publication link.")


def calendar_date(value):
    if not isinstance(value, str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", value, flags=re.ASCII):
        raise PublicationError("Publication Chronicle needs a factual YYYY-MM-DD publication date.")
    try:
        return date.fromisoformat(value)
    except ValueError as exc:
        raise PublicationError(f"Invalid publication calendar date {value}.") from exc


def identifier(value):
    return isinstance(value, str) and bool(IDENTIFIER.fullmatch(value))


def text_label(value):
    return (isinstance(value, str) and 0 < len(value) <= 240 and value == value.strip()
            and value.isprintable() and not re.search(r"(?:https?://|mailto:|\b[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}\b)", value))


def validate_news(snapshot, contexts):
    if (not isinstance(snapshot, dict) or set(snapshot) != {"schemaVersion", "entries"} or type(snapshot["schemaVersion"]) is not int
            or snapshot["schemaVersion"] != 1 or not isinstance(snapshot["entries"], list)):
        raise PublicationError("Invalid Publication Chronicle snapshot schema.")
    entry_keys = {"id", "publishedAt", "title", "language", "category", "publishingIdentity",
                  "publicationStatus", "publicProjection", "links"}
    link_keys = {"id", "platform", "publishedAt", "url"}
    entries, instances, addresses = set(), set(), set()
    for entry in snapshot["entries"]:
        if not isinstance(entry, dict) or set(entry) not in (entry_keys, entry_keys | {"careerContextIds"}):
            raise PublicationError("A Chronicle entry has missing or extra fields.")
        entry_id = entry["id"]
        if not identifier(entry_id) or entry_id in entries:
            raise PublicationError("Publication Chronicle canonical IDs must be stable and unique.")
        entries.add(entry_id)
        if entry["publicationStatus"] != "published" or entry["publicProjection"] != "approved":
            raise PublicationError("The public Chronicle snapshot accepts only confirmed, cleared publications.")
        when = calendar_date(entry["publishedAt"])
        wanted = entry.get("careerContextIds", [])
        if (not text_label(entry["title"]) or not isinstance(entry["language"], str)
                or not LANGUAGE.fullmatch(entry["language"]) or not identifier(entry["category"])
                or not isinstance(entry["publishingIdentity"], str) or entry["publishingIdentity"] not in IDENTITIES
                or not isinstance(wanted, list)
                or not all(isinstance(key, str) for key in wanted) or len(wanted) != len(set(wanted))
                or not set(wanted) <= set(contexts)):
            raise PublicationError(f"Invalid title, language, identity or career context for {entry_id}.")
        if not isinstance(entry["links"], list) or not entry["links"]:
            raise PublicationError(f"The published record {entry_id} needs a confirmed platform instance.")
        dates = []
        for item in entry["links"]:
            if not isinstance(item, dict) or set(item) != link_keys or not identifier(item["id"]):
                raise PublicationError(f"Invalid platform instance for {entry_id}.")
            address = permalink(item["url"], item["platform"])
            if item["id"] in instances or address in addresses:
                raise PublicationError("A platform instance may belong to only one Chronicle entry.")
            instances.add(item["id"])
            addresses.add(address)
            dates.append(calendar_date(item["publishedAt"]))
        if when != min(dates):
            raise PublicationError(f"The first publication date differs from the registered instances for {entry_id}.")
    return snapshot


def load_news(manifest):
    return validate_news(read_json(NEWS), manifest["contextIds"])


def latest(snapshot):
    ordered = sorted(snapshot["entries"], key=lambda entry: (-calendar_date(entry["publishedAt"]).toordinal(), entry["id"]))
    return ordered[:20]


def inline(value):
    # Data remains text even inside GitHub HTML disclosures and Pandoc Markdown.
    return escape_label(escape(value, quote=False)).replace("!", r"\!").replace("$", r"\$").replace("~", r"\~")


def chronicle_lines(snapshot):
    order = {key: i for i, key in enumerate(PLATFORMS)}
    for entry in latest(snapshot):
        instances = sorted(entry["links"], key=lambda item: (order[item["platform"]], item["publishedAt"], item["id"]))
        links = " · ".join(f"[{PLATFORMS[item['platform']]}]({item['url']})" for item in instances)
        yield f"- {entry['publishedAt']} — {inline(entry['title'])} — {links}"


def journal_platform_labels(line):
    # A row still wraps normally. The clickable English platform name moves as one word.
    return PLATFORM_LABEL.sub(lambda match: r"`\mbox{`{=latex}" + match[0] + r"`}`{=latex}", line)
