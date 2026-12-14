"""Turn raw Page HTML into a Scrubbed Page and its Visible Text.

Extractors must never see the Gold Labels, so scrubbing removes every form of
structured markup (JSON-LD, microdata, RDFa, meta/OpenGraph) and then checks
that nothing survived.
"""

import re

from bs4 import BeautifulSoup, Comment, NavigableString, Tag

# Elements whose content is never visible text, or which only carry metadata.
_REMOVED_TAGS = ("script", "style", "noscript", "template", "meta", "link", "head")

# Attributes that carry microdata or RDFa. `content` and `datetime` hold
# machine-readable values (e.g. itemprop="telephone" content="+34...").
_STRUCTURED_ATTRS = frozenset(
    {
        "itemscope", "itemtype", "itemprop", "itemid", "itemref",
        "vocab", "typeof", "property", "resource", "prefix", "about",
        "content", "datetime",
    }
)

# Elements that start a new line in Visible Text.
_BLOCK_TAGS = frozenset(
    {
        "address", "article", "aside", "blockquote", "dd", "div", "dl", "dt",
        "figcaption", "footer", "form", "h1", "h2", "h3", "h4", "h5", "h6",
        "header", "hr", "li", "main", "nav", "ol", "p", "pre", "section",
        "table", "tr", "ul",
    }
)
_CELL_TAGS = frozenset({"td", "th"})

# Marks a real line break. Newlines in the HTML source are only whitespace, as
# in a browser. A private-use character is used because it is not whitespace.
_BREAK = "\ue000"


class LeakError(Exception):
    """Structured markup survived scrubbing."""


def find_leaks(html: str) -> list[str]:
    """Describe every piece of structured markup present in `html`."""
    soup = BeautifulSoup(html, "lxml")
    leaks = [
        f"<script type={tag.get('type')}>"
        for tag in soup.find_all("script")
        if "ld+json" in str(tag.get("type", "")).lower()
    ]
    leaks += [f"<{tag.name}>" for tag in soup.find_all(["meta", "link"])]
    for tag in soup.find_all(True):
        leaks += [f"{name}= on <{tag.name}>" for name in tag.attrs if name in _STRUCTURED_ATTRS]
    return leaks


def scrub(html: str) -> str:
    """Return the Scrubbed Page: `html` with all structured markup removed.

    Raises LeakError if any structured markup is still present afterwards.
    """
    soup = BeautifulSoup(html, "lxml")
    for tag in soup.find_all(_REMOVED_TAGS):
        tag.decompose()
    for comment in soup.find_all(string=lambda s: isinstance(s, Comment)):
        comment.extract()
    for tag in soup.find_all(True):
        for name in [n for n in tag.attrs if n in _STRUCTURED_ATTRS]:
            del tag[name]

    scrubbed = str(soup)
    leaks = find_leaks(scrubbed)
    if leaks:
        raise LeakError(f"structured markup survived scrubbing: {leaks}")
    return scrubbed


def visible_text(scrubbed_html: str) -> str:
    """Return the Visible Text of a Scrubbed Page.

    Block elements become separate lines, table cells are separated by " | ",
    and inline elements stay on the same line, so "<b>93</b> 123 45 67" stays
    one phone number.
    """
    soup = BeautifulSoup(scrubbed_html, "lxml")
    for tag in soup.find_all(_REMOVED_TAGS):
        tag.decompose()
    for tag in soup.find_all(True):
        if not isinstance(tag, Tag):
            continue
        if tag.name == "br":
            tag.replace_with(NavigableString(_BREAK))
        elif tag.name in _BLOCK_TAGS:
            tag.insert_before(NavigableString(_BREAK))
            tag.insert_after(NavigableString(_BREAK))
        elif tag.name in _CELL_TAGS:
            tag.insert_after(NavigableString(" | "))

    lines = []
    for raw_line in soup.get_text().split(_BREAK):
        line = re.sub(r"\s+", " ", raw_line).strip(" |")
        if line:
            lines.append(line)
    return "\n".join(lines)
