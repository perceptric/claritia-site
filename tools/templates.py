"""Builds the form template gallery: /templates, one page per industry and one page per template.

The templates come from the app (dev-arrowsterr/claritia, src/lib/forms/templates). Refresh the data there with
  node scripts/export-templates.ts > ../claritia-site/tools/templates.json
then run here:
  python3 tools/templates.py

Every page works without JavaScript: the forms are real HTML, and assets/forms.js adds pages, show-if logic,
checks, the end screen, search and filters on top.
"""
import html, json, pathlib, re, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import shell  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = json.loads((ROOT / "tools" / "templates.json").read_text())
SITE = "https://tryclaritia.com"
APP = "https://app.tryclaritia.com"
CSS_V, JS_V = 17, 16

T = DATA["templates"]
KIND = DATA["kinds"]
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


def theme_fonts_url(tid: str) -> str:
    """Only the font families one style uses, taken from the full Google Fonts link, so a template page loads less."""
    names = []
    for k in ("--f-font", "--f-head"):
        m = re.match(r'\s*"([^"]+)"', TH[tid]["vars"].get(k, ""))
        if m and m.group(1) not in names:
            names.append(m.group(1))
    base, _, query = DATA["fonts"].partition("?")
    keep = [q for q in query.split("&") if q.startswith("family=") and q[7:].split(":")[0].replace("+", " ") in names]
    rest = [q for q in query.split("&") if not q.startswith("family=")]
    return (base + "?" + "&".join(keep + rest)).replace("&", "&amp;") if keep else FONTS_URL


def contrast(a: str, b: str) -> float:
    def lum(h):
        h = h.lstrip("#")
        if len(h) == 3:
            h = "".join(c * 2 for c in h)
        c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
        c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
        return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def button_shade(accent: str, ink: str):
    """A style's own button color when its text reads clearly (4.5:1); else the nearest deeper or lighter shade that does."""
    if not (re.fullmatch(r"#[0-9a-fA-F]{6}", accent or "") and re.fullmatch(r"#[0-9a-fA-F]{6}", ink or "")) or contrast(accent, ink) >= 4.5:
        return None
    toward = 0 if contrast("#ffffff", ink) < contrast("#000000", ink) else 255  # darken under light text, lighten under dark text
    rgb = [int(accent[i:i + 2], 16) for i in (1, 3, 5)]
    for step in range(1, 41):
        c = "#" + "".join(f"{round(v + (toward - v) * step / 40):02x}" for v in rgb)
        if contrast(c, ink) >= 4.5:
            return c
    return None
IND_LABEL = {i["value"]: i["label"] for i in IND}
ORDERED = [t for t in T if t["featured"]] + [t for t in T if not t["featured"]]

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
N["layout"] = {"steps": sum(1 for t in T if t["layout"] == "steps")}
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
    if kind == "layout":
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
    return {"family": FAM_LABEL, "category": CAT_LABEL, "team": TEAM_LABEL, "sub": SUB_LABEL, "industry": IND_LABEL, "layout": {"steps": "Multi-page"}}[kind][v]


def items_of(kind: str, v: str):
    if kind == "layout":
        return [t for t in ORDERED if t["layout"] == v]
    key = {"family": "families", "category": "categories", "team": "teams", "sub": "subs", "industry": "industries"}[kind]
    return [t for t in ORDERED if v in t[key]]


def low(label: str) -> str:
    """A label inside a sentence: lower case, except words that are all capitals (NPS, RSVP, IT, HR) and SaaS."""
    return " ".join(w if (w.isupper() and len(w) > 1) or w == "SaaS" else w.lower() for w in label.split())


def fields_of(t):
    return [f for p in t["schema"]["pages"] for f in p["fields"]]


def questions(t):
    return sum(1 for f in fields_of(t) if f["kind"] not in ("statement", "hidden"))


# Styles: one class per style with its CSS variables, and a drawing file for the styles that have one ----------------


def write_styles() -> None:
    art = ROOT / "assets" / "form-art"
    art.mkdir(parents=True, exist_ok=True)
    rules = ["/* Form styles. Written by tools/templates.py from the app's src/lib/forms/themes.ts. */"]
    for th in THEMES:
        body = ";".join(f"{k}:{v}" for k, v in th["vars"].items())
        shade = button_shade(th["vars"].get("--f-accent", ""), th["vars"].get("--f-accent-ink", ""))
        if shade:
            body += f";--f-btn:{shade}"
        rules.append(f".th-{th['id']}{{{body}}}")
        if th["art"]:
            (art / f"{th['id']}.svg").write_text(th["art"])
            rules.append(f".th-{th['id']} .fart{{background-image:url(/assets/form-art/{th['id']}.svg?v={CSS_V})}}")
    (ROOT / "assets" / "themes.css").write_text("\n".join(rules) + "\n")


def th_attrs(tid: str) -> str:
    """The class and flags that put a box in a style."""
    th = TH[tid]
    return f'class="fth th-{tid}" data-layout="{th["layout"]}" data-input="{th["input"]}" data-shadow="{th["shadow"]}" data-pattern="{th["pattern"]}"' + (" data-dark" if th["dark"] else "")


def swatch(tid: str) -> str:
    return '<span class="sw" aria-hidden="true">' + "".join(f'<i style="background:{c}"></i>' for c in TH[tid]["swatch"]) + "</span>"


def style_bar(current: str, own: bool = False) -> str:
    """The style menu: Default (the style each form comes in) or any of the others, and Shuffle."""
    data = json.dumps({x["id"]: {k: x[k] for k in ("name", "layout", "input", "shadow", "pattern", "dark")} for x in THEMES}).replace("</", "<\\/")
    opts = []
    if own:
        opts.append(f'<li role="option" data-theme="" aria-selected="true"><span class="sw sw--own" aria-hidden="true"><i></i><i></i><i></i></span><span><b>Default</b><small>Each form in the style it comes in</small></span></li>')
    for x in THEMES:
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

SPRITE = shell.SPRITE.replace(
    "</svg>\n",
    '  <symbol id="i-search" viewBox="0 0 16 16" fill="none"><circle cx="7" cy="7" r="4.5" stroke="currentColor" stroke-width="1.5"/><path d="m10.5 10.5 3 3" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/></symbol>\n'
    '  <symbol id="i-star" viewBox="0 0 24 24"><path d="m12 3 2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9z"/></symbol>\n'
    '  <symbol id="i-up" viewBox="0 0 16 16" fill="none"><path d="m4 10 4-4 4 4" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></symbol>\n'
    '  <symbol id="i-shuffle" viewBox="0 0 16 16" fill="none"><path d="M2 4.5h2.5c1.7 0 2.7.8 3.6 2.2l1 1.6c.9 1.4 1.9 2.2 3.6 2.2H14M2 11.5h2.5c1 0 1.8-.3 2.4-.9M10.3 5.4c.6-.6 1.4-.9 2.4-.9H14M12 2.5l2 2-2 2M12 9.5l2 2-2 2" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"/></symbol>\n'
    "</svg>\n",
    1,
)
CLOSE_MARK = shell.CLOSE_MARK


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


# Gallery card previews: a light drawing of the form's first questions ------------------------------------------


def thumb(t, tid: str | None = None) -> str:
    tid = tid or t["theme"]
    s = t["schema"]
    ph = (s.get("cover") or {}).get("photo")
    if ph:
        # A welcome photo: the welcome screen as it opens, the photo on its side.
        attrs = th_attrs(tid).replace('class="fth ', 'class="tp tp--cover fth ')
        right = " tp__cv--right" if ph.get("layout") == "right" else ""
        img = photo_img({**ph, "alt": ""}, "tp__ph", "200px")
        return (f'<span {attrs} data-own="{t["theme"]}" aria-hidden="true"><span class="fth__card"><span class="tp__cv{right}">{img}'
                f'<span class="tp__in"><b class="tp__title">{esc(s["cover"]["title"])}</b><span class="tp__btn">{esc(s["cover"].get("button") or "Start")}</span></span></span></span></span>')
    parts = [f'<b class="tp__title">{esc(s["title"])}</b>']
    if s.get("intro"):
        parts.append(f'<span class="tp__intro">{esc(s["intro"])}</span>')
    shown = [f for f in s["pages"][0]["fields"] if f["kind"] != "hidden"][:5]
    for f in shown:
        k = f["kind"]
        lab = f'<span class="tp__l">{esc(f["label"])}{" *" if f.get("required") else ""}</span>'
        if k in ("short_text", "email", "phone", "url", "number", "money", "date", "time"):
            body = '<span class="tp__box"></span>'
        elif k == "long_text":
            body = '<span class="tp__box tp__box--tall"></span>'
        elif k in ("name", "date_range"):
            body = '<span class="tp__row"><span class="tp__box"></span><span class="tp__box"></span></span>'
        elif k == "address":
            body = '<span class="tp__box"></span><span class="tp__row"><span class="tp__box"></span><span class="tp__box"></span></span>'
        elif k in ("single", "multi"):
            mark = "tp__dot" if k == "single" else "tp__sq"
            opts = f.get("options", [])[:3]
            body = "".join(f'<span class="tp__opt"><i class="{mark}"></i>{esc(o)}</span>' for o in opts)
        elif k == "yes_no":
            o = f.get("options") or ["Yes", "No"]
            body = f'<span class="tp__row"><span class="tp__opt"><i class="tp__dot"></i>{esc(o[0])}</span><span class="tp__opt"><i class="tp__dot"></i>{esc(o[1])}</span></span>'
        elif k == "dropdown":
            body = '<span class="tp__box tp__box--dd"></span>'
        elif k == "rating":
            body = '<span class="tp__stars">' + "".join('<svg><use href="#i-star"/></svg>' for _ in range(f.get("max", 5))) + "</span>"
        elif k in ("nps", "scale"):
            n = 11 if k == "nps" else f.get("max", 5) - f.get("min", 1) + 1
            body = '<span class="tp__steps">' + "<i></i>" * n + "</span>"
        elif k == "matrix":
            body = '<span class="tp__box tp__box--tall"></span>'
        elif k in ("file", "signature"):
            body = '<span class="tp__box tp__box--tall tp__box--dash"></span>'
        elif k == "agree":
            lab = ""
            body = f'<span class="tp__opt tp__opt--plain"><i class="tp__sq"></i>{esc(f["label"])}</span>'
        elif k == "ranking":
            body = "".join(f'<span class="tp__opt">{esc(o)}</span>' for o in f.get("options", [])[:3])
        elif k in ("calc", "payment"):
            if f.get("visible") is False:
                continue
            body = '<span class="tp__box tp__box--total"></span>'
        else:  # statement
            lab = f'<span class="tp__l">{esc(f["label"])}</span>'
            body = ""
        parts.append(f'<span class="tp__f">{lab}{body}</span>')
    btn = s["submit"] if len(s["pages"]) == 1 else "Next"
    parts.append(f'<span class="tp__btn">{esc(btn)}</span>')
    attrs = th_attrs(tid).replace('class="fth ', 'class="tp fth ')
    return f'<span {attrs} data-own="{t["theme"]}" aria-hidden="true"><span class="fth__card"><span class="fart"></span><span class="tp__in">{"".join(parts)}</span></span></span>'


def card(t) -> str:
    tag = '<span class="tag tag--warn">Health</span>' if t["phi"] else ('<span class="tag">Popular</span>' if t["featured"] else "")
    words = " ".join([t["name"], t["blurb"], t["industryLabel"], " ".join(CAT_LABEL[x] for x in t["categories"]), " ".join(FAM_LABEL[x] for x in t["families"]), " ".join(TEAM_LABEL[x] for x in t["teams"]), " ".join(SUB_LABEL[x] for x in t["subs"]), " ".join(f["label"] for f in fields_of(t))]).lower()
    pages = len(t["schema"]["pages"])
    meta = f'{questions(t)} questions' + (f", {pages} pages" if pages > 1 else "")
    return (
        f'<a class="tcard" href="/templates/{t["slug"]}" data-does="{" ".join(t["does"])}" data-feature="{" ".join(t["features"])}" data-layout="{t["layout"]}" data-length="{t["length"]}" data-words="{esc(words)}">'
        f"{thumb(t)}"
        f'<span class="tcard__body"><span class="tcard__top"><b class="tcard__name">{esc(t["name"])}</b>{tag}</span>'
        f'<span class="tcard__blurb">{glue(t["blurb"])}</span>'
        f'<span class="tcard__meta">{esc(t["industryLabel"])} <span aria-hidden="true">/</span> {meta}</span></span></a>'
    )


# The live form on a template page ------------------------------------------------------------------------------

CUR = {"USD": "$", "EUR": "€", "GBP": "£"}


def field(f, pre: str = "") -> str:
    k, key = f["kind"], f["key"]
    fid = f"{pre}f-{key}"
    req = f.get("required")
    star = '<span class="cf__req" aria-hidden="true"> *</span>' if req else ""
    attrs = f'data-key="{key}" data-kind="{k}"' + (" data-req" if req else "")
    if f.get("show"):
        attrs += f' data-show="{esc(json.dumps(f["show"]))}"'
    half = " cf__f--half" if f.get("half") and k in ("short_text", "email", "phone", "url", "number", "money", "date", "time", "dropdown") else ""
    help_ = f'<p class="cf__help" id="{fid}-h">{esc(f["help"])}</p>' if f.get("help") else ""
    err = f'<p class="cf__err" id="{fid}-e" hidden></p>'
    ph = f' placeholder="{esc(f["placeholder"])}"' if f.get("placeholder") else ""
    label = f'<label class="cf__label" for="{fid}">{esc(f["label"])}{star}</label>'
    group = f'<p class="cf__label" id="{fid}-l">{esc(f["label"])}{star}</p>'

    def wrap(lab, inner, cls=""):
        return f'<div class="cf__f{half}{cls}" {attrs}>{lab}{help_}{inner}{err}</div>'

    if k == "statement":
        return f'<div class="cf__f cf__f--note" {attrs}><p class="cf__note-h">{esc(f["label"])}</p>{"<p>" + esc(f["help"]) + "</p>" if f.get("help") else ""}</div>'
    if k == "hidden":
        return ""
    if k == "calc":
        return f'<div class="cf__f cf__calc" {attrs}{" hidden data-off" if f.get("visible") is False else ""}><p class="cf__label">{esc(f["label"])}</p><output class="cf__total" data-calc="{key}" data-format="{f.get("format", "number")}" data-cur="{f.get("currency", "USD")}">0</output></div>'
    if k == "payment":
        amt = f' data-amount="{f["amount"]}"' if f.get("amount") else ""
        return f'<div class="cf__f cf__pay" {attrs}><p class="cf__label">{esc(f["label"])}</p><p class="cf__pay-row"><output class="cf__total" data-pay="{esc(f.get("from", ""))}"{amt} data-format="money" data-cur="{f.get("currency", "USD")}">0</output><span class="cf__pay-card">Card</span></p><p class="cf__help">Card payment opens after the form is sent.</p></div>'
    if k in ("short_text", "email", "phone", "url"):
        typ = {"email": "email", "phone": "tel", "url": "url"}.get(k, "text")
        ac = {"email": "email", "phone": "tel", "url": "url"}.get(k, "organization" if f.get("map") == "company" else "off")
        return wrap(label, f'<input class="cf__in" id="{fid}" name="{key}" type="{typ}" autocomplete="{ac}"{ph}>')
    if k == "long_text":
        return wrap(label, f'<textarea class="cf__in cf__in--area" id="{fid}" name="{key}" rows="4"{ph}></textarea>')
    if k in ("number", "money"):
        pre = f'<span class="cf__pre">{CUR.get(f.get("currency", "USD"), "$")}</span>' if k == "money" else ""
        return wrap(label, f'<span class="cf__money">{pre}<input class="cf__in{" cf__in--pre" if pre else ""}" id="{fid}" name="{key}" type="text" inputmode="decimal"{ph}></span>')
    if k in ("date", "time"):
        return wrap(label, f'<input class="cf__in cf__in--short" id="{fid}" name="{key}" type="{k}">')
    if k == "date_range":
        return wrap(label, f'<span class="cf__row"><input class="cf__in cf__in--short" id="{fid}" name="{key}.from" type="date" aria-label="From"><span class="cf__to">to</span><input class="cf__in cf__in--short" name="{key}.to" type="date" aria-label="To"></span>')
    if k == "name":
        return wrap(label, f'<span class="cf__grid2"><input class="cf__in" id="{fid}" name="{key}.first" autocomplete="given-name" placeholder="First name" aria-label="First name"><input class="cf__in" name="{key}.last" autocomplete="family-name" placeholder="Last name" aria-label="Last name"></span>')
    if k == "address":
        p = lambda n, phx, ac, c="": f'<input class="cf__in {c}" name="{key}.{n}" autocomplete="{ac}" placeholder="{phx}" aria-label="{phx}"' + (f' id="{fid}"' if n == "line1" else "") + ">"
        return wrap(label, f'<span class="cf__addr">{p("line1", "Street address", "address-line1", "cf__a6")}{p("line2", "Apartment, suite (optional)", "address-line2", "cf__a6")}{p("city", "City", "address-level2", "cf__a3")}{p("region", "State or region", "address-level1", "cf__a3")}{p("postal", "Postal code", "postal-code", "cf__a2")}{p("country", "Country", "country-name", "cf__a4")}</span>')
    if k in ("single", "multi", "yes_no"):
        typ = "checkbox" if k == "multi" else "radio"
        opts = f.get("options") or ["Yes", "No"]
        vals = ["yes", "no"] if k == "yes_no" else opts
        two = " cf__opts--2" if (k == "yes_no" or (len(opts) > 4 and all(len(o) < 28 for o in opts))) else ""
        items = "".join(f'<label class="cf__opt"><input type="{typ}" name="{key}" value="{esc(v)}"><span class="cf__mark cf__mark--{typ}"></span><span>{esc(o)}</span></label>' for o, v in zip(opts, vals))
        if f.get("other") and k == "single":
            items += f'<label class="cf__opt"><input type="radio" name="{key}" value="__other"><span class="cf__mark cf__mark--radio"></span><span>Other</span></label><input class="cf__in cf__other" name="{key}.other" placeholder="Type your answer" aria-label="Other" hidden>'
        return wrap(group, f'<div class="cf__opts{two}{" cf__opts--yn" if k == "yes_no" else ""}" role="{"radiogroup" if typ == "radio" else "group"}" aria-labelledby="{fid}-l">{items}</div>')
    if k == "agree":
        return f'<div class="cf__f" {attrs}><label class="cf__agree"><input type="checkbox" name="{key}" value="yes"><span class="cf__mark cf__mark--checkbox"></span><span>{esc(f["label"])}{star}</span></label>{help_}{err}</div>'
    if k == "dropdown":
        items = "".join(f'<li role="option" aria-selected="false" data-value="{esc(o)}"><label><input type="radio" name="{key}" value="{esc(o)}">{esc(o)}</label></li>' for o in f.get("options", []))
        return wrap(label, f'<div class="cf__dd"><button class="cf__in cf__dd-btn" id="{fid}" type="button" aria-haspopup="listbox" aria-expanded="false"><span class="cf__dd-val">{esc(f.get("placeholder") or "Choose…")}</span><svg aria-hidden="true"><use href="#i-chev"/></svg></button><ul class="cf__dd-list" role="listbox" aria-labelledby="{fid}">{items}</ul></div>')
    if k == "rating":
        n = f.get("max", 5)
        items = "".join(f'<label class="cf__star"><input type="radio" name="{key}" value="{i}" aria-label="{i} of {n}"><svg aria-hidden="true"><use href="#i-star"/></svg></label>' for i in range(1, n + 1))
        return wrap(group, f'<div class="cf__stars" role="radiogroup" aria-labelledby="{fid}-l">{items}</div>')
    if k in ("nps", "scale"):
        lo, hi = (0, 10) if k == "nps" else (f.get("min", 1), f.get("max", 5))
        a = f.get("minLabel") or ("Not likely" if k == "nps" else "")
        b = f.get("maxLabel") or ("Very likely" if k == "nps" else "")
        items = "".join(f'<label class="cf__step"><input type="radio" name="{key}" value="{i}"><span>{i}</span></label>' for i in range(lo, hi + 1))
        ends = f'<span class="cf__ends"><span>{esc(a)}</span><span>{esc(b)}</span></span>' if a or b else ""
        return wrap(group, f'<div class="cf__steps" role="radiogroup" aria-labelledby="{fid}-l" style="--n:{hi - lo + 1}">{items}</div>{ends}')
    if k == "ranking":
        items = "".join(f'<li data-value="{esc(o)}"><span class="cf__rank-n">{i + 1}</span><span class="cf__rank-t">{esc(o)}</span><button type="button" class="cf__rank-b" data-move="-1" aria-label="Move {esc(o)} up"><svg><use href="#i-up"/></svg></button><button type="button" class="cf__rank-b cf__rank-b--down" data-move="1" aria-label="Move {esc(o)} down"><svg><use href="#i-up"/></svg></button></li>' for i, o in enumerate(f.get("options", [])))
        return wrap(group, f'<ol class="cf__rank" aria-labelledby="{fid}-l">{items}</ol>')
    if k == "matrix":
        cols = f.get("options", [])
        head = "".join(f"<th scope=\"col\">{esc(c)}</th>" for c in cols)
        rows = "".join(f'<tr><th scope="row">{esc(r)}</th>' + "".join(f'<td><label class="cf__cell"><input type="radio" name="{key}::{esc(r)}" value="{esc(c)}" aria-label="{esc(r)}: {esc(c)}"><span class="cf__mark cf__mark--radio"></span></label></td>' for c in cols) + "</tr>" for r in f.get("rows", []))
        return wrap(group, f'<div class="cf__matrix"><table><thead><tr><td></td>{head}</tr></thead><tbody>{rows}</tbody></table></div>')
    if k == "file":
        many = f.get("maxFiles", 1) > 1
        return wrap(label, f'<label class="cf__drop"><input id="{fid}" type="file" name="{key}"{" multiple" if many else ""}><span>Drop {"files" if many else "a file"} here or <u>browse</u></span><small>Up to 10 MB</small></label><ul class="cf__files"></ul>')
    if k == "signature":
        return wrap(group, f'<div class="cf__sig"><canvas aria-label="Signature pad" data-sig="{key}"></canvas><button type="button" class="cf__sig-clear">Clear</button></div>')
    return ""


def photo_img(ph: dict, cls: str, sizes: str) -> str:
    """A starter photo (assets/form-photos), in the widths it has, with its words and the spot kept in view."""
    n = ph["name"]
    focus = " ".join(f"{x}%" for x in (ph.get("focus") or "50,50").split(","))
    return (f'<img class="{cls}" src="/assets/form-photos/{n}-1280.webp" srcset="/assets/form-photos/{n}-640.webp 640w, /assets/form-photos/{n}-1280.webp 1280w, '
            f'/assets/form-photos/{n}-1920.webp 1920w" sizes="{sizes}" alt="{esc(ph.get("alt", ""))}" style="object-position:{focus}" loading="lazy" decoding="async">')


def cover_html(s) -> str:
    """A cover screen: a title, a line and Start, with its photo beside, on top or behind. Without JS the form shows under it."""
    c = s.get("cover")
    if not c:
        return ""
    line = f'<p class="cf__cover-p">{esc(c["text"])}</p>' if c.get("text") else ""
    pages = f'<p class="cf__cover-n">{len(s["pages"])} pages</p>' if len(s["pages"]) > 1 else ""
    words = f'<h3 class="cf__cover-t">{esc(c["title"])}</h3>{line}{pages}<button type="button" class="cf__btn" data-start>{esc(c.get("button") or "Start")}</button>'
    ph = c.get("photo")
    if not ph:
        return f'<div class="cf__cover" data-cover>{words}</div>'
    lay = ph.get("layout", "right")
    side = lay in ("left", "right")
    return f'<div class="cf__cover cf__cover--{lay}" data-cover>{photo_img(ph, "cf__cover-img", "(min-width: 768px) 40vw, 100vw" if side else "100vw")}<div class="cf__cover-w">{words}</div></div>'


def live_form(t, s=None, pre: str = "", mode: str = "", hidden: bool = False) -> str:
    """The template's form, live. `s` is the form the other way (one page or multi-page), with `pre` on its ids."""
    s = s or t["schema"]
    pages = []
    for i, p in enumerate(s["pages"]):
        title = f'<p class="cf__ptitle">{esc(p["title"])}</p>' if p.get("title") else ""
        pages.append(f'<fieldset class="cf__page" data-page="{i}"><legend class="sr-only">Page {i + 1}</legend>{title}<div class="cf__fields">{"".join(field(f, pre) for f in p["fields"])}</div></fieldset>')
    multi = len(s["pages"]) > 1
    # Marketing email needs a yes: an unchecked box for news, and a plain notice about the reply.
    notice = "" if t["internal"] else ('<label class="cf__agree cf__optin"><input type="checkbox" name="_news" value="yes"><span class="cf__mark cf__mark--checkbox"></span>'
                                        '<span>Email me product news and tips. I can unsubscribe at any time.</span></label>'
                                        '<p class="cf__notice">We\'ll use your details to reply to you.</p>')
    end = s["end"]
    data = json.dumps({"schema": s, "use": f"{APP}/forms/templates/{t['slug']}"}, ensure_ascii=False).replace("</", "<\\/")
    flags = (f' data-pages="{mode}"' if mode else "") + (" hidden" if hidden else "")
    return f"""<form class="cf" novalidate data-cf{flags}>
  <div class="cf__head"><h2 class="cf__title">{esc(s["title"])}</h2>{f'<p class="cf__intro">{esc(s["intro"])}</p>' if s.get("intro") else ""}</div>
  {'<div class="cf__prog" hidden><span class="cf__prog-l"></span><span class="cf__prog-n"></span><span class="cf__bar"><i></i></span></div>' if multi else ""}
  {cover_html(s)}
  {"".join(pages)}
  {notice}
  <div class="cf__acts"><button type="button" class="cf__btn cf__btn--ghost" data-back hidden>Back</button>{'<button type="button" class="cf__later" data-later>Save and finish later</button>' if s.get("resume") else ""}<button type="button" class="cf__btn" data-next data-submit-label="{esc(s["submit"])}">{esc(s["submit"] if not multi else "Next")}</button></div>
  {'<p class="cf__later-note" hidden>On the live form, this emails a link that opens the form where they stopped.</p>' if s.get("resume") else ""}
  <div class="cf__end" hidden role="status"><span class="cf__end-ic"><svg aria-hidden="true"><use href="#i-check"/></svg></span><h3 class="cf__end-t">{esc(end["title"])}</h3><div class="cf__score" hidden></div>{f'<p class="cf__end-p">{esc(end["text"])}</p>' if end.get("text") else ""}{'<div class="cf__book" data-book><div class="cf__days" role="group" aria-label="Day"></div><div class="cf__times" role="group" aria-label="Time"><button type="button">9:00 am</button><button type="button">10:30 am</button><button type="button">1:00 pm</button><button type="button">3:30 pm</button></div><p class="cf__book-note" hidden>Sample times. In the live form this books the meeting on your calendar.</p></div>' if end.get("booking") else ""}<p class="cf__demo">This is a preview, so nothing was sent. <a href="{APP}/forms/templates/{t['slug']}">Use this form template</a> to take real answers.</p><button type="button" class="cf__restart">Start over</button></div>
  <script type="application/json" class="cf__data">{data}</script>
</form>"""


# Pages -------------------------------------------------------------------------------------------------------

CLOSE = lambda line1, line2, href, label: f"""<section class="close">
    <div class="wrap close__in reveal">
      {CLOSE_MARK}
      <h2 class="h2">{line1}<br><span class="two">{line2}</span></h2>
      <div class="close__ctas">
        <a class="btn btn--green btn--lg" href="{href}">{label} <span class="nudge" aria-hidden="true">&rarr;</span></a>
        <a class="btn btn--ghost btn--lg" href="mailto:hello@tryclaritia.com?subject=Claritia%20demo">Book a demo</a>
      </div>
      <p class="small">30-day free trial. No card needed.</p>
    </div>
  </section>"""


def rail_row(kind: str, v: str, on: bool, sub: bool = False) -> str:
    cls = "trail__i" + (" trail__i--sub" if sub else "") + (" is-on" if on else "")
    return f'<a class="{cls}" href="{path_of(kind, v)}"{" aria-current=\"page\"" if on else ""}><span>{esc(label_of(kind, v))}</span><small>{N[kind].get(v, 0)}</small></a>'


def rail(current) -> str:
    """The menus as links: categories inside their group, sub-industries inside their industry, teams."""
    kind, cur = current
    fam_open = cur if kind == "family" else CAT_FAM.get(cur) if kind == "category" else None
    ind_open = cur if kind == "industry" else SUB_PARENT.get(cur) if kind == "sub" else None
    cat_rows = []
    for f in HAS_PAGE["family"]:
        cat_rows.append(rail_row("family", f, kind == "family" and cur == f))
        if f == fam_open:
            cat_rows += [rail_row("category", c, kind == "category" and cur == c, True) for c in HAS_PAGE["category"] if CAT_FAM[c] == f]
    ind_rows = []
    for i in HAS_PAGE["industry"]:
        if COUNT.get(i, 0) < MIN and not (kind == "industry" and cur == i):
            continue
        ind_rows.append(rail_row("industry", i, kind == "industry" and cur == i))
        if i == ind_open:
            ind_rows += [rail_row("sub", x, kind == "sub" and cur == x, True) for x in HAS_PAGE["sub"] if SUB_PARENT[x] == i]
    team_rows = [rail_row("team", x, kind == "team" and cur == x) for x in HAS_PAGE["team"]]
    menu = lambda title, rows, open_: f'<details class="trail__m"{" open" if open_ else ""}><summary class="trail__h">{title}<svg aria-hidden="true"><use href="#i-chev"/></svg></summary>{"".join(rows)}</details>'
    all_on = kind == "all"
    return (
        '<nav class="trail" aria-label="Form template menus">'
        f'<a class="trail__i{" is-on" if all_on else ""}" href="/templates"{" aria-current=\"page\"" if all_on else ""}><span>All form templates</span><small>{len(T)}</small></a>'
        + rail_row("layout", "steps", kind == "layout")
        + menu("Category", cat_rows, True)
        + menu("Industry", ind_rows, True)
        + menu("Team", team_rows, kind == "team" or all_on)
        + "</nav>"
    )


# The filters worked out from each form, as chips: within a menu they widen, across menus they narrow.
CHIP_MENUS = [("does", DATA["does"]), ("feature", DATA["features"]), ("layout", DATA["layouts"]), ("length", DATA["lengths"])]
CHIP_SKIP = {("does", "follow-up"), ("feature", "booking"), ("feature", "score"), ("layout", "one"), ("feature", "hidden")}


CHIP_TITLE = {"does": "What it does", "feature": "Features", "layout": "Layout", "length": "Length"}


def dropdown(title: str, opts: list[str], multi: bool, attrs: str = "") -> str:
    """A menu button and its list: many picks (the filters) or one (Pages). The options are buttons."""
    return (f'<div class="tdd"{" data-multi" if multi else ""}{attrs}><button type="button" class="tdd__btn" aria-haspopup="true" aria-expanded="false">'
            f'<b class="tdd__t">{esc(title)}</b><span class="tdd__n" hidden></span><svg class="tsty__chev" aria-hidden="true"><use href="#i-chev"/></svg></button>'
            f'<div class="tdd__list" role="group" aria-label="{esc(title)}">{"".join(opts)}</div></div>')


def chips_for(items) -> str:
    """The filters: one dropdown per menu, with the values that narrow these templates."""
    out = []
    for m, values in CHIP_MENUS:
        key = {"does": "does", "feature": "features", "layout": "layout", "length": "length"}[m]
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


def jump(current) -> str:
    kind, cur = current
    here = "All form templates" if kind == "all" else label_of(kind, cur)
    group = lambda title, links: f'<p class="tjump__h">{title}</p>' + "".join(f'<a href="{path_of(k, v)}">{esc(label_of(k, v))}</a>' for k, v in links)
    fams = [("family", f) for f in HAS_PAGE["family"]]
    fam_open = cur if kind == "family" else CAT_FAM.get(cur) if kind == "category" else None
    cats = [("category", c) for c in HAS_PAGE["category"] if CAT_FAM[c] == fam_open] if fam_open else []
    inds = [("industry", i) for i in HAS_PAGE["industry"] if COUNT.get(i, 0) >= MIN]
    teams = [("team", x) for x in HAS_PAGE["team"]]
    body = '<a href="/templates">All form templates</a><a href="/templates/multi-page">Multi-page</a>' + group("Category", fams + cats) + group("Industry", inds) + group("Team", teams)
    return f'<details class="tjump"><summary>{esc(here)} <svg aria-hidden="true"><use href="#i-chev"/></svg></summary><div class="tjump__list">{body}</div></details>'


def describe_box() -> str:
    return f"""<form class="tdesc" action="{APP}/forms/new" method="get" data-desc>
          <label class="tdesc__l" for="tdesc-in">Need something else? Describe the form you need.</label>
          <div class="tdesc__row"><input id="tdesc-in" class="tdesc__in" name="ask" maxlength="300" placeholder="A deposit form for custom cake orders" autocomplete="off"><button class="btn btn--primary" type="submit">Build with AI</button></div>
          <div class="tdesc__picks" hidden data-desc-picks></div>
        </form>"""


def gallery(current, items) -> str:
    return f"""<section class="tgal">
    <div class="wrap tgal__in">
      {rail(current)}
      <div class="tgal__main">
        <div class="tfilter">
          <label class="tsearch"><span class="sr-only">Search form templates</span><svg aria-hidden="true"><use href="#i-search"/></svg><input type="search" placeholder="Search {len(items)} form templates" data-search></label>
          <div class="tdds" role="group" aria-label="Filters">{chips_for(items)}</div>
        </div>
        {jump(current)}
        <div class="tbar"><p class="tcount"><span data-count>{len(items)}</span> form templates</p>{style_bar("paper", own=True)}</div>
        <div class="tgrid" data-grid>{"".join(card(t) for t in items)}</div>
        <div class="tnone" hidden data-none><p>No matches.</p><button type="button" class="more" data-clear>Clear the search</button></div>
        {describe_box()}
      </div>
    </div>
  </section>"""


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


def combo_links(c: str) -> str:
    links = [(i, items) for cc, i, items in combos() if cc == c]
    if not links:
        return ""
    return '<div class="wrap tcombo"><span class="tcombo__l">By industry</span>' + "".join(f'<a class="chip" href="{combo_path(c, i)}">{esc(IND_LABEL[i])}</a>' for i, _ in links) + "</div>"


def combo_path(c: str, i: str) -> str:
    return f"/templates/category/{c}/{ind_slug(i)}"


def combo_page(c: str, i: str, items) -> None:
    path = combo_path(c, i)
    who = "any business" if i == "general" else low(IND_LABEL[i])
    title = f"{cat_title(c)} for {who}"
    intro = f"{len(items)} free {low(CAT_LABEL[c])} form templates for {who}, like {and_list([t['name'] for t in items[:3]])}."
    body = f"""<section class="thero thero--sm">
    <div class="wrap"><div class="thero__in">
      <nav class="tcrumb reveal" aria-label="Breadcrumb"><a href="/templates">Form templates</a><span aria-hidden="true">/</span><a href="{path_of("category", c)}">{esc(CAT_LABEL[c])}</a><span aria-hidden="true">/</span><span>{esc(IND_LABEL[i])}</span></nav>
      <h1 class="h2 reveal" data-delay="1">{esc(title)}</h1>
      <p class="lead reveal" data-delay="2">{esc(intro)} Try each one, then use it in a click.</p>
    </div></div>
  </section>
  {gallery(("category", c), items)}
  {CLOSE(esc(title) + ".", "Live on your site in a click.", APP + "/signup", "Start free trial")}"""
    page(path, f"{title} | Claritia", intro, body, [crumbs([("Form templates", "/templates"), (CAT_LABEL[c], path_of("category", c)), (IND_LABEL[i], path)])])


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
    use = f"{APP}/forms/templates?kit={k['id']}"
    body = f"""<section class="thero thero--sm">
    <div class="wrap"><div class="thero__in">
      <nav class="tcrumb reveal" aria-label="Breadcrumb"><a href="/templates">Form templates</a><span aria-hidden="true">/</span><a href="{path_of("industry", ind)}">{esc(IND_LABEL[ind])}</a><span aria-hidden="true">/</span><span>Starter kit</span></nav>
      <h1 class="h2 reveal" data-delay="1">{esc(k["name"])}</h1>
      <p class="lead reveal" data-delay="2">The {len(items)} forms to start with: {esc(and_list([x["name"] for x in items]))}. Add them all in one click, in one style, each with its follow-up ready to turn on.</p>
      <div class="hero__ctas reveal" data-delay="3"><a class="btn btn--primary btn--lg" href="{use}">Use all {len(items)} <span class="nudge" aria-hidden="true">&rarr;</span></a></div>
    </div></div>
  </section>
  <section class="section">
    <div class="wrap"><div class="tgrid tgrid--3">{"".join(card(x) for x in items)}</div></div>
  </section>
  {CLOSE(esc(k["name"]) + ".", "Live on your site in a click.", use, f"Use all {len(items)}")}"""
    page(path, f"{k['name']}: {len(items)} free form templates | Claritia", f"The {len(items)} forms to start with: {and_list([x['name'] for x in items])}. Free, ready to use in one click.", body, [crumbs([("Form templates", "/templates"), (IND_LABEL[ind], path_of("industry", ind)), (k["name"], path)])])


def list_page(kind: str, v: str, title: str, intro: str, trail: list) -> None:
    items = items_of(kind, v)
    path = path_of(kind, v)
    crumb = "".join(f'<a href="{p}">{esc(n)}</a><span aria-hidden="true">/</span>' for n, p in trail)
    body = f"""<section class="thero thero--sm">
    <div class="wrap"><div class="thero__in">
      <nav class="tcrumb reveal" aria-label="Breadcrumb"><a href="/templates">Form templates</a><span aria-hidden="true">/</span>{crumb}<span>{esc(label_of(kind, v))}</span></nav>
      <h1 class="h2 reveal" data-delay="1">{esc(title)}</h1>
      <p class="lead reveal" data-delay="2">{esc(intro)} Try each one, then use it in a click.</p>
    </div></div>
  </section>
  {f'<div class="wrap tkit__wrap">{kit_strip(v)}</div>' if kind == "industry" and v in KIT_OF else ""}
  {combo_links(v) if kind == "category" else ""}
  {gallery((kind, v), items)}
  {CLOSE(esc(title) + ".", "Live on your site in a click.", APP + "/signup", "Start free trial")}"""
    page(path, f"{title} | Claritia", f"{len(items)} free form templates. {intro}", body, [crumbs([("Form templates", "/templates")] + trail + [(label_of(kind, v), path)])])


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
    list_page("family", f, f"{FAM_LABEL[f]} form templates", FAM_INTRO[f], [])


def category_page(c: str):
    list_page("category", c, cat_title(c), cat_intro(c), [(FAM_LABEL[CAT_FAM[c]], path_of("family", CAT_FAM[c]))])


def team_page(x: str):
    list_page("team", x, TEAM_TITLE[x], TEAM_INTRO[x], [])


LOGOS = [("hubspot.svg", "HubSpot"), ("salesforce.svg", "Salesforce"), ("omniscient.svg", "Omniscient"), ("pipedrive.png", "Pipedrive"), ("attio.png", "Attio"),
         ("slack.svg", "Slack"), ("gmail.svg", "Gmail"), ("mailchimp.svg", "Mailchimp"), ("typeform.svg", "Typeform"), ("googlesheets.svg", "Google Sheets"), ("notion.svg", "Notion"),
         ("stripe.svg", "Stripe"), ("zapier.svg", "Zapier"), ("webflow.svg", "Webflow"), ("wordpress.svg", "WordPress"), ("framer.svg", "Framer")]
KINDS_SHOWN = ["short_text", "long_text", "email", "phone", "url", "number", "money", "single", "multi", "dropdown", "yes_no", "agree", "rating", "nps",
               "scale", "ranking", "matrix", "date", "time", "date_range", "name", "address", "file", "signature", "statement", "hidden"]
FEATS = [
    ("Show-if logic", "Ask the next question only when an earlier answer calls for it."),
    ("Pages and progress", "Split long forms into pages with a progress bar."),
    ("Scores and results", "Turn answers into a score and show each person what it means."),
    ("Files and signatures", "Take uploads up to 10 MB and signatures drawn on any screen."),
    ("Booking", "Open your calendar on the thank-you screen, with name and email filled in."),
    ("Consent by region", "An opt-in box where the law asks for one, a short notice everywhere else."),
    ("Every answer a contact", "The company comes from the work email, the campaign from the link."),
    ("Spam stays out", "A hidden trap, rate limits and temporary emails refused."),
]


def stage(t, tid: str) -> str:
    """The form in its style. A form that goes both ways holds the other way too, hidden until Pages picks it."""
    alt = t.get("alt")
    other = "multi" if t["pages"] == "one" else "one"
    forms = live_form(t, mode=t["pages"] if alt else "") + (live_form(t, alt, "alt-", other, True) if alt else "")
    return f"""<div {th_attrs(tid)} data-stage>
          <div class="fth__card"><div class="fart" aria-hidden="true"></div><div class="fth__body">
          {forms}
          </div></div>
        </div>"""


def pages_bar(t) -> str:
    """One page or multi-page, for a form that goes both ways."""
    if not t.get("alt"):
        return ""
    names = {"one": "One page", "multi": "Multi-page"}
    opts = [f'<button type="button" class="tdd__opt" data-pages="{m}" aria-pressed="{"true" if t["pages"] == m else "false"}"><span>{names[m]}</span></button>' for m in ("one", "multi")]
    menu = dropdown(names[t["pages"]], opts, False, f' data-pgs data-default="{t["pages"]}"')
    return f'<div class="tpgs"><span class="tsty__l">Pages</span>{menu}</div>'


def logos() -> str:
    return '<ul class="tlogos">' + "".join(f'<li><img src="/assets/logos/{f}" alt="{esc(n)}" width="28" height="28" loading="lazy"></li>' for f, n in LOGOS) + "</ul>"


def kinds_grid() -> str:
    return '<ul class="tkinds">' + "".join(f"<li>{esc(KIND[k])}</li>" for k in KINDS_SHOWN) + "</ul>"


def feat_grid() -> str:
    return '<div class="tfeats">' + "".join(f'<div class="tfeat"><h3 class="h3">{esc(a)}</h3><p>{esc(b)}</p></div>' for a, b in FEATS) + "</div>"


def steps(use: str) -> str:
    return f"""<ol class="tsteps reveal" data-delay="1">
        <li><span class="tsteps__n">01</span><h3 class="h3">Use the form template</h3><p>It opens in Claritia ready to go, in the style you picked. Answers are linked to your contact fields and the form goes live.</p></li>
        <li><span class="tsteps__n">02</span><h3 class="h3">Connect your tools</h3><p>Send answers to HubSpot, Salesforce or Omniscient, open your calendar after a booking form, and tell your team in Slack.</p></li>
        <li><span class="tsteps__n">03</span><h3 class="h3">Share it anywhere</h3><p>Send the link, or add one line to Webflow, WordPress, Framer or any page. Every answer lands as a contact.</p></li>
      </ol>"""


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
        (f"Is the {low} form template free?", "Yes. Every form template is free on every plan, including the free one. Use it, change it and share it as often as you like."),
        ("Where do the answers go?", "Each answer is saved in Claritia with the page and campaign the visitor came from. From there it can sync to HubSpot, Salesforce or Omniscient."),
        ("How do I put it on my website?", "Share the link, or paste one line of code where the form should show. It fits any website, including Webflow, WordPress, Framer and plain HTML."),
    ]
    if t["phi"]:
        qa.append(("Can it collect health information?", "This form asks for health details, so it stays a draft until your workspace confirms a signed business associate agreement (BAA) with us."))
    else:
        qa.append(("Does it ask for consent?", "Yes. Visitors in the EU, the UK and other strict regions see an opt-in box; everyone else sees a short notice. Claritia saves the exact words each person saw."))
    return qa


def faq_block(qa, head="Questions") -> str:
    return f"""<section class="section">
    <div class="wrap faq">
      <div class="faq__head reveal"><h2 class="h2">{head}</h2><p class="lead">Something else? <a href="mailto:hello@tryclaritia.com">hello@tryclaritia.com</a></p></div>
      <div class="qa reveal" data-delay="1">{"".join(f'<details><summary>{esc(q)} <svg aria-hidden="true"><use href="#i-plus"/></svg></summary><p>{esc(a)}</p></details>' for q, a in qa)}</div>
    </div>
  </section>"""


def template_page(t):
    path = f"/templates/{t['slug']}"
    ind_path = f"/templates/{ind_slug(t['industry'])}"
    use = f"{APP}/forms/templates/{t['slug']}"
    s = t["schema"]
    fl = [f for f in fields_of(t) if f["kind"] != "hidden"]
    asks = "".join(f'<li><span class="tasks__n">{n + 1}</span><span class="tasks__t">{esc(f["label"])}</span><span class="tasks__k">{esc(KIND[f["kind"]])}</span></li>' for n, f in enumerate(fl))
    if len(s["pages"]) > 1:
        # Multi-page: the questions under each page's title, numbered straight through.
        rows, n = [], 0
        for i, pg in enumerate(s["pages"]):
            qs = [f for f in pg["fields"] if f["kind"] not in ("statement", "hidden")]
            if not qs:
                continue
            rows.append(f'<li class="tasks__page"><span class="tasks__n">{i + 1}</span><span class="tasks__t">{esc(pg.get("title") or f"Page {i + 1}")}</span><span class="tasks__k">{len(qs)}</span></li>')
            for f in qs:
                n += 1
                rows.append(f'<li><span class="tasks__n">{n}</span><span class="tasks__t">{esc(f["label"])}</span><span class="tasks__k">{esc(KIND[f["kind"]])}</span></li>')
        asks = "".join(rows)
    pages = len(s["pages"])
    tags = "".join(f'<a class="tag tag--link" href="{path_of("category", x)}">{esc(CAT_LABEL[x])}</a>' if x in PAGED["category"] else f'<span class="tag">{esc(CAT_LABEL[x])}</span>' for x in t["categories"])
    alike = [x for x in ORDERED if x["id"] != t["id"] and set(x["categories"]) & set(t["categories"])]
    same = [x for x in ORDERED if x["id"] != t["id"] and x["industry"] == t["industry"] and x not in alike]
    related = (alike[:6] + same + alike[6:])[:12]
    others = [x["id"] for x in THEMES if x["id"] != t["theme"]]
    looks = [t["theme"]] + others[(T.index(t) * 5) % len(others):][:5]
    looks += [x for x in others if x not in looks][: 6 - len(looks)]
    qa = faqs(t)
    nm = t["name"]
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
        <div class="tpl__ctas"><a class="btn btn--primary btn--lg" href="{use}?theme={t["theme"]}" data-use="{use}" data-theme="{t["theme"]}">Use form template <span class="nudge" aria-hidden="true">&rarr;</span></a><a class="btn btn--ghost btn--lg" href="#try">Explore demo</a></div>
      </div>
    </div>
  </section>
  <section class="tpl" id="try">
    <div class="wrap tpl__in">
      <div class="tpl__main">
        <div class="tbar tbar--tpl">{style_bar(t["theme"])}{pages_bar(t)}</div>
        {stage(t, t["theme"])}
      </div>
      <aside class="tpl__side">
        <div class="tbox">
          <h2 class="tbox__h">What it asks</h2>
          <ol class="tasks">{asks}</ol>
        </div>
        <div class="tbox">
          <h2 class="tbox__h">What happens to answers</h2>
          <ul class="checks tchecks">
            <li><svg aria-hidden="true"><use href="#i-check"/></svg>Each answer is saved with the person who sent it.</li>
            <li><svg aria-hidden="true"><use href="#i-check"/></svg>The page, the campaign and the consent the visitor gave are saved with it.</li>
            <li><svg aria-hidden="true"><use href="#i-check"/></svg>It can sync to HubSpot, Salesforce or Omniscient.</li>
            {'<li><svg aria-hidden="true"><use href="#i-check"/></svg>The thank-you screen opens your booking link, with the name and email filled in.</li>' if s["end"].get("booking") else ""}
            {'<li><svg aria-hidden="true"><use href="#i-check"/></svg>Each person sees their score and what it means.</li>' if s["end"].get("score") else ""}
            {'<li><svg aria-hidden="true"><use href="#i-check"/></svg>It comes with a follow-up email, ready for you to read and turn on.</li>' if "follow-up" in t["does"] else ""}
            {'<li><svg aria-hidden="true"><use href="#i-check"/></svg>People can save and finish later from a link sent by email.</li>' if s.get("resume") else ""}
            {'<li><svg aria-hidden="true"><use href="#i-check"/></svg>After sending, people can download a PDF copy of their answers.</li>' if s.get("copy") else ""}
            {'<li><svg aria-hidden="true"><use href="#i-check"/></svg>People skip the pages that don&#39;t apply to them.</li>' if any(p.get("skip") or p.get("jumps") for p in s["pages"]) else ""}
          </ul>
        </div>
        <a class="btn btn--primary tbox__cta" href="{use}?theme={t["theme"]}" data-use="{use}" data-theme="{t["theme"]}">Use form template <span class="nudge" aria-hidden="true">&rarr;</span></a>
      </aside>
    </div>
  </section>
  <section class="section section--tint">
    <div class="wrap">
      <div class="sec-head reveal"><h2 class="h2">One form, {len(THEMES)} looks.<br><span class="two">Pick one, or bring your color.</span></h2></div>
      <div class="tlooks reveal" data-delay="1">{"".join(f'<button type="button" class="tlook" data-pick="{x}" aria-label="Show the form in {esc(TH[x]["name"])}">{thumb(t, x).replace(" data-own=", " data-fixed data-own=")}<span class="tlook__n">{swatch(x)}<b>{esc(TH[x]["name"])}</b><small>{esc(TH[x]["mood"])}</small></span></button>' for x in looks)}</div>
    </div>
  </section>
  <section class="section">
    <div class="wrap tsplit">
      <div class="sec-head reveal"><h2 class="h2">Make it yours.<br><span class="two">No code.</span></h2><p class="lead">Change any question, add your own from {len(KINDS_SHOWN)} question types, and show each one only when it matters.</p></div>
      <div class="reveal" data-delay="1">{kinds_grid()}</div>
    </div>
    <div class="wrap">{feat_grid()}</div>
  </section>
  <section class="section section--tint">
    <div class="wrap">
      <div class="sec-head reveal"><h2 class="h2">Answers go where you work.<br><span class="two">Live in a minute.</span></h2></div>
      {steps(use)}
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
    page(path, f"{title_h} (free) | Claritia", f"{t['blurb']} A free {t['name'].lower()} form with {questions(t)} questions and {len(THEMES)} styles. Try it, then use it in a click.", body, ld, fonts=theme_fonts_url(t["theme"]))


INDEX_QA = [
    ("Are the form templates free?", "Yes. Every form template is free on every plan, including the free one."),
    ("Can I change a form template?", "Yes. Change any question, its wording and options, the order, the style and the thank-you screen. Tailor can rewrite the wording for your business from one sentence."),
    ("Can I match my brand?", f"Pick one of {len(THEMES)} styles, then set your own button color. Every style works on phones and with a keyboard."),
    ("Where do the answers go?", "Each answer is saved in Claritia. It can sync to HubSpot, Salesforce or Omniscient."),
    ("How do I add a form to my website?", "Share the link, or paste one line of code where the form should show. It fits Webflow, WordPress, Framer and plain HTML."),
    ("Do the forms ask for consent?", "Yes. An opt-in box in the EU, the UK and other strict regions, and a short notice elsewhere. The exact words each person saw are saved."),
]


def styles_strip() -> str:
    sample = next(x for x in T if x["id"] == "general.book-a-call")
    return '<div class="tlooks tlooks--all">' + "".join(
        f'<button type="button" class="tlook" data-global="{x["id"]}" aria-label="Show every form template in {esc(x["name"])}">{thumb(sample, x["id"]).replace(" data-own=", " data-fixed data-own=")}<span class="tlook__n">{swatch(x["id"])}<b>{esc(x["name"])}</b><small>{esc(x["mood"])}</small></span></button>'
        for x in THEMES
    ) + "</div>"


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


# The Multi-page shelf: the longest form templates, 4 pages or more, newest first.
LONG = sorted((t for t in T if len(t["schema"]["pages"]) >= 4), key=lambda t: (t.get("added") or "", len(t["schema"]["pages"])), reverse=True)


def multipage_page():
    list_page("layout", "steps", "Multi-page form templates", f"{N['layout']['steps']} form templates that take people through one page at a time, with a progress bar, skips past pages that don't apply and save and finish later on the long ones.", [])


def index_page():
    body = f"""<section class="thero">
    <div class="wrap"><div class="thero__in">
      
      <h1 class="display reveal" data-delay="1">Form templates<br><span class="two">for every industry.</span></h1>
      <p class="lead reveal" data-delay="2">{len(T)} ready forms for {len(HAS_PAGE["industry"])} industries in {len(THEMES)} styles: demo requests, quotes, intake, applications, surveys and quizzes. Try any of them here. Use one and it goes live on your site in a click, with every answer saved as a contact.</p>
      <div class="hero__ctas reveal" data-delay="3"><a class="btn btn--primary btn--lg" href="#all">Browse form templates</a><a class="btn btn--ghost btn--lg" href="{APP}/signup">Start free</a></div>
    </div></div>
  </section>
  <div id="all"></div>
  {gallery(("all", ""), ORDERED)}
  <section class="section section--tint" id="multi-page">
    <div class="wrap">
      <div class="sec-head reveal"><h2 class="h2">Long forms, one page at a time.<br><span class="two">{N["layout"]["steps"]} multi-page form templates.</span></h2></div>
      <div class="tgrid tgrid--3 reveal" data-delay="1">{"".join(card(t) for t in LONG[:6])}</div>
      <p class="tmore reveal" data-delay="2"><a class="btn btn--ghost" href="/templates/multi-page">See all multi-page form templates <span class="nudge" aria-hidden="true">&rarr;</span></a></p>
    </div>
  </section>
  <section class="section" id="categories">
    <div class="wrap">
      <div class="sec-head reveal"><h2 class="h2">Every kind of form.<br><span class="two">{len(HAS_PAGE["category"])} categories in {len(HAS_PAGE["family"])} groups.</span></h2></div>
      {browse()}
    </div>
  </section>
  <section class="section section--tint" id="kits">
    <div class="wrap">
      <div class="sec-head reveal"><h2 class="h2">The forms to start with.<br><span class="two">{len(KITS)} kits, added in one click.</span></h2></div>
      <div class="tkits reveal" data-delay="1">{"".join(kit_strip(k["industry"]) for k in KITS)}</div>
    </div>
  </section>
  <section class="section section--tint" id="styles">
    <div class="wrap">
      <div class="sec-head reveal"><h2 class="h2">{len(THEMES)} styles for every form.<br><span class="two">Tap one to see the whole gallery in it.</span></h2></div>
      <div class="reveal" data-delay="1">{styles_strip()}</div>
    </div>
  </section>
  <section class="section">
    <div class="wrap">
      <div class="sec-head reveal"><h2 class="h2">Everything a form needs.<br><span class="two">On every form template.</span></h2></div>
      {feat_grid()}
    </div>
  </section>
  <section class="section section--tint">
    <div class="wrap">
      <div class="sec-head reveal"><h2 class="h2">Pick it, connect it, share it.<br><span class="two">Live in a minute.</span></h2></div>
      {steps(APP)}
      <div class="reveal" data-delay="2">{logos()}</div>
    </div>
  </section>
  {faq_block(INDEX_QA)}
  {CLOSE("Make your first form in minutes.", "Free for 30 days, live in a click.", APP + "/signup", "Start free trial")}"""
    page(
        "/templates",
        "Free form templates for every industry | Claritia",
        f"{len(T)} free form templates for {len(HAS_PAGE['industry'])} industries in {len(THEMES)} styles: demo requests, quotes, intake, applications, surveys and quizzes. Try each one, then use it in a click.",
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
    print(f"wrote /templates, {n} list pages ({', '.join(f'{len(v)} {k}' for k, v in HAS_PAGE.items())}) and {len(T)} template pages")
