"""Builds /sample: a sample landing page for Claritia, laid out like arrowsterr.com: the hero with the live demo under
it, the difference, work from your AI, a strip of channels, feature cards that stack as you scroll, everything in a
grid, pricing, the blog, questions and a dark end. Claritia's tokens and green. Not linked and not indexed.
Names and numbers in the pictures are samples. Run: python3 tools/sample.py"""
import sample_scenes
import shell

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


CLAUDE = '<svg class="sp-lg" viewBox="0 0 24 24" aria-hidden="true"><path fill="#d97757" d="M12 2.5l1.6 6.2 5.6-3.3-3.3 5.6 6.2 1.6-6.2 1.6 3.3 5.6-5.6-3.3L12 22.5l-1.6-6.2-5.6 3.3 3.3-5.6L1.9 12.4l6.2-1.6-3.3-5.6 5.6 3.3z"/></svg>'
GPT = '<svg class="sp-lg" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="8.5" fill="none" stroke="#111" stroke-width="2"/><path d="M8 12h8M12 8v8" stroke="#111" stroke-width="2"/></svg>'
CURSOR = '<svg class="sp-lg" viewBox="0 0 24 24" aria-hidden="true"><path fill="#111" d="M12 2l9 5v10l-9 5-9-5V7z"/><path fill="#fff" d="M12 5.5l6 3.4-6 3.4-6-3.4z"/></svg>'
IG = '<svg class="sp-lg" viewBox="0 0 24 24" aria-hidden="true"><defs><linearGradient id="sp-igg" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#feda75"/><stop offset=".4" stop-color="#d62976"/><stop offset="1" stop-color="#4f5bd5"/></linearGradient></defs><rect x="2" y="2" width="20" height="20" rx="6" fill="url(#sp-igg)"/><rect x="6.5" y="6.5" width="11" height="11" rx="5.5" fill="none" stroke="#fff" stroke-width="1.8"/><circle cx="17.2" cy="6.8" r="1.1" fill="#fff"/></svg>'
XL = '<svg class="sp-lg" viewBox="0 0 24 24" aria-hidden="true"><rect width="24" height="24" rx="5" fill="#111"/><path d="M6.5 6h3.2l8 12h-3.2zM17.3 6L6.8 18" stroke="#fff" stroke-width="1.6" fill="none"/></svg>'


# ---------- Hero ----------
# Hero words that take turns after "for": an adjective and an audience
ADJ = "|".join(["Modern", "AI-native", "Future-proof", "Fast-moving", "Ambitious", "Visionary", "Emerging", "Market-leading", "Disruptive"])
WHO = "|".join(["Brands", "Founders", "Marketers", "Social Teams", "Email Marketers", "Content Teams", "Builders"])


def hero() -> str:
    return f"""<section class="sp-hero" aria-labelledby="hero-h">
<div class="sp-frame">
<a class="sp-pill" href="#mcp"><span class="sp-pill__tag">MCP</span>Use Claritia from Claude, ChatGPT and Cursor{i("arrow")}</a>
<h1 class="sp-h1" id="hero-h">The Agentic Marketing Platform for <span class="sp-green sp-rot"><span class="sp-rot__w" data-words="{ADJ}">Modern</span> <span class="sp-rot__w" data-words="{WHO}">Brands</span></span></h1>
<p class="sp-lead">One platform for all Email, Social, Forms and Campaigns.</p>
<p class="sp-cta"><a class="btn btn--primary btn--lg" href="{SIGNUP}">Start free{i("arrow")}</a><a class="btn btn--outline btn--lg" href="#demo">Watch the demo</a></p>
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


# ---------- Work from your AI ----------
# The tools the MCP server has today (src/lib/mcpTools.ts in the app repo).
SKILLS = [
    ("create_form", "Build a form"), ("edit_form", "Change a form"), ("get_answers", "Read the answers"),
    ("publish_form", "Publish a form"), ("create_email", "Write an email"), ("send_test", "Send a test"),
    ("schedule_campaign", "Schedule a send"), ("email_results", "Email results"),
]


def mcp() -> str:
    rows = "".join(f'<li{" class=is-on" if n == 3 else ""}><b>{c}</b><span>{d}</span></li>' for n, (c, d) in enumerate(SKILLS))
    apps = "".join(f'<span>{l} {n}</span>' for l, n in [(CLAUDE, "Claude"), (GPT, "ChatGPT"), (CURSOR, "Cursor"), (CLAUDE, "Claude Code")])
    return f"""<section class="sp-sec sp-sec--bg" id="mcp" aria-labelledby="mcp-h">
<div class="sp-frame sp-split sp-split--mid">
<div class="sp-split__t">
<p class="sp-label">MCP</p>
<h2 class="sp-h2" id="mcp-h">Use Claritia from <span class="sp-tone">Claude, ChatGPT or Cursor</span></h2>
<p class="sp-lead">Connect Claritia once. Then ask your AI tool to build a form, read the answers, write an email or check how your emails did. It uses your data from Claritia.</p>
<p class="sp-cta sp-cta--left"><a class="btn btn--primary btn--lg" href="{SIGNUP}">Connect Claritia{i("arrow")}</a></p>
<p class="sp-apps">{apps}</p>
</div>
<div class="sp-chatwin">
<div class="sp-chatwin__top"><span>{CLAUDE} Claude</span><span class="sp-ok">{i("check")}Claritia connected</span></div>
<div class="sp-chatwin__body">
<p class="sp-chatwin__l">Claritia tools <span>Use arrows to pick</span></p>
<ul class="sp-skills">{rows}</ul>
</div>
<div class="sp-chatwin__in"><span>/</span><span class="sp-caret" aria-hidden="true"></span><span class="sp-send">{i("up")}</span></div>
</div>
</div>
</section>"""


# ---------- Logo strip ----------
def strip() -> str:
    items = [(lg("gmail"), "Gmail"), (lg("outlook", "jpg"), "Outlook"), (lg("linkedin"), "LinkedIn"), (IG, "Instagram"),
             (XL, "X"), (lg("meta"), "Facebook"), (lg("hubspot"), "HubSpot"), (lg("salesforce"), "Salesforce")]
    return f"""<section class="sp-strip" aria-label="Where Claritia sends and posts">
<div class="sp-frame"><p>Sends and posts to</p><div class="sp-strip__row">{"".join(f'<span>{l}{n}</span>' for l, n in items)}</div></div>
</section>"""


# ---------- The feature cards that stack as you scroll ----------
def win(crumb: str, ask: str, tools: int, say: str, body: str) -> str:
    return f"""<div class="sp-shot"><div class="sp-win">
<div class="sp-win__rail"><span class="sp-win__mark"><svg aria-hidden="true"><use href="#mark"/></svg></span>{i("spark")}{i("flag")}{i("mail")}{i("social")}</div>
<div class="sp-win__main">
<p class="sp-win__crumb"><span class="sp-av">A</span><b>Acme</b><span>/</span>Tia<span>/</span><b>{crumb}</b></p>
<div class="sp-win__body">
<p class="sp-ask">{ask}</p>
<p class="sp-used">{i("bolt")}Used {tools} tools</p>
<p class="sp-says">{say}</p>
{body}
</div>
</div>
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
    [f'{i("page")}The State of Email 2027', "Blog", "Jan 11", tag("Draft", "o")],
    [f'{i("mail")}The report is here', "Email", "Jan 11", tag("Draft", "o")],
    [f'{lg("linkedin")}3 findings that surprised us', "LinkedIn", "Jan 12", tag("Ready")],
    [f'{XL}Where budgets are going', "X", "Jan 12", tag("Ready")],
    [f'{IG}What top teams do', "Instagram", "Jan 13", tag("Ready")],
]) + f'<p class="sp-acts"><span class="sp-act sp-act--on">Approve all 5</span><span class="sp-act">Open the campaign</span></p>'

MAIL_BODY = table(["Step", "When", "Status"], [
    [f'{i("form")}Fills the report form', "Start", tag("Trigger", "gr")],
    [f'{i("mail")}Here is your report', "Right away", tag("Ready")],
    [f'{i("mail")}3 findings you may have missed', "Day 2, if opened", tag("Ready")],
    [f'{i("mail")}Your report is waiting', "Day 2, if not opened", tag("Ready")],
    [f'{i("mail")}Want a 15-minute walkthrough?', "Day 5", tag("Draft", "o")],
]) + '<p class="sp-acts"><span class="sp-act sp-act--on">Approve and start</span><span class="sp-act">Open the workflow</span></p>'

SOCIAL_BODY = table(["Post", "When", "Best time"], [
    [f'{lg("linkedin")}3 findings that surprised us', "Tue 9:00", tag("Yes")],
    [f'{IG}What top teams do (carousel)', "Wed 12:30", tag("Yes")],
    [f'{XL}Where budgets are going', "Thu 8:15", tag("Yes")],
    [f'{lg("meta")}The report, in 60 seconds', "Fri 11:00", tag("Close", "o")],
]) + '<p class="sp-acts"><span class="sp-act sp-act--on">Schedule all 4</span><span class="sp-act">Move Friday to 9:00</span></p>'

FORM_BODY = table(["Lead", "From", "Sent to"], [
    ["Jamie Lee, Northwind", "LinkedIn post", f'{lg("hubspot")}{lg("slack")}'],
    ["Sam Ortiz, Brightline", "Email", f'{lg("hubspot")}{lg("slack")}'],
    ["Ava Chen, Fieldnote", "Google search", f'{lg("hubspot")}{lg("slack")}'],
    ["Noah Park, Tidewell", "X post", f'{lg("hubspot")}{lg("slack")}'],
]) + '<p class="sp-acts"><span class="sp-act sp-act--on">Send the report to all 4</span></p>'

RESULT_BODY = table(["Piece", "Clicks", "Leads", ""], [
    [f'{lg("linkedin")}LinkedIn post', "1,420", "71", bar(92)],
    [f'{i("mail")}Report follow-up email', "1,180", "58", bar(76)],
    [f'{i("search")}Blog post', "890", "35", bar(48)],
    [f'{XL}X post', "410", "22", bar(28)],
]) + '<p class="sp-acts"><span class="sp-act sp-act--on">Add 2 more LinkedIn posts</span><span class="sp-act">See every piece</span></p>'

FEATS = [
    ("Your brand", "brand", "Claritia learns your brand", "from your website",
     "Enter your website address. Claritia reads the pages and saves your tone of voice, your colors and the people you write for. Tia uses these notes each time it writes.",
     [("globe", "Reads your website"), ("pen", "Saves your tone of voice and colors"), ("users", "Notes who reads you and what they ask")],
     "Start free", "brand.md", "Learn our brand from acme.com", 4, "I read 38 pages. Here is your voice, your colors and your readers.", BRAND_BODY),
    ("Campaigns", "flag", "Tia plans each campaign", "and writes every piece",
     "Give Tia a goal, like launching a report. Tia lists the pieces you need, gives each one a date and writes a draft of each. Nothing goes out until you approve it.",
     [("flag", "Lists each piece with a date"), ("pen", "Writes each draft in your voice"), ("check", "Waits for your approval")],
     "See campaigns", "State of Email 2027", "Plan the launch of our State of Email report.", 6, "Here is the plan: 5 pieces over 3 days. 3 are ready, 2 need a look.", CAMP_BODY),
    ("Email", "mail", "Tia plans your email workflows", "and writes each email",
     "Tell Tia who the emails are for and what should start them, like a form or a signup. Tia plans each step: which email goes out, how long to wait and what to send if someone does not open. The workflow starts after you approve it.",
     [("flow", "Plans each step and wait time"), ("mail", "Writes each email in your voice"), ("check", "Starts only after you approve it")],
     "See email", "Report follow-up", "Plan a follow-up for people who download the report.", 4, "Here is a workflow with 4 emails over 5 days. It starts when someone fills the report form.", MAIL_BODY),
    ("Social", "social", "Tia writes your social posts", "and puts them on a calendar",
     "Tia turns one idea into a post for each network: LinkedIn, Instagram, X and Facebook. It schedules each post for the hour your followers are most active. Comments from every network come into one inbox.",
     [("social", "Writes a version for each network"), ("cal", "Schedules each post"), ("chat", "Collects comments in one inbox")],
     "See social", "Calendar", "Turn the report into posts for this week.", 3, "I wrote 4 posts and set them at your best hours. Friday is close, not best.", SOCIAL_BODY),
    ("Forms", "form", "Forms on your site", "send leads to your CRM",
     "Describe the form in one sentence and Claritia builds it. Add it to your site with one line of code. Each new lead goes to HubSpot, Salesforce or Slack and gets a follow-up email right away.",
     [("form", "Builds a form from a sentence"), ("link", "Sends leads to HubSpot, Salesforce and Slack"), ("mail", "Sends a follow-up email right away")],
     "See forms", "Report download", "Who downloaded the report today?", 2, "4 new leads today. All 4 are in HubSpot and the team saw them in Slack.", FORM_BODY),
    ("Results", "chart", "Claritia shows what each piece", "brought in",
     "Claritia links each click, lead and sale to the email or post that led to it. Tia reads the numbers and suggests changes for next week's plan.",
     [("chart", "Counts clicks, leads and sales for each piece"), ("star", "Compares channels side by side"), ("bolt", "Suggests changes for next week")],
     "See results", "Results", "How did the launch do?", 5, "LinkedIn brought the most leads. I suggest 2 more posts there next week.", RESULT_BODY),
]


def feats() -> str:
    total = len(FEATS)
    cards = []
    for n, (label, ic, h1, h2, p, pts, btn, crumb, ask, tools, say, body) in enumerate(FEATS):
        items = "".join(f'<li>{i(a)}{t}</li>' for a, t in pts)
        bars = "".join(f'<i{" class=is-on" if k <= n else ""}></i>' for k in range(total))
        ids = {"Your brand": "brand", "Campaigns": "campaigns", "Email": "workflows", "Social": "social", "Forms": "forms", "Results": "results"}
        anchor = f' id="{ids[label]}"' if label in ids else ""
        cards.append(f"""<article class="sp-feat"{anchor} style="--n:{n}">
<div class="sp-feat__t">
<p class="sp-label">{label}</p>
<h3 class="sp-h3">{h1} <span class="sp-tone">{h2}</span></h3>
<p class="sp-lead">{p}</p>
<ul class="sp-pts">{items}</ul>
<p class="sp-cta sp-cta--left"><a class="btn btn--outline" href="{SIGNUP}">{btn}{i("arrow")}</a></p>
<p class="sp-prog" aria-hidden="true"><span>{label}</span><span class="sp-prog__bars">{bars}</span></p>
</div>
{win(crumb, ask, tools, say, body)}
</article>""")
    return f"""<section class="sp-feats" aria-label="What Claritia does">
<div class="sp-frame">{"".join(cards)}</div>
</section>"""


# ---------- Everything you need ----------
def bento() -> str:
    chans = "".join(f'<span class="sp-chan">{l}{n}{tag(t, "gr")}</span>' for l, n, t in [
        (lg("gmail"), "Email", "Weekly"), (lg("linkedin"), "LinkedIn", "Daily"), (IG, "Instagram", "Daily"),
        (XL, "X", "Daily"), (lg("meta"), "Facebook", "Weekly"), (i("form", "sp-lg sp-lg--i"), "Forms", "Always on")])
    sites = "".join(f'<span class="sp-chip">{lg(f)}{n}</span>' for f, n in [("wordpress", "WordPress"), ("webflow", "Webflow"), ("framer", "Framer"), ("shopify", "Shopify")])
    data = "".join(f'<span class="sp-chip">{lg(f)}{n}</span>' for f, n in [("hubspot", "HubSpot"), ("salesforce", "Salesforce"), ("googleanalytics", "Google Analytics"), ("slack", "Slack"), ("zapier", "Zapier")])
    brands = "".join(f'<p class="sp-brandrow">{ic}{n}{tag(t, tone)}</p>' for ic, n, t, tone in [
        (i("mail"), "Report follow-up", "Waiting for you", "o"), (lg("linkedin"), "LinkedIn post", "Approved", "g"), (XL, "X post", "Approved", "g")])
    flow = "".join(f'<p class="sp-brandrow">{i(ic)}{n}<em>{t}</em></p>' for ic, n, t in [
        ("form", "Fills a form", "Start"), ("mail", "Welcome email", "Right away"), ("cal", "Wait 2 days", ""), ("mail", "Follow-up email", "Day 2")])
    return f"""<section class="sp-sec" aria-labelledby="all-h">
<div class="sp-frame">
<div class="sp-head">
<h2 class="sp-h2" id="all-h">What comes <span class="sp-tone">with Claritia</span></h2>
<p class="sp-lead">Brand voice, campaigns, email, social posts, forms and results, in one account.</p>
<p class="sp-cta"><a class="btn btn--outline btn--lg" href="{DEMO}">Book a demo</a><a class="btn btn--primary btn--lg" href="{SIGNUP}">Start free{i("arrow")}</a></p>
</div>
<div class="sp-bento">
<div class="sp-box sp-box--wide"><h3>One calendar <span class="sp-tone">for every channel</span></h3><p>See your emails, social posts and forms on one calendar.</p><div class="sp-chans">{chans}</div></div>
<div class="sp-box"><h3>Email workflows <span class="sp-tone">for each lead</span></h3><p>Welcome emails and follow-ups go out on their own after a form or a signup.</p>{flow}</div>
<div class="sp-box"><h3>Add forms <span class="sp-tone">to your site</span></h3><p>Put forms and landing pages on WordPress, Webflow, Framer or Shopify.</p><div class="sp-chips">{sites}</div></div>
<div class="sp-box"><h3>Send leads <span class="sp-tone">to your tools</span></h3><p>Leads and results go to your CRM, analytics and team chat.</p><div class="sp-chips">{data}</div></div>
<div class="sp-box"><h3>You approve <span class="sp-tone">each piece</span></h3><p>Nothing is sent or posted until you approve it.</p>{brands}</div>
</div>
</div>
</section>"""


# ---------- Pricing (from /pricing) ----------
PLANS = [
    ("Free", "For one person who wants to try it", 0, 0, ["250 submissions/month", "100 AI credits/month", "1,000 emails/month"], False),
    ("Starter", "For small teams", 15, 12, ["2,000 submissions/month", "500 AI credits/month", "10,000 emails/month"], False),
    ("Pro", "For teams that share leads", 39, 31, ["5,000 submissions/month", "2,000 AI credits/month", "50,000 emails/month"], True),
    ("Business", "For larger teams", 79, 63, ["Unlimited submissions", "5,000 AI credits/month", "200,000 emails/month"], False),
]


def pricing() -> str:
    cards = "".join(f"""<div class="sp-plan{" sp-plan--top" if top else ""}">
{'<span class="sp-plan__top">Most picked</span>' if top else ""}<h3>{name}</h3><p class="sp-plan__for">{who}</p>
<p class="sp-plan__price"><b data-m="${m}" data-y="${y}">${m}</b><span>/seat/month</span></p>
<a class="btn {"btn--primary" if top else "btn--outline"} sp-plan__go" href="{SIGNUP}">Start free</a>
<ul>{"".join(f"<li>{i('check')}{x}</li>" for x in lines)}</ul>
</div>""" for name, who, m, y, lines, top in PLANS)
    return f"""<section class="sp-sec sp-sec--bg" id="pricing" aria-labelledby="price-h">
<div class="sp-frame">
<div class="sp-head sp-head--c">
<h2 class="sp-h2" id="price-h">Pricing</h2>
<p class="sp-lead">Start on the Free plan with no card. Paid plans are priced per seat, each month.</p>
<div class="sp-switch" role="group" aria-label="Billing"><button type="button" class="is-on" data-bill="m" aria-pressed="true">Monthly</button><button type="button" data-bill="y" aria-pressed="false">Yearly <em>Save 20%</em></button></div>
</div>
<div class="sp-plans">{cards}</div>
<p class="sp-more"><a href="/pricing/">Compare every feature, plan by plan{i("arrow")}</a></p>
</div>
</section>"""


# ---------- Blog ----------
POSTS = [
    ("sales-follow-up-email", "9 Sales Follow-Up Email Templates for Inbound Leads", "Copy 9 follow-up emails for inbound leads, from a demo request with no booking to the email after a sales call, with timing for each."),
    ("lead-capture-form-examples", "10 Lead Capture Form Examples, With the Fields Each One Needs", "See 10 lead capture forms, from demo requests to quotes and webinars, with the fields each form should ask and the best next step."),
    ("what-is-lead-scoring", "What Is Lead Scoring? Models, Examples and How It Works", "Learn how fit and interest scores work, copy a simple point model, and see how each score decides routing and follow-up."),
    ("multi-step-form", "What Is a Multi-Step Form? When to Use One, With 6 Examples", "Learn when a multi-step form beats a single page, how to split questions into steps, and how to use progress bars and skips."),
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
    ("How is Claritia priced?", "Per seat, each month. The Free plan costs nothing and needs no card. Paid plans start at $15 per seat, or $12 when you pay yearly."),
    ("Which channels can it post to?", "Email, LinkedIn, Instagram, X and Facebook. Forms and landing pages go on your own site."),
    ("How does Claritia learn my brand?", "Add your website. Claritia reads it and writes down your voice, your colors and who reads you. You can change any of it."),
    ("Does anything go out without me?", "No. Tia drafts and schedules, and nothing is sent or posted until you approve it."),
    ("Can I use it from Claude or ChatGPT?", "Yes. Add Claritia as a connector in Claude, ChatGPT or Cursor and use it from the chat you already have open."),
    ("Is there a free plan?", "Yes. Start free and upgrade when your team needs more."),
]


def faq() -> str:
    items = "".join(f"""<div class="sp-faq__i"><h3><button type="button" class="sp-faq__q" aria-expanded="false">{q}{i("down")}</button></h3><p class="sp-faq__a">{a}</p></div>""" for q, a in FAQ)
    return f"""<section class="sp-sec sp-sec--bg" id="faq" aria-labelledby="faq-h">
<div class="sp-frame sp-faq">
<div><h2 class="sp-h2" id="faq-h">Still have questions?</h2><p class="sp-lead">We are happy to walk you through it. Book a call and we will show you Claritia on your own brand.</p><p class="sp-cta sp-cta--left"><a class="btn btn--outline" href="{DEMO}">Book a call</a></p></div>
<div class="sp-faq__list">{items}</div>
</div>
</section>"""


# ---------- The end ----------
def end() -> str:
    return f"""<section class="sp-sec sp-endsec" aria-labelledby="end-h">
<div class="sp-frame"><div class="sp-end">
<div class="sp-end__t">
<h2 class="sp-h2" id="end-h">Try Claritia <span class="sp-tone">for free</span></h2>
<p class="sp-lead">Create an account, add your website and ask Tia for your first campaign. No card needed.</p>
<p class="sp-cta sp-cta--left"><a class="btn btn--green btn--lg" href="{SIGNUP}">Start free{i("arrow")}</a><a class="btn sp-btn-dark btn--lg" href="{DEMO}">Book a demo</a></p>
<div class="sp-endstats"><p><span>Form templates</span><b>840</b></p><p><span>Integrations</span><b>73</b></p><p><span>Channels</span><b>5</b></p></div>
</div>
<div class="sp-term" aria-label="Connecting Claritia to Claude">
<p class="sp-term__top">claude in ~/acme</p>
<pre><span class="sp-term__d">$</span> claude mcp add --transport http claritia https://app.tryclaritia.com/api/mcp
<span class="sp-term__g">✓ Connected to Claritia · workspace Acme</span>
<span class="sp-term__d">&gt;</span> How did last week's emails do?
<span class="sp-term__m">email_results · 3 emails…</span>
  April news     42% opened   <span class="sp-term__g">6.1% clicked</span>
  Report email   38% opened   <span class="sp-term__g">4.8% clicked</span>
  Welcome        55% opened   <span class="sp-term__g">9.2% clicked</span>
<span class="sp-term__g">✓ April news did best · draft a follow-up?</span>
<span class="sp-term__d">$</span> <span class="sp-caret" aria-hidden="true"></span></pre>
</div>
</div>
<p class="sp-note">Sample company. Names and numbers here are samples.</p>
</div>
</section>"""


MAIN = f"""{ICONS}
<div class="sp">
{hero()}
{diff()}
{mcp()}
{strip()}
{feats()}
{bento()}
{pricing()}
{blog()}
{faq()}
{end()}
</div>"""

TITLE = "Claritia: The Agentic Marketing Platform"
DESC = "One platform for all Email, Social, Forms and Campaigns. Tia, the AI agent in Claritia, plans each piece and waits for your approval."
CSS = '<link rel="stylesheet" href="/assets/sample.css?v=5">\n<link rel="stylesheet" href="/assets/sample-demo.css?v=5">\n'
JS = '<script src="/assets/sample.js?v=5" defer></script>\n'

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
    (ROOT / "index.html").write_text(home)
    print("wrote index.html")

    # The old preview address sends people to the home page.
    out = ROOT / "sample" / "index.html"
    out.parent.mkdir(exist_ok=True)
    out.write_text("""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Claritia</title>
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
