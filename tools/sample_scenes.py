"""The animated demo on the home page: five tabs (Campaign, Email, Social, Forms, Results). Each tab is a stage with the
Claritia app as it looks today (its sidebar, a real page and Tia, drawn by tools/app_ui.py) and, at the end, the real
screen where the work lands (Gmail, LinkedIn, Instagram, a website form, HubSpot, Slack, Google Analytics). Timing lives
in data attributes, read by assets/sample.js:
  data-at="ms"    shown at this time        data-off="ms"   hidden at this time
  data-type="..." typed out (data-dur ms)   data-clear="ms" emptied at this time
  data-count="n"  counts up (data-pre, data-suf)
  data-live       this step only happens while the scene plays; the finished picture leaves it out
Without JavaScript, or with reduced motion, every stage shows its finished state."""
import html

import app_ui
from app_ui import composer, ic, made, sidebar, tile, work

esc = lambda s: html.escape(s, quote=True)

SEND = 1600      # the prompt leaves the input
BUSY = 1900      # Tia starts working
VIEW = 2300      # the app switches from the start screen to the result
DONE = 4000      # Tia says what she did
SAY = 4200       # Tia's reply starts typing


def i(name: str, cls: str = "i") -> str:
    return f'<svg class="{cls}" aria-hidden="true"><use href="#sp-{name}"/></svg>'


def logo(name: str, ext: str = "svg", cls: str = "k-lg") -> str:
    return f'<img class="{cls}" src="/assets/logos/{name}.{ext}" alt="" width="16" height="16" loading="lazy">'


IG = '<img class="k-ig" src="/assets/logos/instagram.svg" alt="" width="16" height="16" loading="lazy">'
XL = '<img class="k-x" src="/assets/logos/x.svg" alt="" width="16" height="16" loading="lazy">'
NET = {"li": logo("linkedin"), "x": XL, "ig": IG}


def head(icon: str, hue: str, title: str, crumb: str = "", right: str = "", by_tia: bool = False) -> str:
    """A page's header: its colored tile, where it sits, its name, Tia's mark when she made it, and the buttons."""
    return (f'<div class="au-head">{tile(icon, hue, "au-tile--lg")}{f"<span class=au-head__c>{crumb} /</span>" if crumb else ""}<b>{title}</b>{app_ui.TIA_S if by_tia else ""}'
            f'<span class="au-gap"></span>{right}</div>')


def btn(label: str, icon: str = "", cls: str = "", more: str = "") -> str:
    return f'<span class="au-btn{" " + cls if cls else ""}">{icon}{label}{more}</span>'


def tag(text: str, tone: str) -> str:
    return f'<span class="au-tag au-tag--{tone}">{text}</span>'


def stage(n: int, cls: str, on: str, start: str, page: str, chat: str, over: str) -> str:
    """One scene: the app window with a page and Tia beside it, then whatever opens on top."""
    return f"""<div class="k k--{cls}" data-scene="{n}"><div class="au-app">{sidebar(on)}
<div class="au-panel"><div class="au-page">
<div class="k-view k-empty" data-off="{VIEW}">{app_ui.tia(96)}<b>{start}</b><span>Tell Tia what you need</span></div>
<div class="k-view k-page" data-at="{VIEW}">{page}</div>
</div>{chat}</div></div>{over}</div>"""


def tia(start: str, about: str, ask: str, busy: str, skill: str, say: str, after: str) -> str:
    """Tia's panel, first about the page you start on, then about what she made: your message, Tia at work, then the skill she used, her reply and what she made."""
    typed = f'<span class="k-in__t" data-type="{esc(ask)}" data-at="0" data-dur="1300" data-clear="{SEND}"></span>'
    now = about if start == about else f'<span data-off="{VIEW}">{start}</span><span class="k-now" data-at="{VIEW}">{about}</span>'
    return f"""<div class="au-tia">
<div class="au-tia__top">{app_ui.tia(24)}<b>Tia</b><span>{now}</span><span class="au-gap"></span>{ic("plus")}{ic("x")}</div>
<div class="k-chat">
<p class="k-you" data-at="{SEND}">{esc(ask)}</p>
<div class="k-work" data-at="{BUSY}" data-off="{DONE}">{app_ui.tia(26, "thinking")}<p class="k-busy">{busy}...</p></div>
<div class="k-reply" data-at="{DONE}">{app_ui.tia(26, "happy")}<div>
<p class="k-did">{ic("box")}Used {skill}</p>
<p class="k-say" data-at="{SAY}" data-type="{esc(say)}" data-dur="1300">{esc(say)}</p>
<div class="k-after" data-at="{SAY + 1200}">{after}</div></div></div>
</div>
{composer(now, typed)}</div>"""


# ---------- 1. Campaign: the campaign's Overview, with the drafts Tia wrote ----------
DRAFTS = [
    ("blog", ic("book"), "Blog post", "The State of Email 2027", "Jan 11",
     '<small>2027 report</small><b class="k-art__big">The State<br>of Email</b><span class="k-art__tiles"></span>'),
    ("mail", ic("mail"), "Email", "The report is here", "Jan 11",
     '<span class="k-art__paper"><b>1,200 marketers told us</b><i></i><i></i><i class="k-short"></i></span>'),
    ("li", NET["li"], "LinkedIn post", "3 findings that surprised us", "Jan 12",
     '<b class="k-art__num">72%</b><span class="k-art__cap">read on a phone</span>'),
    ("x", NET["x"], "X post", "Where budgets are going", "Jan 12",
     '<b class="k-art__num">2x</b><span class="k-art__cap">more for email</span>'),
]
OK = 7000  # you approve the drafts


def tabs(on: str) -> str:
    items = [("Overview", "home", ""), ("Tasks", "checks", "3"), ("Pieces", "layers", "5"), ("Calendar", "calendar", ""), ("Docs", "file", ""), ("Results", "chart", ""), ("Activity", "history", "")]
    return '<p class="k-tabs">' + "".join(f'<span{" class=is-on" if t == on else ""}>{ic(c)}{t}{f"<em>{n}</em>" if n else ""}</span>' for t, c, n in items) + "</p>"


def facts(status: str, tone: str, n: int, goal: int, count: str = "") -> str:
    return (f'<p class="k-facts">{tag(status, tone)}<span>Jan 11 <em>to</em> Jan 13</span><span><img src="/assets/demo/men-32.jpg" alt="" width="18" height="18" loading="lazy">Alex Kim</span>'
            f'<span>{ic("target")}<i class="k-meter"><i style="--w:{round(100 * n / goal)}%"></i></i><b{count}>{n}</b><em>/ {goal} sign-ups</em></span><span class="k-facts__on">{ic("mail")}{NET["li"]}{XL}{IG}</span></p>')


def campaign() -> str:
    rows = "".join(
        f"""<div class="k-draft" data-at="{VIEW + 400 + n * 260}"><span class="k-art k-art--{k}">{art}</span>
<span class="k-draft__t"><b>{title}</b><small>{icon}{kind}<i></i>{date}</small></span>
<span class="k-draft__do" data-off="{OK + 300 + n * 160}" data-live>{btn("Change", ic("pencil"), "au-btn--bare")}{btn("Approve", ic("check"))}</span>
<span class="k-draft__ok" data-at="{OK + 300 + n * 160}" data-live>{tag("Scheduled", "blue")}</span></div>"""
        for n, (k, icon, kind, title, date, art) in enumerate(DRAFTS))
    page = f"""{head("megaphone", "pink", "State of Email 2027", "Campaigns", ic("star") + ic("dots"), True)}
<div class="k-camp">{facts("Planning", "orange", 0, 250)}{tabs("Overview")}
<p class="k-todo"><b>Action items</b><i class="k-meter"><i style="--w:80%"></i></i>4 of 5 written</p>
<div class="k-card"><p class="k-card__h">{app_ui.tia(24)}<b>Tia wrote 4 drafts</b><span class="k-all" data-at="{VIEW + 1500}"><span data-off="{OK + 1000}" data-live>{btn("Approve all 4", ic("check"), "au-btn--ink")}</span><span class="k-tap" data-at="{OK - 900}" data-off="{OK + 900}" data-live></span></span></p>{rows}</div>
<div class="k-card k-next" data-at="{VIEW + 1700}"><span class="k-next__d"><b>Jan 13</b><small>Wed</small></span><span class="k-next__i">{IG}</span><span class="k-draft__t"><b>What top teams do</b><small>Instagram carousel{ic("clock")}12:30</small></span>{btn("Write", app_ui.TIA_S)}</div>
</div>"""
    return stage(0, "camp", "campaigns", "Plan your next campaign", page,
                 tia("Campaigns", "State of Email 2027", "Our State of Email report is ready. Can you plan the launch?", "Planning the launch",
                     "Plan a campaign",
                     "Here's the plan: 5 pieces from Jan 11 to 13. I wrote 4 of them from your report. Nothing goes out until you approve it.",
                     made("Created", "Campaign", "State of Email 2027")), "")


# ---------- 2. Email: the workflow editor ----------
def email() -> str:
    letter = '<span class="k-mini"><i></i><b></b><em></em><em></em><em class="k-short"></em></span>'

    def node(at: int, tone: str, icon: str, kind: str, line: str, art: str = "") -> str:
        return f'<div class="k-node" data-at="{at}"><span class="k-node__i k-node__i--{tone}">{ic(icon)}</span><span><b>{kind}</b><small>{line}</small></span>{art}</div>'

    def add(at: int) -> str:
        return f'<span class="k-wire" data-at="{at}">{ic("plus")}</span>'

    v = VIEW
    page = f"""{head("mail", "amber", "Report follow-up", "Workflows", f'<span class="k-hide">{tag("Draft", "gray")}</span><span class="k-saved k-hide">Saved</span><span class="k-tools">{ic("undo")}{ic("redo")}{ic("history")}</span>{btn("Test", ic("play"))}{btn("Publish", ic("globe"), "au-btn--ink")}')}
<div class="k-flow">
<div class="k-node k-node--start" data-at="{v + 200}"><p>{ic("bolt")}Trigger</p><b>Form submitted</b><small>Report download</small></div>{add(v + 400)}
{node(v + 500, "sage", "mail", "Send email", "&ldquo;Here is your report&rdquo;", letter)}{add(v + 750)}
{node(v + 850, "orange", "clock", "Delay", "2 days, then at 9:00 AM")}{add(v + 1050)}
{node(v + 1150, "lilac", "branch", "If/else branch", "If they opened the first email")}
<div class="k-split" data-at="{v + 1400}"><i class="k-split__w"></i>
<div><p>Yes</p>{node(v + 1500, "sage", "mail", "Send email", "&ldquo;3 findings you may have missed&rdquo;", letter)}{add(v + 1800)}</div>
<div><p>No</p>{node(v + 1700, "sage", "mail", "Send email", "&ldquo;Your report is waiting&rdquo;", letter)}{add(v + 1900)}</div></div>
<span class="k-zoom">{ic("minus")}97%{ic("plus")}</span>
</div>"""
    rows = [("Team calendar", "Your week ahead", "4 meetings", "8:41 AM"),
            ("Receipts", "Your December invoice", "Thank you", "Yesterday"),
            ("Product updates", "New in December", "Five time savers", "Dec 16")]
    old = "".join(f'<p class="k-grow"><i class="k-box"></i>{i("star")}<b>{a}</b><span>{b} <em>– {c}</em></span><time>{t}</time></p>' for a, b, c, t in rows)
    over = f"""<div class="k-win k-gmail" data-at="5800">
<div class="k-gbar"><img src="/assets/logos/gmail.svg" alt="" width="22" height="22" loading="lazy"><b>Gmail</b><span class="k-gsearch">{i("search")}Search mail</span><img class="k-av k-av--g" src="/assets/demo/women-65.jpg" alt="" width="26" height="26" loading="lazy"></div>
<div class="k-gbody">
<div class="k-gside"><span class="k-compose">{i("pen")}Compose</span><span class="is-on">Inbox<b>4</b></span><span>Starred</span><span>Sent</span><span>Drafts</span></div>
<div class="k-glist"><p class="k-gtabs"><span class="is-on">Primary</span><span>Promotions</span><span>Updates</span></p>
<p class="k-grow k-grow--new" data-at="6300"><i class="k-box"></i>{i("star")}<b>Acme</b><span><b>Here is your report</b> <em>– The State of Email 2027</em></span><time>Now</time></p>
{old}</div></div></div>"""
    return stage(1, "mail", "emails", "Write to the right people", page,
                 tia("Workflows", "Report follow-up", "Plan a follow-up for people who download the report.", "Building the workflow",
                     "Create a workflow",
                     "I built it as a draft: 3 emails over 2 days. It splits on who opened the first one. Publish it when it looks right.",
                     made("Created", "Workflow", "Report follow-up")),
                 over)


# ---------- 3. Social: the calendar ----------
def social() -> str:
    old = {5: ("x", "16:00", "Office hours recap", "gray"), 7: ("li", "08:30", "Hiring: email lead", "gray"), 21: ("ig", "11:00", "Team photo", "sky")}
    new = {12: [("li", "09:00", "3 findings that surprised us", "sky"), ("x", "10:15", "Where budgets are going", "sun")], 13: [("ig", "12:30", "What top teams do", "plum")]}
    today, at, cells = 11, VIEW + 500, []

    def post(k: str, t: str, title: str, tone: str, mark: str, cls: str = "", when: str = "") -> str:
        return f'<span class="k-post{cls}"{when}><i class="k-post__s k-post__s--{tone}">{ic("lines")}</i><span><small><b>{t}</b>{NET[k]}{mark}</small><em>{title}</em></span></span>'

    for d in range(4, 25):
        chips = ""
        if d in old:
            k, t, title, tone = old[d]
            chips = post(k, t, title, tone, ic("checks" if d < today else "clock"), " k-post--old" if d < today else "")
        for k, t, title, tone in new.get(d, []):
            chips += post(k, t, title, tone, ic("pencil"), " k-post--new", f' data-at="{at}"')
            at += 380
        cells.append(f'<div class="k-day{" is-past" if d < today else ""}{" is-today" if d == today else ""}"><p>{d}</p>{chips}</div>')
    names = "".join(f"<span>{d}</span>" for d in ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"])
    page = f"""{head("calendar", "sky", "Calendar", "", btn("Approve 3", ic("check")) + btn("New post", ic("plus"), "au-btn--ink"))}
<div class="k-bar">{ic("left")}{ic("right")}<b>January 2027</b>{btn("Today", ic("calendar"), "k-hide")}<span class="au-gap"></span>{NET["li"]}{XL}{IG}{btn("Fill with Tia", app_ui.TIA_S)}<span class="k-seg"><span class="is-on">{ic("calendar")}Month</span><span>{ic("columns")}Week</span><span class="k-hide">{ic("lines")}List</span></span></div>
<div class="k-week">{names}</div>
<div class="k-month">{"".join(cells)}</div>"""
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
    return stage(2, "social", "social", "Plan your next post", page,
                 tia("Calendar", "Calendar", "Turn the report into posts for LinkedIn, Instagram and X.", "Writing 3 posts",
                     "Write social posts",
                     "I wrote 3 posts and gave each one a time this week. They go out once you approve them.",
                     made("Created", "Social post", "3 findings that surprised us")),
                 over)


# ---------- 4. Forms: a chat with the form Tia made beside it ----------
def forms() -> str:
    fields = [("Full name", ""), ("Work email", ""), ("Company", ""), ("Role", "Pick one")]
    rows = "".join(f'<div class="k-field" data-at="{VIEW + 400 + n * 220}"><b>{lab}</b><span{" class=k-pick" if ph else ""}>{ph}</span></div>' for n, (lab, ph) in enumerate(fields))
    page = f"""{head("chat", "lilac", "Report download form", "", ic("pencil") + ic("dots"))}
<p class="k-sub">{tile("form", "sage")}<b>Report download</b><span class="k-swap"><span data-off="5200" data-live>{tag("Draft", "gray")}</span><span data-at="5200" data-live>{tag("Live", "green")}</span></span><span class="au-gap"></span>{btn("Edit", ic("pencil"))}{ic("x")}</p>
<div class="k-desk"><div class="k-paper" data-at="{VIEW + 200}"><p class="k-paper__h">Get the State of Email report</p><p class="k-paper__p">What 1,200 marketers changed this year, and what worked.</p>
<div class="k-paper__f">{rows}</div><span class="k-submit" data-at="{VIEW + 1300}">Get the report</span></div></div>"""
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
    return stage(3, "forms", "chat", "Assign a task to Tia", page,
                 tia("New chat", "Report download", "Make a download form for the report, and send new leads to HubSpot.", "Building the form",
                     "Build a lead form",
                     "Your form is ready. Once it's live, each new lead goes to HubSpot and your team hears about it in Slack.",
                     work("form", "sage", "Report download", "Form · Created")),
                 over)


# ---------- 5. Results: the campaign's Results tab ----------
def results() -> str:
    src = [(NET["li"], "LinkedIn", "3 findings that surprised us", 71), (ic("mail"), "Email", "The report is here", 58),
           (ic("globe"), "Google", "The State of Email 2027", 35), (XL, "X", "Where budgets are going", 22)]
    rows = "".join(
        f'<div class="k-src" data-at="{VIEW + 600 + n * 260}"><span>{icon}<b>{name}</b></span><span>{piece}</span><span><i class="k-meter"><i style="--w:{round(100 * v / 71)}%"></i></i><b data-at="{VIEW + 600 + n * 260}" data-count="{v}">{v}</b></span></div>'
        for n, (icon, name, piece, v) in enumerate(src))
    page = f"""{head("megaphone", "pink", "State of Email 2027", "Campaigns", ic("star") + ic("dots"), True)}
<div class="k-camp">{facts("Live", "green", 186, 250, f' data-at="{VIEW + 200}" data-count="186"')}{tabs("Results")}
<p class="k-todo"><b>Sign-up sources</b></p>
<div class="k-card k-srcs"><div class="k-src k-src--h"><span>Source</span><span>Piece</span><span>Sign-ups</span></div>{rows}</div>
</div>"""
    over = f"""<div class="k-win k-ga" data-at="5600">
<div class="k-gabar"><img src="/assets/logos/googleanalytics.svg" alt="" width="20" height="20" loading="lazy"><b>Analytics</b><span class="k-mu">acme.com</span></div>
<p class="k-gah"><small>Sessions · utm_campaign = state-of-email</small><b data-at="5800" data-count="9214">9,214</b></p>
<svg class="k-line" viewBox="0 0 300 90" preserveAspectRatio="none" aria-hidden="true"><path class="k-line__a" d="M0 80 L25 74 L50 70 L75 52 L100 58 L125 40 L150 44 L175 30 L200 34 L225 18 L250 24 L275 12 L300 16 L300 90 L0 90Z"/><path class="k-line__p" data-at="5800" pathLength="1" d="M0 80 L25 74 L50 70 L75 52 L100 58 L125 40 L150 44 L175 30 L200 34 L225 18 L250 24 L275 12 L300 16"/></svg>
</div>"""
    return stage(4, "results", "campaigns", "Plan your next campaign", page,
                 tia("State of Email 2027", "State of Email 2027", "How did the launch do?", "Reading the results", "Review results",
                     "186 sign-ups so far, 74% of your goal. LinkedIn brought in 71 of them, more than any other piece. I'd plan 2 more posts there.",
                     ""),
                 over)


TABS = [
    ("Campaign", "Give Tia a campaign goal. Tia plans it and writes the blog post, the email and the social posts.", campaign),
    ("Email", f'Tia plans an email workflow: which email goes out, when, and what to send next. Emails land in <u>Gmail</u> {logo("gmail", cls="k-inl")} and <u>Outlook</u> {logo("outlook", "jpg", "k-inl")}.', email),
    ("Social", f'Tia writes posts for <u>LinkedIn</u> {logo("linkedin", cls="k-inl")}, <u>Instagram</u> {IG.replace("k-ig", "k-inl")} and <u>X</u> {XL.replace("k-x", "k-inl")} and schedules each one.', social),
    ("Forms", f'Ask Tia for a form. It sends each new lead to <u>HubSpot</u> {logo("hubspot", cls="k-inl")} and <u>Slack</u> {logo("slack", cls="k-inl")}.', forms),
    ("Results", f'Tia reads <u>Google Analytics</u> {logo("googleanalytics", cls="k-inl")} and shows the visits and leads from each piece.', results),
]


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
    """The demo under the hero: the five tabs in a column that stays put while the five stages scroll past it. On small
    screens the tabs sit on top and show one stage at a time (assets/sample.js). Each tab also links to its page."""
    tabs = "".join(
        f'<div class="sp-dtabw{" is-on" if n == 0 else ""}"><button type="button" class="sp-dtab{" is-on" if n == 0 else ""}" data-tab="{n}" aria-pressed="{"true" if n == 0 else "false"}">'
        f'<span class="sp-dtab__ic">{i(TAB_ICON[name])}</span><span class="sp-dtab__t"><b>{name}</b><small>{TAB_PAGE[name][0]}</small></span>'
        f'<span class="sp-dtab__bar" aria-hidden="true"></span></button>'
        f'<a class="sp-dtab__go" href="{TAB_PAGE[name][1]}"><span>See {TAB_PAGE[name][2]}{i("arrow")}</span></a></div>'
        for n, (name, _say, _fn) in enumerate(TABS))
    stages = "".join(
        f'<div class="sp-dstage{" is-on" if n == 0 else ""}"><p class="sp-dsay">{say}</p>{fn()}</div>'
        for n, (name, say, fn) in enumerate(TABS))
    return f"""<div class="sp-demo" id="demo">
<div class="sp-dtabs" role="group" aria-label="What Claritia does">{tabs}</div>
<div class="sp-dstages">{stages}</div>
</div>"""
