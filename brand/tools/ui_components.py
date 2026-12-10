"""Render helpers for the public site: the one place page chrome is written.

Every text parameter below is HTML-ready (already escaped by the caller, or deliberately
carrying inline markup such as <code>); use `esc()` for plain strings. Hrefs are
document-relative: pass the page's depth `prefix` ("" at the root, "../" one level down).

Trails. A trail is the list of ancestors plus the current page, WITHOUT the root:
[("Docs", "docs"), ("Rules", "docs/rules"), ("Dashes", "docs/rules/dashes")]. Home is always
added as the root by `crumbs` and `breadcrumb_jsonld`, from the same list, so the DOM and the
structured data cannot disagree. A leading ("Home", "") entry is accepted and ignored. Pages with
no ancestor (home and the standalone B pages) pass an empty trail and get no breadcrumb.

Public API
    esc(text)
    page_href(prefix, slug)
    crumbs(trail, prefix)                         -> <nav class="crumbs"> or ""
    breadcrumb_jsonld(trail, origin)              -> BreadcrumbList dict
    page_head(variant, eyebrow, h1, lead, ...)    -> variant "home" | "page" | "article"
    heading(level, text, id=None)                 -> <hN>, with a "#" anchor when id is given
    section(id, eyebrow, title, body, level=2)    -> <section> with eyebrow? + heading
    faq(items) / faq_items(items) / faq_jsonld(items)  -> HTML and FAQPage from the same list
    specimen(marked_html, extra_class="")         -> prose specimen block (sans, page ground)
    specimen_pair(label, before, after, ...)      -> Input / Output pair, never inside <code>
    cta_row(primary, secondary=None)              -> .cta-row of one primary + one secondary .btn
    Link, Group, side_nav(...)                    -> the docs and locale sidebars
"""
import html as H
import re
from dataclasses import dataclass, field

ARROW = "→"
_ARROWS = "→⇨→➜➡"


def esc(text):
    return H.escape(str(text))


def page_href(prefix, slug):
    """Document-relative href for a page; trailing slash, root is "./" (or "../"), never empty."""
    slug = slug.strip("/")
    return f"{prefix}{slug}/" if slug else (prefix or "./")


# ── Breadcrumbs ──────────────────────────────────────────────────────────────────────────────


def _normalise_trail(trail):
    items = [(name, slug.strip("/")) for name, slug in trail]
    if items and items[0][1] == "" and items[0][0] == "Home":
        items = items[1:]
    return items


def crumbs(trail, prefix):
    """Home / ancestors / current page. The last trail item is the current page: plain text with
    aria-current="page". An empty trail yields no breadcrumb."""
    items = _normalise_trail(trail)
    if not items:
        return ""
    parts = [f'<a href="{page_href(prefix, "")}">Home</a>']
    for name, slug in items[:-1]:
        parts.append(f'<a href="{page_href(prefix, slug)}">{esc(name)}</a>')
    parts.append(f'<span aria-current="page">{esc(items[-1][0])}</span>')
    return f'<nav class="crumbs" aria-label="Breadcrumb">{" / ".join(parts)}</nav>'


def breadcrumb_jsonld(trail, origin):
    """BreadcrumbList for the same trail `crumbs` renders; {} for an empty trail."""
    items = _normalise_trail(trail)
    if not items:
        return {}
    named = [("Home", "")] + items
    return {
        "@type": "BreadcrumbList",
        "itemListElement": [
            {
                "@type": "ListItem",
                "position": i,
                "name": name,
                "item": f"{origin}/{slug + '/' if slug else ''}",
            }
            for i, (name, slug) in enumerate(named, 1)
        ],
    }


# ── Headings, page head, sections ───────────────────────────────────────────────────────────


def heading(level, text, id=None):
    if id is None:
        return f"<h{level}>{text}</h{level}>"
    return (
        f'<h{level} id="{id}">{text} '
        f'<a class="anchor" href="#{id}" aria-label="Link to this section">#</a></h{level}>'
    )


def page_head(variant, eyebrow, h1, lead, *, extra=""):
    """The top of a page.
    "home":    display H1, lead (A page; no eyebrow)
    "page":    eyebrow, H1, lead (B page, standalone); `extra` is markup placed after the lead
    "article": H1, doc-lead (C page, inside <article class="doc">); breadcrumbs, the updated line
              and the rest are the caller's, before and after
    """
    if variant == "article":
        lead_html = f'<p class="doc-lead">{lead}</p>' if lead else ""
        return f"<h1>{h1}</h1>{lead_html}{extra}"
    eyebrow_html = f'<p class="eyebrow">{eyebrow}</p>' if eyebrow else ""
    lead_html = f'<p class="lead">{lead}</p>' if lead else ""
    if variant == "home":
        return (
            f'<header class="page-head page-head--home">{eyebrow_html}'
            f'<h1 class="display">{h1}</h1>{lead_html}{extra}</header>'
        )
    if variant == "page":
        return f'<header class="page-head">{eyebrow_html}<h1>{h1}</h1>{lead_html}{extra}</header>'
    raise ValueError(f"unknown page_head variant {variant!r}")


def section(id, eyebrow, title, body, level=2):
    """A standalone-page section: eyebrow? + heading, then the body markup."""
    eyebrow_html = f'<p class="eyebrow">{eyebrow}</p>' if eyebrow else ""
    return f'<section id="{id}">{eyebrow_html}{heading(level, title)}{body}</section>'


# ── FAQ ──────────────────────────────────────────────────────────────────────────────────────


def _plain(markup):
    return " ".join(H.unescape(re.sub(r"<[^>]+>", "", markup)).split())


def _faq_answer(item):
    return item["a"] if item.get("html") else esc(item["a"])


def faq_items(items, level=3):
    """The .faq-item rows alone, for a template that already supplies the <div class="faq">."""
    return "".join(
        f'<div class="faq-item"><h{level}>{esc(i["q"])}</h{level}><p>{_faq_answer(i)}</p></div>'
        for i in items
    )


def faq(items, level=3):
    """items: [{"q": text, "a": text}, ...]. "a" is escaped unless the item sets "html": True
    (then it is markup). The matching FAQPage comes from `faq_jsonld(items)`."""
    return f'<div class="faq">{faq_items(items, level)}</div>'


def faq_jsonld(items):
    return {
        "@type": "FAQPage",
        "mainEntity": [
            {
                "@type": "Question",
                "name": i["q"],
                "acceptedAnswer": {"@type": "Answer", "text": _plain(_faq_answer(i))},
            }
            for i in items
        ],
    }


# ── Specimens ────────────────────────────────────────────────────────────────────────────────


def specimen(marked_html, extra_class=""):
    """A prose before/after example, set in the page's reading face on the page ground. Never a
    code panel: a fixed-width face makes the quotation marks lose their shapes and the dashes
    stop differing, which is what a specimen exists to show."""
    cls = f"specimen {extra_class}".rstrip()
    return f'<div class="{cls}">{marked_html}</div>'


def specimen_pair(label, before, after, *, variant="card", after_raw=None):
    """Input / Output pair. `before` and `after` are marked-up specimen HTML (diff_html output).
    `label` is a human caption above the pair ("" for none), never a fixture id.
    variant "card": the .pair grid used inside a .card; "example": the .example-pair used in docs.
    `after_raw` replaces the Output column with other markup (a measured error, say)."""
    caption = f'<div class="lang">{label}</div>' if label else ""
    output = (
        after_raw
        if after_raw is not None
        else f'<p class="specimen-label">Output</p>{specimen(after, "out")}'
    )
    cols = (
        f'<div><p class="specimen-label">Input</p>{specimen(before, "in")}</div><div>{output}</div>'
    )
    if variant == "example":
        return f'{caption}<div class="example-pair">{cols}</div>'
    return f'{caption}<div class="pair">{cols}</div>'


# ── Call to action ───────────────────────────────────────────────────────────────────────────


def _label(text):
    return text.rstrip(_ARROWS + " ")


def cta_row(primary, secondary=None):
    """primary / secondary: (label, href). Labels are sentence case ("Open the playground") and
    carry no arrow glyph; any trailing arrow passed in is dropped."""
    out = f'<a class="btn" href="{primary[1]}">{_label(primary[0])}</a>'
    if secondary:
        out += f'\n    <a class="btn secondary" href="{secondary[1]}">{_label(secondary[0])}</a>'
    return f'<div class="cta-row">\n    {out}\n  </div>'


# ── Side navigation ──────────────────────────────────────────────────────────────────────────


@dataclass
class Link:
    label: str
    href: str
    current: bool = False
    tag: str = ""  # a locale tag shown beside the label, in its canonical case


@dataclass
class Group:
    label: str
    links: list = field(default_factory=list)
    open: bool = False
    collapsible: bool = True  # False: a plain labelled group (the locale sidebar)


def _link_html(link):
    cur = ' aria-current="page"' if link.current else ""
    inner = (
        f"<span>{esc(link.label)}</span><code>{esc(link.tag)}</code>"
        if link.tag
        else esc(link.label)
    )
    return f'<li><a href="{link.href}"{cur}>{inner}</a></li>'


def side_nav(title, aria_label, top, entries, *, cta=None, flat=False):
    """The sidebar of a doc-style page, collapsible on narrow screens.
    top: Link for the overview entry (class nav-top).
    entries: Links and Groups, in order. flat=True wraps them in ul.nav-flat (the locale list);
    flat=False puts collapsible groups straight in the nav (the docs list).
    cta: (strong, text, href), rendered as .nav-cta; the arrow is appended here."""
    top_cur = ' aria-current="page"' if top.current else ""
    body = []
    for e in entries:
        if isinstance(e, Link):
            body.append(_link_html(e))
            continue
        rows = "".join(_link_html(link) for link in e.links)
        if e.collapsible:
            body.append(
                f'<details class="nav-sec"{" open" if e.open else ""}>'
                f"<summary>{esc(e.label)}</summary><ul>{rows}</ul></details>"
            )
        else:
            body.append(f'<li class="nav-group"><span>{esc(e.label)}</span><ul>{rows}</ul></li>')
    inner = "".join(body)
    if flat:
        inner = f'<ul class="nav-flat">{inner}</ul>'
    cta_html = ""
    if cta:
        strong, text, href = cta
        cta_html = f'<a class="nav-cta" href="{href}"><strong>{strong}</strong> <span>{text} {ARROW}</span></a>'
    return (
        f'<details class="doc-nav"><summary>{esc(title)}</summary><nav aria-label="{esc(aria_label)}">'
        f'<a class="nav-top" href="{top.href}"{top_cur}>{esc(top.label)}</a>{inner}{cta_html}</nav></details>'
    )
