"""App windows for every page but the home page: thirteen drawn here, plus the ones on the home page
(tools/home_workspace.py). WIN names each one with the headline and lines that go beside it; row() lays one out next to
its words. Each window shows what the app does today. Everything in these stacks in normal flow, so words can't collide."""
import home_workspace as ws
from home_workspace import at, av, bar, field, icon, lg, node, pic, tag

ICON = {n: icon(f"sp-{n}") for n in ("mail", "form", "check", "cal", "users", "flow", "spark", "chart", "pen", "search", "send", "bolt", "flag", "lock", "page", "link", "globe", "star", "heart")}
CLARITIA = '<i class="rw-by"><svg aria-hidden="true"><use href="#mark"/></svg></i>'
line = '<svg class="rw-w" viewBox="0 0 2 30" aria-hidden="true"><path d="M1 0V30"/><path class="go" d="M1 0V30"/></svg>'
row_ = lambda d, html, cls="": at(d, html, f"rw-li {cls}")
stack = lambda *parts: f'<div class="rw-stack">{"".join(parts)}</div>'
card = lambda *parts, cls="": f'<div class="rw-c rw-card {cls}">{"".join(parts)}</div>'
toast = lambda d, html: at(d, html, "rw-c rw-say")

# ---------- Email ----------
_ver = lambda letter, subject, pct, d, win=False: (
    f'<div class="rw-ver{" is-win" if win else ""}"><p><b>{letter}</b>{at(2.2, ICON["check"] + "Winner", "rw-tag rw-tag--g", "span") if win else ""}</p>'
    f'<h4>{subject}</h4>{pic("cafe-desserts" if win else "cappuccino")}<p class="rw-ver__n"><small>Clicked</small><b>{pct}%</b></p><span class="rw-m"><i style="--w:{float(pct) * 16:.0f}%"></i></span></div>')
ab = stack(card(bar("April news", tag("A/B test", "b")), f'<div class="rw-vers">{_ver("A", "Your April update", "3.1", .3)}{_ver("B", "3 things that changed in April", "4.6", .5, True)}</div>'),
           toast(2.8, ICON["send"] + "<span><b>Version B went to everyone else</b><small>The test used 20% of the list</small></span>"))

welcome = stack(f'<div class="rw-flow rw-flow--c">{at(.2, node(lg("shopify.svg"), "New customer", "Shopify"))}{line}{at(.6, node(ICON["mail"], "Send email", "Welcome to Northwind"))}{line}'
                f'{at(1, node(ICON["cal"], "Delay", "2 days"))}{line}{at(1.4, node(ICON["mail"], "Send email", "How we roast your coffee"))}{line}{at(1.8, node(ICON["mail"], "Send email", "15% off your next bag"))}</div>',
                toast(2.4, ICON["bolt"] + "<span><b>Live</b><small>Starts with the next new customer</small></span>"))

_p = lambda d, who, name, note: row_(d, f"{av(who)}<span><b>{name}</b><small>{note}</small></span>", "rw-li--p")
audience = stack(at(.1, ICON["spark"] + '<span class="ty" style="--n:48">Bought twice, but nothing in the last 90 days</span>', "rw-c rw-line"),
                 card(bar("Quiet regulars", tag("Segment", "b")),
                      at(1.2, f'<span class="rw-chip">Orders <b>2 or more</b></span><span class="rw-chip">Last order <b>over 90 days ago</b></span>', "rw-chips"),
                      _p(1.5, "women-65", "Nina Ross", "2 orders, last one in August"), _p(1.65, "men-46", "Dev Patel", "4 orders, last one in July"), _p(1.8, "women-26", "Sara Ortiz", "3 orders, last one in September"),
                      at(2.1, "<b>312 people</b><small>New matches join on their own</small>", "rw-foot")))

# ---------- Campaigns ----------
_piece = lambda ic, name, c="": f'<span class="rw-piece rw-piece--{c}">{ic}{name}</span>'
_day = lambda d, w, n, *ps: row_(d, f'<span class="rw-day"><small>{w}</small><b>{n}</b></span><span class="rw-pieces">{"".join(ps)}</span>', "rw-li--d")
calendar = stack(at(.1, ICON["spark"] + '<span class="ty" style="--n:39">Launch our spring menu to past customers</span>', "rw-c rw-line"),
                 card(bar("Spring menu", tag("9 pieces")),
                      _day(1.2, "Mon", 9, _piece(ICON["form"], "Tasting sign-up", "f"), _piece(lg("linkedin.svg"), "The story")),
                      _day(1.4, "Tue", 10, _piece(ICON["mail"], "First look", "m"), _piece(lg("instagram.svg"), "Teaser")),
                      _day(1.6, "Wed", 11, _piece(lg("facebook.svg"), "Meet the chef")),
                      _day(1.8, "Thu", 12, _piece(ICON["mail"], "The menu is here", "m"), _piece(lg("x.svg"), "It’s live")),
                      _day(2, "Fri", 13, _piece(ICON["mail"], "Last seats", "m"), _piece(lg("instagram.svg"), "Behind the bar"))))

_task = lambda d, done, name, note, who, t, c="g": row_(d, f'<i class="rw-box{" is-done" if done else ""}">{ICON["check"] if done else ""}</i><span><b>{name}</b><small>{note}</small></span>{who}{tag(t, c)}', "rw-li--t")
tasks = stack(card(bar("Spring menu", "3 of 5 done"),
                   _task(.2, True, "Write the launch email", "Due Monday", CLARITIA, "Done"), _task(.35, True, "Draft 6 posts", "Due Monday", CLARITIA, "Done"),
                   _task(.5, True, "Pick the menu photos", "Due Tuesday", av("women-65"), "Done"), _task(.65, False, "Check the sign-up form", "Due Wednesday", av("men-46"), "In review", "b"),
                   _task(.8, False, "Print the table cards", "Due Thursday", av("women-90"), "To do", "x")),
              toast(1.6, f'{CLARITIA}<span><b>Both drafts are ready for you</b><small>Nothing goes out until you approve it</small></span>'))

_won = lambda d, ic, name, n, w: row_(d, f'{ic}<b>{name}</b><span class="rw-m"><i style="--w:{w}%"></i></span><b class="rw-num">{n}</b>', "rw-li--w")
results = stack(card(at(.1, "<small>Sign-ups from Spring menu</small><b>214</b><em>in 14 days</em>", "rw-big"),
                     _won(.5, ICON["mail"], "The menu is here", 96, 96), _won(.65, lg("instagram.svg"), "Teaser", 58, 58), _won(.8, lg("linkedin.svg"), "The story", 37, 37), _won(.95, ICON["mail"], "First look", 23, 23)),
                toast(2, ICON["spark"] + "<span><b>The launch day email won the most sign-ups</b><small>Want to send it again to people who missed it?</small></span>"))

# ---------- Social ----------
_on = {2: ["linkedin"], 4: ["instagram", "x"], 7: ["facebook"], 9: ["linkedin", "x"], 11: ["instagram"], 15: ["linkedin"], 16: ["instagram", "facebook"], 18: ["x"], 22: ["linkedin"], 24: ["instagram"], 25: ["facebook"], 29: ["linkedin", "instagram"]}
month = stack(card(bar("March", tag("16 posts")), '<div class="rw-month">' + "".join(f"<small>{d}</small>" for d in ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"))
                   + "".join(f'<span><small>{n}</small>' + (at(.3 + n * .05, "".join(lg(f"{x}.svg") for x in _on[n]), "rw-dayl") if n in _on else "") + "</span>" for n in range(1, 32)) + "</div>"),
              toast(2.2, ICON["cal"] + "<span><b>March is full</b><small>Each post goes out when your followers are online</small></span>"))

# ---------- Forms ----------
landing = stack(at(.1, ICON["spark"] + '<span class="ty" style="--n:38">A page for our tasting night on March 12</span>', "rw-c rw-line"),
                card(f'<p class="rw-url"><i></i><i></i><i></i><span>northwind.example/tasting</span></p>{at(1.2, pic("cafe-desserts"), "rw-heroimg")}',
                     f'<div class="rw-land">{at(1.4, "<h4>Taste the spring menu first</h4><p>One evening, five courses and 20 seats.</p>")}{at(1.7, field("Your email", "jamie@example.com") + "<span class=rw-go>Save my seat</span>", "rw-inline")}</div>'))

# ---------- Claritia AI ----------
_note = lambda d, ic, h, t, who: at(d, f"<p>{ic}<b>{h}</b></p><span>{t}</span><small>{who}</small>", "rw-c rw-note")
notes = stack(card(bar("Notes", tag("Saved")), cls="rw-card--bar"),
              _note(.3, ICON["pen"], "How we sound", "Warm and short. We say “bag”, never “unit”, and we don’t shout.", "Learned from your website"),
              _note(.6, ICON["users"], "Who we write for", "People who brew at home, mostly before work. They like knowing where a coffee comes from.", "Edited by Maya"),
              _note(.9, ICON["flag"], "This spring", "Fill the tasting on March 12 and win back regulars who went quiet.", "Added from your chat"))
confirm = stack(at(.1, "Send the spring email to our regulars.", "rw-c rw-bub"),
                card(f'<div class="rw-ask2">{CLARITIA}<span><b>Send this email?</b><small>I’ll wait for your yes.</small></span></div>',
                     at(.9, "<small>Subject</small><b>The menu is here</b>", "rw-kv"), at(1.05, "<small>Goes to</small><b>Regulars, 2,410 people</b>", "rw-kv"), at(1.2, "<small>When</small><b>Thursday at 9:00</b>", "rw-kv"),
                     at(1.5, "<span class='rw-go'>Approve and schedule</span><span class='rw-no'>Change something</span>", "rw-btns")))


def _agent(logo, name, me, tool, say, body):
    """Another assistant (Claude, ChatGPT, Cursor) using Claritia."""
    return stack(card(f'<div class="rw-bar">{lg(logo)}<b>{name}</b><span>{ICON["link"]}Claritia connected</span></div>',
                      f'<div class="rw-talkto">{at(.2, me, "rw-me")}{at(1, ICON["check"] + tool, "rw-tick")}{at(1.4, say, "rw-ai")}{at(1.8, body, "rw-ans")}</div>'))


_a = lambda *cells: '<p>' + "".join(f"<span>{c}</span>" for c in cells) + "</p>"
in_claude = _agent("claude.svg", "Claude", "Plan next week’s posts for our spring menu.", "Used Claritia to plan 4 posts", "Four posts are on your calendar. Each one waits for your yes.",
                   _a(lg("linkedin.svg"), "<b>The story behind the menu</b>", "Mon 9:00") + _a(lg("instagram.svg"), "<b>A first look at the plates</b>", "Tue 12:30") + _a(lg("x.svg"), "<b>It’s live today</b>", "Thu 9:15") + _a(lg("facebook.svg"), "<b>Last seats for the tasting</b>", "Fri 6:00"))
in_gpt = _agent("openai.svg", "ChatGPT", "Make a sign-up form for our tasting night.", "Used Claritia to build a form", "Your form is live. Want me to change anything?",
                '<div class="rw-mini"><b>Save your seat</b>' + field("Name", "Jamie Lee") + field("Email", "jamie@example.com") + '<span class="rw-go">Save my seat</span></div>')
in_cursor = _agent("cursor.svg", "Cursor", "How did Tuesday’s email do?", "Used Claritia to read results", "It beat your last three. Most clicks went to the tasting link.",
                   _a("<b>Delivered</b>", "2,391") + _a("<b>Clicked</b>", "4.6%") + _a("<b>Signed up</b>", "96") + _a("<b>Top link</b>", "Save my seat"))

# ---------- Every window: small label, headline, words, drawing, name for its styles ----------
WIN = {
    "agentic": ("Agentic Email", "Ask for the email, get the design", "Say what you want to send. Claritia writes it and designs it in your brand, and you change anything right on the canvas.", ws.email_ai, "ai"),
    "ab": ("Campaigns", "Every send gets better results", "Claritia writes a few versions, tests them on part of your list and sends the winner to everyone else.", ab, "new"),
    "audience": ("Audience", "The right email for the right people", "Pick who gets each email in plain words, like customers who bought twice. Bring your list over from Mailchimp, Kit or beehiiv in minutes.", audience, "new"),
    "welcome": ("Automations", "Emails that sell while you sleep", "Welcome new customers and win back quiet ones on autopilot. Set it up once with one prompt.", welcome, "new"),
    "tx": ("Transactional Email", "Receipts and sign-in codes, in the same look", "Design them here, then your app sends each one with a single call. You can see who got it and who opened it.", ws.email_tx, "tx"),
    "sync": ("Sync", "Your CRM and your list always agree", "Change a contact in HubSpot or Salesforce and it changes here too. It works the other way as well.", ws.email_sync, "sync"),
    "calendar": ("Calendar", "Every launch on one calendar", "Emails, posts and forms for the whole launch sit on one calendar. Move a piece to a new day and everything stays in sync.", calendar, "new"),
    "tasks": ("Team", "Your team and Claritia on one plan", "Claritia drafts the work and your team picks up the rest. Everyone sees who is on what and what ships next.", tasks, "new"),
    "results": ("Results", "See what every campaign earned", "See the sign-ups each campaign brought in, down to the email or post that won them. Then do more of what works.", results, "new"),
    "month": ("Calendar", "A month of posts, planned in minutes", "Ask for a week of posts and Claritia fills your calendar. Move a post to a new day, or let it go out at the next open slot.", month, "new"),
    "post": ("Posts", "One idea, a post for every network", "Start with one idea. Claritia writes a post for LinkedIn, Instagram, X and Facebook, each in the way people talk there.", ws.social_post, "post"),
    "inbox": ("Inbox", "Never miss a comment", "Comments from every account land in one inbox. Reply in your brand's voice in a few seconds.", ws.social_inbox, "inbox"),
    "stats": ("Analytics", "Know what's working", "Watch your reach and engagement grow, and see how many people signed up because of your posts.", ws.social_stats, "stats"),
    "form": ("Form builder", "Say what it's for, or drag it together", "Describe the form and it's ready to share. Would you rather do it by hand? Drag the pieces into place.", ws.form_ai, "fai"),
    "landing": ("Landing pages", "A page that converts, from one line", "Describe the page and Claritia writes it with your form built in. Publish it on your own site in one click.", landing, "new"),
    "tools": ("Integrations", "Every lead goes straight to your team", "New leads land in HubSpot, Salesforce, Slack or Google Sheets the moment someone hits send. You can call while they're still warm.", ws.form_tools, "tools"),
    "flow": ("Workflows", "The follow-up takes care of itself", "Send big leads to sales and write back to everyone else. You draw the path once and it runs on every answer.", ws.form_flow, "flow"),
    "notes": ("Memory", "It remembers your brand and your goals", "Claritia AI saves your goals, your audience and what it learns as notes. You can read and change every note on the Notes page.", notes, "new"),
    "confirm": ("Your say", "Nothing goes out without your yes", "Before Claritia AI sends or publishes anything, it shows you what, to whom and when. You approve it or change it.", confirm, "new"),
    "claude": ("Claude", "Plan your week from Claude", "Add Claritia as a connector and ask in the chat you already have open. The posts show up on your Claritia calendar.", in_claude, "new"),
    "gpt": ("ChatGPT", "Build a live form in ChatGPT", "Describe the form and you get a link you can share. You can even try it before you sign up.", in_gpt, "new"),
    "cursor": ("Cursor and Claude Code", "Ask for your results where you code", "Create a key in Settings, add it to the command and ask how your emails are doing. No tab to switch to.", in_cursor, "new"),
}


def window(key: str) -> str:
    """One window on its green stage. It plays when it comes on screen (assets/recook/recook.js)."""
    html, css = WIN[key][3:5]
    return f'<div class="rc-live"><div class="rc-st" aria-hidden="true"><div class="rw rw--{css}">{html}</div></div></div>'


def row(n: int, key: str, label=None, h=None, text=None, link=None) -> str:
    w = WIN[key]
    more = f'<p class="sp-cta sp-cta--left"><a class="btn btn--outline" href="{link[1]}">{link[0]}{icon("sp-arrow")}</a></p>' if link else ""
    return (f'<div class="pr-row{" pr-row--flip" if n % 2 else ""}"><div class="pr-copy"><p class="pr-label">{label or w[0]}</p>'
            f'<h2 class="pr-h">{h or w[1]}</h2><p class="pr-text">{text or w[2]}</p>{more}</div><div class="pr-pic">{window(key)}</div></div>')


# The product page that shows more of each window
HOME = {**dict.fromkeys(("agentic", "ab", "audience", "welcome", "tx", "sync"), "email"), **dict.fromkeys(("month", "post", "inbox", "stats"), "social"),
        **dict.fromkeys(("form", "landing", "tools", "flow"), "forms"), **dict.fromkeys(("calendar", "tasks", "results"), "campaigns"),
        **dict.fromkeys(("notes", "confirm"), "ai"), **dict.fromkeys(("claude", "gpt", "cursor"), "mcp")}


def rows(keys, label: str, links=None) -> str:
    """A section of windows, words on the left, then on the right, and so on."""
    links = links or {}
    return f'<section class="sp-sec pr-secs" aria-label="{label}"><div class="sp-frame">{"".join(row(n, k, link=links.get(k)) for n, k in enumerate(keys))}</div></section>'
