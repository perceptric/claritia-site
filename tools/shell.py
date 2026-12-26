"""The parts every generated page shares with the home page: the icon sprite, the header, the phone menu, the footer
and the <head>. They are copied out of index.html, so the header and footer stay one. Used by tools/templates.py and
tools/legal.py."""
import html, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://tryclaritia.com"
SITE_CSS_V = 30
SITE_JS_V = 18
RC_V = 15
OWN_V = 3  # own-ai.css and own-ai.js
# Claritia Visitors: counts page views and names the companies behind them (key for tryclaritia.com).
VISITORS_TAG = '<script defer src="https://app.tryclaritia.com/f/embed.js" data-site="c008a6400aee4d20af3f1b08a62b1aac"></script>'
FONT_CSS = "https://fonts.googleapis.com/css2?family=Inter:opsz,wght@14..32,400..700&amp;display=swap"

INDEX = (ROOT / "index.html").read_text()
esc = lambda s: html.escape(str(s), quote=True)


def block(start: str, end: str) -> str:
    i = INDEX.index(start)
    j = INDEX.index(end, i) + len(end)
    return INDEX[i:j]


def absolute(s: str) -> str:
    """Home-page anchors (href="#pricing") point back at the home page; icon references (<use href="#mark">) stay."""
    return re.sub(r'(<a\b[^>]*?\bhref=")#', r"\1/#", s)


SPRITE = block('<svg width="0" height="0"', "</svg>\n")
HEADER = absolute(block('<header class="site-header">', "</header>"))
SHEET = absolute(block('<div class="sheet">', "</div>\n</div>\n"))
FOOTER = absolute(block('<footer class="site-footer">', "</footer>"))


# Page titles ----------------------------------------------------------------------------------------------------
# Generators pass only the page's own words; head() adds the name, the title case and the length limit.
# Key pages read "Claritia | Words". Every other page reads "Words | Claritia", so its search words come first.
KEY_PAGES = {"/", "/products", "/products/forms", "/pricing", "/integrations", "/blog", "/docs"}  # and everything in /platform/
TITLE_MAX = 60  # Google cuts longer titles off
SMALL = set("a an the and but or nor for as at by in of on to per via vs".split())
AS_IS = {"monday", "monday.com", "beehiiv"}  # names their owners write in small letters


def title_case(s: str) -> str:
    """Title case: small joining words stay small unless they come first, last or after a colon or question mark. Words
    that already have a capital (HubSpot, NPS) and names in AS_IS stay as written."""
    words = s.split()

    def one(w: str, edge: bool) -> str:
        bare = w.strip("()?!:,.\"'")
        if bare in AS_IS or (bare in SMALL and not edge):
            return w
        parts = w.split("-")  # Follow-Up, Go-to-Market
        return "-".join(p if any(c.isupper() or c.isdigit() for c in p) or (0 < i < len(parts) - 1 and p in SMALL)
                        else re.sub(r"[a-z]", lambda m: m.group().upper(), p, count=1) for i, p in enumerate(parts))

    return " ".join(one(w, i in (0, len(words) - 1) or words[i - 1][-1] in ":?!" or w[0] == "(") for i, w in enumerate(words))


def page_title(words, path: str) -> str:
    """The <title>. `words` is one string, or several from longest to shortest: the first that fits TITLE_MAX is used."""
    key = path in KEY_PAGES or path.startswith("/platform/")
    options = [title_case(w) for w in ([words] if isinstance(words, str) else words)]
    full = [f"Claritia | {w}" if key else f"{w} | Claritia" for w in options]
    return next((t for t in full if len(t) <= TITLE_MAX), full[-1])


def head(title, desc: str, path: str, extra: str = "", og: bool = True, og_image: str | None = None, og_type: str = "website") -> str:
    """Everything from <!doctype> to </head>. `title` is the page's own words, without Claritia (see page_title). `extra` is
    more <link>, <style> or <script> lines."""
    title = page_title(title, path)
    url = f"{SITE}{path}"
    social = (
        f"""<meta property="og:site_name" content="Claritia">
<meta property="og:type" content="{og_type}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{og_image or SITE + "/assets/brand/og-image.png"}">
<meta name="twitter:card" content="summary_large_image">
"""
        if og
        else ""
    )
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
{social}<link rel="icon" href="/assets/brand/favicon.ico" sizes="48x48">
<link rel="icon" href="/assets/brand/claritia-mark-small.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/assets/brand/apple-touch-icon.png">
<meta name="theme-color" content="#fafaf5">
<meta name="color-scheme" content="light">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{FONT_CSS}">
<link rel="stylesheet" href="/assets/site.css?v={SITE_CSS_V}">
<link rel="stylesheet" href="/assets/recook/shared.css?v={RC_V}">
<link rel="stylesheet" href="/assets/own-ai.css?v={OWN_V}">
<script src="/assets/own-ai.js?v={OWN_V}" defer></script>
{extra}{VISITORS_TAG}
<script>document.documentElement.classList.add("js");setTimeout(function(){{if(!document.documentElement.classList.contains("rv-on"))document.querySelectorAll(".reveal").forEach(function(e){{e.classList.add("is-in")}})}},2500);</script>
</head>"""


def body(main: str, scripts: str = "", main_attrs: str = 'id="main"', cls: str = "sp-page rc-page") -> str:
    """The page body: skip link, sprite, header, phone menu, the page's main, the footer and the scripts."""
    return f"""<body class="{cls}">
<a class="skip" href="#main">Skip to content</a>

{SPRITE}
{HEADER}
{SHEET}
<main {main_attrs}>
{main}
</main>

{FOOTER}

<script src="/assets/site.js?v={SITE_JS_V}" defer></script>
<script src="/assets/recook/recook.js?v={RC_V}" defer></script>
{scripts}</body>
</html>
"""
