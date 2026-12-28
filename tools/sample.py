"""Builds the home page (index.html): the hero with the live demo under it, the difference, work from your AI with a
tour that changes as you scroll, every integration on a moving strip, everything in a grid, pricing, the blog,
questions and a dark end. Claritia's tokens and green. Run: python3 tools/sample.py"""
import re

import app_ui
import sample_scenes
import home as home_page
import kit
import shell
import ui_art

ROOT = shell.ROOT
SIGNUP = "https://app.tryclaritia.com/signup"
DEMO = "mailto:hello@tryclaritia.com?subject=Claritia%20demo"

ICONS = """<svg width="0" height="0" style="position:absolute" aria-hidden="true">
  <symbol id="sp-mail" viewBox="0 0 24 24"><rect x="3.5" y="5.5" width="17" height="13" rx="2.5"/><path d="M4 7l8 6 8-6"/></symbol>
  <symbol id="sp-social" viewBox="0 0 24 24"><circle cx="6.5" cy="12" r="2.5"/><circle cx="17.5" cy="6" r="2.5"/><circle cx="17.5" cy="18" r="2.5"/><path d="M8.7 10.8l6.6-3.6M8.7 13.2l6.6 3.6"/></symbol>
  <symbol id="sp-flag" viewBox="0 0 24 24"><path d="M5 21V4M5 4h11l-2 4 2 4H5"/></symbol>
  <symbol id="sp-form" viewBox="0 0 24 24"><rect x="5" y="3" width="14" height="18" rx="2.5"/><path d="M8.5 8h7M8.5 12h7M8.5 16h4"/></symbol>
  <symbol id="sp-page" viewBox="0 0 24 24"><rect x="3" y="4" width="18" height="16" rx="2.5"/><path d="M3 8.5h18M8 8.5V20"/></symbol>
  <symbol id="sp-chart" viewBox="0 0 24 24"><path d="M5 19v-7M12 19V5M19 19v-9M3.5 19.5h17"/></symbol>
  <symbol id="sp-spark" viewBox="0 0 24 24"><path d="M12 3c.6 4.6 2.4 6.4 7 7-4.6.6-6.4 2.4-7 7-.6-4.6-2.4-6.4-7-7 4.6-.6 6.4-2.4 7-7z"/></symbol>
  <symbol id="sp-home" viewBox="0 0 24 24"><path d="M4 10.5L12 4l8 6.5V19a1 1 0 0 1-1 1h-4.5v-5.5h-5V20H5a1 1 0 0 1-1-1z"/></symbol>
  <symbol id="sp-users" viewBox="0 0 24 24"><circle cx="9" cy="8.5" r="3"/><path d="M3.5 19a5.5 5.5 0 0 1 11 0M16 5.8a3 3 0 0 1 0 5.4M18 14a5.5 5.5 0 0 1 2.5 5"/></symbol>
  <symbol id="sp-cal" viewBox="0 0 24 24"><rect x="3.5" y="5" width="17" height="15" rx="2.5"/><path d="M3.5 10h17M8 3v4M16 3v4"/></symbol>
  <symbol id="sp-gear" viewBox="0 0 24 24"><circle cx="12" cy="12" r="3"/><path d="M12 3v2.5M12 18.5V21M3 12h2.5M18.5 12H21M5.6 5.6l1.8 1.8M16.6 16.6l1.8 1.8M5.6 18.4l1.8-1.8M16.6 7.4l1.8-1.8"/></symbol>
  <symbol id="sp-check" viewBox="0 0 24 24"><circle cx="12" cy="12" r="8.5"/><path d="M8.5 12.2l2.4 2.4 4.6-5"/></symbol>
  <symbol id="sp-arrow" viewBox="0 0 24 24"><path d="M3 12h17M14 6l6 6-6 6"/></symbol>
  <symbol id="sp-up" viewBox="0 0 24 24"><path d="M12 19V5M6 11l6-6 6 6"/></symbol>
  <symbol id="sp-in" viewBox="0 0 24 24"><rect x="3.5" y="3.5" width="17" height="17" rx="3"/><path d="M8 10.5V16M8 7.5v.5M12 16v-5.5M12 13c0-1.7 1-2.7 2.3-2.7S16.5 11 16.5 13v3"/></symbol>
  <symbol id="sp-ig" viewBox="0 0 24 24"><rect x="3.5" y="3.5" width="17" height="17" rx="5"/><circle cx="12" cy="12" r="3.8"/><path d="M17 7v.01"/></symbol>
  <symbol id="sp-x" viewBox="0 0 24 24"><path d="M4.5 4.5l15 15M19.5 4.5l-15 15"/></symbol>
  <symbol id="sp-lock" viewBox="0 0 24 24"><rect x="5" y="10.5" width="14" height="10" rx="2.5"/><path d="M8.5 10.5V8a3.5 3.5 0 0 1 7 0v2.5"/></symbol>
  <symbol id="sp-search" viewBox="0 0 24 24"><circle cx="11" cy="11" r="6.5"/><path d="M16 16l4 4"/></symbol>
  <symbol id="sp-plus" viewBox="0 0 24 24"><path d="M12 5v14M5 12h14"/></symbol>
  <symbol id="sp-chev" viewBox="0 0 24 24"><path d="M9 6l6 6-6 6"/></symbol>
  <symbol id="sp-grid" viewBox="0 0 24 24"><rect x="4" y="4" width="7" height="7" rx="1.5"/><rect x="13" y="4" width="7" height="7" rx="1.5"/><rect x="4" y="13" width="7" height="7" rx="1.5"/><rect x="13" y="13" width="7" height="7" rx="1.5"/></symbol>
  <symbol id="sp-flow" viewBox="0 0 24 24"><circle cx="6" cy="6" r="2.5"/><circle cx="18" cy="18" r="2.5"/><path d="M8.5 6H14a3 3 0 0 1 3 3v6.5"/></symbol>
  <symbol id="sp-star" viewBox="0 0 24 24"><path d="M12 4l2.4 5 5.4.6-4 3.7 1.1 5.3L12 16l-4.9 2.6 1.1-5.3-4-3.7 5.4-.6z"/></symbol>
  <symbol id="sp-pen" viewBox="0 0 24 24"><path d="M4 20l4-1 11-11-3-3L5 16zM14 6l3 3"/></symbol>
  <symbol id="sp-bell" viewBox="0 0 24 24"><path d="M6 16V11a6 6 0 0 1 12 0v5l1.5 2h-15zM10 20h4"/></symbol>
  <symbol id="sp-globe" viewBox="0 0 24 24"><circle cx="12" cy="12" r="8.5"/><path d="M3.5 12h17M12 3.5c2.4 2.5 3.5 5.3 3.5 8.5s-1.1 6-3.5 8.5c-2.4-2.5-3.5-5.3-3.5-8.5s1.1-6 3.5-8.5z"/></symbol>
  <symbol id="sp-like" viewBox="0 0 24 24"><path d="M7 11v9H4v-9zM7 11l4-7c1.5 0 2.5 1 2.2 2.6L12.6 10H19a1.5 1.5 0 0 1 1.5 1.8l-1.4 6.6A2 2 0 0 1 17.1 20H7"/></symbol>
  <symbol id="sp-chat" viewBox="0 0 24 24"><path d="M4 6a2 2 0 0 1 2-2h12a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2h-7l-5 4v-4H6a2 2 0 0 1-2-2z"/></symbol>
  <symbol id="sp-repost" viewBox="0 0 24 24"><path d="M5 10V8a2 2 0 0 1 2-2h11M15 3l3 3-3 3M19 14v2a2 2 0 0 1-2 2H6M9 21l-3-3 3-3"/></symbol>
  <symbol id="sp-send" viewBox="0 0 24 24"><path d="M21 3L10 14M21 3l-7 18-4-7-7-4z"/></symbol>
  <symbol id="sp-heart" viewBox="0 0 24 24"><path d="M12 20s-7.5-4.6-7.5-10A4.3 4.3 0 0 1 12 7.2 4.3 4.3 0 0 1 19.5 10c0 5.4-7.5 10-7.5 10z"/></symbol>
  <symbol id="sp-save" viewBox="0 0 24 24"><path d="M6 4h12v17l-6-4.5L6 21z"/></symbol>
  <symbol id="sp-bolt" viewBox="0 0 24 24"><path d="M13 3L5 14h6l-1 7 8-11h-6z"/></symbol>
  <symbol id="sp-list" viewBox="0 0 24 24"><path d="M9 6h11M9 12h11M9 18h11M4.5 6h.01M4.5 12h.01M4.5 18h.01"/></symbol>
  <symbol id="sp-link" viewBox="0 0 24 24"><path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/></symbol>
  <symbol id="sp-shield" viewBox="0 0 24 24"><path d="M12 3l7 3v5c0 4.5-3 8.2-7 10-4-1.8-7-5.5-7-10V6z"/><path d="M9 12l2 2 4-4"/></symbol>
  <symbol id="sp-layers" viewBox="0 0 24 24"><path d="M12 4l8.5 4.5L12 13 3.5 8.5zM3.5 12.5L12 17l8.5-4.5M3.5 16.5L12 21l8.5-4.5"/></symbol>
  <symbol id="sp-down" viewBox="0 0 24 24"><path d="M6 9l6 6 6-6"/></symbol>
  <symbol id="sp-out" viewBox="0 0 24 24"><path d="M7 17L17 7M9 7h8v8"/></symbol>
</svg>"""

def i(name: str, cls: str = "i") -> str:
    return f'<svg class="{cls}" aria-hidden="true"><use href="#sp-{name}"/></svg>'


def lg(name: str, ext: str = "svg", cls: str = "sp-lg") -> str:
    return f'<img class="{cls}" src="/assets/logos/{name}.{ext}" alt="" width="18" height="18" loading="lazy">'


CLAUDE = lg("claude")
GPT = lg("openai")
CURSOR = lg("cursor")
IG = lg("instagram")
XL = lg("x")


# ---------- Hero ----------
# Hero words that take turns after "for": an adjective and an audience
ADJ = "|".join(["Modern", "AI-native", "Future-proof", "Fast-moving", "Ambitious", "Visionary", "Emerging", "Market-leading", "Disruptive"])
WHO = "|".join(["Brands", "Founders", "Marketers", "Social Teams", "Email Marketers", "Content Teams", "Builders"])


def hero() -> str:
    return f"""<section class="sp-hero" aria-labelledby="hero-h">
<div class="sp-frame">
<a class="sp-pill" href="#mcp"><span class="sp-pill__tag">MCP</span><span class="sp-pill__long">Use Claritia from Claude, ChatGPT and Cursor</span><span class="sp-pill__short">Works in Claude and ChatGPT</span>{i("arrow")}</a>
<h1 class="sp-h1" id="hero-h">The Agentic Marketing Platform for <span class="sp-green sp-rot"><span class="sp-rot__w" data-words="{ADJ}">Modern</span> <span class="sp-rot__w" data-words="{WHO}">Brands</span></span></h1>
<p class="sp-lead">One platform for all Email, Social, Forms and Campaigns.</p>
<p class="sp-cta"><a class="btn btn--primary btn--lg" href="{SIGNUP}">Start free trial{i("arrow")}</a><a class="btn btn--outline btn--lg" href="#demo">Watch the demo</a>{kit.own_ai(label=kit.USE_OWN)}</p>
{sample_scenes.hero()}
</div>
</section>"""


# ---------- The Claritia difference ----------
def diff() -> str:
    old = "".join(f'<span class="sp-to">{lg_} {n}</span>' for lg_, n in [(CLAUDE, "Claude"), (GPT, "ChatGPT"), (CURSOR, "Cursor")])
    new = "".join(f'<span class="sp-to">{lg_} {n}</span>' for lg_, n in [
        (CLAUDE, "Claude"), (GPT, "ChatGPT"), (CURSOR, "Cursor"), (lg("slack"), "Slack"), (lg("hubspot"), "HubSpot"), (i("link", "sp-lg sp-lg--i"), "API")])
    return f"""<section class="sp-sec" aria-labelledby="diff-h">
<div class="sp-frame sp-split">
<div class="sp-split__t">
<h2 class="sp-h2" id="diff-h">How Claritia <span class="sp-tone">is different</span></h2>
<p class="sp-lead">Most teams use one tool for email, another for social posts and a third for forms. Each tool keeps its own data, and your AI tools can't read it. Claritia keeps your contacts, brand voice and results in one account, and your AI tools can read them.</p>
</div>
<div class="sp-diff">
<div class="sp-diffbox sp-diffbox--old">
<p class="sp-diffbox__l">Separate tools</p>
<div class="sp-diffrow">
<div class="sp-diffsrc">{i("lock")}<b>Five tools</b><span>Each one keeps its own data</span></div>
<svg class="sp-wires sp-wires--3" viewBox="0 0 120 120" preserveAspectRatio="none" aria-hidden="true"><path d="M0 60 C60 60 60 16 120 16"/><path d="M0 60 H120"/><path d="M0 60 C60 60 60 104 120 104"/></svg>
<span class="sp-block" aria-hidden="true">{i("x")}</span>
<div class="sp-tos">{old}</div>
</div>
</div>
<div class="sp-diffbox">
<p class="sp-diffbox__l"><svg class="sp-lg" aria-hidden="true"><use href="#mark"/></svg>Claritia</p>
<div class="sp-diffrow">
<div class="sp-diffsrc sp-diffsrc--on">{i("layers")}<b>One place</b><span>Email, social, forms and results in one account</span></div>
<svg class="sp-wires sp-wires--6" viewBox="0 0 120 200" preserveAspectRatio="none" aria-hidden="true"><path d="M0 100 C60 100 60 14 120 14"/><path d="M0 100 C60 100 60 51 120 51"/><path d="M0 100 C60 100 60 88 120 88"/><path d="M0 100 C60 100 60 124 120 124"/><path d="M0 100 C60 100 60 160 120 160"/><path d="M0 100 C60 100 60 196 120 196"/></svg>
<div class="sp-tos">{new}</div>
</div>
</div>
</div>
</div>
</section>"""


# ---------- Work from your AI, then the tour that changes as you scroll ----------
AGENTS = [("claude", "Claude"), ("openai", "ChatGPT"), ("gemini", "Gemini"), ("cursor", "Cursor"), ("claudecode", "Claude Code"), ("mistral", "Mistral"), ("deepseek", "DeepSeek"), ("perplexity", "Perplexity")]


def word(name: str, label: str) -> str:
    return f'<span class="sp-word"><img src="/assets/logos/{name}.svg" alt="" width="40" height="40">{label}</span>'


def mcp() -> str:
    return f"""<section class="sp-sec sp-agents" id="mcp" aria-labelledby="mcp-h">
<div class="sp-frame">
<h2 class="sp-hx" id="mcp-h">Run it in Claritia, or connect {word("claude", "Claude,")} {word("openai", "ChatGPT")} or any agent.</h2>
<p class="sp-lead sp-lead--xl">Claritia has an API and an MCP server, so Claude, ChatGPT, Gemini, Cursor or any other agent can build your forms, write your emails and read your results.</p>
<p class="sp-cta sp-cta--left"><a class="btn btn--outline btn--lg" href="/platform/mcp/">Connect your agent{i("arrow")}</a></p>
</div>
{feats()}
</section>"""


# ---------- Every integration, moving ----------
def strip() -> str:
    import integrations as ix
    tools = [(ix.TOOLS[k]["logo"], ix.TOOLS[k]["name"], f"/integrations/{k}") for k in ix.ORDER]
    extra = [("linkedin.svg", "LinkedIn", None), ("instagram.svg", "Instagram", None), ("x.svg", "X", None), ("facebook.svg", "Facebook", None)]
    extra += [(f"{n}.svg", label, "/platform/mcp/") for n, label in AGENTS]
    every = extra + tools
    rows = 4
    size = -(-len(every) // rows)
    def row(items, cls):
        chips = "".join((f'<a class="sp-chip2" href="{h}" title="{n}">' if h else f'<span class="sp-chip2" title="{n}">') + f'<img src="/assets/logos/{l}" alt="{n}" width="30" height="30" loading="lazy">' + ("</a>" if h else "</span>") for l, n, h in items)
        return f'<div class="sp-marq {cls}"><div class="sp-marq__t">{chips}</div><div class="sp-marq__t" aria-hidden="true">{chips}</div></div>'
    return f"""<section class="sp-stack" aria-labelledby="stack-h">
<div class="sp-frame"><h2 class="sp-h2 sp-stack__h" id="stack-h">Works with <span class="sp-tone">the tools you already use</span></h2></div>
{row(every[:size], "")}
{row(every[size:size * 2], "sp-marq--rev")}
{row(every[size * 2:size * 3], "")}
{row(every[size * 3:], "sp-marq--rev")}
<p class="sp-cta"><a class="btn btn--outline" href="/integrations/">See all integrations{i("arrow")}</a></p>
</section>"""


# ---------- The feature cards that stack as you scroll ----------
# Where each window sits in the app: the sidebar item, its icon, its color and the page it's under
AREAS = {
    "identity": ("radar", "rose", "Identity"), "campaigns": ("megaphone", "pink", "Campaigns"), "social": ("message", "sky", "Social"),
    "forms": ("form", "sage", "Forms"), "emails": ("mail", "amber", "Workflows"), "chat": ("chat", "lilac", "Chats"),
}
RAIL = [("chat", "chat", "lilac")] + [(key, icon, hue) for key, _name, icon, hue, _more in app_ui.NAV]


def win(crumb: str, ask: str, tools: int, say: str, body: str, area: str = "chat", by: str = "tia") -> str:
    """The app with its sidebar folded: the page's header, your message, the reply with what was made, and the box. `by` is who
    answers: Tia, or "claude" when the page is about your own AI using Claritia."""
    icon, hue, under = AREAS[area]
    crumbs = "" if area == "chat" else f'<span class="au-head__c">{under} /</span>'
    face = app_ui.tia(30, "happy") if by == "tia" else f'<img src="/assets/logos/{by}.svg" alt="" width="26" height="26" loading="lazy">'
    rail = "".join(f'<span class="sp-win__n{" is-on" if key == area else ""}">{app_ui.tile(ic, h)}</span>' for key, ic, h in RAIL)
    return f"""<div class="sp-shot"><div class="sp-win">
<div class="sp-win__rail" aria-hidden="true"><span class="sp-win__mark"><svg><use href="#mark"/></svg></span>{rail}<img src="/assets/demo/men-32.jpg" alt="" width="24" height="24" loading="lazy"></div>
<div class="sp-win__main">
<div class="au-head">{app_ui.tile(icon, hue, "au-tile--lg")}{crumbs}<b>{crumb}</b><span class="au-gap"></span>{app_ui.ic("star")}{app_ui.ic("dots")}</div>
<div class="sp-win__body">
<p class="sp-ask">{ask}</p>
<div class="sp-tia">{face}<div><p class="sp-used">{app_ui.ic("box")}Used {tools} tools</p>
<p class="sp-says">{say}</p></div></div>
{body}
</div>
{app_ui.composer("", "")}</div>
</div></div>"""


def table(head: list[str], rows: list[list[str]], cls: str = "") -> str:
    h = "".join(f"<th>{x}</th>" for x in head)
    r = "".join("<tr>" + "".join(f"<td>{x}</td>" for x in row) + "</tr>" for row in rows)
    return f'<table class="sp-tbl {cls}"><thead><tr>{h}</tr></thead><tbody>{r}</tbody></table>'


def tag(text: str, tone: str = "g") -> str:
    return f'<span class="sp-tag sp-tag--{tone}">{text}</span>'


def bar(pct: int) -> str:
    return f'<span class="sp-meter"><i style="width:{pct}%"></i></span>'


BRAND_BODY = f"""<div class="sp-brand">
<div class="sp-card"><p class="sp-card__l">Voice and colors</p>
<p class="sp-sw"><i style="background:var(--green-strong)"></i>Acme Green<span>#0A7A52</span></p>
<p class="sp-sw"><i style="background:var(--ink)"></i>Night<span>#0F0F0F</span></p>
<p class="sp-sw"><i style="background:var(--tag-orange)"></i>Sand<span>#FFE9CC</span></p>
<p class="sp-voice"><b>We say</b> short sentences and real numbers.<br><b>We avoid</b> hype and long words.</p></div>
<div class="sp-card"><p class="sp-card__l">Who reads you</p>
<p class="sp-who">{i("users")}Marketing leads at SaaS teams</p><p class="sp-who">{i("users")}Founders who run their own marketing</p>
<p class="sp-card__l sp-card__l--2">What they ask</p>
<p class="sp-q">{i("search")}How often should we send?</p><p class="sp-q">{i("search")}What should we post on LinkedIn?</p></div>
</div>"""

CAMP_BODY = table(["Piece", "Channel", "Goes out", ""], [
    [f'{i("page")}The State of Email 2027', "Blog", "Jan 11", tag("Draft", "gr")],
    [f'{i("mail")}The report is here', "Email", "Jan 11", tag("Draft", "gr")],
    [f'{lg("linkedin")}3 findings that surprised us', "LinkedIn", "Jan 12", tag("Ready", "p")],
    [f'{XL}Where budgets are going', "X", "Jan 12", tag("Ready", "p")],
    [f'{IG}What top teams do', "Instagram", "Jan 13", tag("Ready", "p")],
]) + f'<p class="sp-acts"><span class="sp-act sp-act--on">Approve all 5</span><span class="sp-act">Open the campaign</span></p>'

def node(ic: str, kind: str, line: str, hue: str, cls: str = "") -> str:
    """A step in the workflow editor, as the app draws it: a round icon, what it does, then its detail."""
    return f'<div class="sp-fn {cls}"><span class="sp-fn__i sp-fn__i--{hue}">{app_ui.ic(ic)}</span><span class="sp-fn__t"><b>{kind}</b><em>{line}</em></span></div>'


FL = '<i class="sp-fl"></i>'

MAIL_BODY = f"""<div class="sp-flow">
{node("bolt", "Form submitted", "Report download", "sage", "sp-fn--g")}{FL}
{node("mail", "Send email", "&ldquo;Here is your report&rdquo;", "sage")}{FL}
{node("clock", "Delay", "2 days, then at 9:00 AM", "orange")}{FL}
{node("branch", "If/else branch", "If they opened the first email", "lilac")}{FL}
<div class="sp-fb">
<div><em class="sp-fb__l">Yes</em>{node("mail", "Send email", "&ldquo;3 findings you may have missed&rdquo;", "sage")}</div>
<div><em class="sp-fb__l">No</em>{node("mail", "Send email", "&ldquo;Your report is waiting&rdquo;", "sage")}</div>
</div>
</div>
<p class="sp-acts"><span class="sp-act sp-act--on">Approve and start</span><span class="sp-act">Edit a step</span></p>"""


# The picture on each post in the tour's week, in the colors of the home page demo (sample-demo.css)
POST_ART = {
    "a": ('blog', '<b class="k-art__big">The report<br>is live</b><span class="k-art__tiles"></span>'),
    "b": ('li', '<b class="k-art__num">72%</b><span class="k-art__cap">read on a phone</span>'),
    "c": ('ig', '<b class="k-art__big">What top<br>teams do</b>'),
    "d": ('x', '<b class="k-art__num">2x</b><span class="k-art__cap">more for email</span>'),
    "e": ('mail', '<b class="k-art__num">60</b><span class="k-art__cap">seconds</span>'),
}


def post(net: str, label: str, title: str, when: str, tone: str) -> str:
    color, art = POST_ART[tone]
    return f'<div class="sp-pc"><span class="sp-pc__img k-art k-art--{color}" aria-hidden="true">{art}</span><p class="sp-pc__t">{net}<b>{label}</b></p><p class="sp-pc__x">{title}</p><p class="sp-pc__w">{when}</p></div>'


SOCIAL_BODY = f"""<div class="sp-cal">
<div><p class="sp-cal__d">Mon</p>{post(XL, "X", "The report is live", "8:15", "a")}</div>
<div><p class="sp-cal__d">Tue</p>{post(lg("linkedin"), "LinkedIn", "3 findings that surprised us", "9:00", "b")}</div>
<div><p class="sp-cal__d">Wed</p>{post(IG, "Instagram", "What top teams do", "12:30", "c")}</div>
<div><p class="sp-cal__d">Thu</p>{post(XL, "X", "Where budgets are going", "8:15", "d")}</div>
<div><p class="sp-cal__d">Fri</p>{post(lg("facebook"), "Facebook", "The report in 60 seconds", "11:00", "e")}</div>
</div>
<p class="sp-acts"><span class="sp-act sp-act--on">Schedule all 5</span><span class="sp-act">Move Friday to 9:00</span></p>"""

FORM_BODY = f"""<div class="sp-collect">
<div class="sp-card sp-formx"><p class="sp-card__l">Your form</p>
<p class="sp-formx__h">Get the State of Email report</p>
<span class="sp-formx__f">Name</span><span class="sp-formx__f">Work email</span>
<span class="sp-formx__b">Send me the report</span>
<p class="sp-formx__code">&lt;script src="claritia.js"&gt;</p></div>
<div class="sp-card"><p class="sp-card__l">New leads</p>
<p class="sp-lead2"><img class="sp-av" src="/assets/demo/women-26.jpg" alt="" width="22" height="22" loading="lazy"><span><b>Jamie Lee</b><small>Northwind, from LinkedIn</small></span>{lg("hubspot")}{lg("slack")}</p>
<p class="sp-lead2"><img class="sp-av" src="/assets/demo/men-46.jpg" alt="" width="22" height="22" loading="lazy"><span><b>Sam Ortiz</b><small>Brightline, from email</small></span>{lg("hubspot")}{lg("slack")}</p>
<p class="sp-lead2"><img class="sp-av" src="/assets/demo/women-44.jpg" alt="" width="22" height="22" loading="lazy"><span><b>Ava Chen</b><small>Fieldnote, from Google</small></span>{lg("hubspot")}{lg("slack")}</p>
<p class="sp-lead2"><img class="sp-av" src="/assets/demo/men-75.jpg" alt="" width="22" height="22" loading="lazy"><span><b>Noah Park</b><small>Tidewell, from X</small></span>{lg("hubspot")}{lg("slack")}</p></div>
</div>
<p class="sp-acts"><span class="sp-act sp-act--on">Send the report to all 4</span></p>"""

RESULT_BODY = f"""<div class="sp-kpis"><p><span>Clicks</span><b>3,900</b></p><p><span>Leads</span><b>186</b></p><p><span>Sales</span><b>$12,400</b></p></div>""" + table(["Piece", "Clicks", "Leads", ""], [
    [f'{lg("linkedin")}LinkedIn post', "1,420", "71", bar(92)],
    [f'{i("mail")}Report follow-up email', "1,180", "58", bar(76)],
    [f'{i("search")}Blog post', "890", "35", bar(48)],
    [f'{XL}X post', "410", "22", bar(28)],
]) + '<p class="sp-acts"><span class="sp-act sp-act--on">Add 2 more LinkedIn posts</span><span class="sp-act">See every piece</span></p>'

# word, id, line above the window, crumb, ask, tools, say, body
FEATS = [
    ("Learn", "brand", "Tia reads your website and saves your voice, your colors and your readers.",
     "brand.md", "Learn our brand from acme.com", 4, "I read 38 pages. Here is your voice, your colors and your readers.", BRAND_BODY),
    ("Plan", "campaigns", "Type a goal. Tia lists every piece, gives it a date and writes it in your voice.",
     "State of Email 2027", "Plan the launch of our State of Email report.", 6, "Here is the plan: 5 pieces over 3 days. 3 are ready, 2 need a look.", CAMP_BODY),
    ("Attract", "social", "One idea becomes a post for each network, set for the hour your followers are most active.",
     "Calendar", "Turn the report into posts for this week.", 3, "I wrote 5 posts and set them at your best hours. Friday is close, not best.", SOCIAL_BODY),
    ("Collect", "forms", "Describe a form in one sentence. Each new lead goes to your CRM and your team.",
     "Report download", "Who downloaded the report today?", 2, "4 new leads today. All 4 are in HubSpot and the team saw them in Slack.", FORM_BODY),
    ("Nurture", "workflows", "Each lead gets the right follow-up email, on its own, based on what they open.",
     "Report follow-up", "Plan a follow-up for people who download the report.", 4, "Here is a workflow: 3 emails over 2 days. It splits on who opened the first one.", MAIL_BODY),
    ("Measure", "results", "See which piece brought in each lead and sale, then plan next week from it.",
     "Results", "How did the launch do?", 5, "LinkedIn brought the most leads. I suggest 2 more posts there next week.", RESULT_BODY),
]


# The icon beside each word in the tour, by step id
STEP_ICONS = {"brand": "globe", "campaigns": "flag", "social": "social", "forms": "form", "workflows": "flow", "results": "chart"}

STEP_AREAS = {"brand": "identity", "campaigns": "campaigns", "social": "social", "forms": "forms", "workflows": "emails", "results": "campaigns"}


def feats() -> str:
    steps = []
    for n, (word_, sid, line, crumb, ask, tools, say, body) in enumerate(FEATS):
        icon = STEP_ICONS[sid]
        steps.append(f"""<li class="sp-step{" is-on" if n == 0 else ""}" id="{sid}" data-step="{n}">
<button type="button" class="sp-step__h"><span class="sp-step__ic">{i(icon)}</span><span class="sp-step__w">{word_}</span></button>
<div class="sp-step__more"><div><p class="sp-step__line">{line}</p></div></div>
<div class="sp-step__pane">{win(crumb, ask, tools, say, body, STEP_AREAS[sid])}</div>
</li>""")
    return f"""<div class="sp-frame sp-tour" style="--steps:{len(FEATS)}">
<div class="sp-tour__stick"><span class="sp-tour__rail" aria-hidden="true"><i></i></span><ol class="sp-tour__list">{"".join(steps)}</ol></div>
</div>"""


# ---------- One workspace: a drawing of the app in each card (tools/ui_art.py) ----------
WORKSPACE = [
    ("cal", "wide", "Every channel", "on one calendar", "See each email, post and form by the day it goes out. Drag a piece to a new day to move it."),
    ("team", "", "Your whole team", "in one place", "Comment on any piece, hand out tasks and see who is on what. Every plan has unlimited teammates."),
    ("flow", "", "Emails that", "follow up for you", "Welcome and follow-up emails go out on their own after a signup, a form or an order."),
    ("siteform", "", "Forms on", "any site", "Add forms and landing pages to WordPress, Webflow, Framer or Shopify with one line."),
    ("leads", "", "Leads go straight", "to your tools", "Each new lead lands in HubSpot, Salesforce and Slack a few seconds after the form is sent."),
    ("brand", "", "Everything", "in your brand", "Claritia reads your website and writes every piece in your voice, colors and fonts."),
    ("results", "wide", "See what brought in", "each sale", "Visits, leads and sales for every email and post, side by side, so you know what to do more of."),
]


def bento() -> str:
    cards = "".join(f'<div class="sp-box sp-ws{" sp-box--wide" if w else ""}">{ui_art.ART[k]()}<h3>{a} <span class="sp-tone">{b}</span></h3><p>{t}</p></div>'
                    for k, w, a, b, t in WORKSPACE)
    return f"""<section class="sp-sec" aria-labelledby="all-h">
<div class="sp-frame">
<div class="sp-head">
<h2 class="sp-h2" id="all-h">One workspace <span class="sp-tone">to rule it all</span></h2>
<p class="sp-lead">Campaigns, email, social posts, forms and results, in one place your whole team can use.</p>
<p class="sp-cta"><a class="btn btn--outline btn--lg" href="{DEMO}">Book a demo</a><a class="btn btn--primary btn--lg" href="{SIGNUP}">Start free trial{i("arrow")}</a></p>
</div>
<div class="sp-bento">{cards}</div>
</div>
</section>"""


# ---------- Pricing (from /pricing) ----------
PLANS = [
    ("Free trial", "Try all of Claritia for 30 days", 0, 0, ["1,000 emails in the 30 days", "100 AI credits", "250 form submissions", "3 social accounts", "Unlimited teammates"], False),
    ("Growth", "For small teams that send each week", 49, 39, ["10,000 emails/month", "1,000 AI credits/month", "2,000 form submissions/month", "5 social accounts", "Unlimited teammates"], False),
    ("Pro", "For teams that send to bigger lists", 149, 119, ["50,000 emails/month", "5,000 AI credits/month", "10,000 form submissions/month", "15 social accounts", "Unlimited teammates"], True),
    ("Scale", "For teams with large lists", 399, 319, ["200,000 emails/month", "15,000 AI credits/month", "Unlimited form submissions", "50 social accounts", "Unlimited teammates"], False),
]

# What each plan adds on top of the one before it (tools/pricing.py has every feature).
PLAN_PLUS = [
    ("What you get", ["Forms, social posts, email and landing pages", "Claritia AI writes in your brand", "1,000 form templates", "Connect HubSpot, Slack and your other tools", "Use it from Claude or ChatGPT"]),
    ("Everything in the trial, plus", ["Your brand on every form", "No Claritia badge on forms", "Redirect people after a form", "Take payments and e-signatures"]),
    ("Everything in Growth, plus", ["Emails from your own domain", "Your own link tracking domain", "Inbox health report", "Save half-finished answers"]),
    ("Everything in Pro, plus", ["Your own domain for forms", "Salesforce two-way sync", "Chat help"]),
]


PLAN_ICONS = [("Forms, social", "layers"), ("Claude", "link"), ("payment", "heart"), ("Alerts", "bell"), ("CRM and Slack", "flow"), ("drop off", "chart"), ("half-finished", "list"), ("templates", "grid"), ("email", "mail"), ("AI", "spark"), ("form submission", "form"), ("social account", "social"), ("teammate", "users"),
              ("account manager", "users"), ("API", "link"), ("badge", "shield"), ("CRM", "link"), ("Slack", "chat"), ("Chat help", "chat"),
              ("Signature", "pen"), ("brand", "pen"), ("domain", "globe"), ("Inbox health", "chart"), ("Drop-off", "chart"), ("Route", "flow"),
              ("Partial", "list"), ("Salesforce", "repost")]


def plan_icon(line: str) -> str:
    """The icon beside a plan line, by what the line is about (also used by tools/pricing.py)."""
    return next((icon for word, icon in PLAN_ICONS if re.search(rf"\b{re.escape(word)}", line, 0 if word == "AI" else re.I)), "check")


def pricing() -> str:
    cards = "".join(f"""<div class="sp-plan{" sp-plan--top" if top else ""}">
{'<span class="sp-plan__top">Most picked</span>' if top else ""}<h3>{name}</h3><p class="sp-plan__for">{who}</p>
<p class="sp-plan__price"><b data-m="${m}" data-y="${y}">${m}</b><span>{"/month" if m else "for 30 days"}</span></p>
<a class="btn {"btn--primary" if top else "btn--outline"} sp-plan__go" href="{SIGNUP}">Start free trial</a>
<ul>{"".join(f'<li><span class="sp-plan__ic sp-plan__ic--{plan_icon(x)}">{i(plan_icon(x))}</span>{x}</li>' for x in lines)}</ul>
<p class="sp-plan__plus">{plus[0]}</p>
<ul class="sp-plan__more">{"".join(f'<li>{i("check")}{x}</li>' for x in plus[1])}</ul>
</div>""" for (name, who, m, y, lines, top), plus in zip(PLANS, PLAN_PLUS))
    return f"""<section class="sp-sec sp-sec--bg" id="pricing" aria-labelledby="price-h">
<div class="sp-frame">
<div class="sp-head sp-head--c">
<h2 class="sp-h2" id="price-h">Pricing</h2>
<p class="sp-lead">Every plan has forms, social posts, email and AI, with unlimited teammates. Pick a plan by how many emails you send.</p>
<div class="sp-switch" role="group" aria-label="Billing"><button type="button" class="is-on" data-bill="m" aria-pressed="true">Monthly</button><button type="button" data-bill="y" aria-pressed="false">Yearly <em>Save 20%</em></button></div>
</div>
<div class="sp-plans">{cards}</div>
<div class="sp-planx">
<p><b>Enterprise</b> Custom email volume, custom social accounts and a named account manager. <a href="{DEMO}">Book a demo</a></p>
<p><b>Extra email packs</b> On any paid plan: +10,000 emails for $10/month, +50,000 for $40/month or +100,000 for $70/month.</p>
</div>
<p class="sp-more"><a href="/pricing/">Compare every feature, plan by plan{i("arrow")}</a></p>
</div>
</section>"""


# ---------- Blog ----------
POSTS = [
    ("sales-follow-up-email", "9 Sales Follow-Up Email Templates for Inbound Leads", "Copy 9 follow-up emails for inbound leads, from a demo request with no booking to the email after a sales call, with timing for each."),
    ("lead-capture-form-examples", "10 Lead Capture Form Examples and Fields to Include", "See 10 lead capture forms, from demo requests to quotes and webinars, with the fields each form should ask and the best next step."),
    ("what-is-lead-scoring", "What Is Lead Scoring? Models, Examples and How It Works", "Learn how fit and interest scores work, copy a simple point model, and see how each score decides routing and follow-up."),
    ("multi-step-form", "What Is a Multi-Step Form? How It Works and 6 Examples", "Learn when a multi-step form beats a single page, how to split questions into steps, and how to use progress bars and skips."),
]


def blog() -> str:
    cards = "".join(f'<a class="sp-post" href="/blog/{s}/"><h3>{t}</h3><p>{d}</p><p class="sp-post__by"><span class="sp-av">C</span>Claritia team<span>November 19, 2026</span></p></a>' for s, t, d in POSTS)
    return f"""<section class="sp-sec" aria-labelledby="blog-h">
<div class="sp-frame">
<div class="sp-head sp-head--row"><h2 class="sp-h2" id="blog-h">From the blog</h2><a class="btn btn--outline" href="/blog/">All articles{i("arrow")}</a></div>
<div class="sp-posts">{cards}</div>
</div>
</section>"""


# ---------- Questions ----------
FAQ = [
    ("How is Claritia priced?", "By how many emails you send each month. Growth is $49 a month, or $39 when you pay yearly. Forms, social and unlimited teammates come with every plan. Need more emails? Add a pack from $10 a month."),
    ("Which channels can it post to?", "Email, LinkedIn, Instagram, X and Facebook. Forms and landing pages go on your own site."),
    ("How does Claritia learn my brand?", "Add your website. Claritia reads it and writes down your voice, your colors and who reads you. You can change any of it."),
    ("Can my whole team use it?", "Yes. Every plan has unlimited teammates, so marketing, sales and your agency can work in one place."),
    ("Can I use it from Claude or ChatGPT?", "Yes. Add Claritia as a connector in Claude, ChatGPT or Cursor and use it from the chat you already have open."),
    ("Is there a free trial?", "Yes. Try all of Claritia free for 30 days, with no card. When the trial ends, your forms keep saving every answer until you pick a plan."),
]


def faq() -> str:
    items = "".join(f"""<div class="sp-faq__i"><h3><button type="button" class="sp-faq__q" aria-expanded="false">{q}{i("down")}</button></h3><p class="sp-faq__a">{a}</p></div>""" for q, a in FAQ)
    return f"""<section class="sp-sec sp-sec--bg" id="faq" aria-labelledby="faq-h">
<div class="sp-frame sp-faq">
<div><h2 class="sp-h2" id="faq-h">Still have questions?</h2><p class="sp-lead">We are happy to walk you through it. Book a call and we will show you Claritia on your own brand.</p><p class="sp-cta sp-cta--left"><a class="btn btn--outline" href="{DEMO}">Book a call</a></p></div>
<div class="sp-faq__list">{items}</div>
</div>
</section>"""


def about() -> str:
    """What Claritia is and how it uses Google, in plain words. Google's app review reads this page for both, so keep it
    in step with the "Google user data" table in tools/legal.py."""
    rows = [
        ("Who it's for", "Marketing teams and small businesses that send emails, post on social media and collect leads with forms."),
        ("What you do in it", "Build forms, write and send emails, plan social posts, set up follow-up workflows and see the results. Tia, our AI assistant, writes the drafts and your team approves them."),
        ("How it uses Google", "You can sign in with Google. If you choose to, you can also send email from your Gmail address, save form answers to Google Sheets, Docs or Drive, import a Google Form, and see Google Ads results next to your leads. Claritia uses your Google data only for the features you turn on, and never to train AI."),
        ("What Tia makes", "Words and page layouts for your marketing. Claritia doesn't make AI photos or videos of people, and sexual or intimate images are not allowed on it."),
    ]
    items = "".join(f'<div class="sp-about__i"><h3>{a}</h3><p>{b}</p></div>' for a, b in rows)
    return f"""<section class="sp-sec sp-sec--bg" id="about" aria-labelledby="about-h">
<div class="sp-frame sp-faq">
<div><h2 class="sp-h2" id="about-h">What Claritia does</h2><p class="sp-lead">Claritia is a web app where a marketing team makes its forms, emails and social posts, sends them, and follows up with the leads that come in.</p><p class="sp-about__links"><a href="/privacy#google-user-data">How we handle Google data</a><a href="/terms">Terms</a></p></div>
<div class="sp-faq__list">{items}</div>
</div>
</section>"""


MAIN = f"""{ICONS}{app_ui.SYMBOLS}
<div class="sp">
{hero()}
{about()}
{diff()}
{mcp()}
{strip()}
{bento()}
{pricing()}
{blog()}
{faq()}
{kit.end()}
</div>"""

TITLE = "The Agentic Marketing Platform"
DESC = "One platform for all Email, Social, Forms and Campaigns. Plan, write, post and send every piece from one workspace."
CSS = '<link rel="stylesheet" href="/assets/sample.css?v=23">\n<link rel="stylesheet" href="/assets/ui-art.css?v=9">\n<link rel="stylesheet" href="/assets/sample-demo.css?v=10">\n' + app_ui.CSS
JS = '<script src="/assets/sample.js?v=13" defer></script>\n'

def main() -> None:
    # The home page. index.html also holds the header, phone menu and footer that tools/shell.py copies into every other
    # page, so those parts are kept from the file as it is and only the head, the main and the page script change.
    INDEX = (ROOT / "index.html").read_text()
    top = INDEX[INDEX.index('<a class="skip"'):INDEX.index("<main")]
    foot = INDEX[INDEX.index("</main>") + len("</main>"):INDEX.index('<script src="/assets/site.js')]
    home = (shell.head(TITLE, DESC, "/", CSS) + f"""
<body class="home sp-page">
{top}<main id="main">
{MAIN}
</main>{foot}<script src="/assets/site.js?v={shell.SITE_JS_V}" defer></script>
{JS}</body>
</html>
""")
    (ROOT / "index.html").write_text(home_page.build(home))
    print("wrote index.html")

    # The old preview address sends people to the home page.
    out = ROOT / "sample" / "index.html"
    out.parent.mkdir(exist_ok=True)
    out.write_text("""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Claritia | The Agentic Marketing Platform</title>
<meta name="robots" content="noindex">
<link rel="canonical" href="https://tryclaritia.com/">
<meta http-equiv="refresh" content="0; url=/">
</head>
<body><a href="/">Go to the Claritia home page</a></body>
</html>
""")
    print("wrote", out.relative_to(ROOT))


if __name__ == "__main__":
    main()
