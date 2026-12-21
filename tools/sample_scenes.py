"""The animated demo on /sample: five tabs (Campaign, Email, Social, Forms, Results). Each tab is a stage with the
Claritia app, its chat and, at the end, the real screen where the work lands (Gmail, LinkedIn, Instagram, a website
form, HubSpot, Slack, Google Analytics). Timing lives in data attributes, read by assets/sample.js:
  data-at="ms"    shown at this time        data-off="ms"   hidden at this time
  data-type="..." typed out (data-dur ms)   data-clear="ms" emptied at this time
  data-count="n"  counts up (data-pre, data-suf)
Without JavaScript, or with reduced motion, every stage shows its finished state."""
import html

esc = lambda s: html.escape(s, quote=True)

SEND = 1600      # the prompt leaves the input
BUSY = 1900      # Claritia starts working
VIEW = 2300      # the app switches from empty to the result
DONE = 4000      # Claritia says what it did
SAY = 4200       # Claritia's reply starts typing


def i(name: str, cls: str = "i") -> str:
    return f'<svg class="{cls}" aria-hidden="true"><use href="#sp-{name}"/></svg>'


def logo(name: str, ext: str = "svg", cls: str = "k-lg") -> str:
    return f'<img class="{cls}" src="/assets/logos/{name}.{ext}" alt="" width="16" height="16" loading="lazy">'


IG = '<img class="k-ig" src="/assets/logos/instagram.svg" alt="" width="16" height="16" loading="lazy">'
XL = '<img class="k-x" src="/assets/logos/x.svg" alt="" width="16" height="16" loading="lazy">'

RAIL = ["home", "spark", "flag", "users", "mail", "social", "form", "chart", "gear"]


def app(on: str, crumb_end: str, view: str) -> str:
    rail = "".join(f'<span class="k-ri{" is-on" if n == on else ""}">{i(n)}</span>' for n in RAIL)
    return f"""<div class="k-app">
<div class="k-rail" aria-hidden="true"><span class="k-mark"><svg><use href="#mark"/></svg></span>{rail}<img class="k-me" src="/assets/demo/men-32.jpg" alt="" width="26" height="26" loading="lazy"></div>
<div class="k-main">
<div class="k-top"><span class="k-crumb" data-off="{VIEW}">Home</span><span class="k-crumb" data-at="{VIEW}">{crumb_end}</span><span class="k-fill"></span><span class="k-search">{i("search")}Search<kbd>Ctrl K</kbd></span><span class="k-newchat">{i("plus")}New chat</span></div>
<div class="k-body">
<div class="k-view k-empty" data-off="{VIEW}"><span class="k-spark">{i("spark")}</span><b>Ask Claritia anything</b><span>It knows your audience, your brand and your results.</span></div>
<div class="k-view" data-at="{VIEW}">{view}</div>
</div></div></div>"""


def tia(ask: str, busy: str, did: str, say: str) -> str:
    return f"""<div class="k-tia">
<div class="k-tia__top"><span class="k-tia__tab is-on">Chat</span><span class="k-tia__tab">History</span></div>
<div class="k-chat">
<p class="k-you" data-at="{SEND}">{esc(ask)}</p>
<p class="k-busy" data-at="{BUSY}" data-off="{DONE}"><span class="k-spin" aria-hidden="true"></span>{busy}</p>
<p class="k-did" data-at="{DONE}">{i("check")}<span>{did}</span><em>{i("chev")}</em></p>
<p class="k-say" data-at="{SAY}" data-type="{esc(say)}" data-dur="1500">{esc(say)}</p>
</div>
<div class="k-in"><p class="k-in__line"><span class="k-in__t" data-type="{esc(ask)}" data-at="0" data-dur="1300" data-clear="{SEND}"></span><span class="k-in__ph">Ask Claritia, or type / for a skill</span></p>
<div class="k-in__bar">{i("plus")}<span class="k-model">{i("spark")}Claritia</span><span class="k-fill"></span><span class="k-go">{i("up")}</span></div></div>
</div>"""


def stage(n: int, cls: str, on: str, crumb: str, view: str, chat: str, over: str) -> str:
    return f'<div class="k k--{cls}" data-scene="{n}">{app(on, crumb, view)}{chat}{over}</div>'


# ---------- 1. Campaign ----------
CARDS = [
    ("blog", "page", "Blog post", "The State of Email 2027", "Jan 11",
     '<small>2027 report</small><b class="k-art__big">The State<br>of Email</b><span class="k-art__tiles" aria-hidden="true"></span>'),
    ("mail", "mail", "Email", "The report is here", "Jan 11",
     '<span class="k-art__paper"><small>Acme</small><b>1,200 marketers told us what changed</b><i></i><i></i><i class="k-short"></i></span>'),
    ("li", None, "LinkedIn post", "3 findings that surprised us", "Jan 12",
     '<small>Finding 1</small><b class="k-art__num">72%</b><span class="k-art__cap">open email on a phone</span>'),
    ("x", None, "X post", "Where budgets are going", "Jan 12",
     '<small>Finding 2</small><span class="k-art__cap">more spent on email</span><b class="k-art__num k-art__num--r">2x</b>'),
    ("ig", None, "Instagram carousel", "What top teams do", "Jan 13",
     '<span class="k-art__list"><span><small>01</small>Send every week</span><span><small>02</small>Own your list</span><span><small>03</small>Measure revenue</span></span>'),
    ("web", "cal", "Webinar", "The report, walked through", "Jan 13",
     '<span class="k-art__date"><small>Jan</small><b>13</b></span><b class="k-art__mid">The report, walked through</b><small class="k-art__live">Live at 9:00 AM</small>'),
]
KIND_ICON = {"li": logo("linkedin"), "x": XL, "ig": IG}


def campaign() -> str:
    cards = "".join(
        f"""<div class="k-card" data-at="{VIEW + 300 + n * 220}"><div class="k-art k-art--{k}">{art}</div>
<div class="k-meta"><span class="k-kind">{KIND_ICON.get(k) or i(ic)}{kind}<span class="k-draft"><i></i>Draft</span></span><b>{title}</b><span class="k-date">{i("cal")}{date}, 2027</span></div></div>"""
        for n, (k, ic, kind, title, date, art) in enumerate(CARDS))
    view = f"""<div class="k-camp">
<div class="k-tabs"><span>{i("page")}Brief</span><span>{i("check")}Tasks</span><span class="is-on">{i("grid")}Deliverables</span><span>{i("flow")}Automations</span><span>{i("chart")}Results</span></div>
<div class="k-camp__h"><b>Deliverables</b><span class="k-tag k-tag--o">6 to review</span></div>
<div class="k-cards">{cards}</div></div>"""
    over = f"""<div class="k-toast k-toast--camp" data-at="6200"><span class="k-toast__i">{i("check")}</span><span><b>Campaign ready for review</b><small>6 drafts, from 1 report</small></span><span class="k-toast__btn">Review</span></div>"""
    return stage(0, "camp", "flag", 'Campaigns <span class="k-sep">›</span> <b>State of Email 2027</b>', view,
                 tia("Our State of Email report is ready. Can you plan the launch?", "Creating campaign",
                     "Created <b>State of Email 2027</b>",
                     "Done. A blog post, an email, three social posts and a webinar, all drafted from the report. Want to review them?"),
                 over)


# ---------- 2. Email ----------
def email() -> str:
    def step(at: int, ic: str, title: str, when: str, cls: str = "") -> str:
        return f'<p class="k-step{cls}" data-at="{at}"><span class="k-step__i">{i(ic)}</span><b>{title}</b><em>{when}</em></p>'
    view = f"""<div class="k-wf">
<div class="k-camp__h"><b>Report follow-up</b><span class="k-tag k-tag--o">Waiting for you</span></div>
<p class="k-wf__sub">{i("flow")}Starts when someone fills the report form</p>
<div class="k-wf__steps">
{step(VIEW + 200, "form", "Fills the report form", "Start", " k-step--start")}
{step(VIEW + 500, "mail", "Here is your report", "Right away")}
{step(VIEW + 800, "cal", "Wait 2 days", "", " k-step--wait")}
<div class="k-wf__split" data-at="{VIEW + 1100}"><p class="k-wf__if">Opened the first email?</p>
<div class="k-wf__two">
<p class="k-step"><span class="k-step__i">{i("mail")}</span><b>3 findings you may have missed</b><em>Yes</em></p>
<p class="k-step"><span class="k-step__i">{i("mail")}</span><b>Your report is waiting</b><em>No</em></p>
</div></div>
{step(VIEW + 1500, "cal", "Wait 3 days", "", " k-step--wait")}
{step(VIEW + 1800, "mail", "Want a 15-minute walkthrough?", "Day 5")}
</div></div>"""
    rows = [("Team calendar", "Your week ahead", "4 meetings and 2 deadlines", "8:41 AM"),
            ("Receipts", "Your December invoice", "Thanks for your payment", "Yesterday"),
            ("Product updates", "New in December", "Five small things that save you time", "Dec 16")]
    old = "".join(f'<p class="k-grow"><i class="k-box"></i>{i("star")}<b>{a}</b><span>{b} <em>– {c}</em></span><time>{t}</time></p>' for a, b, c, t in rows)
    over = f"""<div class="k-win k-gmail" data-at="5800">
<div class="k-gbar"><img src="/assets/logos/gmail.svg" alt="" width="22" height="22" loading="lazy"><b>Gmail</b><span class="k-gsearch">{i("search")}Search mail</span><img class="k-av k-av--g" src="/assets/demo/women-65.jpg" alt="" width="26" height="26" loading="lazy"></div>
<div class="k-gbody">
<div class="k-gside"><span class="k-compose">{i("pen")}Compose</span><span class="is-on">Inbox<b>4</b></span><span>Starred</span><span>Sent</span><span>Drafts</span></div>
<div class="k-glist"><p class="k-gtabs"><span class="is-on">Primary</span><span>Promotions</span><span>Updates</span></p>
<p class="k-grow k-grow--new" data-at="6300"><i class="k-box"></i>{i("star")}<b>Acme</b><span><b>Here is your report</b> <em>– The State of Email 2027, as promised</em></span><time>Now</time></p>
{old}</div></div></div>"""
    return stage(1, "mail", "mail", 'Email <span class="k-sep">›</span> <b>Report follow-up</b>', view,
                 tia("Plan a follow-up for people who download the report.", "Planning workflow",
                     "Built <b>Report follow-up</b>",
                     "4 emails over 5 days. The first goes out the moment someone fills the form. Approve it to start."),
                 over)


# ---------- 3. Social ----------
DAYS = ["Mon 12", "Tue 13", "Wed 14", "Thu 15", "Fri 16", "Sat 17", "Sun 18"]


def social() -> str:
    old = {0: [("li", "8:30", "Hiring: email lead")], 2: [("x", "16:00", "Office hours recap")], 4: [("ig", "11:00", "Team photo")]}
    new = {1: ("li", "9:00", "3 findings that surprised us"), 2: ("ig", "12:30", "What top teams do"), 3: ("x", "8:15", "Where budgets are going")}
    cols = []
    for d, name in enumerate(DAYS):
        chips = "".join(f'<span class="k-post k-post--old">{KIND_ICON[k]}<em>{t}</em>{txt}</span>' for k, t, txt in old.get(d, []))
        if d in new:
            k, t, txt = new[d]
            chips += f'<span class="k-post k-post--{k}" data-at="{VIEW + 300 + (d - 1) * 380}">{KIND_ICON[k]}<em>{t}</em>{txt}</span>'
        cols.append(f'<div class="k-day{" is-today" if d == 1 else ""}"><p>{name}</p>{chips}</div>')
    view = f"""<div class="k-social">
<div class="k-social__h"><b>January 12 to 18</b><span class="k-seg"><span>Day</span><span class="is-on">Week</span><span>Month</span></span><span class="k-chan">{logo("linkedin")}{IG}{XL}</span></div>
<div class="k-week">{"".join(cols)}</div>
<p class="k-best" data-at="{VIEW + 1600}">{i("spark")}Picked the hours your followers are most active</p></div>"""
    over = f"""<div class="k-win k-li" data-at="5600">
<div class="k-libar"><img src="/assets/logos/linkedin.svg" alt="" width="22" height="22" loading="lazy"><span class="k-lisearch">{i("search")}Search</span><span class="k-linav">{i("home")}{i("users")}{i("mail")}{i("bell")}</span></div>
<div class="k-lipost">
<p class="k-liwho"><span class="k-av k-av--ink">A</span><span><b>Acme</b><small>2,480 followers</small><small>Now · {i("globe", "i k-tiny")}</small></span><span class="k-lifollow">+ Follow</span></p>
<p class="k-litext">We asked 1,200 marketers what changed this year. Three answers surprised us. The biggest: 72% of your readers open email on a phone.</p>
<div class="k-liart"><small>Finding 1</small><b>72%</b><span>open email on a phone</span></div>
<p class="k-lieng"><span class="k-likes"><i class="k-r1"></i><i class="k-r2"></i><i class="k-r3"></i></span><span data-at="6200" data-count="128">128</span><em>14 comments · 9 reposts</em></p>
<p class="k-liact"><span>{i("like")}Like</span><span>{i("chat")}Comment</span><span>{i("repost")}Repost</span><span>{i("send")}Send</span></p>
</div></div>
<div class="k-win k-phone" data-at="6600">
<div class="k-igtop"><b>Instagram</b><span>{i("heart")}{i("send")}</span></div>
<p class="k-igwho"><span class="k-ring"><span class="k-av k-av--ink">A</span></span><b>acme</b><em>acme.com</em></p>
<div class="k-igart"><span class="k-art__list"><span><small>01</small>Send every week</span><span><small>02</small>Own your list</span><span><small>03</small>Measure revenue</span></span></div>
<p class="k-igact">{i("heart")}{i("chat")}{i("send")}<span class="k-fill"></span>{i("save")}</p>
<p class="k-igliked"><b>Liked by <span data-at="7000" data-count="214">214</span> others</b></p>
<p class="k-igcap"><b>acme</b> What top teams do differently, from our 2027 report.</p>
</div>"""
    return stage(2, "social", "social", 'Social <span class="k-sep">›</span> <b>Calendar</b>', view,
                 tia("Turn the report into posts for LinkedIn, Instagram and X.", "Writing 3 posts",
                     "Scheduled <b>3 posts</b>",
                     "They go out this week, at the hours your followers are most active. Here is how the LinkedIn post looks."),
                 over)


# ---------- 4. Forms ----------
def forms() -> str:
    fields = [("Full name", "Jamie Lee", "text"), ("Work email", "jamie@northwind.io", "text"), ("Company", "Northwind", "text"), ("Role", "Head of Marketing", "pick")]
    rows = "".join(
        f'<div class="k-field" data-at="{VIEW + 200 + n * 260}"><span class="k-grip">⋮⋮</span><span><small>{lab}</small><span class="k-input{" k-input--pick" if kind == "pick" else ""}">{ph}</span></span></div>'
        for n, (lab, ph, kind) in enumerate(fields))
    view = f"""<div class="k-forms">
<div class="k-build"><p class="k-build__h"><b>Report download</b><span class="k-tag k-tag--g">Live</span></p>{rows}
<span class="k-submit" data-at="{VIEW + 1300}">Get the report</span></div>
<div class="k-after"><p class="k-after__h">When someone submits</p>
<p class="k-step" data-at="{VIEW + 1600}">{logo("hubspot")}<span><b>Add to HubSpot</b><small>As a lead, source Report form</small></span><span class="k-sw is-on"></span></p>
<p class="k-step" data-at="{VIEW + 1850}">{logo("slack")}<span><b>Post in Slack</b><small>#marketing</small></span><span class="k-sw is-on"></span></p>
<p class="k-step" data-at="{VIEW + 2100}">{i("mail")}<span><b>Send the report</b><small>By email, right away</small></span><span class="k-sw is-on"></span></p>
</div></div>"""
    over = f"""<div class="k-win k-site" data-at="5400">
<div class="k-browser"><span class="k-url">{i("lock")}acme.com/report</span></div>
<div class="k-sitebody">
<div class="k-sitecopy"><p class="k-sitenav"><b>Acme</b><span>Product</span><span>Pricing</span></p><small>Free report</small><b>The 2027 State of Email</b><span>What 1,200 marketers changed this year, and what worked.</span></div>
<div class="k-siteform">
<p><small>Full name</small><span class="k-input" data-at="5900" data-type="Jamie Lee" data-dur="500"></span></p>
<p><small>Work email</small><span class="k-input" data-at="6500" data-type="jamie@northwind.io" data-dur="800"></span></p>
<p><small>Company</small><span class="k-input" data-at="7400" data-type="Northwind" data-dur="400"></span></p>
<span class="k-sitebtn" data-at="8000">Get the report</span>
</div></div>
<span class="k-cursor" data-at="5700" aria-hidden="true"></span>
</div>
<div class="k-win k-hub" data-at="8600">
<div class="k-hubbar"><img src="/assets/logos/hubspot.svg" alt="" width="20" height="20" loading="lazy"><b>Contacts</b><span class="k-hubnew">New</span></div>
<p class="k-hubwho"><img class="k-av k-av--hub" src="/assets/demo/women-26.jpg" alt="" width="40" height="40" loading="lazy" title="Jamie Lee"><span><b>Jamie Lee</b><small>jamie@northwind.io</small></span></p>
<dl class="k-hubprops"><dt>Lifecycle stage</dt><dd>Lead</dd><dt>Original source</dt><dd>Claritia, Report form</dd><dt>Company</dt><dd>Northwind</dd></dl>
</div>
<div class="k-slack" data-at="9100"><img src="/assets/logos/slack.svg" alt="" width="20" height="20" loading="lazy"><span><b>Claritia</b> <small>#marketing · now</small><span>New lead from the report form: Jamie Lee, Northwind</span></span></div>"""
    return stage(3, "forms", "form", 'Forms <span class="k-sep">›</span> <b>Report download</b>', view,
                 tia("Add a download form for the report to our site, and send new leads to HubSpot.", "Building form",
                     "Published <b>Report download</b>",
                     "It is live on acme.com/report. New leads go to HubSpot, and the team hears about them in Slack."),
                 over)


# ---------- 5. Results ----------
def results() -> str:
    bars = [18, 26, 64, 52, 40, 34, 46, 88, 72, 58, 44, 38, 30, 28]
    barhtml = "".join(f'<i style="--h:{h}%" data-at="{VIEW + 300 + n * 70}"{" class=is-hi" if h > 70 else ""}></i>' for n, h in enumerate(bars))
    src = [("linkedin", "LinkedIn", 38), ("mail", "Email", 31), ("globe", "Search", 19), ("x", "X", 12)]
    srows = "".join(
        f'<p class="k-src" data-at="{VIEW + 1300 + n * 200}">{logo("linkedin") if k == "linkedin" else (XL if k == "x" else i(k))}<span>{name}</span><span class="k-srcbar"><i style="--w:{p}%"></i></span><b>{p}%</b></p>'
        for n, (k, name, p) in enumerate(src))
    view = f"""<div class="k-results">
<div class="k-kpis">
<p><small>Downloads</small><b data-at="{VIEW}" data-count="412">412</b><em class="k-up">{i("up")}24%</em></p>
<p><small>New leads</small><b data-at="{VIEW + 150}" data-count="186">186</b><em class="k-up">{i("up")}31%</em></p>
<p><small>Pipeline</small><b data-at="{VIEW + 300}" data-count="48" data-pre="$" data-suf="k">$48k</b><em class="k-up">{i("up")}18%</em></p>
</div>
<div class="k-chart"><p><b>Downloads by day</b><span class="k-mu">Jan 11 to 24</span></p><div class="k-bars">{barhtml}</div></div>
<div class="k-srcs"><p class="k-srcs__h">Where downloads came from</p>{srows}</div>
</div>"""
    over = f"""<div class="k-win k-ga" data-at="5600">
<div class="k-gabar"><img src="/assets/logos/googleanalytics.svg" alt="" width="20" height="20" loading="lazy"><b>Analytics</b><span class="k-mu">acme.com</span></div>
<p class="k-gah"><small>Sessions · utm_campaign = state-of-email</small><b data-at="5800" data-count="9214">9,214</b></p>
<svg class="k-line" viewBox="0 0 300 90" preserveAspectRatio="none" aria-hidden="true"><path class="k-line__a" d="M0 80 L25 74 L50 70 L75 52 L100 58 L125 40 L150 44 L175 30 L200 34 L225 18 L250 24 L275 12 L300 16 L300 90 L0 90Z"/><path class="k-line__p" data-at="5800" pathLength="1" d="M0 80 L25 74 L50 70 L75 52 L100 58 L125 40 L150 44 L175 30 L200 34 L225 18 L250 24 L275 12 L300 16"/></svg>
</div>"""
    return stage(4, "results", "chart", 'Campaigns <span class="k-sep">›</span> <b>State of Email 2027</b> <span class="k-sep">›</span> Results', view,
                 tia("How did the launch do?", "Reading 5 reports", "Read <b>5 reports</b>",
                     "412 downloads and 186 new leads. LinkedIn brought 38% of them, so I moved it first in next month's plan."),
                 over)


TABS = [
    ("Campaign", "Give Claritia a campaign goal. It writes the blog post, the emails, the social posts and the webinar invite.", campaign),
    ("Email", f'Plan an email workflow: which email goes out, when, and what to send next. Emails land in <u>Gmail</u> {logo("gmail", cls="k-inl")} and <u>Outlook</u> {logo("outlook", "jpg", "k-inl")}.', email),
    ("Social", f'Write posts for <u>LinkedIn</u> {logo("linkedin", cls="k-inl")}, <u>Instagram</u> {IG.replace("k-ig", "k-inl")} and <u>X</u> {XL.replace("k-x", "k-inl")} and schedules each one.', social),
    ("Forms", f'A form on your site sends each new lead to <u>HubSpot</u> {logo("hubspot", cls="k-inl")} and <u>Slack</u> {logo("slack", cls="k-inl")}.', forms),
    ("Results", f'Claritia reads <u>Google Analytics</u> {logo("googleanalytics", cls="k-inl")} and shows the visits and leads from each piece.', results),
]


def section() -> str:
    names = "".join(
        f'<button type="button" class="sp-verb{" is-on" if n == 0 else ""}" data-tab="{n}"><small>0{n + 1}</small><b>{name}</b></button>'
        for n, (name, _say, _fn) in enumerate(TABS))
    steps = "".join(
        f'<div class="sp-step{" is-on" if n == 0 else ""}"><p class="sp-step__m"><small>0{n + 1}</small>{name}</p><p class="sp-step__say">{say}</p>{fn()}</div>'
        for n, (name, say, fn) in enumerate(TABS))
    return f"""<section class="sp-sec sp-verbs" id="how" aria-labelledby="how-h">
<div class="sp-frame">
<div class="sp-verbs__head"><h2 class="sp-h2 sp-h2--xl" id="how-h">One agent for every email, post and form.</h2>
<p class="sp-lead">Say what you want. It plans the campaign, writes each piece, posts and sends it at the right time, and learns from what happened.</p></div>
<div class="sp-verbs__track"><div class="sp-verbs__pin">
<nav class="sp-verblist" aria-label="What Claritia does">{names}</nav>
<div class="sp-steps">{steps}</div>
</div></div>
</div>
</section>"""


TAB_ICON = {"Campaign": "flag", "Email": "mail", "Social": "social", "Forms": "form", "Results": "chart"}
# (one line under the name, the page it links to, the link's words)
TAB_PAGE = {
    "Campaign": ("Plan every launch, end to end", "/platform/campaigns/", "Campaigns"),
    "Email": ("Workflows and sends in your brand", "/platform/email/", "Email"),
    "Social": ("Write once, post everywhere", "/platform/social/", "Social"),
    "Forms": ("Turn visitors into leads", "/platform/forms/", "Forms"),
    "Results": ("See what each piece brought in", "/platform/campaigns/", "Results"),
}


def hero() -> str:
    """The demo under the hero: the five tabs in a column beside one stage at a time. Each tab plays its scene, then the
    next one starts. Each tab also links to its page."""
    tabs = "".join(
        f'<div class="sp-dtabw{" is-on" if n == 0 else ""}"><button type="button" class="sp-dtab{" is-on" if n == 0 else ""}" data-tab="{n}" aria-pressed="{"true" if n == 0 else "false"}">'
        f'<span class="sp-dtab__ic">{i(TAB_ICON[name])}</span><span class="sp-dtab__t"><b>{name}</b><small>{TAB_PAGE[name][0]}</small></span>'
        f'<span class="sp-dtab__bar" aria-hidden="true"></span></button>'
        f'<a class="sp-dtab__go" href="{TAB_PAGE[name][1]}">See {TAB_PAGE[name][2]}{i("arrow")}</a></div>'
        for n, (name, _say, _fn) in enumerate(TABS))
    stages = "".join(
        f'<div class="sp-dstage{" is-on" if n == 0 else ""}"><p class="sp-dsay">{say}</p>{fn()}</div>'
        for n, (name, say, fn) in enumerate(TABS))
    return f"""<div class="sp-demo" id="demo">
<div class="sp-dtabs" role="group" aria-label="What Claritia does">{tabs}</div>
<div class="sp-dstages">{stages}</div>
</div>"""
