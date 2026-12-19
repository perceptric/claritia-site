"""Builds /sample: a sample landing page for Claritia. Wide, quiet sections and short two-tone headings, Claritia's
tokens and green, and a pinned list of verbs that shows Tia doing each one. Not linked from the site and not indexed.
Names and numbers on it are samples. Run: python3 tools/sample.py"""
import pathlib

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
</svg>"""


def i(name: str, cls: str = "i") -> str:
    return f'<svg class="{cls}" aria-hidden="true"><use href="#sp-{name}"/></svg>'


def li(icon: str, name: str, meta: str, tag: str, tone: str = "") -> str:
    return f'<div class="sp-li">{i(icon)}<span>{name}<span class="sp-mu">{meta}</span></span><span class="sp-tag{tone}">{tag}</span></div>'


def acc(items: list[tuple[str, str]]) -> str:
    out = []
    for n, (q, a) in enumerate(items):
        open_ = n == 0
        out.append(f"""<div class="sp-acc__i{" is-open" if open_ else ""}"><h3><button type="button" class="sp-acc__q" aria-expanded="{"true" if open_ else "false"}">{q}</button></h3><p class="sp-acc__a">{a}</p></div>""")
    return '<div class="sp-acc">' + "".join(out) + "</div>"


def stats(rows: list[tuple[str, str]], src: str) -> str:
    cells = "".join(f'<div class="sp-stat"><b>{n}</b><span>{t}</span></div>' for n, t in rows)
    return f'<div class="sp-stats">{cells}</div><p class="sp-src">{src}</p>'


TOOLS = [("hubspot", "HubSpot"), ("salesforce", "Salesforce"), ("shopify", "Shopify"), ("linkedin", "LinkedIn"), ("meta", "Meta"), ("stripe", "Stripe")]
CHANNELS = [("in", "LinkedIn"), ("ig", "Instagram"), ("x", "X"), ("social", "Facebook"), ("social", "TikTok"), ("mail", "Every inbox")]

QUOTES = [
    ("It writes like us", "Tia drafts our newsletter in our voice. I edit two lines and send it.", "Maya R."),
    ("We post every day now", "We went from two posts a week to one a day, with the same team.", "Daniel K."),
    ("Finally, one place", "Email, social and our forms live in one tool. Nothing falls through.", "Priya S."),
    ("The plan writes itself", "I type the goal, and the campaign is waiting for me in the morning.", "Tom W."),
    ("Approvals are simple", "Nothing goes out until I say yes. That made it easy to trust.", "Lena M."),
    ("Our list keeps growing", "The forms and the follow-up emails do the work we never had time for.", "Chris B."),
    ("It learns", "Every campaign is a little better than the last one. Tia remembers what worked.", "Ana G."),
    ("Less busywork", "I spend my week on ideas now, and Tia handles the rest.", "Sam O."),
]

BIG = [
    ("“Claritia is like hiring a marketing team that never runs out of hours.”", "Jordan Ruiz", "Head of Marketing", "Acme"),
    ("“We send more, post more and still finish on Friday.”", "Maya Reyes", "Growth Lead", "Northwind"),
    ("“Tia writes the first draft of everything. We just make it ours.”", "Sam Okafor", "Founder", "Fieldnote"),
]


def people() -> str:
    cards = "".join(
        f'<div class="sp-q"><div class="sp-q__card"><b>{t}</b><p>{q}</p></div><span class="sp-q__line" aria-hidden="true"></span><p class="sp-q__who"><span class="sp-av">{w[0]}</span>{w}</p></div>'
        for t, q, w in QUOTES)
    copy = cards.replace('class="sp-q"', 'class="sp-q" aria-hidden="true"')
    return f"""<section class="sp-sec sp-people" aria-labelledby="ppl-h">
<div class="sp-frame"><h2 class="sp-h2" id="ppl-h">Marketing teams <span class="sp-tone">can't imagine their week without Claritia</span></h2></div>
<div class="sp-wall"><div class="sp-wall__run">{cards}{copy}</div></div>
<div class="sp-frame"><p class="sp-note">Sample quotes for this draft.</p></div>
</section>"""


def big() -> str:
    items = "".join(
        f'<figure class="sp-big__i{" is-on" if n == 0 else ""}"><blockquote>{q}</blockquote><figcaption><p class="sp-big__who">{w}</p><p class="sp-big__role">{r}</p><p class="sp-big__co">{co}</p></figcaption></figure>'
        for n, (q, w, r, co) in enumerate(BIG))
    bars = "".join(f'<button type="button" aria-label="Quote {n + 1}"></button>' for n in range(len(BIG)))
    return f"""<section class="sp-sec sp-sec--dark sp-big" aria-label="What teams say">
<div class="sp-frame"><div class="sp-big__q">{items}</div><div class="sp-bars3">{bars}</div></div>
</section>"""


def arrow() -> str:
    # 14 x 10 tiles: a bar from the left, then a point on the right.
    rows = []
    for y in range(10):
        for x in range(14):
            d = abs(y - 4.5)
            if x >= 8 and d <= (13 - x) + 0.5:
                cls = "c" if x >= 11 else "b"
            elif x < 8 and 3 <= y <= 6:
                cls = "a" if x < 5 else "b"
            else:
                cls = ""
            rows.append(f'<i class="{cls}"></i>' if cls else "<i></i>")
    return '<div class="sp-arrow" aria-hidden="true">' + "".join(rows) + "</div>"


MAIN = f"""{ICONS}
<div class="sp">
<section class="sp-hero" aria-labelledby="hero-h">
<div class="sp-frame">
<h1 class="sp-h1" id="hero-h">The best marketing teams &amp; AI agents run on Claritia</h1>
<p class="sp-lead">Automatically plan, write and send every email and social post. Give your team and Tia the context to do their best work.</p>
<p class="sp-ask">How will your team use Claritia?</p>
<div class="sp-uses">
<button type="button" class="sp-use" data-use="newsletters" aria-pressed="false">{i("mail")}Send newsletters</button>
<button type="button" class="sp-use" data-use="social" aria-pressed="false">{i("social")}Post to social</button>
<button type="button" class="sp-use" data-use="campaigns" aria-pressed="false">{i("flag")}Run campaigns</button>
<button type="button" class="sp-use" data-use="leads" aria-pressed="false">{i("form")}Capture leads</button>
<button type="button" class="sp-use" data-use="pages" aria-pressed="false">{i("page")}Build landing pages</button>
<button type="button" class="sp-use" data-use="reports" aria-pressed="false">{i("chart")}Report on results</button>
</div>
<p class="sp-hero__go"><a class="sp-btn" href="{SIGNUP}" data-uses-go data-base="{SIGNUP}">Get started</a></p>
</div>
</section>

<div class="sp-band"><div class="sp-frame sp-band__in">
<p class="sp-band__t"><span>Works with the tools</span>your team already uses</p>
<div class="sp-logos">{"".join(f'<span class="sp-logo"><img src="/assets/logos/{f}.svg" alt="" width="26" height="26">{n}</span>' for f, n in TOOLS)}</div>
</div></div>

<section class="sp-sec--dark sp-say-sec"><div class="sp-frame">
<p class="sp-say">Your team’s most valuable asset is how your brand actually sounds. <span class="sp-tone">Claritia learns that voice so every time you send an email or a post, every campaign and every channel gets better.</span></p>
</div></section>

{sample_scenes.section()}

<section class="sp-sec sp-sec--bg" aria-labelledby="voice-h"><div class="sp-frame">
<div class="sp-split">
<div>
<h2 class="sp-h2" id="voice-h">Your marketing runs on your brand voice. <span class="sp-tone">Capture it.</span></h2>
{acc([
    ("Capture your voice as your team works", "Turn past emails, posts and notes into context Tia can read, without anyone lifting a finger."),
    ("Scale the campaigns that work", "Give your team and Tia a plan to follow for every launch, newsletter and post. Keep every channel on brand."),
    ("Give your AI tools the context they’ve been missing", "Connect Claritia to Claude, ChatGPT and your other AI tools, so they know your audience, your voice and your results."),
])}
<p class="sp-split__go"><a class="sp-btn" href="{SIGNUP}">Get started</a></p>
</div>
<div class="sp-split__pic"><div class="sp-frameart"><div class="sp-card">
<p class="sp-t">Brand voice</p><p class="sp-mu">Learned from 48 emails, 120 posts and your website</p>
<div class="sp-voice"><span class="sp-chip">Plain</span><span class="sp-chip">Warm</span><span class="sp-chip">Short sentences</span><span class="sp-chip">No hype</span><span class="sp-chip">First names</span></div>
<p class="sp-quoteline">“We write the way we talk to customers on a call: short, kind and to the point.”</p>
<div class="sp-list">{li("mail", "Newsletter", "Every Tuesday", "Learned", " sp-tag--g")}{li("in", "LinkedIn", "Founder voice", "Learned", " sp-tag--g")}{li("ig", "Instagram", "Captions", "Learned", " sp-tag--g")}{li("page", "Website", "acme.com", "Learned", " sp-tag--g")}{li("form", "Sales notes", "12 files", "Reading", " sp-tag--o")}</div>
</div></div></div>
</div>
{stats([("12x", "faster from idea to sent campaign"), ("98%", "of drafts approved with small edits"), ("35 hours", "saved per marketer per month")], "Source: sample numbers for this draft")}
</div></section>

<section class="sp-sec sp-sec--dark" aria-labelledby="see-h"><div class="sp-frame">
<div class="sp-split sp-split--flip">
<div>
<h2 class="sp-h2" id="see-h">Now you can see what your marketing does. <span class="sp-tone">Improve it.</span></h2>
{acc([
    ("See every campaign in one place", "Tia reads your opens, clicks, replies and sign-ups, and shows you what works and what doesn’t."),
    ("Know exactly what to send next", "Get a plan for next week, built from what your audience actually read and clicked."),
    ("Build your content plan in days", "Turn your goals into a month of emails and posts. Prove what each one brought in."),
])}
<p class="sp-split__go"><a class="sp-btn sp-btn--line" href="{SIGNUP}">Get started</a></p>
</div>
<div class="sp-split__pic"><div class="sp-frameart"><div class="sp-card">
<p class="sp-t">This month</p><p class="sp-mu">All campaigns</p>
<div class="sp-nums"><div class="sp-num"><span class="sp-mu">Sign-ups</span><b>1,284</b></div><div class="sp-num"><span class="sp-mu">Opens</span><b>46%</b></div><div class="sp-num"><span class="sp-mu">Replies</span><b>312</b></div></div>
<div class="sp-list">{li("in", "LinkedIn posts", "brought 38% of sign-ups", "Do more", " sp-tag--g")}{li("mail", "Tuesday newsletter", "best open rate", "Keep", " sp-tag--b")}{li("ig", "Instagram reels", "few clicks", "Try less", " sp-tag--o")}{li("page", "Pricing page popup", "41% of trial starts", "Keep", " sp-tag--b")}</div>
</div></div></div>
</div>
</div>
<div class="sp-frame sp-line" style="margin-top:132px">
{stats([("95%", "of teams say they do more with the same people"), ("5 days", "to build your content plan"), ("2x", "more posts every week")], "Source: sample numbers for this draft")}
</div>
</section>

<section class="sp-sec sp-sec--bg" aria-labelledby="any-h"><div class="sp-frame sp-teams">
<h2 class="sp-h2 sp-h2--xl" id="any-h"><span class="sp-ln">Any team.</span> <span class="sp-ln">Every channel.</span></h2>
<div class="sp-rows">
<a class="sp-row" href="{SIGNUP}"><span class="sp-ico">{i("mail")}</span>Send newsletters{i("arrow")}</a>
<a class="sp-row" href="{SIGNUP}"><span class="sp-ico">{i("social")}</span>Post to social{i("arrow")}</a>
<a class="sp-row" href="{SIGNUP}"><span class="sp-ico">{i("flag")}</span>Launch a product{i("arrow")}</a>
<a class="sp-row" href="/products/forms"><span class="sp-ico">{i("form")}</span>Grow your list{i("arrow")}</a>
<a class="sp-row" href="{SIGNUP}"><span class="sp-ico">{i("cal")}</span>Fill your webinars{i("arrow")}</a>
</div>
</div></section>

{people()}

{big()}

<section class="sp-sec sp-sec--dark sp-line" aria-labelledby="safe-h"><div class="sp-frame">
<h2 class="sp-h2 sp-h2--xl" id="safe-h">Safe sending, <span class="sp-tone">built in</span></h2>
<div class="sp-safe">
<div class="sp-safe__c"><div class="sp-safe__art"><div class="sp-gate">
<div class="sp-gate__r">Ask before sending email<span class="sp-sw is-on"></span></div>
<div class="sp-gate__r">Ask before posting<span class="sp-sw is-on"></span></div>
<div class="sp-gate__r">Ask before changing a page<span class="sp-sw is-on"></span></div>
<div class="sp-gate__r">Send without asking<span class="sp-sw"></span></div>
</div></div>
<h3>Approve everything first</h3><p>Nothing goes live until you approve it. Choose what Tia can do on its own.</p></div>
<div class="sp-safe__c"><div class="sp-safe__art"><svg class="sp-shield" viewBox="0 0 150 176" aria-hidden="true"><path d="M75 4l67 24v52c0 46-30 78-67 92C38 158 8 126 8 80V28z" fill="none" stroke="currentColor" stroke-width="1.5"/><path d="M75 4v168" stroke="currentColor" stroke-width="1" opacity=".35"/><rect x="58" y="84" width="34" height="28" rx="5" fill="#fff"/><path d="M64 84v-8a11 11 0 0 1 22 0v8" fill="none" stroke="#fff" stroke-width="5"/></svg></div>
<h3>Protect your audience</h3><p>Your contacts stay yours. Unsubscribes stick, and every email has a one-click way out.</p></div>
<div class="sp-safe__c"><div class="sp-safe__art"><div class="sp-badges"><span class="sp-badge">SPF</span><span class="sp-badge">DKIM</span><span class="sp-badge">DMARC</span><span class="sp-badge">GDPR</span><span class="sp-badge">CAN-SPAM</span></div></div>
<h3>Land in the inbox</h3><p>Every email is signed from your own domain, so it reaches people and not their spam folder.</p></div>
</div>
</div></section>

<div class="sp-band sp-band--light"><div class="sp-frame sp-band__in">
<p class="sp-band__t"><span>Posts and sends</span>to every channel</p>
<div class="sp-logos">{"".join(f'<span class="sp-logo">{i(f)}{n}</span>' for f, n in CHANNELS)}</div>
</div></div>

<section class="sp-end" aria-labelledby="end-h"><div class="sp-frame"><div class="sp-endcard">
<div><h2 class="sp-h2" id="end-h">Ready to hand your marketing to Tia?</h2><a class="sp-btn" href="{SIGNUP}">Get started</a></div>
{arrow()}
</div></div></section>
</div>"""

page = shell.head(
    "Claritia: the agentic marketing platform for email and social",
    "Plan, write and send every email and social post with Tia, an AI agent that knows your business.",
    "/sample",
    '<meta name="robots" content="noindex">\n<link rel="stylesheet" href="/assets/sample.css?v=2">\n<link rel="stylesheet" href="/assets/sample-demo.css?v=3">\n',
    og=False,
) + "\n" + shell.body(MAIN, '<script src="/assets/sample.js?v=2" defer></script>\n').replace('<body>', '<body class="home sp-page">', 1)

out = ROOT / "sample" / "index.html"
out.parent.mkdir(exist_ok=True)
out.write_text(page)
print("wrote", out.relative_to(ROOT))
