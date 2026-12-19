"""Builds /sample: a sample landing page for Claritia. Wide, quiet sections and short two-tone headings, Claritia's
tokens and green, and a pinned list of verbs that shows Tia doing each one. Not linked from the site and not indexed.
Names and numbers on it are samples. Run: python3 tools/sample.py"""
import pathlib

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
</svg>"""


def i(name: str, cls: str = "i") -> str:
    return f'<svg class="{cls}" aria-hidden="true"><use href="#sp-{name}"/></svg>'


def rail(on: str) -> str:
    items = ["home", "spark", "users", "mail", "social", "form", "chart", "gear"]
    return '<div class="sp-rail" aria-hidden="true">' + "".join(
        f'<svg class="i{" is-on" if n == on else ""}"><use href="#sp-{n}"/></svg>' for n in items) + "</div>"


def window(on: str, crumb: str, body: str) -> str:
    return f"""<div class="sp-app">{rail(on)}<div class="sp-app__main"><div class="sp-crumb">{crumb}</div><div class="sp-app__body">{body}</div></div></div>"""


def tia(ask: str, did: str, steps: str, say: str) -> str:
    return f"""<div class="sp-tia"><div class="sp-tia__top">Tia</div><div class="sp-tia__chat">
<p class="sp-you">{ask}</p>
<p class="sp-did">{i("check")}<b>{did}</b><em>{steps}</em></p>
<p class="sp-tia__say">{say}</p></div>
<div class="sp-tia__box"><span>Ask Tia</span><span class="sp-send">{i("up")}</span></div></div>"""


def li(icon: str, name: str, meta: str, tag: str, tone: str = "") -> str:
    return f'<div class="sp-li">{i(icon)}<span>{name}<span class="sp-mu">{meta}</span></span><span class="sp-tag{tone}">{tag}</span></div>'


# The five verbs. Each: number, verb, the sentence, the app window, Tia's side.
STEPS = [
    ("Plan",
     "Turn one goal into a <u>campaign</u> across email, social and your website.",
     window("spark", 'Campaigns <span>›</span> <b>Spring launch</b>',
            '<p class="sp-t">Spring launch</p><p class="sp-mu">Goal: 200 sign-ups by April 30</p><div class="sp-list">'
            + li("mail", "Launch email", "Apr 2", "Draft")
            + li("in", "LinkedIn post", "Apr 2", "Draft")
            + li("ig", "Instagram carousel", "Apr 3", "Draft")
            + li("page", "Landing page", "/spring", "Draft")
            + li("mail", "Reminder email", "Apr 9", "Draft")
            + li("mail", "Newsletter feature", "Apr 16", "Draft")
            + "</div>"),
     tia("We launch the new plan on April 2. Plan a campaign that gets 200 sign-ups.",
         "Planned Spring launch", "4 steps",
         "Done. Two emails, three posts and a landing page. Each one is a draft until you approve it.")),
    ("Write",
     "Draft every <u>email</u> and post in your brand voice, from your own notes.",
     window("mail", 'Email <span>›</span> <b>Launch email</b>',
            '<dl class="sp-kv"><dt>Subject</dt><dd>The new plan is here</dd><dt>Test</dt><dd>Your team just got two more hours a week</dd><dt>From</dt><dd>Maya at Acme</dd></dl>'
            '<div class="sp-mail"><p class="sp-t">Meet the new Team plan</p><p>Last month you told us the same thing: posting every day takes too long. So we fixed it.</p>'
            '<p>The Team plan writes, schedules and reports on your posts, so you can get back to the work only you can do.</p><span class="sp-mail__btn">See the plan</span></div>'),
     tia("Write the launch email. Keep it short, like our last newsletter.",
         "Wrote Launch email", "3 steps",
         "I used your voice notes and the prices on your pricing page. There are two subject lines to test.")),
    ("Post",
     "Schedule posts to <u>LinkedIn, Instagram and X</u> from one calendar.",
     window("social", 'Social <span>›</span> <b>LinkedIn post</b>',
            '<div class="sp-post"><div class="sp-post__bar"><span>Scheduled for Apr 2, 9:00 AM</span><span>412 / 3,000</span></div>'
            '<div class="sp-post__in"><div class="sp-post__who"><span class="sp-av">A</span><span><b>Acme</b><br><span class="sp-mu">2,480 followers</span></span></div>'
            '<div class="sp-post__art"><b>Same team. Twice the posts.</b><small>The Team plan, out April 2</small></div>'
            '<p style="margin-top:10px">Most teams post less than they want to. The new Team plan writes the first draft for you.</p></div></div>'),
     tia("Turn the launch email into a LinkedIn post and an Instagram carousel.",
         "Scheduled 2 posts", "2 steps",
         "Both go out on April 2, at the hours your followers are most active.")),
    ("Send",
     "Send <u>newsletters</u> and follow-ups to the right people, at the right time.",
     window("mail", 'Email <span>›</span> <b>Launch email</b> <span>›</span> Send',
            '<p class="sp-t">Ready to send</p><dl class="sp-kv"><dt>To</dt><dd>Newsletter readers who opened in the last 90 days</dd>'
            '<dt>People</dt><dd>3,106</dd><dt>When</dt><dd>Apr 2, at each reader\'s best hour</dd><dt>Checks</dt><dd><span class="sp-tag sp-tag--g">Links work</span> <span class="sp-tag sp-tag--g">Domain signed</span></dd></dl>'
            '<div class="sp-list">' + li("check", "Approved by Maya", "Mar 30", "Done", " sp-tag--g") + li("cal", "Sends in", "2 days", "Scheduled", " sp-tag--b") + "</div>"),
     tia("Send it to newsletter readers who opened in the last 90 days.",
         "Scheduled Launch email", "2 steps",
         "3,106 people. Each one gets it at the hour they usually open email.")),
    ("Learn",
     "See what <u>worked</u>, and let Tia carry it into the next campaign.",
     window("chart", 'Campaigns <span>›</span> <b>Spring launch</b> <span>›</span> Results',
            '<p class="sp-t">Spring launch</p><p class="sp-mu">April 2 to April 30</p>'
            '<div class="sp-nums"><div class="sp-num"><span class="sp-mu">Sign-ups</span><b>212</b></div><div class="sp-num"><span class="sp-mu">Opens</span><b>48%</b></div><div class="sp-num"><span class="sp-mu">Clicks</span><b>6.1%</b></div></div>'
            '<div class="sp-bars" aria-hidden="true">' + "".join(f'<i style="height:{h}%"{" class=is-hi" if h > 80 else ""}></i>' for h in [22, 30, 86, 64, 40, 34, 52, 92, 58, 38, 30, 26]) + "</div>"),
     tia("How did the launch do?",
         "Read 5 reports", "3 steps",
         "212 sign-ups, just over the goal. The LinkedIn post brought in 38% of them, so I moved it first in next month's plan.")),
]


def verbs() -> str:
    names = "".join(
        f'<button type="button" class="sp-verb{" is-on" if n == 0 else ""}"><small>0{n + 1}</small><b>{v}</b></button>'
        for n, (v, *_rest) in enumerate(STEPS))
    steps = "".join(
        f"""<div class="sp-step{" is-on" if n == 0 else ""}"><p class="sp-step__m"><small>0{n + 1}</small>{v}</p><p class="sp-step__say">{say}</p><div class="sp-shot">{app}{side}</div></div>"""
        for n, (v, say, app, side) in enumerate(STEPS))
    return f"""<section class="sp-sec sp-verbs" id="how" aria-labelledby="how-h">
<div class="sp-frame">
<div class="sp-verbs__head"><h2 class="sp-h2 sp-h2--xl" id="how-h">One agent for every email and every post.</h2>
<p class="sp-lead">Tell Tia what you want. It plans the campaign, writes each piece, sends it at the right time and learns from what happened. Nothing goes live until you approve it.</p></div>
<div class="sp-verbs__track"><div class="sp-verbs__pin">
<nav class="sp-verblist" aria-label="What Tia does">{names}</nav>
<div class="sp-steps">{steps}</div>
</div></div>
<p class="sp-note">Sample company. Names and numbers in these pictures are samples.</p>
</div>
</section>"""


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

{verbs()}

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
    '<meta name="robots" content="noindex">\n<link rel="stylesheet" href="/assets/sample.css?v=1">\n',
    og=False,
) + "\n" + shell.body(MAIN, '<script src="/assets/sample.js?v=1" defer></script>\n').replace('<body>', '<body class="home sp-page">', 1)

out = ROOT / "sample" / "index.html"
out.parent.mkdir(exist_ok=True)
out.write_text(page)
print("wrote", out.relative_to(ROOT))
