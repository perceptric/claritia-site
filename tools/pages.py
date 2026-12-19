"""Builds the Platform pages at /platform/<slug>/ from tools/pages.json and the Solutions pages at /solutions/<slug>/ from
tools/solutions.json, with the parts of the home page: a hero with a picture of Claritia at work, three feature blocks, what
it works with, the industries, four questions and the dark end. Names and numbers in the pictures are samples
(BRAND.md). Run after tools/nav.py and tools/sample.py: python3 tools/pages.py, then python3 tools/nav.py again so the
menus link the new pages."""
import html
import json
import re

import nav
import sample
import shell
import solutions_plus as plus
import ui_art

ROOT = shell.ROOT
# (folder, data file, the first word of the breadcrumb)
SECTIONS = [("platform", "pages.json", "Platform"), ("solutions", "solutions.json", "Solutions"), ("compare", "compare.json", "Compare")]
DATA = {folder: json.loads((ROOT / "tools" / src).read_text()) for folder, src, _ in SECTIONS}
CSS = ('<link rel="stylesheet" href="/assets/sample.css?v=10">\n<link rel="stylesheet" href="/assets/sample-demo.css?v=5">\n'
       '<link rel="stylesheet" href="/assets/pages.css?v=9">\n<link rel="stylesheet" href="/assets/ui-art.css?v=6">\n')
JS = '<script src="/assets/sample.js?v=5" defer></script>\n'
i, lg, tag = sample.i, sample.lg, sample.tag
esc = lambda s: html.escape(s, quote=True)

# Logos that are drawn in place, not loaded from /assets/logos.
DRAWN = {"instagram": sample.IG, "x": sample.XL, "claude": sample.CLAUDE, "chatgpt": sample.GPT, "cursor": sample.CURSOR}
TONES = {"Ready": "g", "Sent": "g", "Approved": "g", "Verified": "g", "Winner": "g", "Top": "g", "Scheduled": "g", "Posted": "g", "Done": "g",
         "Draft": "o", "Waiting": "o", "Needs you": "o"}


def ext(key: str) -> str:
    """The logo file's extension: most are svg, a few are png or jpg."""
    return next((e for e in ("svg", "png", "jpg") if (ROOT / "assets" / "logos" / f"{key}.{e}").exists()), "svg")


def mark(name: str) -> str:
    """A logo (logo:hubspot), an icon (icon:mail) or nothing."""
    kind, _, key = name.partition(":")
    if kind == "logo":
        return DRAWN.get(key) or lg(key, ext(key))
    return i(key) if kind == "icon" else ""


def cell(v: str) -> str:
    """A table cell: "tag:Ready" is a status tag, "mark|text" puts a logo or icon before the text."""
    if v.startswith("tag:"):
        word = v[4:]
        return tag(esc(word), TONES.get(word, "gr"))
    if "|" in v:
        m, _, text = v.partition("|")
        return mark(m) + esc(text)
    return esc(v)


def shot(p: dict) -> str:
    rows = [[cell(c) for c in r] for r in p["rows"]]
    acts = "".join(f'<span class="sp-act{" sp-act--on" if n == 0 else ""}">{esc(a)}</span>' for n, a in enumerate(p["acts"]))
    body = sample.table([esc(h) for h in p["head"]], rows) + f'<p class="sp-acts">{acts}</p>'
    return sample.win(esc(p["crumb"]), esc(p["ask"]), p["tools"], esc(p["say"]), body)


ANIM_V = 3


def anim(p: dict) -> str:
    """The hero animation: a still poster, with the live animation laid over it once the page's script runs. The
    animation is a page of its own in /assets/heroes (built in the claritia-animations project) and shows its poster
    frame when the visitor asks for less motion."""
    a = p["anim"]
    return (f'<div class="pg-anim"><img src="/assets/heroes/{a}.webp?v={ANIM_V}" width="1600" height="1000" alt="{esc(p["anim_alt"])}" fetchpriority="high">'
            f'<iframe data-src="/assets/heroes/{a}.html?v={ANIM_V}" title="{esc(p["anim_alt"])}" tabindex="-1" aria-hidden="true" loading="lazy"></iframe></div>'
            '<script>document.querySelectorAll(".pg-anim iframe[data-src]").forEach(f=>{f.onload=()=>f.classList.add("on");f.src=f.dataset.src;f.removeAttribute("data-src")})</script>')


def hero(p: dict, group: str, top: str) -> str:
    return f"""<section class="sp-hero pg-hero" aria-labelledby="hero-h">
<div class="sp-frame">
<p class="pg-crumb"><a href="/">{top}</a><span aria-hidden="true">/</span>{esc(group)}</p>
<h1 class="sp-h1" id="hero-h">{esc(p["h1"])} <span class="sp-green">{esc(p["tone"])}</span></h1>
<p class="sp-lead">{esc(p["lead"])}</p>
<p class="sp-cta"><a class="btn btn--primary btn--lg" href="{sample.SIGNUP}">Start free trial{i("arrow")}</a><a class="btn btn--outline btn--lg" href="{sample.DEMO}">Book a demo</a></p>
{anim(p) if p.get("anim") else f'<div class="pg-shot">{shot(p)}</div>'}
</div>
</section>"""


def blocks(p: dict) -> str:
    cards = "".join(f'<div class="sp-box pg-box"><span class="pg-ic">{i(ic)}</span><h3>{esc(h)}</h3><p>{esc(t)}</p></div>' for ic, h, t in p["blocks"])
    return f"""<section class="sp-sec" aria-labelledby="how-h">
<div class="sp-frame">
<div class="sp-head"><h2 class="sp-h2" id="how-h">{esc(p["how"][0])} <span class="sp-tone">{esc(p["how"][1])}</span></h2></div>
<div class="pg-grid">{cards}</div>
</div>
</section>"""


def works(p: dict) -> str:
    items = "".join(f'<span>{mark(m)}{esc(n)}</span>' for m, n in p["works"])
    return f"""<section class="sp-strip" aria-label="Works with">
<div class="sp-frame"><p>Works with</p><div class="sp-strip__row">{items}</div></div>
</section>"""


# An icon for each industry, from the page sprite.
IND_ICON = {"saas": "grid", "ecommerce": "heart", "agency": "users", "consulting": "chat", "healthcare": "shield", "real-estate": "home",
            "education": "pen", "legal": "lock", "fitness": "bolt", "b2b-services": "flag", "nonprofits": "like", "restaurants": "star"}


def industries() -> str:
    """The industries from the Solutions menu, each linked to its page, or its templates until the page exists."""
    tiles = "".join(f'<a class="pg-ind" href="{h}">{i(IND_ICON.get(s, "star"))}{esc(n)}</a>'
                    for n, s, t in nav.INDUSTRY if (h := nav.go(f"/solutions/{s}", nav.tmpl_fallback(t))))
    return f"""<section class="sp-sec sp-sec--bg" aria-labelledby="ind-h">
<div class="sp-frame">
<div class="sp-head"><h2 class="sp-h2" id="ind-h">Powering Marketing teams <span class="sp-tone">across all industries</span></h2></div>
<div class="pg-inds">{tiles}</div>
</div>
</section>"""


def compare(p: dict) -> str:
    """Compare pages only: a row per topic, with how Claritia does it and how the other tool does it."""
    if not p.get("cmp"):
        return ""
    other = esc(p["other"])
    rows = "".join(f'<tr><th scope="row">{esc(t)}</th><td>{esc(a)}</td><td data-other="{other}">{esc(b)}</td></tr>' for t, a, b in p["cmp"])
    return f"""<section class="sp-sec" aria-labelledby="cmp-h">
<div class="sp-frame">
<div class="sp-head"><h2 class="sp-h2" id="cmp-h">Claritia and {other} <span class="sp-tone">side by side</span></h2></div>
<div class="pg-cmp-wrap"><table class="pg-cmp"><thead><tr><th scope="col"><span class="sr-only">Topic</span></th><th scope="col">Claritia</th><th scope="col">{other}</th></tr></thead><tbody>{rows}</tbody></table></div>
<p class="pg-cmp-note">{esc(p["note"])}</p>
</div>
</section>"""


def faq(p: dict) -> str:
    items = "".join(f"""<div class="sp-faq__i"><h3><button type="button" class="sp-faq__q" aria-expanded="false">{esc(q)}{i("down")}</button></h3><p class="sp-faq__a">{esc(a)}</p></div>""" for q, a in p["faq"])
    return f"""<section class="sp-sec" id="faq" aria-labelledby="faq-h">
<div class="sp-frame sp-faq">
<div><h2 class="sp-h2" id="faq-h">{esc(p.get("faq_h", ["Questions about", ""])[0])} <span class="sp-tone">{esc(p.get("faq_h", ["", p["name"] if p["name"] in KEEP_CASE else p["name"].lower()])[1])}</span></h2><p class="sp-lead">We are happy to show you Claritia on your own brand.</p><p class="sp-cta sp-cta--left"><a class="btn btn--outline" href="{sample.DEMO}">Book a demo</a></p></div>
<div class="sp-faq__list">{items}</div>
</div>
</section>"""


KEEP_CASE = {"Claritia AI", "MCP server", "A/B tests"}


def faq_ld(p: dict) -> str:
    data = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p["faq"]]}
    return f'<script type="application/ld+json">{json.dumps(data)}</script>\n'


def sec_row(n: int, s: dict) -> str:
    """One big section of a product page: a label, a headline and a few lines beside a picture of that part of the app."""
    more = f'<p class="sp-cta sp-cta--left"><a class="btn btn--outline" href="{esc(s["link"][1])}">{esc(s["link"][0])}{i("arrow")}</a></p>' if s.get("link") else ""
    return f"""<div class="pr-row{' pr-row--flip' if n % 2 else ''}">
<div class="pr-copy"><p class="pr-label">{esc(s["label"])}</p><h2 class="pr-h">{esc(s["h"])}</h2><p class="pr-text">{esc(s["text"])}</p>{more}</div>
<div class="pr-pic">{shot(s)}</div>
</div>"""


def secs(p: dict) -> str:
    return f"""<section class="sp-sec pr-secs" aria-label="{esc(p["name"])}">
<div class="sp-frame">{"".join(sec_row(n, s) for n, s in enumerate(p["secs"]))}</div>
</section>"""


def also(p: dict) -> str:
    def card(ic: str, h: str, t: str, art: str = "") -> str:
        """With a drawing from tools/ui_art.py when the card names one, or its icon."""
        top = ui_art.ART[art]() if art else f'<span class="pg-ic">{i(ic)}</span>'
        return f'<div class="sp-box pg-box pr-also{" pr-also--art" if art else ""}">{top}<h3>{esc(h)}</h3><p>{esc(t)}</p></div>'
    cards = "".join(card(*a) for a in p["also"])
    if p.get("also_h"):
        also_h = f'{esc(p["also_h"][0])} <span class="sp-tone">{esc(p["also_h"][1])}</span>'
    else:
        also_h = f'Also in <span class="sp-tone">{esc(p["name"] if p["name"] == "Claritia AI" else p["name"].lower())}</span>'
    sub = f'<p class="sp-lead">{esc(p["also_sub"])}</p>' if p.get("also_sub") else ""
    return f"""<section class="sp-sec sp-sec--bg" aria-labelledby="also-h">
<div class="sp-frame">
<div class="sp-head"><h2 class="sp-h2" id="also-h">{also_h}</h2>{sub}</div>
<div class="pg-grid">{cards}</div>
</div>
</section>"""


def who(p: dict) -> str:
    """Who the product is for: a card per kind of customer, when the page lists them."""
    if not p.get("who"):
        return ""
    wh = p.get("who_h", ["Built for", "anyone who posts"])
    cards = "".join(f'<div class="pg-who__c">{ui_art.avs(*a)}<h3>{esc(h)}</h3><p>{esc(t)}</p></div>' for h, t, a in p["who"])
    return f"""<section class="sp-sec" aria-labelledby="who-h">
<div class="sp-frame">
<div class="sp-head"><h2 class="sp-h2" id="who-h">{esc(wh[0])} <span class="sp-tone">{esc(wh[1])}</span></h2></div>
<div class="pg-who">{cards}</div>
</div>
</section>"""


def product(p: dict, folder: str, top: str) -> str:
    """A product page, laid out like Quotient's: hero, two or three big sections, Also in, questions and the dark end."""
    main = f"""{sample.ICONS}
<div class="sp">
{hero(p, p["name"], top)}
{works(p)}
{secs(p)}
{also(p)}
{who(p)}
{faq(p)}
{sample.end()}
</div>"""
    head = shell.head(p["title"], p["desc"], f'/{folder}/{p["slug"]}', CSS + faq_ld(p))
    return head + shell.body(main, JS).replace("<body>", '<body class="home sp-page">', 1)


def sol_cards(p: dict, x: dict) -> str:
    """Six picture cards for a Solutions page, from the scenes in tools/ui_art.py."""
    def card(key: str) -> str:
        h, t = plus.CARDS[key]
        return f'<div class="sp-box pg-box pr-also pr-also--art">{ui_art.ART[key]()}<h3>{esc(h)}</h3><p>{esc(t)}</p></div>'
    return f"""<section class="sp-sec sp-sec--bg" aria-labelledby="get-h">
<div class="sp-frame">
<div class="sp-head"><h2 class="sp-h2" id="get-h">Everything you need, <span class="sp-tone">in one place</span></h2><p class="sp-lead">Built for {esc(p["name"].lower() if p["name"] not in ("SaaS",) else p["name"])}, from the first idea to the last sale.</p></div>
<div class="pg-grid">{"".join(card(k) for k in x["cards"])}</div>
</div>
</section>"""


def sol_week(x: dict) -> str:
    steps = "".join(f'<div class="pg-wk__s"><p class="pg-wk__d"><span>{n + 1}</span>{esc(d)}</p>{ui_art.ART[art]()}<h3>{esc(h)}</h3><p>{esc(t)}</p></div>'
                    for n, (d, h, t, art) in enumerate(x["week"]))
    return f"""<section class="sp-sec" aria-labelledby="wk-h">
<div class="sp-frame">
<div class="sp-head"><h2 class="sp-h2" id="wk-h">A week <span class="sp-tone">with Claritia</span></h2></div>
<div class="pg-wk">{steps}</div>
</div>
</section>"""


def sol_facts(x: dict) -> str:
    items = "".join(f'<div class="pg-fact"><b>{esc(plus.FACTS[k][0])}</b><span>{esc(plus.FACTS[k][1])}</span></div>' for k in x["facts"])
    return f'<section class="sp-sec pg-facts-sec" aria-label="Claritia in numbers"><div class="sp-frame"><div class="pg-facts">{items}</div></div></section>'


def sol_links(x: dict) -> str:
    def card(slug: str) -> str:
        name, h, art = plus.PRODUCTS[slug]
        return f'<a class="pg-link" href="/platform/{slug}/">{ui_art.ART[art]()}<span><small>{esc(name)}</small><b>{esc(h)}</b><em>See {esc(name)}{i("arrow")}</em></span></a>'
    return f"""<section class="sp-sec sp-sec--bg" aria-labelledby="lk-h">
<div class="sp-frame">
<div class="sp-head"><h2 class="sp-h2" id="lk-h">See how it <span class="sp-tone">works</span></h2></div>
<div class="pg-links">{"".join(card(s) for s in x["links"])}</div>
</div>
</section>"""


def solution(p: dict, group: dict, folder: str, top: str) -> str:
    """A Solutions page: hero animation, what it works with, six picture cards, a week with Claritia, three facts,
    the two product pages that matter most, the industries, questions and the dark end."""
    x = plus.PAGES[p["slug"]]
    p = dict(p, h1=x["h1"], tone=x["tone"], lead=x["lead"], desc=x["lead"], anim=x["anim"], anim_alt=plus.ANIM_ALT[x["anim"]])
    if (ROOT / "assets/heroes/v" / f'{p["slug"]}.html').exists():  # this industry's own version of the animation
        p["anim"] = f'v/{p["slug"]}'
    main = f"""{sample.ICONS}
<div class="sp">
{hero(p, group["name"], top)}
{works(p)}
{sol_cards(p, x)}
{sol_week(x)}
{sol_facts(x)}
{sol_links(x)}
{industries()}
{faq(p)}
{sample.end()}
</div>"""
    head = shell.head(p["title"], p["desc"], f'/{folder}/{p["slug"]}', CSS + faq_ld(p))
    return head + shell.body(main, JS).replace("<body>", '<body class="home sp-page">', 1)


def page(p: dict, group: dict, folder: str, top: str) -> str:
    if p.get("kind") == "product":
        return product(p, folder, top)
    if folder == "solutions" and p["slug"] in plus.PAGES:
        return solution(p, group, folder, top)
    main = f"""{sample.ICONS}
<div class="sp">
{hero(p, group["name"], top)}
{compare(p)}
{blocks(p)}
{works(p)}
{industries()}
{faq(p)}
{sample.end()}
</div>"""
    head = shell.head(p["title"], p["desc"], f'/{folder}/{p["slug"]}', CSS + faq_ld(p))
    return head + shell.body(main, JS).replace("<body>", '<body class="home sp-page">', 1)


LASTMOD = "2026-12-19"


def sitemap(folder: str) -> None:
    """Each section's pages go in their own block of sitemap.xml, right after the home page."""
    sm = ROOT / "sitemap.xml"
    text = re.sub(rf"\s*<!-- {folder}:start -->.*?<!-- {folder}:end -->", "", sm.read_text(), flags=re.S)
    lines = "\n".join(f"  <url><loc>{shell.SITE}/{folder}/{p['slug']}</loc><lastmod>{LASTMOD}</lastmod></url>" for g in DATA[folder] for p in g["pages"])
    anchor = f"<url><loc>{shell.SITE}/</loc>"
    at = text.index("\n", text.index(anchor))
    sm.write_text(text[:at] + f"\n  <!-- {folder}:start -->\n{lines}\n  <!-- {folder}:end -->" + text[at:])


def main() -> None:
    for folder, _, top in SECTIONS:
        pages = [(p, group) for group in DATA[folder] for p in group["pages"]]
        for p, group in pages:
            out = ROOT / folder / p["slug"] / "index.html"
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(page(p, group, folder, top))
        sitemap(folder)
        print(f"wrote {folder}/ with {len(pages)} pages and its sitemap block")


if __name__ == "__main__":
    main()
