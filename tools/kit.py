"""The parts that give every page the home page's look: the green hero with a person on each side of the headline, the
moving drawings, the green band with a prompt, and the envelope that closes the page. Styles are in
assets/recook/shared.css and the drawings start in assets/recook/recook.js; tools/shell.py puts both on every page.

Who smiles on which page, and what the band says there, is in tools/people.py. Photos come from assets/photos and
assets/recook/photos (docs/photos.json says where each one is from); a 600px copy is kept in assets/photos/sm."""
import html
import json
import pathlib
import subprocess
from urllib.parse import quote

ROOT = pathlib.Path(__file__).resolve().parent.parent
FORMS_N = len(json.loads((ROOT / "tools" / "templates.json").read_text())["templates"])  # every form in the gallery
APP = "https://app.tryclaritia.com"
DEMO = "mailto:hello@tryclaritia.com?subject=Claritia%20demo"
esc = lambda s: html.escape(str(s), quote=True)
icon = lambda n, c="i": f'<svg class="{c}" aria-hidden="true"><use href="#{n}"/></svg>'
fig = lambda n, cls="": f'<div class="{("rc-fig " + cls).strip()}" data-fig="{n}" aria-hidden="true"></div>'

# The photos on the home page, which docs/photos.json doesn't describe
ALT = {
    "heroL": "A woman with a big smile", "heroR": "A woman smiling over her shoulder at her desk", "endL": "A woman in glasses laughing",
    "band": "Four friends laughing together outside", "founders": "A smiling woman in a dark jacket",
    "teams": "Four people talking around a low table", "agency": "A woman presenting while her team claps", "shop": "A smiling shop owner in a blue apron",
    "social": "Three women laughing as they walk down a street", "consult": "A woman explaining a plan at a whiteboard",
}
_listed = json.loads((ROOT / "docs" / "photos.json").read_text())
for _p in _listed if isinstance(_listed, list) else _listed["photos"]:
    ALT.setdefault(pathlib.Path(_p["file"]).stem, _p.get("alt", ""))
# Where the face is, for photos that don't crop well from the middle
AT = {"founders": "50% 12%", "man-denim-shirt": "50% 14%", "man-big-laugh": "50% 30%", "woman-laughing-laptop": "50% 22%", "woman-glasses-laptop": "50% 24%", "endL": "50% 20%",
      "man-explaining": "62% 50%", "interview-notes": "82% 50%", "two-women-red-laptop": "50% 40%", "woman-scarf-phone": "50% 20%", "consult": "72% 40%", "agency": "40% 40%", "man-plants-desk": "42% 40%",
      "team-lunch": "46% 30%", "woman-big-screen": "88% 40%", "pug-in-tie": "50% 38%", "shop": "50% 30%", "two-men-cafe": "20% 40%", "woman-laptop-smile": "60% 40%", "event-crew": "75% 50%", "wall-painter": "50% 60%"}


def source(name: str) -> pathlib.Path:
    for d in ("assets/recook/photos", "assets/photos"):
        if (ROOT / d / f"{name}.webp").exists():
            return ROOT / d / f"{name}.webp"
    raise FileNotFoundError(name)


def photo(name: str, eager: bool = False, big: bool = False) -> str:
    src = source(name)
    if not big:
        sm = ROOT / "assets" / "photos" / "sm" / f"{name}.webp"
        if not sm.exists():
            sm.parent.mkdir(exist_ok=True)
            subprocess.run(["convert", str(src), "-resize", "600x>", "-quality", "80", str(sm)], check=True)
        src = sm
    at = f' style="object-position:{AT[name]}"' if name in AT else ""
    return f'<img src="/{src.relative_to(ROOT)}" alt="{esc(ALT[name])}" loading="{"eager" if eager else "lazy"}"{at}>'


FLOOR = ('<div class="rc-floor" aria-hidden="true"><div><div class="rc-floor__t">' + "".join(
    f'<i style="--x:{x};--y:{y + 12 * k}"></i>' for k in (0, 1) for x, y in [(3, 1), (13, 2), (5, 6), (11, 8), (2, 10)]) + "</div></div></div>")
PAUSE = ('<button type="button" class="rc-pause" aria-pressed="false" aria-label="Pause motion" title="Pause motion"><svg viewBox="0 0 24 24" aria-hidden="true">'
         '<path class="rc-pause__a" d="M9 6v12M15 6v12"/><path class="rc-pause__b" d="M8 5.5v13l10-6.5z"/></svg></button>')


def _note(mark: str, bold: str, small: str) -> str:
    """The little card on a photo. `mark` is an icon (mail) or logos (logo:slack.svg+x.svg)."""
    if mark.startswith("logo:"):
        m = '<span class="rc-note__l">' + "".join(f'<img src="/assets/logos/{n}" alt="" width="18" height="18">' for n in mark[5:].split("+")) + "</span>"
    else:
        m = f'<span class="rc-note__i">{icon(mark)}</span>'
    return f'<span class="rc-note">{m}<span><b>{esc(bold)}</b><small>{esc(small)}</small></span></span>'


def people(left, right) -> str:
    """The two people beside a headline. Each is (photo, mark, bold line, small line)."""
    side = lambda s, p: f'<div class="rc-side rc-side--{s}"><div class="rc-ph">{photo(p[0], eager=True)}{_note(*p[1:])}</div></div>'
    return f'<div class="rc-people">{side("l", left)}{side("r", right)}</div>'


def tone(words: str) -> str:
    """The second half of a headline, in the green box."""
    return f'<span class="sp-green rc-tone" style="--n:{len(words)}">{esc(words)}</span>'


def hero(h1: str, box: str, lead: str, who=None, before: str = "", cta: str = "", after: str = "", id: str = "hero-h") -> str:
    """The opening of a page: headline with its green box, a line or two, the buttons, and whatever comes under them."""
    return f"""<section class="sp-hero rc-hero" aria-labelledby="{id}">
{FLOOR}
{PAUSE}
<div class="sp-frame">
{people(*who) if who else ""}
{before}
<h1 class="sp-h1" id="{id}">{esc(h1)} {tone(box) if box else ""}</h1>
<p class="sp-lead">{esc(lead)}</p>
{cta}
{after}
</div>
</section>"""


# Claritia from the visitor's own AI (assets/own-ai.css and own-ai.js, which tools/shell.py puts on every page): a button that
# opens the pop-up, and links that open Claude or ChatGPT with the first message written in. The script fits that message to
# the page; these are the ones that work without it.
MCP = f"{APP}/api/mcp"
CHAT = {"claude": ("claude", "Claude", "https://claude.ai/new?q="), "chatgpt": ("openai", "ChatGPT", "https://chatgpt.com/?q=")}
FIRST = f"Help me design a form for my business with Claritia: https://tryclaritia.com/platform/mcp\n\nAsk me what the form is for and what it needs to ask. When I'm happy with it, put it live with the Claritia connector. If Claritia isn't connected yet, show me how to add it with this address: {MCP}\nThe guide: https://tryclaritia.com/platform/mcp"


def add_to_claude(url: str = MCP) -> str:
    """Claude's own link for adding a connector: the form opens filled in, and the person confirms."""
    return "https://claude.ai/customize/connectors?modal=add-custom-connector&connectorName=Claritia&connectorUrl=" + quote(url, safe="")


def own_chat(which: str, look: str = "btn--primary btn--lg") -> str:
    """Open in Claude, or Open in ChatGPT."""
    f, name, to = CHAT[which]
    return f'<a class="btn {look} own-chat" data-own-chat="{which}" href="{esc(to + quote(FIRST, safe=""))}" target="_blank" rel="noopener"><span class="own__lg"><img src="/assets/logos/{f}.svg" alt="" width="16" height="16"></span>Open in {name}</a>'


SHIELD = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3.5l7 2.6v5.2c0 4.3-2.9 7.6-7 9.2-4.1-1.6-7-4.9-7-9.2V6.1z"/><path d="M8.8 12.1l2.2 2.2 4.2-4.4"/></svg>'


def own_bar() -> str:
    """The strip at the top of every page's footer."""
    return f"""<div class="own-bar"><div><h2 class="own-bar__h">Use Claritia from your own AI</h2><p>We’ll write the first message for you. You can make a form with no account.</p></div>
<div class="own-bar__go">{own_chat("claude", "own-bar__b")}{own_chat("chatgpt", "own-bar__b")}</div>
<p class="own-bar__safe">{SHIELD}<span>Claude shows a caution on every message a link fills in, whoever it comes from. Read it, then send it. Google has verified Claritia’s app. For a direct connection, <a data-own-add href="{esc(add_to_claude())}" target="_blank" rel="noopener">add Claritia to Claude</a> or <a href="/platform/mcp/#steps">follow the guide</a>.</span></p></div>"""


def own_ai(form: str = "", size: str = " btn--lg", label: str = "Design from your own AI") -> str:
    """The button that opens the pop-up. `form` is the template's name, on a page about one template.
    Without JavaScript it's a link to the MCP page."""
    logos = "".join(f'<img src="/assets/logos/{n}.svg" alt="" width="16" height="16">' for n in ("claude", "openai"))
    return f'<a class="btn btn--outline{size} own-btn" href="/platform/mcp/#steps" data-own-ai="{esc(form)}"><span class="own-btn__l">{logos}</span>{esc(label)}</a>'


USE_OWN = "Use it from your own AI"  # the label on pages that aren't about forms or emails


GLOBE = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="8.5"/><path d="M3.5 12h17M12 3.5c2.4 2.3 3.6 5.1 3.6 8.5s-1.2 6.2-3.6 8.5c-2.4-2.3-3.6-5.1-3.6-8.5s1.2-6.2 3.6-8.5z"/></svg>'
BRAND_CTA = "Build it in your brand"


def brand_box(path: str, id: str, **keep) -> str:
    """Build it in your brand: a website box and its button. A plain form, so it works without JavaScript: the app gets the
    template's own address with the website on it (`site`), keeps both through sign-up, reads the brand and opens the
    template in it (docs/signup.md in the app repo). `keep` is what else the address says (use=..., style=own)."""
    hidden = "".join(f'<input type="hidden" name="{k}" value="{esc(v)}">' for k, v in keep.items())
    return (f'<form class="bbox" action="{APP}{path}" method="get">{hidden}<label class="bbox__in" for="{id}"><span class="sr-only">Your website</span>{GLOBE}'
            f'<input id="{id}" name="site" type="text" inputmode="url" autocomplete="url" autocapitalize="none" spellcheck="false" maxlength="200" placeholder="yourcompany.com"></label>'
            f'<button class="btn btn--primary btn--lg" type="submit">{BRAND_CTA}{icon("arrow", "i s14 arr")}</button></form>')


def brand_band(box: str, what: str, pic: str, cls: str = "") -> str:
    """The section about it on every template's page: what happens to a typed website, drawn on this very template, which
    goes from gray to color when it comes into view. `pic` is the template's picture."""
    li = lambda d: f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'
    chips = [('<rect x="4" y="4" width="16" height="16" rx="4"/><path d="M4.5 16l4.5-4.5 4 4 2.5-2.5 4 4"/><circle cx="14.5" cy="8.5" r="1.2"/>', "Logo"),
             ('<circle cx="9" cy="9" r="5"/><circle cx="15" cy="9" r="5"/><circle cx="12" cy="14.5" r="5"/>', "Colors"),
             ('<path d="M5 7V5h14v2M12 5v14M9 19h6"/>', "Type"), ('<rect x="3.5" y="7.5" width="17" height="9" rx="4.5"/><path d="M9 12h6"/>', "Buttons")]
    rows = "".join(f'<li style="--i:{i}">{li(d)}{t}</li>' for i, (d, t) in enumerate(chips))
    return f"""<section class="section section--tint tbrand" id="brand">
    <div class="wrap tbrand__in">
      <div class="tbrand__t reveal"><h2 class="h2">Your brand, on this {what}</h2>
        <p class="lead">Type your website, and Claritia reads your logo, colors and fonts from it. Your {what} opens in them right after you sign up, so there's no design work to do first.</p>
        {box}
        <p class="tbrand__s">Free for 30 days. No credit card needed.</p></div>
      <div class="tbrand__pic {cls} reveal" data-delay="1" aria-hidden="true">
        <div class="tbrand__bar">{GLOBE}<span>yourcompany.com</span></div>
        <ul class="tbrand__chips">{rows}</ul>
        <div class="tbrand__doc">{pic}</div>
      </div>
    </div>
  </section>"""


def buttons(*items, more: str = "") -> str:
    """(label, link) for each button; the first one is the dark one. `more` is a button already written, put last."""
    return '<p class="sp-cta">' + "".join(f'<a class="btn {"btn--primary" if n == 0 else "btn--outline"} btn--lg" href="{esc(u)}">{esc(t)}{icon("arrow", "i s14 arr") if n == 0 else ""}</a>' for n, (t, u) in enumerate(items)) + more + "</p>"


def band(h: str, p: str, asks, pic: str) -> str:
    """The green band: a few words, a prompt that types itself, and a photo."""
    return f'''<section class="rc-bandwrap" aria-labelledby="band-h"><div class="rc-band">
<div class="rc-band__t"><h2 id="band-h">{esc(h)}</h2>
<p>{esc(p)}</p>
<a class="rc-ask" href="{APP}/signup"><span class="rc-ask__t" data-asks="{esc("|".join(asks))}">{esc(asks[0])}</span><span class="rc-ask__b">Start free{icon("arrow")}</span></a></div>
<div class="rc-band__p">{photo(pic, big=True)}</div>
</div></section>'''


def scenes(h: str, box: str, items, lead: str = "") -> str:
    """Three or four moving drawings, each with a heading and a line: (figure, heading, line)."""
    li = "".join(f'<li>{fig(f)}<h3>{esc(a)}</h3><p>{esc(b)}</p></li>' for f, a, b in items)
    sub = f'<p class="sp-lead">{esc(lead)}</p>' if lead else ""
    return f"""<section class="sp-sec rc-scenes" aria-labelledby="sc-h"><div class="sp-frame">
<div class="sp-head rc-head"><h2 class="sp-h2" id="sc-h">{esc(h)} <span class="sp-tone">{esc(box)}</span></h2>{sub}</div>
<ol class="rc-scenes__l rc-scenes__l--{len(items)}">{li}</ol></div></section>"""


CREDIT = '<p class="rc-credit">Photos from Burst, Nappy, StockSnap and the WordPress Photo Directory. The people in them aren’t Claritia customers.</p>'


def end(h: str = "Your next launch", box: str = "could start today", lead: str = "Add your website and ask for your first campaign. The first 30 days are free, with no card.",
        go=("Start free trial", f"{APP}/signup"), who=("endL", "man-denim-shirt")) -> str:
    """The end of every page: the envelope opens, a letter comes out, and it's sent."""
    return f"""<section class="sp-sec sp-endsec" aria-labelledby="end-h">
<div class="sp-frame"><div class="sp-end">
<div class="rc-end rc-end--l">{photo(who[0])}</div><div class="rc-end rc-end--r">{photo(who[1])}</div>
<div class="sp-end__t">
<h2 class="sp-h2" id="end-h">{esc(h)} <span class="sp-tone">{esc(box)}</span></h2>
<p class="sp-lead">{esc(lead)}</p>
<p class="sp-cta"><a class="btn btn--green btn--lg" href="{esc(go[1])}">{esc(go[0])}{icon("arrow", "i s14 arr")}</a><a class="btn sp-btn-dark btn--lg" href="{DEMO}">Book a demo</a></p>
<div class="sp-endstats"><p><span>Form templates</span><b data-countup>{FORMS_N:,}</b></p><p><span>Integrations</span><b data-countup>65</b></p><p><span>Free trial</span><b data-countup>30 days</b></p></div>
</div>
<div class="sp-end__stage" aria-hidden="true"><i class="sp-end__glow"></i><div class="sp-end__figure">{fig("envelope", "rc-env")}</div></div>
</div>
{CREDIT}</div>
</section>"""
