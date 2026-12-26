"""Builds the form template gallery: /templates, one page per industry and one page per template. The email gallery
(tools/emails.py) is its other half and uses the same parts: `switch`, `frame`, `bar` and the card grid.

The templates come from the app (dev-arrowsterr/claritia, src/lib/forms/templates). Refresh the data there with
  node scripts/export-templates.ts > ../claritia-site/tools/templates.json
then run here:
  python3 tools/templates.py

Every page works without JavaScript: the forms are real HTML, and assets/forms.js adds pages, show-if logic,
checks, the end screen, search and filters on top.
"""
import html, json, pathlib, re, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import kit  # noqa: E402
import shell  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = json.loads((ROOT / "tools" / "templates.json").read_text())
SITE = "https://tryclaritia.com"
APP = "https://app.tryclaritia.com"
CSS_V, JS_V = 31, 25

T = DATA["templates"]
KIND = DATA["kinds"]
FORM_KINDS = DATA["formKinds"]
FORM_KIND = {k["id"]: k["label"] for k in FORM_KINDS}
ICONS = DATA["icons"]
USE = {u["value"]: u["label"] for u in DATA["useCases"]}
IND = [i for i in DATA["industries"]]
esc = lambda s: html.escape(str(s), quote=True)


def glue(s: str) -> str:
    """Escaped text with its last two words joined by a no-break space, so a short line never ends on one word.
    For text that can't balance on its own, like card blurbs cut to two lines."""
    head, sep, last = str(s).rpartition(" ")
    if not sep or len(last) > 14 or len(head.rsplit(" ", 1)[-1]) + len(last) > 24:
        return esc(s)
    return esc(head) + "&nbsp;" + esc(last)


def ind_slug(v: str) -> str:
    return "any-business" if v == "general" else v.replace("_", "-")


THEMES = DATA["themes"]
TH = {x["id"]: x for x in THEMES}
FONTS_URL = DATA["fonts"].replace("&", "&amp;")


def is_b2b(tid: str) -> bool:
    return bool(TH[tid].get("b2b"))


def theme_fonts_url(tid: str) -> str:
    """Only the fonts one style uses, so a template page loads less."""
    return TH[tid]["fonts"].replace("&", "&amp;")


IND_LABEL = {i["value"]: i["label"] for i in IND}
# As the app's gallery shows them: featured ones first, and neighbors that differ.
ORDERED = sorted(T, key=lambda t: DATA["order"].index(t["id"]))

# The menus (the app's src/lib/forms/gallery/taxonomy.ts). A list page exists for a value with MIN or more templates;
# the first 24 industries keep their pages whatever their count, so no old link breaks.
MIN = DATA["minShown"]
FAM = DATA["families"]
FAM_LABEL = {x["id"]: x["label"] for x in FAM}
CATS = DATA["categories"]
CAT_LABEL = {x["id"]: x["label"] for x in CATS}
CAT_FAM = {x["id"]: x["family"] for x in CATS}
TEAMS = DATA["teams"]
TEAM_LABEL = {x["id"]: x["label"] for x in TEAMS}
SUBS = DATA["subs"]
SUB_LABEL = {x["id"]: x["label"] for x in SUBS}
SUB_PARENT = {x["id"]: x["parent"] for x in SUBS}
FIRST_IND = {"general", "saas", "agency", "consulting", "legal", "accounting", "finance", "insurance", "real_estate", "construction", "solar", "healthcare",
             "wellness", "fitness", "education", "ecommerce", "manufacturing", "logistics", "automotive", "hospitality", "events", "nonprofit", "hr", "it"}


def tally(key):
    out = {}
    for t in T:
        for v in t[key]:
            out[v] = out.get(v, 0) + 1
    return out


N = {"family": tally("families"), "category": tally("categories"), "team": tally("teams"), "sub": tally("subs"), "industry": tally("industries")}
# Written in pages. Every template has a one-page and a multi-page version; these come in pages.
N["pages"] = {"multi": sum(1 for t in T if t["pages"] == "multi")}
COUNT = N["industry"]
HAS_PAGE = {
    "family": [x["id"] for x in FAM if N["family"].get(x["id"], 0) >= MIN],
    "category": [x["id"] for x in CATS if N["category"].get(x["id"], 0) >= MIN],
    "team": [x["id"] for x in TEAMS if N["team"].get(x["id"], 0) >= MIN],
    "industry": [i["value"] for i in IND if i["value"] in FIRST_IND or COUNT.get(i["value"], 0) >= MIN],
    "sub": [x["id"] for x in SUBS if N["sub"].get(x["id"], 0) >= MIN],
}
PAGED = {k: set(v) for k, v in HAS_PAGE.items()}


def path_of(kind: str, v: str) -> str:
    if kind == "pages":
        return "/templates/multi-page"
    if kind == "family":
        return f"/templates/group/{v}"
    if kind == "category":
        return f"/templates/category/{v}"
    if kind == "team":
        return f"/templates/team/{v}"
    if kind == "sub":
        return f"/templates/{ind_slug(SUB_PARENT[v])}/{v}"
    return f"/templates/{ind_slug(v)}"


def label_of(kind: str, v: str) -> str:
    return {"family": FAM_LABEL, "category": CAT_LABEL, "team": TEAM_LABEL, "sub": SUB_LABEL, "industry": IND_LABEL, "pages": {"multi": "Multi-page"}}[kind][v]


def items_of(kind: str, v: str):
    if kind == "pages":
        return [t for t in ORDERED if t["pages"] == v]
    key = {"family": "families", "category": "categories", "team": "teams", "sub": "subs", "industry": "industries"}[kind]
    return [t for t in ORDERED if v in t[key]]


def low(label: str) -> str:
    """A label inside a sentence: lower case, except words that are all capitals (NPS, RSVP, IT, HR) and SaaS."""
    return " ".join(w if (w.isupper() and len(w) > 1) or w == "SaaS" else w.lower() for w in label.split())


def fields_of(t):
    return [f for p in t["schema"]["pages"] for f in p["fields"]]


def is_shown(f) -> bool:
    """Whether people see it: a hidden value and a sum that only feeds another one stay out of sight."""
    return f["kind"] != "hidden" and not (f["kind"] == "calc" and f.get("visible") is False)


def questions(t):
    return sum(1 for f in fields_of(t) if is_shown(f) and f["kind"] not in ("statement", "terms"))


# Styles: written once, in the app (its src/lib/studio/looks.ts). `data-s` on a box names the style it's in ----------


def write_styles() -> None:
    """The app's rules for the gallery cards and for live forms, so a card, the form here and the form it becomes all
    look the same."""
    out = "/* Form styles. Written by tools/templates.py from the app (scripts/export-templates.ts there). */\n" + DATA["cardCss"] + "\n" + DATA["formCss"] + "\n"
    (ROOT / "assets" / "themes.css").write_text(out)


def swatch(tid: str) -> str:
    return '<span class="sw" aria-hidden="true">' + "".join(f'<i style="background:{c}"></i>' for c in TH[tid]["swatch"]) + "</span>"


def style_bar(current: str, own: bool = False) -> str:
    """The style menu: Default (the style each form comes in) or any of the others, and Shuffle. The B2B styles have a
    section of their own, first on a form that comes in one, as in the app."""
    data = json.dumps([x["id"] for x in THEMES])
    opts = []
    if own:
        opts.append(f'<li role="option" data-theme="" aria-selected="true"><span class="sw sw--own" aria-hidden="true"><i></i><i></i><i></i></span><span><b>Default</b><small>Each form in the style it comes in</small></span></li>')
    b2b_first = not own and is_b2b(current)
    head = ""
    for x in sorted(THEMES, key=lambda x: is_b2b(x["id"]) != b2b_first):
        section = "B2B styles" if is_b2b(x["id"]) else "Styles"
        if section != head:
            head = section
            opts.append(f'<li role="presentation" class="tsty__h">{head}</li>')
        sel = "true" if (x["id"] == current and not own) else "false"
        opts.append(f'<li role="option" data-theme="{x["id"]}" aria-selected="{sel}">{swatch(x["id"])}<span><b>{esc(x["name"])}</b><small>{esc(x["mood"])}</small></span></li>')
    shown = '<span class="sw sw--own" aria-hidden="true"><i></i><i></i><i></i></span><b>Default</b>' if own else f'{swatch(current)}<b>{esc(TH[current]["name"])}</b>'
    return f"""<div class="tsty" data-styles{" data-own" if own else ""}>
        <span class="tsty__l">Style</span>
        <div class="tsty__dd">
          <button type="button" class="tsty__btn" aria-haspopup="listbox" aria-expanded="false" aria-label="Form style">{shown}<svg class="tsty__chev" aria-hidden="true"><use href="#i-chev"/></svg></button>
          <ul class="tsty__list" role="listbox" aria-label="Form styles">{"".join(opts)}</ul>
        </div>
        <button type="button" class="tsty__shuffle" data-shuffle aria-label="Try another style"><svg aria-hidden="true"><use href="#i-shuffle"/></svg><span>Shuffle</span></button>
        <script type="application/json" class="tsty__data">{data}</script>
      </div>"""


# Shared page parts, copied from the home page so the header, menu and footer stay one --------------------------

# Icons only the galleries' menus use, in the same strokes as the site's (tools/nav.py)
GALLERY_ICONS = {
    "g-quiz": '<circle cx="12" cy="12" r="8.5"/><path d="M9.6 9.6a2.5 2.5 0 1 1 3.6 2.3c-.8.4-1.2.9-1.2 1.8M12 16.5v.1"/>',
    "g-calc": '<rect x="5" y="3.5" width="14" height="17" rx="2.5"/><path d="M8.5 7.5h7M8.7 12v.1M12 12v.1M15.3 12v.1M8.7 16v.1M12 16v.1M15.3 16v.1"/>',
    "g-coins": '<ellipse cx="12" cy="6.5" rx="7" ry="2.8"/><path d="M5 6.5V12c0 1.5 3.1 2.8 7 2.8s7-1.3 7-2.8V6.5M5 12v5.5c0 1.5 3.1 2.8 7 2.8s7-1.3 7-2.8V12"/>',
    "g-umbrella": '<path d="M3.5 12a8.5 8.5 0 0 1 17 0zM12 3.5V2.5M12 12v6.5a2 2 0 0 0 4 0"/>',
    "g-hammer": '<path d="M13 9l-8.5 8.5a1.8 1.8 0 0 0 2.5 2.5L15.5 11.5"/><path d="M11 6.5L14 3.5c2.5 0 4 1 5.5 2.5l1.5 3.5-3 3z"/>',
    "g-sun": '<circle cx="12" cy="12" r="3.8"/><path d="M12 3v2M12 19v2M3 12h2M19 12h2M5.6 5.6L7 7M17 17l1.4 1.4M18.4 5.6L17 7M7 17l-1.4 1.4"/>',
    "g-tooth": '<path d="M12 6c-1.5-1.2-3-2-4.7-2C5 4 3.8 6 4 8.5c.2 2.5 1.3 3.7 1.7 6 .4 2.7.7 6 2.3 6 2 0 1.5-5.5 4-5.5s2 5.5 4 5.5c1.6 0 1.9-3.3 2.3-6 .4-2.3 1.5-3.5 1.7-6C20.2 6 19 4 16.7 4c-1.7 0-3.2.8-4.7 2z"/>',
    "g-scissors": '<circle cx="6.5" cy="6.5" r="2.5"/><circle cx="6.5" cy="17.5" r="2.5"/><path d="M8.6 8L20 18M8.6 16L20 6"/>',
    "g-factory": '<path d="M4 20V9.5l5 3.5V9.5l5 3.5V4h5.5v16z"/><path d="M8 16.5h1.5M13 16.5h1.5"/>',
    "g-truck": '<path d="M3 6.5h11v10H3zM14 10h3.8l3.2 3.2v3.3h-7z"/><circle cx="7.5" cy="17.5" r="1.8"/><circle cx="17" cy="17.5" r="1.8"/>',
    "g-car": '<path d="M4 12l1.8-5A2 2 0 0 1 7.7 5.5h8.6A2 2 0 0 1 18.2 7L20 12v6H4zM4 12h16M7.5 15v.1M16.5 15v.1M6 18v2M18 18v2"/>',
    "g-bed": '<path d="M3.5 6v13M3.5 16h17M20.5 19v-5.5a3 3 0 0 0-3-3H10V16"/><circle cx="6.8" cy="12" r="1.5"/>',
    "g-laptop": '<rect x="5" y="5" width="14" height="10" rx="2"/><path d="M2.5 18.5h19"/>',
    "g-camera": '<path d="M4 8.5A1.5 1.5 0 0 1 5.5 7H8l1.5-2.5h5L16 7h2.5A1.5 1.5 0 0 1 20 8.5v9a1.5 1.5 0 0 1-1.5 1.5h-13A1.5 1.5 0 0 1 4 17.5z"/><circle cx="12" cy="13" r="3.3"/>',
    "g-target": '<circle cx="12" cy="12" r="8.5"/><circle cx="12" cy="12" r="4.5"/><path d="M12 12v.1"/>',
    "g-paw": '<circle cx="5.5" cy="11" r="1.7"/><circle cx="9.5" cy="6.5" r="1.8"/><circle cx="14.5" cy="6.5" r="1.8"/><circle cx="18.5" cy="11" r="1.7"/><path d="M12 11c-2.5 0-5 3-5 5.7C7 18.3 8.2 19 9.5 19c1 0 1.5-.4 2.5-.4s1.5.4 2.5.4c1.3 0 2.5-.7 2.5-2.3C17 14 14.5 11 12 11z"/>',
    "g-candle": '<path d="M8.5 11h7v9.5h-7zM12 11V8.5M12 8.5c-1.5 0-2.2-1-2.2-2C9.8 5 12 3 12 3s2.2 2 2.2 3.5c0 1-.7 2-2.2 2zM6 20.5h12"/>',
    "g-trophy": '<path d="M7.5 4h9v5.5a4.5 4.5 0 0 1-9 0zM7.5 5.5H4c0 3 1.2 5 3.8 5.3M16.5 5.5H20c0 3-1.2 5-3.8 5.3M12 14v3.5M8.5 20h7a3.5 3.5 0 0 0-7 0z"/>',
    "g-landmark": '<path d="M4 9.5L12 4l8 5.5zM6 9.5V17M10 9.5V17M14 9.5V17M18 9.5V17M4 20h16M5 17h14"/>',
    "g-bag": '<path d="M5.5 8h13l1 12h-15zM9 10.5V7a3 3 0 0 1 6 0v3.5"/>',
    "g-ruler": '<path d="M15.5 3.5l5 5-12 12-5-5zM12.5 6.5l2 2M9.5 9.5l2 2M6.5 12.5l2 2"/>',
    "g-lock": '<rect x="5" y="10.5" width="14" height="10" rx="2.5"/><path d="M8 10.5V8a4 4 0 0 1 8 0v2.5"/>',
    "g-sprout": '<path d="M12 20.5V11M12 13.5c0-4-2.5-6-7.5-6 0 4 2.5 6 7.5 6zM12 11c0-4 2.5-6.5 7.5-6.5 0 4.5-2.5 6.5-7.5 6.5z"/>',
    "g-headset": '<path d="M4.5 14v-2a7.5 7.5 0 0 1 15 0v2"/><rect x="3.5" y="13" width="4" height="6" rx="1.5"/><rect x="16.5" y="13" width="4" height="6" rx="1.5"/><path d="M18.5 19c0 1.5-2 2.3-4.5 2.3"/>',
    "g-badge": '<rect x="5" y="5" width="14" height="15.5" rx="2.5"/><circle cx="12" cy="11.5" r="2.3"/><path d="M8.5 17.5c.5-1.5 1.8-2.3 3.5-2.3s3 .8 3.5 2.3M10 5V3h4v2"/>',
    "g-box": '<path d="M12 3.5l7.5 4v9L12 20.5l-7.5-4v-9zM4.5 7.5l7.5 4 7.5-4M12 11.5v9"/>',
    "g-love": '<path d="M12 19.5S4.5 15 4.5 9.3A4.2 4.2 0 0 1 12 6.7a4.2 4.2 0 0 1 7.5 2.6C19.5 15 12 19.5 12 19.5z"/>',
}
SPRITE = shell.SPRITE.replace(
    "</svg>\n",
    "".join(f'  <symbol id="{k}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">{v}</symbol>\n' for k, v in GALLERY_ICONS.items()) +
    '  <symbol id="i-search" viewBox="0 0 16 16" fill="none"><circle cx="7" cy="7" r="4.5" stroke="currentColor" stroke-width="1.5"/><path d="m10.5 10.5 3 3" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/></symbol>\n'
    '  <symbol id="i-star" viewBox="0 0 24 24"><path d="m12 3 2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9z"/></symbol>\n'
    '  <symbol id="i-up" viewBox="0 0 16 16" fill="none"><path d="m4 10 4-4 4 4" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></symbol>\n'
    '  <symbol id="i-shuffle" viewBox="0 0 16 16" fill="none"><path d="M2 4.5h2.5c1.7 0 2.7.8 3.6 2.2l1 1.6c.9 1.4 1.9 2.2 3.6 2.2H14M2 11.5h2.5c1 0 1.8-.3 2.4-.9M10.3 5.4c.6-.6 1.4-.9 2.4-.9H14M12 2.5l2 2-2 2M12 9.5l2 2-2 2" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"/></symbol>\n'
    "</svg>\n",
    1,
)


def page(path: str, title: str, desc: str, body: str, ld: list, fonts: str | None = None) -> None:
    # A template page loads its own style's fonts; the rest wait until a style menu or preview needs them (forms.js).
    font_links = (f'<link rel="stylesheet" href="{fonts}">\n<link rel="stylesheet" href="{FONTS_URL}" media="print" data-fonts-all>\n'
                  f'<noscript><link rel="stylesheet" href="{FONTS_URL}"></noscript>\n') if fonts else f'<link rel="stylesheet" href="{FONTS_URL}">\n'
    extra = (
        font_links +
        f'<link rel="stylesheet" href="/assets/forms.css?v={CSS_V}">\n'
        f'<link rel="stylesheet" href="/assets/themes.css?v={CSS_V}">\n'
        + "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>\n' for x in ld)
    )
    out = shell.head(title, desc, path, extra) + "\n" + shell.body(body, f'<script src="/assets/forms.js?v={JS_V}" defer></script>\n').replace(shell.SPRITE, SPRITE, 1)
    dest = ROOT / path.strip("/") / "index.html"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(out)


def crumbs(items):
    return {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": f"{SITE}{p}"} for i, (n, p) in enumerate(items)],
    }


# Gallery cards ----------------------------------------------------------------------------------------------


def thumb(t, tid: str | None = None) -> str:
    """The form as it opens, drawn by the app (its src/lib/forms/gallery/card.ts), in its own style or another. Both
    versions are in it: the multi-page one shows inside [data-pages="multi"]."""
    return t["card"].replace(f'data-s="{t["theme"]}"', f'data-s="{tid or t["theme"]}" data-own="{t["theme"]}"', 1)


def card(t) -> str:
    words = " ".join([t["name"], t["blurb"], t["industryLabel"], " ".join(CAT_LABEL[x] for x in t["categories"]), " ".join(FAM_LABEL[x] for x in t["families"]), " ".join(TEAM_LABEL[x] for x in t["teams"]), " ".join(SUB_LABEL[x] for x in t["subs"]), FORM_KIND[t["kind"]], " ".join(f["label"] for f in fields_of(t))]).lower()
    # On the right: how many questions, or how many pages when the cards show their multi-page version.
    size = f'<span class="tcard__pg"><span class="fc-o">{questions(t)} questions</span><span class="fc-m">{t["count"]} pages</span></span>'
    return (
        f'<a class="tcard" href="/templates/{t["slug"]}" data-kind="{t["kind"]}" data-does="{" ".join(t["does"])}" data-feature="{" ".join(t["features"])}" data-way="{t["pages"]}" data-length="{t["length"]}" data-words="{esc(words)}">'
        f"{thumb(t)}"
        f'<span class="tcard__body"><b class="tcard__name">{esc(t["name"])}</b>'
        f'<span class="tcard__blurb">{glue(t["blurb"])}</span>'
        f'<span class="tcard__meta"><span>{esc(t["industryLabel"])}</span>{size}</span></span></a>'
    )


# The live form on a template page ------------------------------------------------------------------------------

def money(n) -> str:
    return f"${n:,.2f}"


def middle(f):
    """Where a slider starts: the middle, on one of its steps."""
    lo, hi, step = f.get("min", 0), f.get("max", 100), f.get("step", 1)
    n = lo + int((hi - lo) / 2 / step + 0.5) * step
    return int(n) if n == int(n) else n


# The questions whose own box or group carries aria-required.
SAYS_REQ = {"short_text", "email", "phone", "url", "long_text", "number", "money", "date", "time", "date_range", "address",
            "single", "yes_no", "agree", "rating", "nps", "scale", "smileys", "thumbs", "amount"}


def is_own(f) -> bool:
    """Whether a contact question is about the person filling the form in: only then may the browser offer their own
    email or phone. A reference's or a guardian's stays empty, so nobody sends their own by mistake."""
    return f.get("map") == f["kind"] or bool(re.match(r"(your |personal |signer )?(email|phone)\b(?! for purchase)", f["label"], re.I))


def field(f, pre: str = "", fk: str = "", ask: int = 0) -> str:
    """One question, in the same parts as in the app (its src/lib/studio/fromForm.ts, src/lib/forms/element.ts and
    src/lib/forms/extras.ts), whose classes here start with cf-. What forms.js holds on to starts with cf__. `fk` is the
    kind of form it's in, and `ask` its number in a quiz."""
    k, key = f["kind"], f["key"]
    fid = f"{pre}f-{key}"
    req = f.get("required")
    # One box, or a group of radios, says it's required itself. What has no such state (a set of checkboxes, a menu
    # button, a file) says it in its label, for screen readers only.
    says = k in SAYS_REQ
    rq = ' aria-required="true"' if req else ""
    star = ('<span class="cf-rq" aria-hidden="true">*</span>' + ("" if says else '<span class="sr-only"> (required)</span>')) if req else ""
    attrs = f'data-key="{key}" data-kind="{k}"' + (" data-req" if req else "")
    if f.get("show"):
        attrs += f' data-show="{esc(json.dumps(f["show"]))}"'
    half = " cf-half" if f.get("half") and k in ("short_text", "email", "phone", "url", "number", "money", "date", "time", "dropdown", "single") else ""
    help_ = f'<p class="cf-text cf-help" id="{fid}-h">{esc(f["help"])}</p>' if f.get("help") else ""
    err = f'<p class="cf-error cf__err" id="{fid}-e" hidden></p>'
    ph = f' placeholder="{esc(f["placeholder"])}"' if f.get("placeholder") else ""
    label = f'<label class="cf-label cf__label" for="{fid}">{esc(f["label"])}{star}</label>'
    group = f'<p class="cf-label cf__label" id="{fid}-l"{f' data-cl-n="{ask}"' if ask else ""}>{esc(f["label"])}{star}</p>'
    lab_by = f'aria-labelledby="{fid}-l"'
    # A short rating sits beside its question, a row each.
    row = " cf-row" if fk == "ratings" and (k in ("smileys", "thumbs") or (k in ("rating", "scale") and f.get("max", 5) <= 5)) else ""

    def wrap(lab, inner, cls=""):
        return f'<div class="cf__f cf-q{half}{cls}" {attrs}>{lab}{help_}{inner}{err}</div>'

    if k == "statement" and f.get("title"):
        return f'<h3 class="cf__f cf-heading cf-h2" {attrs}>{esc(f["label"])}</h3>'
    if k == "terms":
        return f'<div class="cf__f cf-doc" {attrs}><h3 class="cf-heading cf-h2">{esc(f["label"])}</h3><ol class="cf-terms">{"".join(f"<li>{esc(x)}</li>" for x in f["lines"])}</ol></div>'
    if k == "statement":
        return f'<div class="cf__f cf-text" {attrs}><p>{esc(f["label"])}</p>{"<p>" + esc(f["help"]) + "</p>" if f.get("help") else ""}</div>'
    if k == "hidden":
        return ""
    if k == "calc":
        return f'<div class="cf__f cf-q" {attrs}{" hidden data-off" if f.get("visible") is False else ""}><p class="cf-label cf__label">{esc(f["label"])}</p><output class="cf-field" data-calc="{key}" data-format="{f.get("format", "number")}" data-cur="{f.get("currency", "USD")}">0</output></div>'
    if k == "payment":
        amt = f' data-amount="{f["amount"]}"' if f.get("amount") else ""
        return f'<div class="cf__f cf-q" {attrs}><div class="cf-py cf__pay"><span class="cf__label">{esc(f["label"])}</span><b><output data-pay="{esc(f.get("from", ""))}"{amt} data-format="money" data-cur="{f.get("currency", "USD")}">0</output></b></div><p class="cf-text cf-help">Card payment opens after the form is sent.</p></div>'
    if k in ("short_text", "email", "phone", "url"):
        typ = {"email": "email", "phone": "tel", "url": "url"}.get(k, "text")
        ac = {"email": "email", "phone": "tel", "url": "url"}.get(k, f.get("auto") or ("organization" if f.get("map") == "company" else "off"))
        if k in ("email", "phone") and not is_own(f):
            ac = "off"
        return wrap(label, f'<input class="cf-field" id="{fid}" name="{key}" type="{typ}" autocomplete="{ac}"{ph}{rq}>')
    if k == "long_text":
        return wrap(label, f'<textarea class="cf-field" id="{fid}" name="{key}" rows="4"{ph}{rq}></textarea>')
    if k in ("number", "money"):
        return wrap(label, f'<input class="cf-field" id="{fid}" name="{key}" type="text" inputmode="decimal"{ph}{rq}>')
    if k in ("date", "time"):
        bday = ' autocomplete="bday"' if f["label"].strip().lower() in ("date of birth", "your date of birth") else ""
        return wrap(label, f'<input class="cf-field" id="{fid}" name="{key}" type="{k}"{bday}{rq}>')
    if k == "date_range":
        return wrap(label, f'<div class="cf-mn"><div class="cf-r2"><input class="cf-field" id="{fid}" name="{key}.from" type="date" aria-label="From"{rq}><input class="cf-field" name="{key}.to" type="date" aria-label="To"{rq}></div></div>')
    if k == "address":
        p = lambda n, phx, ac: f'<input class="cf-field" name="{key}.{n}" autocomplete="{ac}" placeholder="{phx}" aria-label="{phx}"' + (f' id="{fid}"' if n == "line1" else "") + (rq if n in ("line1", "city") else "") + ">"
        return wrap(label, f'<div class="cf-mn">{p("line1", "Street address", "address-line1")}{p("line2", "Apartment, suite (optional)", "address-line2")}<div class="cf-r2">{p("city", "City", "address-level2")}{p("region", "State or region", "address-level1")}</div><div class="cf-r2">{p("postal", "Postal code", "postal-code")}{p("country", "Country", "country-name")}</div></div>')
    if k in ("single", "multi", "yes_no"):
        typ = "checkbox" if k == "multi" else "radio"
        opts = f.get("options") or ["Yes", "No"]
        vals = ["yes", "no"] if k == "yes_no" else opts
        items = "".join(f'<label class="cf-choice"><input type="{typ}" name="{key}" value="{esc(v)}"> {esc(o)}</label>' for o, v in zip(opts, vals))
        other = ""
        if f.get("other") and k == "single":
            items += f'<label class="cf-choice"><input type="radio" name="{key}" value="__other"> Other</label>'
            other = f'<input class="cf-field cf__other" name="{key}.other" placeholder="Type your answer" aria-label="Other" hidden>'
        return wrap(group, f'<div class="cf-choices cf__opts" role="{"radiogroup" if typ == "radio" else "group"}" aria-labelledby="{fid}-l"{rq if typ == "radio" else ""}>{items}</div>{other}', " cf-ask" if ask else "")
    if k == "agree":
        return f'<div class="cf__f cf-q" {attrs}><label class="cf-check cf__label"><input type="checkbox" name="{key}" value="yes"{rq}><span>{esc(f["label"])}{star}</span></label>{help_}{err}</div>'
    if k == "dropdown":
        items = "".join(f'<li role="option" aria-selected="false" data-value="{esc(o)}"><label><input type="radio" name="{key}" value="{esc(o)}">{esc(o)}</label></li>' for o in f.get("options", []))
        return wrap(label, f'<button class="cf-field cf-cl-pick cf__dd-btn" id="{fid}" type="button" aria-haspopup="listbox" aria-expanded="false"><span class="cf__dd-val">{esc(f.get("placeholder") or "Choose one")}</span><svg aria-hidden="true"><use href="#i-chev"/></svg></button><ul class="cf__dd-list" role="listbox" aria-labelledby="{fid}">{items}</ul>', " cf__dd")
    if k == "rating":
        n = f.get("max", 5)
        items = "".join(f'<label class="cf__star"><input type="radio" name="{key}" value="{i}" aria-label="{i} of {n}"><span aria-hidden="true">★</span></label>' for i in range(1, n + 1))
        return wrap(group, f'<div class="cf-rt cf-rs cf__stars" role="radiogroup" aria-labelledby="{fid}-l"{rq}>{items}</div>', row)
    if k in ("nps", "scale"):
        lo, hi = (0, 10) if k == "nps" else (f.get("min", 1), f.get("max", 5))
        a = f.get("minLabel") or ("Not likely" if k == "nps" else "")
        b = f.get("maxLabel") or ("Very likely" if k == "nps" else "")
        items = "".join(f'<label><input type="radio" name="{key}" value="{i}"><span>{i}</span></label>' for i in range(lo, hi + 1))
        ends = f'<p class="cf-text cf-help cf__ends"><span>{esc(a)}</span><span>{esc(b)}</span></p>' if a or b else ""
        return wrap(group, f'<div class="cf__scale"><div class="cf-rt cf-rn cf__steps" role="radiogroup" aria-labelledby="{fid}-l"{rq} style="--n:{hi - lo + 1}">{items}</div>{ends}</div>', row)
    if k in ("smileys", "thumbs"):
        faces = [(ICONS["thumb"].replace("<svg ", '<svg style="transform:rotate(180deg)" ', 1), "Thumbs down"), (ICONS["thumb"], "Thumbs up")] if k == "thumbs" else list(zip(ICONS["faces"], ICONS["names"]))
        items = "".join(f'<button type="button" role="radio" aria-checked="false" aria-label="{n}" data-v="{i + 1}" tabindex="{-1 if i else 0}">{svg}</button>' for i, (svg, n) in enumerate(faces))
        return wrap(group, f'<div class="cf-xf cf__faces" role="radiogroup" {lab_by}{rq}>{items}</div>', row)
    if k == "products":
        items = "".join(f'<span><span>{esc(o)}</span><br><span class="cf-xm">{money(p)}</span></span><div class="cf-xb"><button type="button" class="cf-pl" data-step="-1" aria-label="One less {esc(o)}">−</button><input class="cf-field cf-in" type="number" min="0" max="999" step="1" inputmode="numeric" name="{key}::{esc(o)}" value="0" aria-label="How many {esc(o)}"><button type="button" class="cf-pl" data-step="1" aria-label="One more {esc(o)}">+</button></div><span></span>' for o, p in zip(f["options"], f["prices"]))
        return wrap(group, f'<div class="cf-xr"><div class="cf-xq cf__items" role="group" {lab_by}>{items}</div><p class="cf-xm" aria-live="polite" data-total>Total $0.00</p></div>')
    if k == "points":
        n = f.get("total", 100)
        items = "".join(f'<span>{esc(o)}</span><input class="cf-field cf-in" type="number" min="0" max="{n}" step="1" inputmode="numeric" name="{key}::{esc(o)}" aria-label="{esc(o)}"><span></span>' for o in f["options"])
        return wrap(group, f'<div class="cf-xr"><div class="cf-xq cf__items" role="group" {lab_by}>{items}</div><p class="cf-xm" aria-live="polite" data-points="{n}">{n} of {n} points left</p></div>')
    if k == "amount":
        items = "".join(f'<button type="button" class="cf-pl" role="radio" aria-checked="false" data-v="{p}">${p:,}</button>' for p in f["prices"])
        return wrap(group, f'<div class="cf-xr"><div class="cf-xb cf__amounts" role="radiogroup" {lab_by}{rq}>{items}</div><input class="cf-field cf-in" type="number" min="0" step="0.01" inputmode="decimal" name="{key}" placeholder="Other amount" aria-label="Other amount"></div>')
    if k in ("table", "times"):
        cols = f["options"]
        cell = lambda r, c: (f'<td><input type="checkbox" name="{key}::{esc(r)}" value="{esc(c)}" aria-label="{esc(r)}, {esc(c)}"></td>' if k == "times" else
                             f'<td data-l="{esc(c)}"><input class="cf-field cf-in" type="text" name="{key}::{esc(r)}: {esc(c)}" aria-label="{esc(r)}, {esc(c)}"></td>')
        rows = "".join(f'<tr><th scope="row">{esc(r)}</th>{"".join(cell(r, c) for c in cols)}</tr>' for r in f["rows"])
        head = "".join(f'<th class="cf-lb" scope="col">{esc(c)}</th>' for c in cols)
        return wrap(group, f'<div class="cf-xs" role="group" {lab_by}><table class="cf-xt"><tbody><tr><th></th>{head}</tr>{rows}</tbody></table></div>')
    if k == "rows":
        typ = {"email": "email", "phone": "tel", "date": "date"}
        cells = "".join(f'<div class="cf-gf" data-l="{esc(c["label"])}"><input class="cf-field cf-in" type="{typ.get(c.get("type"), "text")}" autocomplete="off" name="{key}::{i}" aria-label="{esc(c["label"])}" placeholder="{esc(c["label"])}"{" inputmode=decimal" if c.get("type") == "number" else ""}></div>' for i, c in enumerate(f["cols"]))
        return wrap(group, f'<div class="cf-gr">{cells}</div><button type="button" class="cf-bt" data-add="{f.get("max", 10)}">{esc(f.get("add") or "Add another")}</button>', " cf__rows")
    if k == "slider":
        lo, hi, mid, d = f.get("min", 0), f.get("max", 100), middle(f), "$" if f.get("format") == "money" else ""
        unit = ("" if f.get("unit") == "%" else " ") + esc(f["unit"]) if f.get("unit") else ""
        return (f'<div class="cf__f cf-q cf-slide" {attrs}><div class="cf-slide-top"><label class="cf-label cf__label" for="{fid}">{esc(f["label"])}</label><output class="cf-val" data-pre="{d}" data-unit="{unit}">{d}{mid:,}{unit}</output></div>{help_}'
                f'<input class="cf-range" id="{fid}" name="{key}" type="range" min="{lo}" max="{hi}" step="{f.get("step", 1)}" value="{mid}" style="--p:{(mid - lo) / (hi - lo) * 100:.2f}%"><div class="cf-slide-ends" aria-hidden="true"><span>{d}{lo:,}</span><span>{d}{hi:,}</span></div>{err}</div>')
    if k == "range":
        lo, hi, step = f.get("min", 0), f.get("max", 100), f.get("step", 1)
        one = lambda cls, typ, n, v, lab: f'<input{cls} type="{typ}" min="{lo}" max="{hi}" step="{step}" value="{v}" data-end="{n}" aria-label="{lab}">'
        both = lambda cls, typ: (one(cls, typ, "from", lo, "Lowest"), one(cls, typ, "to", hi, "Highest"))
        a, b = both("", "range")
        c, d = both(' class="cf-field cf-in"', "number")
        return wrap(group, f'<div class="cf-xr cf__range" role="group" {lab_by}><div class="cf-xg" style="--a:0%;--b:100%">{a}{b}</div><div class="cf-xw">{c}<span>to</span>{d}</div></div>')
    if k == "ranking":
        items = "".join(f'<li data-value="{esc(o)}"><span class="cf__rank-n">{i + 1}</span><span class="cf__rank-t">{esc(o)}</span><button type="button" class="cf__rank-b" data-move="-1" aria-label="Move {esc(o)} up"><svg><use href="#i-up"/></svg></button><button type="button" class="cf__rank-b cf__rank-b--down" data-move="1" aria-label="Move {esc(o)} down"><svg><use href="#i-up"/></svg></button></li>' for i, o in enumerate(f.get("options", [])))
        return wrap(group, f'<ol class="cf__rank" aria-labelledby="{fid}-l">{items}</ol>')
    if k == "matrix":
        cols = f.get("options", [])
        if fk == "checklist":
            rows = "".join(f'<tr><th scope="row">{esc(r)}</th>' + "".join(f'<td><input type="radio" name="{key}::{esc(r)}" value="{esc(c)}" data-l="{esc(c)}" aria-label="{esc(r)}: {esc(c)}"></td>' for c in cols) + "</tr>" for r in f.get("rows", []))
            return wrap(group, f'<div class="cf-gw"><table class="cf-gd" style="--n:{len(cols)}"><tbody>{rows}</tbody></table></div>')
        head = "".join(f"<th scope=\"col\">{esc(c)}</th>" for c in cols)
        rows = "".join(f'<tr><th scope="row">{esc(r)}</th>' + "".join(f'<td><label class="cf__cell"><input type="radio" name="{key}::{esc(r)}" value="{esc(c)}" aria-label="{esc(r)}: {esc(c)}"></label></td>' for c in cols) + "</tr>" for r in f.get("rows", []))
        return wrap(group, f'<div class="cf-gw"><table class="cf-gd"><thead><tr><td></td>{head}</tr></thead><tbody>{rows}</tbody></table></div>')
    if k == "file":
        many = f.get("maxFiles", 1) > 1
        return wrap(label, f'<input class="cf-field" id="{fid}" type="file" name="{key}"{" multiple" if many else ""}><p class="cf-text cf-help">Up to 10 MB</p>')
    if k == "signature":
        return wrap(group, f'<div class="cf-mn"><canvas class="cf-sg" aria-label="Signature pad" data-sig="{key}"></canvas><button type="button" class="cf-text cf-help cf__clear">Clear</button></div>')
    return ""


def as_asked(s):
    """A full name is asked as first and last name, side by side, as the app's form asks it. A sentence that names it
    names both."""
    full = [f["key"] for p in s["pages"] for f in p["fields"] if f["kind"] == "name"]
    if s.get("say") and full:
        s = {**s, "say": [re.sub(r"\{(\w+)\}", lambda m: f"{{{m[1]}_first}} {{{m[1]}_last}}" if m[1] in full else m[0], x) for x in s["say"]]}

    def one(f):
        if f["kind"] != "name":
            return [f]
        part = lambda n, lab, auto, req: {**{k: v for k, v in f.items() if k not in ("help", "placeholder", "map", "required")}, "kind": "short_text", "key": f"{f['key']}_{n}", "label": lab, "half": True, "auto": auto, **({"required": True} if req else {})}
        return [part("first", "First name", "given-name", f.get("required")), part("last", "Last name", "family-name", False)]
    return {**s, "pages": [{**p, "fields": [x for f in p["fields"] for x in one(f)]} for p in s["pages"]]}


def cover_html(s) -> str:
    """A cover screen: a title, a line and Start. Without JS the form shows under it."""
    c = s.get("cover")
    if not c:
        return ""
    line = f'<p class="cf-text">{esc(c["text"])}</p>' if c.get("text") else ""
    return f'<header class="cf__cover" data-cover><h2 class="cf-heading cf-h1">{esc(c["title"])}</h2>{line}<button type="button" class="cf-btn" data-start>{esc(c.get("button") or "Start")}</button></header>'


WHO = {"email", "name", "phone", "company", "title", "website", "country"}


def layout(s, kind: str):
    """What sits beside the questions on a wide page, as in the app (its src/lib/studio/fromForm.ts): the price of an
    order or a calculator, there from the first page on; or who's asking, on a one-page form with enough to ask."""
    priced = lambda f: f["kind"] == "payment" or (f["kind"] == "calc" and f.get("visible") is not False)
    asks = lambda f: f["kind"] not in ("payment", "calc", "statement", "terms", "hidden")
    price, who = [], []
    if kind in ("order", "calculator"):
        price = [f["key"] for p in s["pages"] if any(asks(f) for f in p["fields"]) for f in p["fields"] if priced(f)]
    if kind == "classic" and len(s["pages"]) == 1 and not s.get("say"):
        fs = s["pages"][0]["fields"]
        at = [i for i, f in enumerate(fs) if f.get("map") in WHO or f.get("auto")]
        if len(at) >= 3 and at[-1] - at[0] == len(at) - 1 and (at[0] == 0 or at[-1] == len(fs) - 1) and sum(map(asks, fs)) - len(at) >= 4:
            who = [fs[i]["key"] for i in at]
    return price, who


def word(f, pre: str) -> str:
    """A question typed inside its sentence, as wide as the words that say what goes there."""
    ph = f.get("placeholder") or f["label"].lower()
    w = 8.6 if f["kind"] == "date" else max(5, len(ph) * 0.55 + 2.4) if f["kind"] == "dropdown" else min(14, max(3.2, round(len(ph) * 0.55 + 1, 1)))
    out = field({**{k: v for k, v in f.items() if k != "half"}, "placeholder": ph}, pre)
    return out.replace('class="cf__f cf-q', f'style="--w:{w:g}em" class="cf__f cf-q', 1)


def sentence(s, p, pre: str):
    """The sentences that name this page's questions, each question where its word goes, and the keys they hold."""
    by = {f["key"]: f for f in p["fields"]}
    lines = [x for x in s.get("say") or [] if any(k in by for k in re.findall(r"\{(\w+)\}", x))]
    if not lines:
        return "", set()

    def gap(b):
        """A question, with the comma or the full stop after it kept on its line."""
        key, after = b[1:].split("}")
        q = word(by[key], pre) if key in by else ""
        return f'<div class="cf-tight">{q}{esc(after)}</div>' if q and after else q + esc(after)

    fill = lambda x: "".join(gap(b) if b[:1] == "{" else esc(b) for b in re.split(r"(\{\w+\}[,.!?;:)]*)", x))
    return f'<div class="cf-say">{"".join(f"""<div class="cf-line">{fill(x)}</div>""" for x in lines)}</div>', {k for x in lines for k in re.findall(r"\{(\w+)\}", x)}


def live_form(t, s=None, pre: str = "", mode: str = "", hidden: bool = False) -> str:
    """The template's form, live, laid out as its kind. `s` is the form the other way (one page or multi-page), with
    `pre` on its ids."""
    s = as_asked(s or t["schema"])
    kind = t["kind"]
    multi = len(s["pages"]) > 1
    price, who = layout(s, kind)
    asked = 0
    pages = []

    def draw(f):
        nonlocal asked
        scored = kind == "quiz" and f.get("points") and f["kind"] in ("single", "multi", "yes_no")
        asked += 1 if scored else 0
        return field(f, pre, kind, asked if scored else 0)
    for i, p in enumerate(s["pages"]):
        name = p.get("title") or (f"Step {i + 1}" if multi else "")
        title = f'<h3 class="cf-heading cf-h2 cf__ptitle"><span>{esc(name)}</span>{"<span class=cf__pn></span>" if multi else ""}</h3>' if name else ""
        say, said = sentence(s, p, pre)
        rest = [f for f in p["fields"] if f["key"] not in said and f["key"] not in price]
        main = "".join(draw(f) for f in rest if f["key"] not in who)
        page_ = f'<fieldset class="cf__page" data-cl-step data-page="{i}"><legend class="sr-only">Page {i + 1}</legend>{title}{say}{f"""<div class="cf-fields">{main}</div>""" if main else ""}</fieldset>'
        side = f'<div class="cf-side cf-who cf-fields">{"".join(draw(f) for f in rest if f["key"] in who)}</div>' if who else ""
        pages += [side, page_] if side and rest[0]["key"] in who else [page_, side]
    prices = f'<div class="cf-side cf-price">{"".join(field(f, pre) for p in s["pages"] for f in p["fields"] if f["key"] in price)}</div>' if price else ""
    # Marketing email needs a yes: an unchecked box for news, and a plain notice about the reply.
    notice = "" if not t["news"] else ('<div class="cf__legal"><label class="cf-check"><input type="checkbox" name="_news" value="yes">'
                                        '<span>Email me product news and tips. I can unsubscribe at any time.</span></label>'
                                        '<p class="cf-text cf-help">We\'ll use your details to reply to you.</p></div>')
    end = s["end"]
    data = json.dumps({"schema": s, "use": f"{APP}/templates/forms/{t['slug']}"}, ensure_ascii=False).replace("</", "<\\/")
    flags = (f' data-pages="{mode}"' if mode else "") + (" hidden" if hidden else "")
    look = "cf-form-card" + (f" cf-k-{kind}" if kind != "classic" else "") + (" cf-beside" if price or who else "")
    return f"""<div class="{look}"><form class="cf" novalidate data-cf{flags}>
  <header class="cf-header cf__head">{'<div class="cf-bar cf__bar" hidden aria-hidden="true"><i></i></div>' if multi else ""}<h2 class="cf-heading cf-h1">{esc(s["title"])}</h2>{f'<p class="cf-text">{esc(s["intro"])}</p>' if s.get("intro") else ""}</header>
  {cover_html(s)}
  {prices}{"".join(pages)}
  {notice}
  <div class="cf-nav cf__acts"><button type="button" class="cf-btn-secondary" data-back hidden>Back</button>{'<button type="button" class="cf-text cf-help cf__later" data-later>Save and finish later</button>' if s.get("resume") else ""}<button type="button" class="cf-btn" data-next data-submit-label="{esc(s["submit"])}">{esc(s["submit"] if not multi else "Next")}</button></div>
  {'<p class="cf-text cf-help cf__later-note" hidden>On the live form, this emails a link that opens the form where they stopped.</p>' if s.get("resume") else ""}
  <div class="cf-thanks cf__end" data-cl-thanks hidden role="status"><span class="cf-thanks-mark" aria-hidden="true"></span><h3 class="cf-heading cf-h2">{esc(end["title"])}</h3><div class="cf__score" hidden></div>{f'<p class="cf-text">{esc(end["text"])}</p>' if end.get("text") else ""}{'<div class="cf__book" data-book><div class="cf__days" role="group" aria-label="Day"></div><div class="cf__times" role="group" aria-label="Time"><button type="button">9:00 am</button><button type="button">10:30 am</button><button type="button">1:00 pm</button><button type="button">3:30 pm</button></div><p class="cf-text cf-help cf__book-note" hidden>Sample times. In the live form this books the meeting on your calendar.</p></div>' if end.get("booking") else ""}<p class="cf-text cf__demo">This is a preview, so nothing was sent. <a href="{APP}/templates/forms/{t['slug']}">Use this form template</a> to take real answers.</p><button type="button" class="cf-text cf-help cf__restart">Start over</button></div>
  <script type="application/json" class="cf__data">{data}</script>
</form></div>"""


# Pages -------------------------------------------------------------------------------------------------------

def CLOSE(line1: str, line2: str, href: str, label: str) -> str:
    """The envelope that ends each page, with this page's own first line."""
    return kit.end(html.unescape(line1).rstrip("."), line2.rstrip(".").replace("Live on", "live on").replace("Start with", "start with").replace("Free for", "free for"),
                   "Every form comes with its follow-up emails. The first 30 days are free, with no card.", (label, href), ("shop", "woman-scarf-phone"))


# Who smiles beside each gallery headline: the pair is picked by the page's address, so it stays the same on every build
PAIRS = [("shop", "woman-scarf-phone"), ("woman-laughing-laptop", "man-smiling-office"), ("founders", "man-big-laugh"), ("heroR", "man-denim-shirt"), ("woman-glasses-laptop", "man-denim-shirt"),
         ("heroL", "man-explaining"), ("consult", "man-in-suit"), ("two-women-red-laptop", "man-plants-desk")]


def gallery_hero(path: str, title: str, lead: str, items, crumb: str = "", cta: str = "") -> str:
    a, b = PAIRS[sum(map(ord, path)) % len(PAIRS)]
    h, cut, box = title.partition(" for ")
    box = "for " + box if cut else next((w for w in ("form templates", "starter kit") if h.endswith(" " + w)), "")
    if not cut and box:
        h = h[: -len(box) - 1]
    first = items[0]
    name = first["name"] if len(first["name"]) < 25 else "New answer"
    who = ((a, "form", name, f"{questions(first)} questions"), (b, "mail", "Follow-up sent", "A few seconds later"))
    return kit.hero(h, box, lead, who, crumb, cta)


# The icons in the gallery's menus. The same kind of thing has the same icon in the site's Templates menu and under Emails.
FAM_ICON = {"leads": "n-trend", "booking": "clock", "money": "card", "apply": "n-user", "events": "n-cal", "feedback": "n-star",
            "quizzes": "g-quiz", "intake": "n-users", "operations": "n-check", "legal": "n-file"}
IND_ICON = {"general": "n-store", "saas": "n-code", "agency": "n-brief", "consulting": "n-chat", "legal": "n-scale", "accounting": "g-calc", "finance": "g-coins",
            "insurance": "g-umbrella", "real_estate": "n-home", "construction": "g-hammer", "solar": "g-sun", "healthcare": "n-heart", "wellness": "g-tooth", "fitness": "n-dumb",
            "beauty": "g-scissors", "education": "n-cap", "ecommerce": "n-cart", "manufacturing": "g-factory", "logistics": "g-truck", "automotive": "g-car", "hospitality": "g-bed",
            "events": "n-cal", "nonprofit": "n-hand", "hr": "n-users", "it": "g-laptop", "food": "n-fork", "creative": "g-camera", "coaching": "g-target", "pets": "g-paw",
            "faith": "g-candle", "sports": "g-trophy", "government": "g-landmark", "media": "n-news", "retail": "g-bag", "architecture": "g-ruler", "security": "g-lock",
            "agriculture": "g-sprout", "personal": "n-user"}
TEAM_ICON = {"marketing": "n-ads", "sales": "n-trend", "success": "n-smile", "support": "g-headset", "hr": "n-users", "recruiting": "g-badge", "operations": "n-check",
             "finance": "g-coins", "it": "g-laptop", "product": "g-box", "founders": "n-rocket", "events": "n-cal", "teachers": "n-cap", "care": "n-heart",
             "volunteers": "n-hand", "personal": "n-user"}


def go_row(label: str, href: str, n: int, ic: str = "", on: bool = False, sub: bool = False) -> str:
    """A page in one of the gallery's menus. A `sub` sits under the row above it."""
    return (f'<a class="tdd__opt{" tdd__opt--sub" if sub else ""}" href="{href}"{" aria-current=\"page\"" if on else ""}>{kit.icon(ic) if ic else ""}'
            f'<span>{esc(label)}</span><small>{n:,}</small></a>')


def go_menu(title: str, rows: list[str], here: str = "", ic: str = "") -> str:
    """A dropdown of pages. Its button says which one you're on."""
    return (f'<div class="tdd tdd--go{" is-on" if here else ""}"><button type="button" class="tdd__btn" aria-haspopup="true" aria-expanded="false" aria-label="{esc(f"{title}: {here}" if here else title)}">'
            f'{kit.icon(ic) if ic else ""}<b class="tdd__t">{esc(here or title)}</b><svg class="tsty__chev" aria-hidden="true"><use href="#i-chev"/></svg></button>'
            f'<div class="tdd__list" role="group" aria-label="{esc(title)}">{"".join(rows)}</div></div>')


def menus(current, ind: str = "") -> str:
    """Category, Industry and Team. A group shows its own categories under it, and an industry its smaller ones. On a
    category's page the Industry menu keeps the category; `ind` is the industry already picked there."""
    kind, cur = current
    here = lambda k: label_of(k, cur) if kind == k else ""
    fam = cur if kind == "family" else CAT_FAM.get(cur) if kind == "category" else None
    cats = [go_row("All categories", "/templates", len(T), "n-grid", kind == "all")]
    for f in HAS_PAGE["family"]:
        cats.append(go_row(label_of("family", f), path_of("family", f), N["family"][f], FAM_ICON[f], kind == "family" and cur == f))
        if f == fam:
            cats += [go_row(label_of("category", c), path_of("category", c), N["category"][c], "", kind == "category" and cur == c and not ind, True) for c in HAS_PAGE["category"] if CAT_FAM[c] == f]
    cats.append(go_row("Multi-page forms", path_of("pages", "multi"), N["pages"]["multi"], "n-layers", kind == "pages"))
    both = [(i, items) for c, i, items in combos() if kind == "category" and c == cur]
    if both:
        inds = [go_row("All industries", path_of("category", cur), N["category"][cur], "n-grid")]
        inds += [go_row(IND_LABEL[i], combo_path(cur, i), len(items), IND_ICON[i], i == ind) for i, items in both]
    else:
        par = cur if kind == "industry" else SUB_PARENT.get(cur) if kind == "sub" else None
        inds = [go_row("All industries", "/templates", len(T), "n-grid")]
        for i in HAS_PAGE["industry"]:
            if COUNT.get(i, 0) < MIN and par != i:
                continue
            inds.append(go_row(label_of("industry", i), path_of("industry", i), N["industry"].get(i, 0), IND_ICON[i], kind == "industry" and cur == i))
            if i == par:
                inds += [go_row(label_of("sub", x), path_of("sub", x), N["sub"][x], "", kind == "sub" and cur == x, True) for x in HAS_PAGE["sub"] if SUB_PARENT[x] == i]
    teams = [go_row("All teams", "/templates", len(T), "n-grid")] + [go_row(label_of("team", x), path_of("team", x), N["team"][x], TEAM_ICON[x], kind == "team" and cur == x) for x in HAS_PAGE["team"]]
    ind_ic = IND_ICON[ind] if ind else IND_ICON.get(cur if kind == "industry" else SUB_PARENT.get(cur, "") if kind == "sub" else "", "")
    return (go_menu("Category", cats, here("family") or here("category") or ("Multi-page forms" if kind == "pages" else ""), FAM_ICON.get(fam, "n-layers" if kind == "pages" else ""))
            + go_menu("Industry", inds, IND_LABEL[ind] if ind else here("industry") or here("sub"), ind_ic)
            + go_menu("Team", teams, here("team"), TEAM_ICON[cur] if kind == "team" else ""))


# The filters worked out from each form, as chips: within a menu they widen, across menus they narrow.
CHIP_MENUS = [("kind", FORM_KINDS), ("does", DATA["does"]), ("feature", DATA["features"]), ("length", DATA["lengths"])]
CHIP_SKIP = {("does", "follow-up"), ("feature", "booking"), ("feature", "score"), ("feature", "hidden")}


CHIP_TITLE = {"kind": "Kind", "does": "What it does", "feature": "Features", "length": "Length"}


def dropdown(title: str, opts: list[str], multi: bool, attrs: str = "") -> str:
    """A menu button and its list of picks. The options are buttons."""
    return (f'<div class="tdd"{" data-multi" if multi else ""}{attrs}><button type="button" class="tdd__btn" aria-haspopup="true" aria-expanded="false">'
            f'<b class="tdd__t">{esc(title)}</b><span class="tdd__n" hidden></span><svg class="tsty__chev" aria-hidden="true"><use href="#i-chev"/></svg></button>'
            f'<div class="tdd__list" role="group" aria-label="{esc(title)}">{"".join(opts)}</div></div>')


def chips_for(items) -> str:
    """The filters: one dropdown per menu, with the values that narrow these templates."""
    out = []
    for m, values in CHIP_MENUS:
        key = {"kind": "kind", "does": "does", "feature": "features", "length": "length"}[m]
        opts = []
        for v in values:
            if (m, v["id"]) in CHIP_SKIP:
                continue
            n = sum(1 for t in items if (v["id"] in t[key] if isinstance(t[key], list) else t[key] == v["id"]))
            if n >= 2 and n < len(items):
                opts.append(f'<button type="button" class="tdd__opt" data-m="{m}" data-v="{v["id"]}" aria-pressed="false"><span>{esc(v["label"])}</span><small>{n}</small></button>')
        if opts:
            out.append(dropdown(CHIP_TITLE[m], opts, True))
    return "".join(out)


def describe_box() -> str:
    return f"""<form class="tdesc" action="{APP}/forms/new" method="get" data-desc>
          <label class="tdesc__l" for="tdesc-in">Need something else? Describe the form you need.</label>
          <div class="tdesc__row"><input id="tdesc-in" class="tdesc__in" name="ask" maxlength="300" placeholder="A deposit form for custom cake orders" autocomplete="off"><button class="btn btn--primary" type="submit">Build with AI</button></div>
          <div class="tdesc__picks" hidden data-desc-picks></div>
          <div class="tdesc__own"><span>Already use Claude or ChatGPT?</span>{kit.own_ai(size="")}</div>
        </form>"""


def pages_switch(way: str, kept: bool = False) -> str:
    """One page or Multi-page: every card in a gallery, or the form on its own page. `kept` starts on the last pick."""
    names = {"one": "One page", "multi": "Multi-page"}
    opts = "".join(f'<button type="button" role="radio" data-way="{m}" aria-checked="{"true" if m == way else "false"}" tabindex="{0 if m == way else -1}">{names[m]}</button>' for m in names)
    return f'<div class="tpgs" role="radiogroup" aria-label="Pages" data-pgs="{way}"{" data-kept" if kept else ""}>{opts}</div>'


EMAIL_COUNT = len(json.loads((ROOT / "tools" / "emails.json").read_text())["templates"])
# Cards shown before Show more (forms.js and forms.css know the same number).
BATCH = 24


def switch(on: str) -> str:
    """Forms, Emails or Workflows: the three parts of the gallery, over its menus."""
    halves = [("forms", "n-form", "/templates", "Forms"), ("emails", "n-mail", "/email-templates", "Emails"), ("workflows", "n-flow", "/workflow-templates", "Workflows")]
    return ('<nav class="tswitch" aria-label="Templates">' + "".join(
        f'<a href="{h}"{" aria-current=\"true\"" if k == on else ""}>{kit.icon(ic)}{n}</a>' for k, ic, h, n in halves) + "</nav>")


def frame(on: str, menus_: str, search: str, tools: str, grid: str, noun: str, n: int, after: str = "", top: str = "") -> str:
    """A gallery page: Forms or Emails and the search, then the menus and the tools, then the cards. Under 1,024px the
    tools wait behind Filters."""
    filters = f'<button type="button" class="tdd__btn tfbtn" data-tools aria-expanded="false" aria-controls="ttools">{kit.icon("filter")}Filters</button>' if tools else ""
    return f"""<section class="tgal" id="all">
    <div class="wrap tgal__in">
      <div class="tgal__head"><div class="tgal__top">
        {switch(on)}
        <label class="tsearch"><span class="sr-only">{search}</span><svg aria-hidden="true"><use href="#i-search"/></svg><input type="search" placeholder="{search}" data-search></label>
      </div>
      <div class="tgal__bar">
        <nav class="tdds tdds--go" aria-label="{noun.capitalize()} menus">{menus_}{filters}</nav>
        {f'<div class="tgal__tools" id="ttools">{tools}</div>' if tools else ""}
      </div></div>
      {top}
      <p class="tcount" role="status" hidden data-count-line><span data-count>{n:,}</span> {noun}s <button type="button" class="more" data-clear>Clear</button></p>
      {grid}
      <p class="tmore" hidden data-more><button type="button" class="btn btn--outline">Show more</button></p>
      <div class="tnone" hidden data-none><p>No matches.</p><button type="button" class="more" data-clear>Clear the search</button></div>
      {after}
    </div>
  </section>"""


def gallery(current, items, way: str = "one", top: str = "", ind: str = "") -> str:
    tools = f'<div class="tdds" role="group" aria-label="Filters">{chips_for(items)}</div><div class="tbar__r">{style_bar("paper", own=True)}{pages_switch(way, kept=way == "one")}</div>'
    grid = f'<div class="tgrid" data-grid data-noun="form template" data-pages="{way}">{"".join(card(t) for t in items)}</div>'
    return frame("forms", menus(current, ind), "Search form templates", tools, grid, "form template", len(items), describe_box(), top)


INTROS = {
    "general": "Contact forms, sign-ups, feedback and surveys that work for any business.",
    "saas": "Demo requests, trials, onboarding and product feedback for software teams.",
    "agency": "Project inquiries, client intake and creative briefs for agencies.",
    "consulting": "Consultation requests, discovery questions and proposals for consultants.",
    "legal": "Case reviews, client intake and document requests for law firms.",
    "accounting": "Tax intake, bookkeeping quotes and year-end checklists for accountants.",
    "finance": "Financial reviews, risk quizzes and loan applications for advisors and lenders.",
    "insurance": "Quote requests, claims and policy reviews for insurance teams.",
    "real_estate": "Home valuations, buyer inquiries, showings and rental applications for agents and landlords.",
    "construction": "Free estimates, service calls and remodel planners for contractors.",
    "solar": "Savings checks, energy audits and charger installs for energy companies.",
    "healthcare": "Appointment requests, patient intake and feedback for clinics.",
    "wellness": "New patient bookings, consultations and waivers for dental and wellness practices.",
    "fitness": "Trial classes, memberships, bookings and waivers for gyms and salons.",
    "education": "Course inquiries, applications, feedback and quizzes for schools and trainers.",
    "ecommerce": "Wholesale inquiries, product quizzes, returns and reviews for online stores.",
    "manufacturing": "Requests for quote, samples and supplier onboarding for manufacturers.",
    "logistics": "Freight quotes, carrier onboarding and driver applications for logistics teams.",
    "automotive": "Test drives, trade-ins and service bookings for dealers and shops.",
    "hospitality": "Event inquiries, catering, reservations and guest feedback for hotels and restaurants.",
    "events": "Registration, speaker calls, sponsor inquiries and post-event surveys.",
    "nonprofit": "Volunteer sign-ups, pledges, grant applications and RSVPs for nonprofits.",
    "hr": "Job applications, onboarding, engagement surveys and reviews for HR teams.",
    "it": "IT assessments, support tickets and security quizzes for IT providers.",
    "beauty": "Bookings, consultations and consent forms for salons, spas and studios.",
    "food": "Reservations, catering requests and orders for restaurants, caterers and bakeries.",
    "creative": "Inquiries, briefs and bookings for photographers, video makers and design studios.",
    "coaching": "Discovery calls, intake and check-ins for coaches.",
    "pets": "Appointments, intake and boarding forms for vets, groomers and pet sitters.",
    "faith": "Sign-ups, prayer requests and volunteer forms for churches and faith groups.",
    "sports": "Registrations, tryouts and waivers for clubs and leagues.",
    "government": "Requests, permits and feedback for cities and public services.",
    "media": "Pitches, subscriptions and reader surveys for publishers and podcasts.",
    "retail": "Orders, returns and loyalty sign-ups for shops.",
    "architecture": "Project inquiries and briefs for architects and interior designers.",
    "security": "Quotes, site surveys and incident reports for security companies.",
    "agriculture": "Orders, quotes and visit requests for farms and growers.",
    "personal": "RSVPs, sign-ups and planners for life outside work.",
}

FAM_INTRO = {
    "leads": "Contact forms, demo requests, quotes and consultations that turn visitors into leads.",
    "booking": "Appointments, bookings, reservations and rentals that land on your calendar.",
    "money": "Orders, payments, donations and calculators that show a price.",
    "apply": "Applications, registrations, sign-ups and memberships with everything you need to say yes.",
    "events": "Event registration, RSVPs, webinars and calls for speakers.",
    "feedback": "Surveys, feedback, NPS and reviews that tell you what to fix and what to keep.",
    "quizzes": "Quizzes, scorecards and product finders that score each answer and show a result.",
    "intake": "Intake and onboarding forms that collect what you need before the first meeting.",
    "operations": "Requests, reports, checklists and inspections for the work behind the scenes.",
    "legal": "Consent forms, waivers and releases with a signature on file.",
}

TEAM_TITLE = {
    "marketing": "Form templates for marketing teams", "sales": "Form templates for sales teams", "success": "Form templates for customer success teams",
    "support": "Form templates for support teams", "hr": "Form templates for HR teams", "recruiting": "Form templates for recruiters",
    "operations": "Form templates for operations teams", "finance": "Form templates for finance teams", "it": "Form templates for IT teams",
    "product": "Form templates for product teams", "founders": "Form templates for founders and owners", "events": "Form templates for event organizers",
    "teachers": "Form templates for teachers and trainers", "care": "Form templates for care staff", "volunteers": "Form templates for volunteer leads",
    "personal": "Personal form templates",
}
TEAM_INTRO = {
    "marketing": "Sign-ups, downloads, webinars and surveys that grow your list and show what people want.",
    "sales": "Demo requests, quotes and consultations that qualify each lead and book the meeting.",
    "success": "Onboarding, check-ins, NPS and feedback that keep customers happy.",
    "support": "Tickets, bug reports and requests with the details you need to help.",
    "hr": "Onboarding, time off, engagement surveys and reviews for your people.",
    "recruiting": "Job applications, referrals and interview scorecards.",
    "operations": "Intake, requests, checklists and reports that keep work moving.",
    "finance": "Applications, intake and checklists for finance work.",
    "it": "Support tickets, assessments and requests for IT teams.",
    "product": "Feature requests, bug reports, beta sign-ups and research surveys.",
    "founders": "The forms a small business needs first: contact, quotes, bookings and feedback.",
    "events": "Registration, speakers, sponsors, volunteers and surveys after the event.",
    "teachers": "Course inquiries, applications, feedback and quizzes.",
    "care": "Appointments, intake, consent and feedback for patients and clients.",
    "volunteers": "Volunteer sign-ups, RSVPs and applications.",
    "personal": "RSVPs, sign-ups and planners for life outside work.",
}


KITS = DATA.get("kits", [])
KIT_OF = {k["industry"]: k for k in KITS}
BY_ID = {t["id"]: t for t in T}
SHARED_NAMES = {t["name"] for t in T if sum(x["name"] == t["name"] for x in T) > 1}  # their page titles also say the industry


# A category inside one industry ("Quote form templates for construction"), when 3 or more templates fit.
COMBO_MIN = 3


_COMBOS = None


def combos():
    global _COMBOS
    if _COMBOS is not None:
        return _COMBOS
    out = []
    for c in HAS_PAGE["category"]:
        for i in HAS_PAGE["industry"]:
            items = [t for t in ORDERED if c in t["categories"] and i in t["industries"]]
            if len(items) >= COMBO_MIN and len(items) < N["category"][c]:
                out.append((c, i, items))
    _COMBOS = out
    return out


def combo_path(c: str, i: str) -> str:
    return f"/templates/category/{c}/{ind_slug(i)}"


def combo_page(c: str, i: str, items) -> None:
    path = combo_path(c, i)
    who = "any business" if i == "general" else low(IND_LABEL[i])
    title = f"{cat_title(c)} for {who}"
    intro = f"{len(items)} free {low(CAT_LABEL[c])} form templates for {who}, like {and_list([t['name'] for t in items[:3]])}."
    crumb = f'<nav class="tcrumb" aria-label="Breadcrumb"><a href="/templates">Form templates</a><span aria-hidden="true">/</span><a href="{path_of("category", c)}">{esc(CAT_LABEL[c])}</a><span aria-hidden="true">/</span><span>{esc(IND_LABEL[i])}</span></nav>'
    body = f"""{gallery_hero(path, title, intro + " Try each one, then use it in a click.", items, crumb, f'<p class="sp-cta">{kit.own_ai()}</p>')}
  {gallery(("category", c), items, ind=i)}
  {CLOSE(esc(title) + ".", "Live on your site in a click.", APP + "/signup", "Start free trial")}"""
    page(path, [f"Free {title}", title, title.replace(" form templates for ", " forms for ")], intro, body, [crumbs([("Form templates", "/templates"), (CAT_LABEL[c], path_of("category", c)), (IND_LABEL[i], path)])])


def kit_strip(industry: str) -> str:
    k = KIT_OF.get(industry)
    if not k:
        return ""
    names = and_list([BY_ID[x]["name"] for x in k["templates"]])
    return f'<a class="tkit" href="/templates/kits/{k["id"]}"><span class="tkit__l">Starter kit</span><b>{esc(k["name"])}</b><span class="tkit__t">{esc(names)}</span><span class="tkit__go">See the kit <span class="nudge" aria-hidden="true">&rarr;</span></span></a>'


def kit_page(k) -> None:
    items = [BY_ID[x] for x in k["templates"]]
    path = f"/templates/kits/{k['id']}"
    ind = k["industry"]
    use = f"{APP}/templates/forms?kit={k['id']}"
    crumb = f'<nav class="tcrumb" aria-label="Breadcrumb"><a href="/templates">Form templates</a><span aria-hidden="true">/</span><a href="{path_of("industry", ind)}">{esc(IND_LABEL[ind])}</a><span aria-hidden="true">/</span><span>Starter kit</span></nav>'
    lead = f"The {len(items)} forms to start with: {and_list([x['name'] for x in items])}. Add them all in one click, in one style, each with its follow-up ready to turn on."
    body = f"""{gallery_hero(path, k["name"], lead, items, crumb, kit.buttons((f"Use all {len(items)}", use), more=kit.own_ai()))}
  <section class="section">
    <div class="wrap"><div class="tgrid tgrid--3">{"".join(card(x) for x in items)}</div></div>
  </section>
  {CLOSE(esc(k["name"]) + ".", "Live on your site in a click.", use, f"Use all {len(items)}")}"""
    page(path, [f"{k['name']}: {len(items)} free form templates", f"{k['name']}: {len(items)} form templates", k["name"]], f"The {len(items)} forms to start with: {and_list([x['name'] for x in items])}. Free, ready to use in one click.", body, [crumbs([("Form templates", "/templates"), (IND_LABEL[ind], path_of("industry", ind)), (k["name"], path)])])


def list_page(kind: str, v: str, title: str, intro: str, trail: list, seo=None) -> None:
    items = items_of(kind, v)
    path = path_of(kind, v)
    crumb = "".join(f'<a href="{p}">{esc(n)}</a><span aria-hidden="true">/</span>' for n, p in trail)
    crumbs_ = f'<nav class="tcrumb" aria-label="Breadcrumb"><a href="/templates">Form templates</a><span aria-hidden="true">/</span>{crumb}<span>{esc(label_of(kind, v))}</span></nav>'
    body = f"""{gallery_hero(path, title, intro + " Try each one, then use it in a click.", items, crumbs_, f'<p class="sp-cta">{kit.own_ai()}</p>')}
  {gallery((kind, v), items, "multi" if kind == "pages" else "one", kit_strip(v) if kind == "industry" else "")}
  {CLOSE(esc(title) + ".", "Live on your site in a click.", APP + "/signup", "Start free trial")}"""
    page(path, seo or [f"Free {title}", title], f"{len(items)} free form templates. {intro}", body, [crumbs([("Form templates", "/templates")] + trail + [(label_of(kind, v), path)])])


def cat_title(c: str) -> str:
    lab = CAT_LABEL[c]
    return f"{lab} templates" if lab.lower().endswith(" form") or lab.lower() == "form" else f"{lab} form templates"


def cat_intro(c: str) -> str:
    items = items_of("category", c)
    names = [t["name"] for t in items[:3]]
    return f"{len(items)} free {low(CAT_LABEL[c])} form templates, like {and_list(names)}."



def industry_page(i):
    v = i["value"]
    lab = i["label"]
    list_page("industry", v, f"{lab} form templates", INTROS.get(v, f"Forms for {low(lab)}."), [])


def sub_page(x: str):
    par = SUB_PARENT[x]
    list_page("sub", x, f"{SUB_LABEL[x]} form templates", f"Forms for {low(SUB_LABEL[x])}: {INTROS.get(par, '')[0].lower()}{INTROS.get(par, '')[1:]}", [(IND_LABEL[par], path_of("industry", par))])


def family_page(f: str):
    lab = FAM_LABEL[f]
    # A few families share a name with a category or an industry, so their page titles say more.
    same = lab in CAT_LABEL.values() or lab in IND_LABEL.values()
    list_page("family", f, f"{lab} form templates", FAM_INTRO[f], [], [f"{len(items_of('family', f))} free {low(lab)} form templates"] if same else None)


def category_page(c: str):
    list_page("category", c, cat_title(c), cat_intro(c), [(FAM_LABEL[CAT_FAM[c]], path_of("family", CAT_FAM[c]))])


def team_page(x: str):
    list_page("team", x, TEAM_TITLE[x], TEAM_INTRO[x], [], ["Free form templates for personal use"] if x == "personal" else None)


LOGOS = [("hubspot.svg", "HubSpot"), ("salesforce.svg", "Salesforce"), ("omniscient.svg", "Omniscient"), ("pipedrive.png", "Pipedrive"), ("attio.png", "Attio"),
         ("slack.svg", "Slack"), ("gmail.svg", "Gmail"), ("mailchimp.svg", "Mailchimp"), ("typeform.svg", "Typeform"), ("googlesheets.svg", "Google Sheets"), ("notion.svg", "Notion"),
         ("stripe.svg", "Stripe"), ("zapier.svg", "Zapier"), ("webflow.svg", "Webflow"), ("wordpress.svg", "WordPress"), ("framer.svg", "Framer")]
KINDS_SHOWN = list(KIND)
# What a form can do. The drawing of each is in assets/recook/forms.js.
FEATS = [
    ("logic", "Show-if logic", "Ask the next question only when an earlier answer calls for it."),
    ("pages", "Pages and progress", "Split long forms into pages with a progress bar."),
    ("score", "Scores and results", "Turn answers into a score and show each person what it means."),
    ("sign", "Files and signatures", "Take uploads up to 10 MB and signatures drawn on any screen."),
    ("book", "Booking", "Open your calendar on the thank-you screen, with name and email filled in."),
    ("consent", "Consent by region", "An opt-in box where the law asks for one, a short notice everywhere else."),
    ("contact", "Every answer a contact", "The company comes from the work email, the campaign from the link."),
    ("guard", "Spam stays out", "A hidden trap, rate limits and temporary emails refused."),
]
# The question types in six groups, each with its icon in KIND_ICON.
KIND_GROUPS = [
    ("text", "Words and numbers", ("short_text", "long_text", "number", "money", "url", "statement", "hidden")),
    ("pick", "Choices", ("single", "multi", "dropdown", "yes_no", "agree", "ranking", "matrix")),
    ("rate", "Ratings", ("rating", "nps", "scale", "smileys", "thumbs", "slider", "range", "points")),
    ("who", "People and dates", ("name", "email", "phone", "address", "date", "date_range", "time", "times")),
    ("doc", "Files and tables", ("file", "signature", "terms", "table", "rows")),
    ("pay", "Orders and payments", ("products", "amount", "calc", "payment")),
]
assert sorted(k for _, _, ks in KIND_GROUPS for k in ks) == sorted(KIND), "every question type belongs to one group"
KIND_ICON = {
    "text": '<path d="M5 6.5V5h14v1.5M12 5v14M9.5 19h5"/>',
    "pick": '<rect x="3.5" y="5" width="6" height="6" rx="1.8"/><path d="m5.2 8 1.1 1.1 1.8-2.2M13 8h7.5M13 16h7.5"/><rect x="3.5" y="13" width="6" height="6" rx="1.8"/>',
    "rate": '<path d="m12 4 2.4 5 5.5.8-4 3.9 1 5.5-4.9-2.6-4.9 2.6 1-5.5-4-3.9 5.5-.8z"/>',
    "who": '<circle cx="12" cy="8.2" r="3.7"/><path d="M4.8 19.5c.8-3.6 3.6-5.4 7.2-5.4s6.4 1.8 7.2 5.4"/>',
    "doc": '<path d="M13.5 3.5H7A1.5 1.5 0 0 0 5.5 5v14A1.5 1.5 0 0 0 7 20.5h10a1.5 1.5 0 0 0 1.5-1.5V8.5zM13.5 3.5v5h5M9 13h6M9 16.5h4"/>',
    "pay": '<rect x="3.5" y="5.5" width="17" height="13" rx="2.5"/><path d="M3.5 10h17M7 14.5h3.5"/>',
}


def stage(t, tid: str) -> str:
    """The form in its style, with the other way (one page or multi-page) beside it, hidden until Pages picks it."""
    alt = t["alt"]
    other = "multi" if t["pages"] == "one" else "one"
    forms = live_form(t, mode=t["pages"]) + live_form(t, alt, "alt-", other, True)
    return f"""<div class="fth" data-s="{tid}" data-stage>
          <div class="cf-page">
          {forms}
          </div>
        </div>"""


def logos() -> str:
    return '<ul class="tlogos">' + "".join(f'<li><img src="/assets/logos/{f}" alt="{esc(n)}" width="28" height="28" loading="lazy"></li>' for f, n in LOGOS) + "</ul>"


def scene(name: str, cls: str = "") -> str:
    """One of the form pages' line drawings (assets/recook/forms.js). It plays once, and again when its card is pointed at."""
    return f'<div class="{f"rc-fig {cls}".strip()}" data-fig="{name}" data-figs="forms" data-once aria-hidden="true"></div>'


def kinds_grid() -> str:
    svg = lambda k: f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{KIND_ICON[k]}</svg>'
    return '<div class="tkinds">' + "".join(f'<div><h3>{svg(k)}{esc(name)}</h3><ul>{"".join(f"<li>{esc(KIND[x])}</li>" for x in ks)}</ul></div>' for k, name, ks in KIND_GROUPS) + "</div>"


def feat_grid() -> str:
    return '<ul class="tscenes tscenes--4">' + "".join(f'<li data-replay>{scene(f)}<div><h3 class="h3">{esc(a)}</h3><p>{esc(b)}</p></div></li>' for f, a, b in FEATS) + "</ul>"


def steps(t) -> str:
    one = "It opens in Claritia, in the style you picked. Take out the health record questions first, because Claritia doesn't publish those yet." if t["held"] else "It opens in Claritia ready to go, in the style you picked. Answers are linked to your contact fields and the form goes live."
    two = ("sign", "Read it with your team", "Go through the questions with whoever looks after privacy at your practice, and keep only what you need to reply.") if t["phi"] else ("connect", "Connect your tools", "Send answers to HubSpot, Salesforce or Omniscient, add your booking link to the thank-you, and tell your team in Slack.")
    three = ("share", "Share it anywhere", "Send the link, or add one line to Webflow, WordPress, Framer or any page. Every answer lands as a contact.")
    return '<ol class="tscenes tscenes--3">' + "".join(
        f'<li data-replay>{scene(f)}<div><span class="tscenes__n">{n}</span><h3 class="h3">{esc(a)}</h3><p>{esc(b)}</p></div></li>'
        for n, (f, a, b) in enumerate((("golive", "Use the form template", one), two, three), 1)
    ) + "</ol>"


def short_labels(t, n=4):
    out = []
    for f in fields_of(t):
        lab = f["label"].strip()
        if f["kind"] in ("statement", "hidden", "agree", "signature") or "?" in lab or len(lab.split()) > 3:
            continue
        out.append(lab[0].lower() + lab[1:] if not lab[:2].isupper() else lab)
        if len(out) >= n:
            break
    return out


def and_list(xs):
    return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " and " + xs[-1]


def describe(t) -> str:
    labs = short_labels(t)
    asks = f" It asks for {and_list(labs)}" + (f", plus {questions(t) - len(labs)} more questions" if questions(t) > len(labs) else "") + "." if labs else ""
    return f"{t['blurb']}{asks} Use this free form template as it is, or change any question, the style and the thank-you screen, then share it or put it on your site."


def faqs(t):
    name = t["name"]
    low = name.lower()
    labs = short_labels(t, 6)
    qa = [
        (f"Can I customize the {low} form?", f"Yes. Add, remove and reorder questions, change the wording and options, and set which ones are required. Pick one of {len(THEMES)} styles or your own color. Tailor can also rewrite the wording for your business from one sentence."),
        (f"What does the {low} form collect?", (f"It asks for {and_list(labs)}" + (f", plus {questions(t) - len(labs)} more questions" if questions(t) > len(labs) else "") + ". You can add or remove any of them.") if labs else f"It has {questions(t)} questions, listed on this page. You can add or remove any of them."),
        (f"Is the {low} form mobile-friendly?", "Yes. Every form fits phones, tablets and computers, and works with a keyboard and screen readers."),
        (f"Is the {low} form template free?", "Yes. Every form template is free on every plan and in the 30-day trial. Use it, change it and share it as often as you like."),
        ("Where do the answers go?", "Each answer is saved in Claritia with the page and campaign the visitor came from." + ("" if t["phi"] else " From there it can sync to HubSpot, Salesforce or Omniscient.")),
        ("How do I put it on my website?", "Share the link, or paste one line of code where the form should show. It fits any website, including Webflow, WordPress, Framer and plain HTML."),
    ]
    if t["phi"]:
        qa.append(("Can it collect health information?", "Not health records, for now. This form asks about things like medicines or conditions, and Claritia doesn't publish those questions yet. Take them out and the rest is ready to use, so people can reach you and share the details in your own care system." if t["held"] else "Keep it to contact details and the reason someone is reaching out. Claritia isn't set up to hold health records yet, so ask for medical details in your own care system."))
    elif t["news"]:
        qa.append(("Does it ask for consent?", "Yes. Visitors in the EU, the UK and other strict regions see an opt-in box; everyone else sees a short notice. Claritia saves the exact words each person saw."))
    return qa


def faq_block(qa, head="Questions") -> str:
    return f"""<section class="section">
    <div class="wrap faq">
      <div class="faq__head reveal"><h2 class="h2">{head}</h2><p class="lead">Something else? <a href="mailto:hello@tryclaritia.com">hello@tryclaritia.com</a></p></div>
      <div class="qa reveal" data-delay="1">{"".join(f'<details><summary>{esc(q)} <svg aria-hidden="true"><use href="#i-plus"/></svg></summary><p>{esc(a)}</p></details>' for q, a in qa)}</div>
    </div>
  </section>"""


# The panel beside the form: its questions, each with an icon, and where an answer goes (assets/forms.js, "The panel").
# Icons for the kinds of question that need their own; the rest wear their group's (KIND_ICON).
ROW_ICON = {
    "single": '<circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="3" fill="currentColor" stroke="none"/>',
    "yes_no": '<rect x="3" y="7" width="18" height="10" rx="5"/><circle cx="16" cy="12" r="2.6" fill="currentColor" stroke="none"/>',
    "multi": '<rect x="4.5" y="4.5" width="15" height="15" rx="4"/><path d="m8.5 12.2 2.4 2.4 4.6-5"/>',
    "dropdown": '<rect x="3.5" y="6.5" width="17" height="11" rx="3"/><path d="m13.5 11 2 2 2-2M7 12h3"/>',
    "slider": '<path d="M3.5 12h5M15.5 12h5"/><circle cx="12" cy="12" r="3.5"/>',
    "calc": '<rect x="5" y="3.5" width="14" height="17" rx="2.5"/><path d="M8.5 7.5h7M8.7 12v.1M12 12v.1M15.3 12v.1M8.7 16v.1M12 16v.1M15.3 16v.1"/>',
    "date": '<rect x="4" y="5.5" width="16" height="14.5" rx="3"/><path d="M4 10h16M8.5 3.5v4M15.5 3.5v4M8.5 14.5h3"/>',
    "time": '<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/>',
    "email": '<rect x="3.5" y="5.5" width="17" height="13" rx="3"/><path d="m4.5 8 7.5 5.5L19.5 8"/>',
    "phone": '<path d="M7 3.8 9.6 8 7.8 10c1.2 2.6 3.4 4.8 6.1 6.1l2-1.8 4.3 2.6c0 2-1.6 3.5-3.5 3.500C10 20 4 14 3.7 7.3 3.7 5.4 5 3.8 7 3.800z"/>',
    "address": '<path d="M12 20.500s-6.5-5.6-6.5-10.500a6.5 6.5 0 0 1 13 0c0 4.9-6.5 10.5-6.5 10.500z"/><circle cx="12" cy="10" r="2.3"/>',
    "file": '<path d="M12 15.500v-10M8 9l4-4 4 4M5 15v3a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2v-3"/>',
    "signature": '<path d="M3.5 17c3-1 5.5-9 7.5-9s-1.5 7.5.5 7.5 2.5-3 4-3 .5 2.5 5 2M4 20.500h16"/>',
    "url": '<path d="M10 14a4 4 0 0 0 5.7 0l3-3A4 4 0 0 0 13 5.300l-1 1M14 10a4 4 0 0 0-5.7 0l-3 3A4 4 0 0 0 11 18.700l1-1"/>',
    "ranking": '<path d="M7 19V5M4 8l3-3 3 3M13 7h7M13 12h5M13 17h3"/>',
    "table": '<rect x="4" y="5" width="16" height="14" rx="2.5"/><path d="M4 10h16M10 10v9"/>',
}
ROW_ICON |= {"number": '<path d="M9.5 4.5 7.5 19.500M16.5 4.500l-2 15M4.5 9.500h15M4 14.500h15"/>', "range": ROW_ICON["slider"], "scale": ROW_ICON["slider"], "times": ROW_ICON["date"], "date_range": ROW_ICON["date"], "rows": ROW_ICON["table"], "matrix": ROW_ICON["table"]}
STEP_ICON = {
    "person": KIND_ICON["who"],
    "mail": ROW_ICON["email"],
    "cal": ROW_ICON["date"],
    "score": KIND_ICON["rate"],
    "pdf": KIND_ICON["doc"],
    "later": ROW_ICON["time"],
    "skip": '<path d="M4 7h6c4 0 4 10 8 10h2M17 14l3 3-3 3M4 17h5"/>',
}
FIRST_ROWS = 6
SIDE_PEOPLE = ["man-smiling-office", "woman-laughing-laptop", "woman-glasses-laptop", "two-women-red-laptop", "woman-laptop-smile", "man-plants-desk"]


def line_icon(d: str) -> str:
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'


def question_rows(s) -> str:
    """Every question with its icon. Pressing one goes to it in the form; an answered one gets a check."""
    paged, rows, n = len(s["pages"]) > 1, [], 0
    for i, pg in enumerate(s["pages"]):
        qs = [f for f in pg["fields"] if is_shown(f) and f["kind"] not in ("statement", "terms")]
        if qs and paged:
            rows.append(f'<li class="tq__page{" is-more" if n >= FIRST_ROWS else ""}">{esc(pg.get("title") or f"Page {i + 1}")}</li>')
        for f in qs:
            n += 1
            d = ROW_ICON.get(f["kind"]) or KIND_ICON[next(k for k, _, ks in KIND_GROUPS if f["kind"] in ks)]
            live = f'<output data-tq-live>{"$0" if f.get("format") == "money" else "0"}</output>' if f["kind"] == "calc" else ""
            rows.append(f'<li class="{"tq--calc" if live else ""}{" is-more" if n > FIRST_ROWS else ""}" style="--i:{min(n, FIRST_ROWS)}"><button type="button" data-tq="{f["key"]}"><span class="tq__i">{line_icon(d)}</span>'
                        f'<span class="tq__t">{esc(f["label"])}<small>{esc(KIND[f["kind"]])}</small></span>{live or """<span class="tq__ok" aria-hidden="true"></span>"""}</button></li>')
    more = f'<button type="button" class="tq__more" data-tq-more aria-expanded="false"><span>All {n} questions</span><svg aria-hidden="true"><use href="#i-chev"/></svg></button>' if n > FIRST_ROWS else ""
    return f"""<div class="tbox tq" data-tq-box>
          <div class="tq__head"><h2 class="tbox__t">Questions included</h2><span class="tq__count"><svg viewBox="0 0 20 20" aria-hidden="true"><circle cx="10" cy="10" r="8"/><circle cx="10" cy="10" r="8" pathLength="100" data-tq-ring/></svg><span data-tq-n>{n}</span></span></div>
          <ol class="tq__l">{"".join(rows)}</ol>{more}
        </div>"""


def next_steps(t) -> str:
    """Where one answer goes, as a path that lights up: a photo, then a step for each thing this form does."""
    s = t["schema"]
    logo = lambda *n: '<span class="tn__logos">' + "".join(f'<img src="/assets/logos/{x}.svg" alt="{x.capitalize().replace("Hubspot", "HubSpot")}" width="18" height="18">' for x in n) + "</span>"
    # A form that asks for no email saves its answers without a contact.
    items = [("pdf", "Saved answers", "Every answer, with its page and campaign", "") if "anonymous" in t["does"] else
             ("person", "Contact record", "Answers, page and consent in one place" if t["news"] else "Answers, page and campaign in one place", "")]
    if s["end"].get("score"):
        items.append(("score", "Personal score", "A result and what it means", ""))
    if not t["phi"]:
        items.append(("", "CRM sync", "A copy in your own CRM", logo("hubspot", "salesforce", "omniscient")))
    if "follow-up" in t["does"]:
        items.append(("mail", "Follow-up email", "A draft for you to read and turn on", ""))
    if t["next"]:
        items.append(("cal", "Booking button", "Your calendar on the thank-you screen", ""))
    if s.get("resume"):
        items.append(("later", "Saved progress", "A link by email to finish later", ""))
    if s.get("copy"):
        items.append(("pdf", "PDF copy", "A download after sending", ""))
    if any(p.get("skip") or p.get("jumps") for p in s["pages"]):
        items.append(("skip", "Page skipping", "Only the pages that apply", ""))
    who = SIDE_PEOPLE[sum(map(ord, t["slug"])) % len(SIDE_PEOPLE)]
    li = "".join(f'<li style="--i:{i}"><span class="tn__i">{line_icon(STEP_ICON[ic]) if ic else line_icon("""<path d="M4.5 9.500a8 8 0 0 1 14-2.500M19.5 14.500a8 8 0 0 1-14 2.500M18.8 3.500V7h-3.500M5.2 20.500V17h3.5"/>""")}</span><span class="tn__t"><b>{esc(h)}</b><small>{esc(d)}</small></span>{lg}</li>' for i, (ic, h, d, lg) in enumerate(items))
    return f"""<div class="tbox tn" data-tn>
          <h2 class="tbox__t tn__h">Next steps for each answer</h2>
          <div class="tn__pic">{kit.photo(who)}<span class="tn__note"><span class="tn__tick">{line_icon('<path d="m6 12.5 4 4 8-9"/>')}</span><span><b>New answer</b><small>{esc(t["name"])}</small></span></span></div>
          <ol class="tn__l">{li}</ol>
        </div>"""


def template_page(t):
    path = f"/templates/{t['slug']}"
    ind_path = f"/templates/{ind_slug(t['industry'])}"
    use = f"{APP}/templates/forms/{t['slug']}"
    s = t["schema"]
    fl = [f for f in fields_of(t) if is_shown(f) and f["kind"] not in ("statement", "terms")]
    asks = question_rows(s)
    pages = len(s["pages"])
    tags = "".join(f'<a class="tag tag--link" href="{path_of("category", x)}">{esc(CAT_LABEL[x])}</a>' if x in PAGED["category"] else f'<span class="tag">{esc(CAT_LABEL[x])}</span>' for x in t["categories"])
    alike = [x for x in ORDERED if x["id"] != t["id"] and set(x["categories"]) & set(t["categories"])]
    same = [x for x in ORDERED if x["id"] != t["id"] and x["industry"] == t["industry"] and x not in alike]
    related = (alike[:6] + same + alike[6:])[:12]
    # Five more looks from its own set: B2B styles on a form that comes in one, the rest on the others.
    others = [x["id"] for x in THEMES if x["id"] != t["theme"] and is_b2b(x["id"]) == is_b2b(t["theme"])]
    looks = [t["theme"]] + others[(T.index(t) * 5) % len(others):][:5]
    looks += [x for x in others if x not in looks][: 6 - len(looks)]
    qa = faqs(t)
    nm = t["name"]
    brand = lambda i: kit.brand_box(f"/templates/forms/{t['slug']}", i, theme="own")
    # The request names this template. Forms with health questions we don't publish keep the general one.
    own = kit.own_ai("" if t["held"] else nm)
    title_h = nm if nm.lower().endswith("template") else f"{nm} template" if nm.lower().endswith(" form") else f"{nm} form template"
    body = f"""<section class="thero thero--tpl">
    <div class="wrap">
      <nav class="tcrumb" aria-label="Breadcrumb"><a href="/templates">Form templates</a><span aria-hidden="true">/</span><a href="{ind_path}">{esc(t["industryLabel"])}</a><span aria-hidden="true">/</span><span>{esc(t["name"])}</span></nav>
      <div class="tpl__top">
        <div class="tpl__copy">
          <h1 class="h2">{esc(title_h)}</h1>
          <p class="lead">{esc(describe(t))}</p>
          <div class="tpl__tags"><span class="tag tag--sig">Free</span>{tags}<span class="tag">{questions(t)} questions</span>{f'<span class="tag">{pages} pages</span>' if pages > 1 else ""}</div>
        </div>
        <div class="tpl__ctas">{brand("bb-top")}<a class="btn btn--outline btn--lg" href="{use}?theme={t["theme"]}" data-use="{use}" data-theme="{t["theme"]}">Use form template</a>{own}</div>
      </div>
    </div>
  </section>
  <section class="tpl" id="try">
    <div class="wrap tpl__in">
      <div class="tpl__main">
        <div class="tbar tbar--tpl">{style_bar(t["theme"])}{pages_switch(t["pages"])}</div>
        {stage(t, t["theme"])}
      </div>
      <aside class="tpl__side">
        {asks}
        {next_steps(t)}
        <a class="btn btn--primary tbox__cta" href="{use}?theme={t["theme"]}" data-use="{use}" data-theme="{t["theme"]}">Use form template <span class="nudge" aria-hidden="true">&rarr;</span></a>
      </aside>
    </div>
  </section>
  {kit.brand_band(brand("bb-band"), "form", thumb(t), "tbrand__pic--form")}
  <section class="section">
    <div class="wrap">
      <div class="sec-head reveal"><h2 class="h2">One form, {len(THEMES)} looks.<br><span class="two">Pick one, or bring your color.</span></h2></div>
      <div class="tlooks reveal" data-delay="1">{"".join(f'<button type="button" class="tlook" data-pick="{x}" aria-label="Show the form in {esc(TH[x]["name"])}">{thumb(t, x)}<span class="tlook__n">{swatch(x)}<b>{esc(TH[x]["name"])}</b><small>{esc(TH[x]["mood"])}</small></span></button>' for x in looks)}</div>
    </div>
  </section>
  <section class="section">
    <div class="wrap tsplit">
      <div class="sec-head reveal"><h2 class="h2">Make it yours.<br><span class="two">No code.</span></h2><p class="lead">Change any question, add your own from {len(KINDS_SHOWN)} question types, and show each one only when it matters.</p></div>
      <div class="tbuild" data-replay>{scene("build")}</div>
    </div>
    <div class="wrap">{kinds_grid()}</div>
  </section>
  <section class="section">
    <div class="wrap">
      <div class="sec-head reveal"><h2 class="h2">More than questions.<br><span class="two">All of this is included.</span></h2></div>
      {feat_grid()}
    </div>
  </section>
  <section class="section section--tint">
    <div class="wrap">
      <div class="sec-head reveal"><h2 class="h2">Answers go where you work.<br><span class="two">Live in a minute.</span></h2></div>
      {steps(t)}
      <div class="reveal" data-delay="2">{logos()}</div>
    </div>
  </section>
  {faq_block(qa, "Frequently asked questions")}
  <section class="section section--tint">
    <div class="wrap">
      <div class="trel__head"><h2 class="h2">Related form templates</h2><span class="trel__more">{"".join(f'<a class="more" href="{path_of(k, v)}">{esc(label_of(k, v))} <span class="nudge" aria-hidden="true">&rarr;</span></a>' for k, v in [("category", c) for c in t["categories"] if c in PAGED["category"]][:2] + ([("industry", t["industry"])] if t["industry"] in PAGED["industry"] else []))}</span></div>
      <div class="tgrid tgrid--3">{"".join(card(x) for x in related)}</div>
    </div>
  </section>
  {CLOSE("Make your first form in minutes.", "Start with this form template.", f"{use}?theme={t['theme']}", "Use form template")}"""
    ld = [
        crumbs([("Form templates", "/templates"), (t["industryLabel"], ind_path), (t["name"], path)]),
        {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qa]},
    ]
    seo = f"{title_h} for {'any business' if t['industry'] == 'general' else low(t['industryLabel'])}" if nm in SHARED_NAMES else title_h
    short = seo.replace(" form template for ", " form for ") if nm in SHARED_NAMES else seo.replace(" form template", " template")
    page(path, [seo, short] if nm.lower().startswith("free ") else [f"{seo} (free)", seo, short], f"{t['blurb']} A free {t['name'].lower()} form with {questions(t)} questions and {len(THEMES)} styles. Try it, then use it in a click.", body, ld, fonts=theme_fonts_url(t["theme"]))


INDEX_QA = [
    ("Are the form templates free?", "Yes. Every form template is free on every plan and in the 30-day trial."),
    ("Can I change a form template?", "Yes. Change any question, its wording and options, the order, the style and the thank-you screen. Tailor can rewrite the wording for your business from one sentence."),
    ("Can I match my brand?", f"Pick one of {len(THEMES)} styles, then set your own button color. Every style works on phones and with a keyboard."),
    ("Where do the answers go?", "Each answer is saved in Claritia. It can sync to HubSpot, Salesforce or Omniscient."),
    ("How do I add a form to my website?", "Share the link, or paste one line of code where the form should show. It fits Webflow, WordPress, Framer and plain HTML."),
    ("Do the forms ask for consent?", "Yes. An opt-in box in the EU, the UK and other strict regions, and a short notice elsewhere. The exact words each person saw are saved."),
]


def browse() -> str:
    cols = []
    for f in HAS_PAGE["family"]:
        cats = [c for c in HAS_PAGE["category"] if CAT_FAM[c] == f]
        links = "".join(f'<li><a href="{path_of("category", c)}">{esc(CAT_LABEL[c])}</a><small>{N["category"][c]}</small></li>' for c in cats)
        links += f'<li><a href="{path_of("family", f)}">All {esc(low(FAM_LABEL[f]))}</a><small>{N["family"][f]}</small></li>'
        cols.append(f'<div class="tcats__g"><h3 class="h3"><a href="{path_of("family", f)}">{esc(FAM_LABEL[f])}</a></h3><ul>{links}</ul></div>')
    teams = "".join(f'<li><a href="{path_of("team", x)}">{esc(TEAM_LABEL[x])}</a><small>{N["team"][x]}</small></li>' for x in HAS_PAGE["team"])
    cols.append(f'<div class="tcats__g"><h3 class="h3">Teams</h3><ul>{teams}</ul></div>')
    return f'<div class="tcats reveal" data-delay="1">{"".join(cols)}</div>'


def multipage_page():
    list_page("pages", "multi", "Multi-page form templates", f"{N['pages']['multi']} form templates that take people through one page at a time, with a progress bar, skips past pages that don't apply and save and finish later on the long ones.", [])


def kit_list() -> str:
    """Every starter kit by name, in columns."""
    return '<ul class="tkl">' + "".join(f'<li><a href="/templates/kits/{k["id"]}"><span>{esc(k["name"].removesuffix(" starter kit"))}</span><small>{len(k["templates"])} forms</small></a></li>' for k in KITS) + "</ul>"


def index_page():
    lead = f"{len(T):,} ready forms for {len(HAS_PAGE["industry"])} industries. Try any of them here, then use one and it goes live on your site in a click."
    who = (("shop", "form", "New quote request", "Sent from your website"), ("woman-scarf-phone", "mail", "Follow-up sent", "A few seconds later"))
    body = f"""{kit.hero("Form templates", "for every industry", lead, who, cta=kit.buttons(("Browse form templates", "#all"), ("Start free", APP + "/signup"), more=kit.own_ai()))}
  {gallery(("all", ""), ORDERED)}
  <section class="section" id="categories">
    <div class="wrap">
      <div class="sec-head reveal"><h2 class="h2">All {len(HAS_PAGE["category"])} categories</h2></div>
      {browse()}
    </div>
  </section>
  <section class="section" id="kits">
    <div class="wrap">
      <div class="sec-head reveal"><h2 class="h2">Starter kits</h2><p class="lead">The forms a business usually needs first, added together in one style.</p></div>
      {kit_list()}
    </div>
  </section>
  <section class="section">
    <div class="wrap">
      <div class="sec-head reveal"><h2 class="h2">Included features</h2></div>
      {feat_grid()}
      <div class="reveal" data-delay="1">{logos()}</div>
    </div>
  </section>
  {faq_block(INDEX_QA)}
  {CLOSE("Make your first form in minutes.", "Free for 30 days, live in a click.", APP + "/signup", "Start free trial")}"""
    page(
        "/templates",
        f"{len(T):,} free form templates for every industry",
        f"{len(T):,} free form templates for {len(HAS_PAGE['industry'])} industries in {len(THEMES)} styles: demo requests, quotes, intake, applications, surveys and quizzes. Try each one, then use it in a click.",
        body,
        [crumbs([("Form templates", "/templates")]), {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in INDEX_QA]}],
    )


def sitemap():
    sm = ROOT / "sitemap.xml"
    text = sm.read_text()
    text = re.sub(r"\s*<!-- templates:start -->.*?<!-- templates:end -->", "", text, flags=re.S)
    urls = ["/templates", "/templates/multi-page"] + [path_of(k, v) for k in ("family", "category", "industry", "sub", "team") for v in HAS_PAGE[k]] + [f"/templates/kits/{k['id']}" for k in KITS] + [combo_path(c, i) for c, i, _ in combos()] + [f"/templates/{t['slug']}" for t in T]
    lines = "\n".join(f"  <url><loc>{SITE}{u}</loc></url>" for u in urls)
    text = text.replace("</urlset>", f"  <!-- templates:start -->\n{lines}\n  <!-- templates:end -->\n</urlset>")
    sm.write_text(text)


if __name__ == "__main__":
    slugs = [t["slug"] for t in T]
    assert len(set(slugs)) == len(slugs), "template slugs repeat"
    assert not set(slugs) & ({ind_slug(i["value"]) for i in IND} | {"group", "category", "team", "kits", "multi-page"}), "a template and a list page share a slug"
    write_styles()
    index_page()
    for i in IND:
        if i["value"] in PAGED["industry"]:
            industry_page(i)
    for x in HAS_PAGE["sub"]:
        sub_page(x)
    for f in HAS_PAGE["family"]:
        family_page(f)
    for c in HAS_PAGE["category"]:
        category_page(c)
    for x in HAS_PAGE["team"]:
        team_page(x)
    multipage_page()
    for k in KITS:
        kit_page(k)
    for c, i, items in combos():
        combo_page(c, i, items)
    for t in T:
        template_page(t)
    sitemap()
    n = sum(len(v) for v in HAS_PAGE.values()) + len(KITS) + len(combos())
    print(f"wrote /templates, {n} list pages ({', '.join(f'{len(v)} {k}' for k, v in HAS_PAGE.items())}) and {len(T):,} template pages")
