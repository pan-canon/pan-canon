"""The BERUF README's structured HTML boundary and its journal projection."""
from __future__ import annotations

from dataclasses import dataclass, field
from html import unescape
from html.parser import HTMLParser
import posixpath
import re

from publication_state import PublicationError

HEADINGS = {"h2": "#", "h3": "##", "h4": "###"}
ELEMENTS = {*HEADINGS, "details", "summary", "p", "a", "span", "strong", "pre"}
VOID = {"br", "img"}
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})[ \t]*([^\n]*)")
NATIVE_LINK = re.compile(r"\]\(#([\w.-]+)\)")
RECOMMENDATIONS = "canon-beruf:recommendations"
LINE_BREAK = "\x1e"
TREE_BRANCH = re.compile(r"^([ │]*)(?:├|└)──")
TREE_SPACER = re.compile(r"^[ │]*$")
STACKSET_NAME = re.compile(r"^[A-Z][A-Z0-9-]+@[0-9]+$")
# Limits suggest editorial splits. TeX's breakable box owns actual page placement.
TREE_UNIT_ROWS = 24
TREE_COLUMNS = 52
SHORT_TREE_ROWS = 12
INDEPENDENT_TREE_SECTIONS = {
    "LINEAGE COLOR SYSTEM": {"STRUCTURAL IDS", "RULES", "OUTSIDE THE MAP"},
    "BERUF :: CONTENTS": {"SELECTED PROJECTS & ARTIFACTS"},
    "SCUBA SPACE": {"├── STATUS"},
    "STACK MODEL": {"EFFECTIVE STACK"},
    "STACKSET CREATION RULE": {"COMPOSITION OVER INHERITANCE"},
    "OVERRIDE RULES": {"NOTE", "EXAMPLE"},
    "C++ STATUS": {"FUTURE"},
}


@dataclass
class Element:
    tag: str
    attrs: dict = field(default_factory=dict)
    children: list = field(default_factory=list)


class ReadmeParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=False)
        self.root = Element("document")
        self.stack = [self.root]

    def handle_starttag(self, tag, attrs):
        if tag not in ELEMENTS | VOID:
            raise PublicationError(f"Unsupported README HTML element <{tag}> at line {self.getpos()[0]}.")
        node = Element(tag, dict(attrs))
        self.stack[-1].children.append(node)
        if tag not in VOID:
            self.stack.append(node)

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VOID:
            self.handle_endtag(tag)

    def handle_endtag(self, tag):
        if self.stack[-1].tag != tag:
            raise PublicationError(f"Mismatched README HTML closing tag </{tag}> at line {self.getpos()[0]}.")
        self.stack.pop()

    def handle_data(self, data):
        target = self.stack[-1].children
        if target and isinstance(target[-1], str):
            target[-1] += data
        else:
            target.append(data)

    def handle_entityref(self, name):
        self.handle_data(f"&{name};")

    def handle_charref(self, name):
        self.handle_data(f"&#{name};")

    def handle_comment(self, data):
        self.stack[-1].children.append(Element("comment", {"text": data.strip()}))

    def parse(self, source):
        fence = None
        for line in source.splitlines(keepends=True):
            match = FENCE.match(line)
            if fence:
                fence.children.append(line)
                if match and match[1][0] == fence.attrs["delimiter"][0] and len(match[1]) >= len(fence.attrs["delimiter"]) and not match[2].strip():
                    fence = None
            elif match and all(node.tag != "pre" for node in self.stack):
                fence = Element("fence", {"delimiter": match[1], "info": match[2].strip()}, [line])
                self.stack[-1].children.append(fence)
            else:
                self.feed(line)
        self.close()
        if fence or len(self.stack) != 1:
            raise PublicationError("Unclosed README HTML element or Markdown fence.")
        return self.root


def elements(node):
    yield node
    for child in node.children:
        if isinstance(child, Element):
            yield from elements(child)


def plain_text(node):
    return unescape("".join(child if isinstance(child, str) else plain_text(child)
                            for child in node.children))


def parse_readme(source, evidence_anchors=()):
    root = ReadmeParser().parse(source)
    nodes = list(elements(root))
    ids = [node.attrs["id"] for node in nodes if node.attrs.get("id")]
    if len(ids) != len(set(ids)):
        raise PublicationError("BERUF contains duplicate internal anchors.")
    refs = set(NATIVE_LINK.findall(source))
    refs.update(href[1:] for node in nodes if (href := node.attrs.get("href", "")).startswith("#"))
    unresolved = (refs | set(evidence_anchors)) - set(ids)
    if unresolved:
        raise PublicationError("Unresolved BERUF anchors: " + ", ".join(sorted(unresolved)))
    mermaid = [node for node in nodes if node.tag == "fence" and node.attrs["info"] == "mermaid"]
    markers = [node for node in nodes if node.tag == "comment" and node.attrs["text"] == RECOMMENDATIONS]
    if len(mermaid) != 1 or len(markers) != 1:
        raise PublicationError("BERUF requires one Mermaid block and one recommendations insertion point.")
    for item in nodes:
        if item.tag == "details" and any(mermaid[0] is child for child in item.children):
            blocks = [child for child in item.children if not isinstance(child, str) or child.strip()]
            if all(isinstance(child, Element) and child.tag in {"summary", "br", "fence"}
                   and (child.tag != "fence" or child is mermaid[0]) for child in blocks):
                return root, set(ids), item
    raise PublicationError("The Mermaid diagram must have its own GitHub disclosure.")


def escape_label(value):
    escaped = re.sub(r"([\\`*_{}\[\]#<>|])", r"\\\1", value)
    return re.sub(r"(?<![\w])@(?=[A-Za-z])", r"\\@", escaped)


def markdown_link(label, target):
    return f"[{escape_label(label)}](<{target}>)"


def latex_block(command):
    return "```{=latex}\n" + command + "\n```"


@dataclass
class TreeLine:
    visible: str = ""
    markdown: str = ""
    has_link: bool = False


def tree_lines(node):
    lines = [TreeLine()]
    for part in node.children:
        if isinstance(part, str):
            fragments = unescape(part).split("\n")
            for index, fragment in enumerate(fragments):
                if index:
                    lines.append(TreeLine())
                lines[-1].visible += fragment
                fixed = re.sub(r" {2,}|^ +", lambda match: "\u00a0" * len(match[0]), escape_label(fragment))
                lines[-1].markdown += fixed
        elif part.tag == "a" and part.attrs.get("href"):
            label = plain_text(part)
            if "\n" in label:
                raise PublicationError("Tree links must occupy one authored text line.")
            lines[-1].visible += label
            lines[-1].markdown += markdown_link(label, part.attrs["href"])
            lines[-1].has_link = True
        else:
            raise PublicationError(f"Unsupported <{part.tag}> inside a BERUF tree.")
    while lines and not lines[0].visible.strip():
        lines.pop(0)
    while lines and not lines[-1].visible.strip():
        lines.pop()
    return lines


def tree_rows(line):
    return max(1, (len(line.visible) + TREE_COLUMNS - 1) // TREE_COLUMNS)


def independent_sections(lines):
    if not lines:
        return []
    root = lines[0].visible.strip()
    headings = INDEPENDENT_TREE_SECTIONS.get(root, set())
    registry = bool(STACKSET_NAME.fullmatch(root))
    cuts = [0]
    for index, line in enumerate(lines[1:], 1):
        value = line.visible.rstrip()
        if value in headings or (registry and STACKSET_NAME.fullmatch(value)):
            cuts.append(index)
    cuts.append(len(lines))
    return [lines[a:b] for a, b in zip(cuts, cuts[1:])]


def related_boundaries(lines):
    """Keep a parent's first child, wrapped notes and short tails with their context."""
    related = set()
    meaningful = [i for i, line in enumerate(lines) if not TREE_SPACER.fullmatch(line.visible)]
    for left, right in zip(meaningful, meaningful[1:]):
        if right - left > 3:
            continue
        previous, following = lines[left].visible, lines[right].visible
        old_branch, new_branch = TREE_BRANCH.match(previous), TREE_BRANCH.match(following)
        old_indent = len(previous) - len(previous.lstrip(" │"))
        new_indent = len(following) - len(following.lstrip(" │"))
        child = old_branch and new_branch and new_indent > old_indent
        continuation = not new_branch and new_indent > 0 and (
            new_indent > old_indent if old_branch else old_indent > 0 and new_indent >= old_indent)
        if child or continuation or right == meaningful[-1]:
            related.update(range(left, right))
    return related


def tree_cut(lines, start, related):
    limit, rows = start, 0
    while limit < len(lines) and rows + tree_rows(lines[limit]) <= TREE_UNIT_ROWS:
        rows += tree_rows(lines[limit])
        limit += 1
    if limit == len(lines):
        return limit
    if limit == start:
        return start + 1
    # Prefer a shallow sibling after a genuine spacer. Keep the wrapping budget
    # approximate and leave real vertical breaking to the native box.
    candidates = []
    prior_depth = None
    used = 0
    for pos in range(start, limit + 1):
        branch = TREE_BRANCH.match(lines[pos].visible)
        if branch:
            depth = len(branch[1])
            if (pos > start and pos - 1 not in related and prior_depth is not None
                    and depth <= prior_depth and used >= TREE_UNIT_ROWS // 2):
                candidates.append((bool(TREE_SPACER.fullmatch(lines[pos - 1].visible)), -depth, used, pos))
            prior_depth = depth
        used += tree_rows(lines[pos])
    if candidates:
        return max(candidates)[-1]
    for pos in range(limit, start, -1):
        if pos - 1 not in related and TREE_BRANCH.match(lines[pos].visible):
            return pos
    return limit


def tree_units(lines):
    for section in independent_sections(lines):
        start, marker = 0, None
        related = related_boundaries(section)
        while start < len(section):
            end = tree_cut(section, start, related)
            tail = None
            if end < len(section):
                branch = TREE_BRANCH.match(section[end].visible)
                tail = branch[1] + "│" if branch else "│"
            yield section[start:end], marker, tail
            start, marker = end, tail


def tree_markdown(node):
    blocks = []
    for authored, before, after in tree_units(tree_lines(node)):
        lines = list(authored)
        while lines and not lines[0].visible.strip():
            lines.pop(0)
        while lines and not lines[-1].visible.strip():
            lines.pop()
        def continuation(text):
            return TreeLine(text, text.replace(" ", "\u00a0"))

        if before and (not lines or lines[0].visible.rstrip() != before):
            lines.insert(0, continuation(before))
        if after and (not lines or lines[-1].visible.rstrip() != after):
            lines.append(continuation(after))
        if any(line.has_link for line in lines):
            rows = [line.markdown or "\u00a0" for line in lines]
            # Keep edge-only continuation markers attached to a content row.
            # The native box can still split between ordinary interior rows.
            first = next(i for i, line in enumerate(lines) if not TREE_SPACER.fullmatch(line.visible))
            last = max(i for i, line in enumerate(lines) if not TREE_SPACER.fullmatch(line.visible))
            keep = related_boundaries(lines) | set(range(first)) | set(range(last, len(rows) - 1))
            for i in keep:
                rows[i] += r"`\vadjust{\penalty10000}`{=latex}"
            body = "\n".join("| " + row for row in rows)
            blocks.append("\n\n".join((latex_block(r"\begin{BerufTree}"), body, latex_block(r"\end{BerufTree}"))))
        elif lines:
            block = "```text\n" + "\n".join(line.visible for line in lines) + "\n```"
            rows = sum(tree_rows(line) for line in lines)
            if rows <= SHORT_TREE_ROWS:
                # Reserve space through the native breakable box. Longer material keeps its normal breaks.
                block = "\n\n".join((latex_block(rf"\begingroup\tcbset{{lines before break={rows + 1}}}"),
                                      block, latex_block(r"\endgroup")))
            blocks.append(block)
    return "\n\n" + "\n\n".join(blocks) + "\n\n"


def project_tables(markdown):
    """Project the registered two-column STACKSET table one bundle per row."""
    anchor = re.compile(r'^(\[\]\{#stackset-[^}]+\})(`[^`]+`)$')
    output = []
    fence = None
    for line in markdown.split("\n"):
        opener = FENCE.match(line)
        if opener:
            if not fence:
                fence = opener[1]
            elif opener[1].startswith(fence) and not opener[2].strip():
                fence = None
        if not fence and line.startswith("|") and line.rstrip().endswith("|"):
            cells = re.split(r"(?<!\\)\|", line.strip().strip("|"))
            if len(cells) == 2 and "[]{#stackset-" in cells[1]:
                bundles = cells[1].split(LINE_BREAK)
                for index, bundle in enumerate(bundles):
                    value = anchor.sub(r"\2\1", bundle.strip())
                    output.append(f"| {cells[0].strip() if not index else ''} | {value} |")
                continue
            output.append(line.replace(LINE_BREAK, "; "))
        else:
            output.append(line.replace(LINE_BREAK, "\n"))
    return "\n".join(output)


def publish_readme(root, mermaid_disclosure, manifest, doc, related, map_image, draft, recommendations):
    evidence = {}
    for item in related:
        url = (posixpath.relpath(item["publicPath"], start=posixpath.dirname(doc["publicPath"])) if draft
               else manifest["siteUrl"] + item["publicPath"])
        evidence.setdefault(item["indexAnchor"], []).append("- " + markdown_link(item.get("linkTitle", item["title"]), url))

    def render(node):
        if isinstance(node, str):
            # The class supplies its own heading rules. This operates on prose
            # text nodes only; fenced code and pseudo-graphics are separate nodes.
            return re.sub(r"(?m)^-{3,}[ \t]*$", "", node).replace(
                "the authored SVG map, the collapsed\nMermaid representation, explanatory notes",
                "the authored SVG map, explanatory notes").replace(
                "Principal professional and system headings remain\nvisible when the associated records are collapsed.",
                "The PDF edition presents the associated records in full.").replace(
                "The map uses a route-based topology.", "The map (@fig:beruf-map) uses a route-based topology.").replace(
                "WordPress/WooCommerce", r"WordPress\slash{}WooCommerce")
        if node is mermaid_disclosure:
            return "\n"
        if node.tag == "pre":
            return tree_markdown(node)
        if node.tag == "fence":
            return "".join(node.children)
        if node.tag == "comment":
            return recommendations if node.attrs["text"] == RECOMMENDATIONS else ""
        if node.tag in HEADINGS:
            anchor_id = node.attrs["id"]
            title = "Context Index" if anchor_id == "contents" else plain_text(node)
            start = (latex_block(r"\begin{landscape}" + "\n" + r"\thispagestyle{empty}") + "\n\n"
                     if anchor_id == "beruf-map" else "")
            return f"\n\n{start}{HEADINGS[node.tag]} {title} {{#{anchor_id}}}\n\n"
        if node.tag == "img":
            if manifest.get("map") and node.attrs.get("src", "").removeprefix("./") != manifest["map"]:
                raise PublicationError("The README and manifest disagree on the active BERUF map.")
            figure = f"![Chronology and institutional lineages of BERUF]({map_image}){{#fig:beruf-map width=100%}}"
            return "\n\n" + figure + "\n\n" + latex_block(r"\end{landscape}")
        if node.tag == "br":
            return LINE_BREAK
        contents = "".join(render(child) for child in node.children)
        if node.tag in {"a", "span"}:
            if node.attrs.get("id"):
                return f"[{contents}]{{#{node.attrs['id']}}}"
            return markdown_link(plain_text(node), node.attrs["href"])
        if node.tag == "strong":
            return "**" + contents + "**"
        return "\n\n" + contents + "\n\n"

    output, pending_links = [], []
    for child in root.children:
        if isinstance(child, Element) and child.tag in HEADINGS:
            output.extend(pending_links)
            pending_links = ["\n\n" + link + "\n" for link in evidence.pop(child.attrs["id"], [])]
        output.append(render(child))
    output.extend(pending_links)
    if evidence:
        raise PublicationError("Documentary evidence must attach to a top-level README heading.")
    return project_tables("".join(output))
