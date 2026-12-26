"""Builds the Platform pages at /platform/<slug>/ from tools/pages.json and the Solutions pages at /solutions/<slug>/ from
tools/solutions.json, with the parts of the home page (tools/kit.py): a green hero with people and Claritia at work, app
windows beside their words (tools/windows.py), the green band, the industries, questions and the envelope. Who is on which
page and which windows it shows is in tools/people.py. Names and numbers in the pictures are samples
(BRAND.md). Run after tools/nav.py and tools/sample.py: python3 tools/pages.py, then python3 tools/nav.py again so the
menus link the new pages."""
import html
import json
from collections import Counter
import re

import app_ui
import connect
import kit
import nav
import people
import sample
import shell
import solutions_plus as plus
import ui_art
import windows

ROOT = shell.ROOT
# (folder, data file, the first word of the breadcrumb)
SECTIONS = [("platform", "pages.json", "Platform"), ("solutions", "solutions.json", "Solutions"), ("compare", "compare.json", "Compare")]
DATA = {folder: json.loads((ROOT / "tools" / src).read_text()) for folder, src, _ in SECTIONS}
CSS = ('<link rel="stylesheet" href="/assets/sample.css?v=22">\n<link rel="stylesheet" href="/assets/sample-demo.css?v=9">\n' + app_ui.CSS +
       '<link rel="stylesheet" href="/assets/pages.css?v=14">\n<link rel="stylesheet" href="/assets/ui-art.css?v=9">\n'
       f'<link rel="stylesheet" href="/assets/recook/workspace.css?v={shell.RC_V}">\n')
JS = '<script src="/assets/sample.js?v=11" defer></script>\n'
i, lg, tag = sample.i, sample.lg, sample.tag
esc = lambda s: html.escape(s, quote=True)

# Logos that are drawn in place, not loaded from /assets/logos.
DRAWN = {"instagram": sample.IG, "x": sample.XL, "claude": sample.CLAUDE, "chatgpt": sample.GPT, "cursor": sample.CURSOR,
         # the Typeform logo file is a word, which nobody can read this small
         "typeform": '<svg viewBox="0 0 24 24" width="24" height="24" fill="#262627"><rect x="2" y="5" width="5" height="14" rx="2.5"/><rect x="9" y="5" width="13" height="14" rx="4.5"/></svg>'}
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
    return sample.win(esc(p["crumb"]), esc(p["ask"]), p["tools"], esc(p["say"]), body, by="claude" if p["slug"] == "mcp" else "tia")


ANIM_V = 3


def anim(p: dict) -> str:
    """The hero animation: a still poster, with the live animation laid over it once the page's script runs. The
    animation is a page of its own in /assets/heroes (built in the claritia-animations project) and shows its poster
    frame when the visitor asks for less motion. The loop opens on an empty app, so the finished picture stays up for a
    moment first."""
    a = p["anim"]
    return (f'<div class="pg-anim"><img src="/assets/heroes/{a}.webp?v={ANIM_V}" width="1600" height="1000" alt="{esc(p["anim_alt"])}" fetchpriority="high">'
            f'<iframe data-src="/assets/heroes/{a}.html?v={ANIM_V}" title="{esc(p["anim_alt"])}" tabindex="-1" aria-hidden="true" loading="lazy"></iframe></div>'
            '<script>document.querySelectorAll(".pg-anim iframe[data-src]").forEach(f=>setTimeout(()=>{f.onload=()=>f.classList.add("on");f.src=f.dataset.src;f.removeAttribute("data-src")},2400))</script>')


def hero(p: dict, group: str, top: str, me: dict, folder: str) -> str:
    crumb = f'<p class="pg-crumb"><a href="/">{top}</a><span aria-hidden="true">/</span>{esc(p["name"] if folder == "compare" else group)}</p>'
    show = "" if folder == "compare" else anim(p) if p.get("anim") else f'<div class="pg-shot">{shot(p)}</div>'
    if p["slug"] == "mcp":  # the guide opens with its two chats and the way to the steps
        cta = f'<p class="sp-cta">{kit.own_chat("claude")}{kit.own_chat("chatgpt")}<a class="btn btn--outline btn--lg" href="#steps">See the steps</a></p>'
    else:
        own = kit.own_ai() if p["slug"] in ("forms", "email") and folder == "platform" else kit.own_ai(label=kit.USE_OWN)
        cta = kit.buttons(("Start free trial", sample.SIGNUP), ("Book a demo", sample.DEMO), more=own)
    return kit.hero(p["h1"], p["tone"], p["lead"], me["who"], crumb, cta, show)


def before_after(p: dict, me: dict) -> str:
    """Compare pages: what you juggle today beside one place for all of it."""
    b, other = me["before"], esc(p["other"])
    def tool(f, text):
        name = {"buffer.svg": "Buffer", "mailchimp.svg": "Mailchimp", "typeform.svg": "Typeform", "hubspot.svg": "HubSpot"}[f]
        m = mark("logo:" + f[:-4])
        return f'<li>{m}<span><b>{name}</b><small>{esc(text)}</small></span></li>'
    old = "".join(tool(b[n], b[n + 1]) for n in range(0, 6, 2))
    new = "".join(f"<li>{i(ic)}<span><b>{t}</b><small>{d}</small></span></li>" for ic, t, d in [("mail", "Email", "Campaigns and automations"), ("social", "Social", "Four networks and one inbox"), ("form", "Forms", "With the follow-up built in")])
    return f"""<section class="sp-sec rc-ba" aria-labelledby="ba-h"><div class="sp-frame">
<div class="sp-head"><h2 class="sp-h2" id="ba-h">Three tools <span class="sp-tone">or just one</span></h2></div>
<div class="sp-diff">
<div class="sp-diffbox sp-diffbox--old"><p class="rc-ba__l">Before</p><h3>{other}, plus a tool for everything else</h3><ul class="pg-ba">{old}</ul></div>
<div class="sp-diffbox"><p class="rc-ba__l rc-ba__l--on">After</p><h3>All of it in Claritia</h3><ul class="pg-ba pg-ba--new">{new}</ul></div>
</div></div></section>"""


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


# The industry tabs: what Claritia does there, three wins, and the page it links to.
IND_TAB = {
    "saas": ("Turn free trials into paying customers. Claritia writes your onboarding emails, posts every launch and books demos from your site.",
             ["Onboarding emails that get people set up", "A post for every feature you ship", "Demo forms that fill your calendar"]),
    "ecommerce": ("Sell more of what you already make. Claritia writes emails with your products and photos, and brings back shoppers who left their cart.",
                  ["Welcome emails with a first-order code", "Cart reminders that win back sales", "Launch emails for every new product"]),
    "agency": ("Run every client from one place. Each client gets their own brand, and your team plans a month of posts in an afternoon.",
               ["A workspace for every client", "A month of posts in every client’s voice", "Reports clients can open on their own"]),
    "consulting": ("Keep your calendar full of good calls. Claritia shares your ideas each week and turns readers into booked calls.",
                   ["A booking form on your site in minutes", "Posts that show what you know", "Follow-up emails after every call"]),
    "healthcare": ("Fill your schedule with new patients. People book online, get a reminder and come back for their next visit.",
                   ["New patient booking forms", "Reminders so fewer people miss visits", "Check-up emails that bring patients back"]),
    "real-estate": ("Book more showings with less effort. Every listing gets its own page, posts and a tour form that sends buyers your way.",
                    ["A tour form for every listing", "Posts for open houses and new listings", "Emails that keep buyers in touch"]),
    "education": ("Fill every class and course. Students sign up online and hear from you before day one.",
                  ["Sign-up forms for every class", "Welcome emails for new students", "Posts that bring in the next group"]),
    "legal": ("Get more of the right cases. People ask for a review online, and a lawyer gets every request right away.",
              ["Private case review forms", "Every request sent to the right lawyer", "Emails that answer common questions"]),
    "fitness": ("Bring in new members and keep them coming. Claritia runs your challenges, class posts and free-week emails.",
                ["Free-week emails that turn into memberships", "Posts for every class and challenge", "Sign-up forms for new members"]),
    "b2b-services": ("Turn what you know into new clients. Claritia launches your reports and guides, and follows up with every reader.",
                     ["Download pages for reports and guides", "A launch plan for every piece", "Follow-ups for every new lead"]),
    "nonprofits": ("Raise more and keep donors close. Thank every donor, show them the good they did and invite them back.",
                   ["Thank-you emails for every gift", "Stories that show your impact", "Volunteer and event sign-ups"]),
    "restaurants": ("Fill more tables every week. Share your specials, run tasting nights and bring regulars back.",
                    ["Posts for this week’s specials", "Booking forms for events", "Emails that bring regulars back"]),
}


def industries(current: str = "") -> str:
    """Industry tabs: pick one and see what Claritia does there, with that industry's own animation playing beside it."""
    items = [(n, s, h) for n, s, t in nav.INDUSTRY if (h := nav.go(f"/solutions/{s}", nav.tmpl_fallback(t))) and s in IND_TAB]
    on = next((k for k, (_, s, _) in enumerate(items) if s == current), 0)
    tabs, panes = [], []
    for k, (n, s, h) in enumerate(items):
        a = f"v/{s}" if (ROOT / f"assets/heroes/v/{s}.html").exists() else "email"
        para, wins = IND_TAB[s]
        sel = "true" if k == on else "false"
        tabs.append(f'<button type="button" class="pg-itab" role="tab" aria-selected="{sel}" data-i="{k}"><span>{i(IND_ICON.get(s, "star"))}</span>{esc(n)}</button>')
        lis = "".join(f'<li>{i("check")}{esc(w)}</li>' for w in wins)
        panes.append(f"""<div class="pg-ipane{' is-on' if k == on else ''}" role="tabpanel" data-i="{k}">
<div class="pg-ipane__t"><p class="pg-ipane__eb"><i></i>Use cases</p><h3>{esc(n)}</h3><p>{esc(para)}</p><ul>{lis}</ul>
<a class="btn pg-ibtn" href="{h}">See {esc(n)}{i("arrow")}</a></div>
<div class="pg-ipane__demo"><div class="pg-ishot"><img src="/assets/heroes/{a}.webp?v={ANIM_V}" alt="Claritia for {esc(n)}" width="1600" height="1000" loading="lazy"><iframe data-src="/assets/heroes/{a}.html?v={ANIM_V}" title="Claritia for {esc(n)}" tabindex="-1" aria-hidden="true"></iframe></div></div>
</div>""")
    return f"""<section class="sp-sec sp-sec--bg pg-indsec" aria-labelledby="ind-h">
<div class="sp-frame">
<div class="sp-head pg-indhead"><h2 class="sp-h2" id="ind-h">Made for your industry. <span class="sp-tone">See it in yours.</span></h2>
<p class="sp-lead">Clinics, gyms, law firms and online shops all grow with Claritia. Pick yours and watch it work.</p></div>
<div class="pg-itabs-w"><div class="pg-itabs" role="tablist" style="--cols:{-(-len(items) // 2)}" aria-label="Industries">{"".join(tabs)}</div></div>
<div class="pg-ipanes">{"".join(panes)}</div>
</div>
<script>(()=>{{const r=document.currentScript.closest('section'),t=[...r.querySelectorAll('.pg-itab')],p=[...r.querySelectorAll('.pg-ipane')];
const load=k=>{{const f=p[k].querySelector('iframe');if(f&&f.dataset.src){{f.onload=()=>f.classList.add('on');f.src=f.dataset.src;f.removeAttribute('data-src')}}}};
const go=k=>{{t.forEach((b,j)=>b.setAttribute('aria-selected',j===k));p.forEach((x,j)=>x.classList.toggle('is-on',j===k));load(k)}};
t.forEach((b,k)=>b.addEventListener('click',()=>{{go(k);b.scrollIntoView({{block:'nearest',inline:'nearest'}})}}));
const bar=r.querySelector('.pg-itabs'),cur=t.find(b=>b.getAttribute('aria-selected')==='true');if(cur)bar.scrollLeft=cur.offsetLeft-bar.offsetWidth/2+cur.offsetWidth/2;
new IntersectionObserver((e,o)=>{{if(e[0].isIntersecting){{load(t.findIndex(b=>b.getAttribute('aria-selected')==='true'));o.disconnect()}}}},{{rootMargin:'300px'}}).observe(r)}})()</script>
</section>"""


def mcp_sec() -> str:
    """Use Claritia from Claude, ChatGPT or any agent: the words on the left, a chat in Claude doing the work on the right."""
    logos = "".join(f'<a class="pg-agent" href="/platform/mcp/"><img src="/assets/logos/{n}.svg" alt="" width="28" height="28">{esc(label)}</a>' for n, label in sample.AGENTS)
    draft = [("Subject", "Spring sale starts Monday"), ("Button", "Shop the sale"), ("Goes to", "Not picked yet"), ("Status", "Draft, test sent")]
    rows = "".join(f'<li><small>{esc(n)}</small><b>{esc(t)}</b></li>' for n, t in draft)
    demo = f"""<div class="pg-chat" aria-label="Claude writing an email in Claritia">
<div class="pg-chat__top"><img src="/assets/logos/claude.svg" alt="" width="20" height="20"><b>Claude</b><span class="pg-chat__on"><i></i>Claritia connected</span></div>
<div class="pg-chat__body">
<div class="pg-cm pg-cm--me"><p>Write an email about our spring sale and send me a test.</p><img src="/assets/demo/women-44.jpg" alt="" width="28" height="28"></div>
<div class="pg-cm pg-cm--tool"><img src="/assets/brand/claritia-mark.svg" alt="" width="18" height="18"><span>Claritia is writing your email</span><em class="pg-cm__spin"></em><em class="pg-cm__ok">{i("check")}Done</em></div>
<div class="pg-cm pg-cm--ai"><img src="/assets/logos/claude.svg" alt="" width="22" height="22"><div><p>Your draft is ready and a test is in your inbox. Nothing goes to customers until you say so.</p>
<ul class="pg-cm__posts">{rows}</ul></div></div>
</div>
<div class="pg-chat__in"><span>Reply to Claude…</span><i>{i("arrow")}</i></div>
</div>
<script>(()=>{{const c=document.currentScript.previousElementSibling;let on=0;const run=()=>{{c.classList.remove('go');void c.offsetWidth;c.classList.add('go')}};
new IntersectionObserver(e=>{{if(e[0].isIntersecting&&!on){{on=1;run();setInterval(run,11000)}}}}).observe(c)}})()</script>"""
    return f"""<section class="sp-sec sp-agents pg-mcp" id="mcp" aria-labelledby="mcp-h">
<div class="sp-frame pg-mcp__grid">
<div>
<h2 class="sp-h2" id="mcp-h">Run it in Claritia, or from {sample.word("claude", "Claude")} and {sample.word("openai", "ChatGPT")}</h2>
<p class="sp-lead">Ask your AI chat to build a form, write an email or check your results. Claritia does the work in your brand.</p>
<div class="pg-agents">{logos}</div>
<p class="sp-cta sp-cta--left"><a class="btn btn--outline btn--lg" href="/platform/mcp/">Connect your agent{i("arrow")}</a></p>
</div>
{demo}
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


def also(p: dict) -> str:
    def card(ic: str, h: str, t: str, art: str = "", link=None) -> str:
        """With a drawing from tools/ui_art.py when the card names one, or its icon. `link` is (words, address)."""
        top = ui_art.ART[art]() if art else f'<span class="pg-ic">{i(ic)}</span>'
        more = f'</p><p><a class="more" href="{link[1]}">{esc(link[0])}{i("arrow")}</a>' if link else ""
        return f'<div class="sp-box pg-box pr-also{" pr-also--art" if art else ""}">{top}<h3>{esc(h)}</h3><p>{esc(t)}{more}</p></div>'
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


# A photo and, when there is one, a page for each kind of customer on the product pages
WHO = {"Marketers": ("woman-laptop-smile", "email-marketers"), "Startups": ("founders", "founders"), "Agencies": ("agency", "agencies"), "Online stores": ("shop", "ecommerce"),
       "Founders": ("man-plants-desk", "founders"), "Marketing teams": ("teams", "marketing-teams"), "Service businesses": ("wall-painter", "small-business"), "Event teams": ("event-crew", "webinar"),
       "Product launches": ("gold-balloons", "launch"), "Webinars and events": ("talk-audience", "webinar"), "Sales and promos": ("flower-buckets", "ecommerce"), "Newsletters": ("mailbox-row", "email-marketers")}


def who(p: dict) -> str:
    """Who the product is for: a photo card per kind of customer, when the page lists them."""
    if not p.get("who"):
        return ""
    wh = p.get("who_h", ["Built for", "anyone who posts"])
    cards = "".join(f'<a class="rc-card" href="/solutions/{WHO[h][1]}/"><span class="rc-card__p">{kit.photo(WHO[h][0])}</span><h3>{esc(h)}</h3><p>{esc(t)}</p>'
                    f'<span class="rc-card__go">See how{i("arrow")}</span></a>' for h, t, a in p["who"])
    return f"""<section class="sp-sec" aria-labelledby="who-h">
<div class="sp-frame">
<div class="sp-head"><h2 class="sp-h2" id="who-h">{esc(wh[0])} <span class="sp-tone">{esc(wh[1])}</span></h2></div>
<div class="rc-cards rc-cards--4">{cards}</div>
</div>
</section>"""


def product(p: dict, folder: str, top: str) -> str:
    """A product page: hero, a row for each app window, the green band, what else it does, who it's for, questions, the envelope."""
    me, mcp = people.PLATFORM[p["slug"]], p["slug"] == "mcp"
    main = f"""{sample.ICONS}{app_ui.SYMBOLS}
<div class="sp">
{hero(p, p["name"], top, me, folder)}
{works(p) if not mcp else connect.guide() + connect.first() + connect.asks()}
{windows.rows(me["rows"], esc(p["name"]))}
{kit.band(*me["band"])}
{"" if mcp else also(p) if p.get("also") else blocks(p)}
{who(p)}
{faq(p)}
{kit.end(*me["end"], who=me["faces"])}
</div>"""
    head = shell.head(p["title"], p["desc"], f'/{folder}/{p["slug"]}', CSS + (connect.HEAD if mcp else "") + faq_ld(p))
    return head + shell.body(main, JS, cls="home sp-page")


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


# The moving drawing that fits each step of the week, by the picture tools/solutions_plus.py names for it
SCENE = {"cal": "plan", "camp_link": "plan", "ai_week": "plan", "workspace": "plan", "social_cal": "plan", "tasks": "plan", "brand": "learn", "versions": "learn", "prompt_email": "learn", "mail_brand": "learn", "template": "learn", "prompt_form": "collect",
         "crosspost": "attract", "besttime": "attract", "inbox": "attract", "queue": "attract", "siteform": "collect", "leads": "collect", "payments": "collect", "logic": "collect", "imports": "collect",
         "followup": "nurture", "flow": "nurture", "triggers": "nurture", "inbox_land": "nurture", "results": "measure", "form_stats": "measure", "social_stats": "measure", "clicks": "measure", "engaged": "measure"}


def sol_week(x: dict) -> str:
    used, steps = [], []
    for d, h, t, art in x["week"]:
        f = SCENE.get(art, "plan")
        if f in used:  # three different drawings
            f = next(k for k in ("plan", "attract", "nurture", "measure", "learn") if k not in used)
        used.append(f)
        steps.append((f, h, t, d))
    li = "".join(f'<li>{kit.fig(f)}<p class="rc-scenes__d">{esc(d)}</p><h3>{esc(h)}</h3><p>{esc(t)}</p></li>' for f, h, t, d in steps)
    return f"""<section class="sp-sec rc-scenes" aria-labelledby="wk-h">
<div class="sp-frame">
<div class="sp-head rc-head"><h2 class="sp-h2" id="wk-h">A week <span class="sp-tone">with Claritia</span></h2></div>
<ol class="rc-scenes__l">{li}</ol>
</div>
</section>"""


NAMES = {"ai": "Claritia AI", "mcp": "the MCP server"}


def more(keys) -> dict:
    """Under each window, a link to the product page that shows more of it. Each page is linked once."""
    links = {}
    for k in keys:
        to = windows.HOME[k]
        if to not in links.values():
            links[k] = to
    return {k: (f"See {NAMES.get(t) or plus.PRODUCTS[t][0]}", f"/platform/{t}/") for k, t in links.items()}


def solution(p: dict, group: dict, folder: str, top: str) -> str:
    """A Solutions page: hero, what it works with, three app windows, the green band, six picture cards, a week with
    Claritia in moving drawings, your AI chat, the industries, questions and the envelope."""
    me = people.SOLUTIONS[p["slug"]]
    x = plus.PAGES[p["slug"]]
    p = dict(p, h1=x["h1"], tone=x["tone"], lead=x["lead"], desc=x["lead"], anim=x["anim"], anim_alt=plus.ANIM_ALT[x["anim"]])
    if (ROOT / "assets/heroes/v" / f'{p["slug"]}.html').exists():  # this industry's own version of the animation
        p["anim"] = f'v/{p["slug"]}'
    main = f"""{sample.ICONS}{app_ui.SYMBOLS}
<div class="sp">
{hero(p, group["name"], top, me, folder)}
{works(p)}
{plus.in_words_of(p["slug"], windows.rows(me["rows"], "Claritia at work", more(me["rows"])) + kit.band(*me["band"]) + sol_cards(p, x) + sol_week(x) + mcp_sec())}
{industries(p["slug"])}
{faq(p)}
{kit.end(who=(me["who"][0][0], me["who"][1][0]))}
</div>"""
    head = shell.head(p["title"], p["desc"], f'/{folder}/{p["slug"]}', CSS + faq_ld(p))
    return head + shell.body(main, JS, cls="home sp-page")


def page(p: dict, group: dict, folder: str, top: str) -> str:
    if folder == "platform":
        return product(p, folder, top)
    if folder == "solutions" and p["slug"] in plus.PAGES:
        return solution(p, group, folder, top)
    me = people.COMPARE[p["slug"]]
    main = f"""{sample.ICONS}{app_ui.SYMBOLS}
<div class="sp">
{hero(p, group["name"], top, me, folder)}
{before_after(p, me)}
{compare(p)}
{windows.rows(me["rows"], "Claritia at work", more(me["rows"]))}
{kit.band(*me["band"])}
{blocks(p)}
{works(p)}
{industries()}
{faq(p)}
{kit.end("Try both", "and keep the one you like", who=(me["who"][0][0], me["who"][1][0]))}
</div>"""
    head = shell.head(p["title"], p["desc"], f'/{folder}/{p["slug"]}', CSS + faq_ld(p))
    return head + shell.body(main, JS, cls="home sp-page")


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
    # How many form templates an industry's page counts, from the gallery's own data, so the number is never old.
    count = Counter(i for t in json.loads((ROOT / "tools/templates.json").read_text())["templates"] for i in t["industries"])
    for p in (p for group in DATA["solutions"] for p in group["pages"]):
        key = p["slug"].replace("-", "_")
        n = count[key] or count[key.rstrip("s")]
        for qa in p.get("faq", []):
            if "{forms}" in qa[1]:
                if not n:
                    raise SystemExit(f"tools/solutions.json: no form templates for {p['slug']}")
                qa[1] = qa[1].replace("{forms}", str(n))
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
