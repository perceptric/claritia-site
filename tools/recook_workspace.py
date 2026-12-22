"""The "One workspace" section of the home page demo: four products, three cards each, and one drawn app window per card.
Every window shows what the app does today (perceptric/claritia, main). tools/recook.py puts it on the page."""

icon = lambda n: f'<svg class="i" aria-hidden="true"><use href="#{n}"/></svg>'
lg = lambda n: f'<img class="rw-lg" src="/assets/logos/{n}" alt="" width="18" height="18" loading="lazy">'
av = lambda n, c="": f'<img class="rw-av {c}" src="/assets/demo/{n}.jpg" alt="" width="28" height="28" loading="lazy">'
pic = lambda n: f'<img class="rw-pic" src="/assets/recook/photos/w-{n}.webp" alt="" loading="lazy">'
tag = lambda t, c="g": f'<span class="rw-tag rw-tag--{c}">{t}</span>'
MARK = '<svg class="rw-mark" aria-hidden="true"><use href="#mark"/></svg>'
# Something that arrives d seconds after its window opens
at = lambda d, html, cls="", el="div": f'<{el} class="in {cls}" style="--d:{d}">{html}</{el}>'
bar = lambda title, right="": f'<div class="rw-bar">{MARK}<b>{title}</b><span>{right}</span></div>'

# ---------- Email ----------


def mail(head, text, photo, btn, sel=False):
    h = f'<div class="rw-sel"><i>Heading</i><h4><span class="ty" style="--n:{len(head)}">{head}</span></h4></div>' if sel else f"<h4>{head}</h4>"
    return f'<p class="rw-mail__b">Northwind Coffee</p>{pic(photo)}{h}<p>{text}</p><span class="rw-mail__go">{btn}</span>'


email_ai = f'''<div class="rw-dots"></div>
<div class="rw-c rw-chat">{bar("Holiday blend")}
<div class="rw-chat__b">{at(.2, "Announce our holiday blend. Warm and short, with one photo.", "rw-me")}
{at(1, "Here are two versions in your voice.", "rw-ai")}
{at(1.3, icon("sp-check") + "Your colors and logo", "rw-tick")}{at(1.6, icon("sp-check") + "Photo from your library", "rw-tick")}{at(1.9, icon("sp-check") + "Subject line and preview", "rw-tick")}</div>
<p class="rw-type">Ask for a change<i>{icon("sp-up")}</i></p></div>
{at(.9, '<p class="rw-lab">Version A</p><div class="rw-mail">' + mail("The holiday blend is back", "Orange peel, dark chocolate and a slow roast. We only make it in December.", "cappuccino", "Save me a bag", True) + "</div>", "rw-art rw-art--a")}
{at(1.5, '<p class="rw-lab">Version B</p><div class="rw-mail">' + mail("Your winter mornings, sorted", "The holiday blend just came off the roaster. Get yours before it goes.", "cafe-desserts", "Order the blend") + "</div>", "rw-art rw-art--b rw-wide")}
{at(2.6, f"<b>Title</b><b>B</b><em>I</em><u>U</u>{icon('sp-link')}{icon('sp-spark')}", "rw-tool")}'''

email_tx = f'''<div class="rw-c rw-code"><p class="rw-code__h"><i></i><i></i><i></i><span>POST /api/v1/emails/send</span></p>
<pre>{{
  <b>"email"</b>: <s>"order-receipt"</s>,
  <b>"to"</b>: <s>"jamie@example.com"</s>,
  <b>"data"</b>: {{
    <b>"name"</b>: <s>"Jamie"</s>,
    <b>"order_id"</b>: <s>"NW-2041"</s>,
    <b>"total"</b>: <s>"$38.00"</s>
  }}
}}</pre>{at(.8, icon("sp-check") + "Sent", "rw-code__ok")}</div>
{at(1.1, f'<p class="rw-mail__b">Northwind Coffee</p><h4>Thanks, <mark>Jamie</mark></h4><p>We got order <mark>NW-2041</mark> and it ships tomorrow.</p><p class="rw-sum"><span>Holiday blend, 2 bags</span><b>$32.00</b></p><p class="rw-sum"><span>Shipping</span><b>$6.00</b></p><p class="rw-sum rw-sum--t"><span>Total</span><b><mark>$38.00</mark></b></p><span class="rw-mail__go">Track my order</span>', "rw-mail rw-rcpt")}
<div class="rw-c rw-log">{bar("Logs", tag("Live"))}<div class="rw-rows">
{at(1.7, "<span>jamie@example.com</span><span>Order receipt</span>" + tag("Opened"), "rw-row")}
{at(2, "<span>priya@example.com</span><span>Sign-in code</span>" + tag("Delivered"), "rw-row")}
{at(2.3, "<span>sam@example.com</span><span>Shipping update</span>" + tag("Clicked", "b"), "rw-row")}</div></div>'''


def record(head, rows, cls):
    return f'<div class="rw-c rw-rec {cls}">{head}<div class="rw-rec__w">{av("women-68", "rw-av--l")}<span><b>Ivy Lee</b><small>ivy@fieldnote.example</small></span></div>' + "".join(f"<p><small>{k}</small><span>{v}</span></p>" for k, v in rows) + "</div>"


new = lambda old, now, d: f'<span class="rw-chg" style="--d:{d}"><s>{old}</s><b>{now}</b></span>'
email_sync = f'''<div class="rw-pair">{record(f'<p class="rw-rec__h">{lg("hubspot.svg")}<b>HubSpot</b></p>', [("Job title", new("Marketing lead", "Head of Growth", .8)), ("Company", "Fieldnote"), ("Phone", "555 0142")], "")}
<div class="rw-link" aria-hidden="true"><svg viewBox="0 0 90 60" preserveAspectRatio="none"><path d="M0 20H90M90 40H0"/><path class="go" d="M0 20H90"/><path class="go go--b" d="M90 40H0"/></svg><span>{icon("sp-repost")}</span></div>
{record(f'<p class="rw-rec__h">{MARK}<b>Claritia</b></p>', [("Job title", new("Marketing lead", "Head of Growth", 2)), ("Company", "Fieldnote"), ("Lists", tag("Newsletter") + tag("Webinar", "b"))], "")}</div>
<div class="rw-c rw-conn">
{at(1.2, lg("hubspot.svg") + "<b>HubSpot</b><small>Both ways</small>" + tag("In sync"), "rw-row")}
{at(1.5, lg("salesforce.svg") + "<b>Salesforce</b><small>Both ways</small>" + tag("In sync"), "rw-row")}
{at(1.8, lg("stripe.svg") + "<b>Stripe</b><small>Customers into your lists</small>" + tag("In sync"), "rw-row")}</div>'''

# ---------- Forms ----------
field = lambda label, text: f'<div class="rw-f"><small>{label}</small><span>{text}</span></div>'
form_ai = f'''<div class="rw-c rw-app">{bar("Tasting sign-up", tag("Draft", "x"))}<div class="rw-split">
<div class="rw-chat__b rw-side">{at(.2, "A sign-up form for our coffee tasting. Ask what they brew with.", "rw-me")}
{at(1, "Your form is ready.", "rw-ai")}{at(1.3, icon("sp-check") + "4 questions", "rw-tick")}{at(1.6, icon("sp-check") + "Northwind colors", "rw-tick")}{at(1.9, icon("sp-check") + "Answers go to HubSpot", "rw-tick")}
{at(2.5, "Add a phone number", "rw-me")}<p class="rw-type">Ask for a change<i>{icon("sp-up")}</i></p></div>
<div class="rw-form">{at(.9, "<h4>Save your seat</h4><p>Dec 14 at 6 PM, 20 seats</p>")}
{at(1.1, field("Name", "Jamie Lee"))}{at(1.25, field("Email", "jamie@example.com"))}
{at(1.4, '<div class="rw-f"><small>How do you brew?</small><span class="rw-opts"><b>Pour over</b><b class="is-on">Espresso</b><b>French press</b></span></div>')}
<div class="rw-drop"><div class="rw-f rw-drag"><small>{icon("sp-grid")}Phone</small><span>555 0100</span></div></div>
{at(1.55, "Save my seat", "rw-go")}</div></div></div>'''

TOOLS = [("hubspot.svg", "HubSpot"), ("salesforce.svg", "Salesforce"), ("slack.svg", "Slack"), ("googlesheets.svg", "Google Sheets"), ("stripe.svg", "Stripe"), ("notion.svg", "Notion"), ("mailchimp.svg", "Mailchimp"), ("shopify.svg", "Shopify"), ("airtable.svg", "Airtable"), ("googleanalytics.svg", "Analytics"), ("wordpress.svg", "WordPress"), ("webflow.svg", "Webflow")]
ON = {0: .8, 2: 1.1, 3: 1.4}
form_tools = f'''<div class="rw-c rw-app">{bar("Integrations", "")}<div class="rw-find">{icon("sp-search")}Search 65 tools</div>
<div class="rw-tools">{"".join(f'<div class="rw-toolc">{lg(f)}<b>{n}</b>' + (at(ON[k], icon("sp-check") + "On", "rw-on", "span") if k in ON else '<span class="rw-add">Connect</span>') + "</div>" for k, (f, n) in enumerate(TOOLS))}</div></div>
{at(1.9, f'{av("women-68", "rw-av--l")}<span><b>Ivy Lee just filled in your form</b><small>Added to HubSpot, posted in #leads, saved in Sheets</small></span>', "rw-c rw-toast")}'''

node = lambda ic, t, s, cls="": f'<span class="rw-n {cls}"><i>{ic}</i><span><b>{t}</b><small>{s}</small></span></span>'
form_flow = f'''<div class="rw-dots"></div><div class="rw-flow">
{at(.2, node(icon("sp-form"), "Form submitted", "Get a quote", "rw-n--s"))}
<svg class="rw-w" viewBox="0 0 2 30" aria-hidden="true"><path d="M1 0V30"/><path class="go" d="M1 0V30"/></svg>
{at(.6, node(icon("sp-flow"), "If/else branch", "Team is over 50 people", "rw-n--o"))}
<svg class="rw-w rw-w--y" viewBox="0 0 400 44" preserveAspectRatio="none" aria-hidden="true"><path d="M200 0V10Q200 22 188 22H112Q100 22 100 34V44M200 0V10Q200 22 212 22H288Q300 22 300 34V44"/><path class="go" d="M200 0V10Q200 22 188 22H112Q100 22 100 34V44"/><path class="go" d="M200 0V10Q200 22 212 22H288Q300 22 300 34V44"/></svg>
<div class="rw-legs"><div>{at(1, tag("Yes"), "rw-leg")}{at(1.1, node(icon("sp-users"), "Route lead", "To Maya, sales"))}<svg class="rw-w" viewBox="0 0 2 30" aria-hidden="true"><path d="M1 0V30"/><path class="go" d="M1 0V30"/></svg>{at(1.6, node(lg("slack.svg"), "Slack message", "#big-leads"))}</div>
<div>{at(1, tag("No", "x"), "rw-leg")}{at(1.3, node(icon("sp-mail"), "Send email", "Your quote is on its way"))}<svg class="rw-w" viewBox="0 0 2 30" aria-hidden="true"><path d="M1 0V30"/><path class="go" d="M1 0V30"/></svg>{at(1.8, node(icon("sp-cal"), "Delay", "2 days"))}<svg class="rw-w" viewBox="0 0 2 30" aria-hidden="true"><path d="M1 0V30"/><path class="go" d="M1 0V30"/></svg>{at(2.1, node(icon("sp-mail"), "Send email", "Any questions?"))}</div></div></div>'''

# ---------- Social ----------
post = lambda f, net, text, photo, when, d, cls="": at(d, f'<p class="rw-post__h">{lg(f)}<b>{net}</b><small>{when}</small></p><p>{text}</p>{pic(photo) if photo else ""}', f"rw-c rw-post {cls}")
social_post = f'''<div class="rw-c rw-ask">{icon("sp-spark")}<span><span class="ty" style="--n:34">Our holiday blend is back on Friday</span></span><b>Write posts</b></div>
<div class="rw-posts"><div>
{post("linkedin.svg", "LinkedIn", "We started roasting this blend in a garage nine winters ago. It's back on Friday, and the recipe hasn't changed.", "cafe-desserts", "Fri 9:00", 1.5)}
{post("facebook.svg", "Facebook", "Who's been asking about the holiday blend? It lands on Friday, in the shop and online.", "", "Fri 10:00", 2.4)}</div><div>
{post("instagram.svg", "Instagram", "Orange peel. Dark chocolate. Friday.", "cappuccino", "Fri 12:00", 1.8)}
{post("x.svg", "X", "The holiday blend is back on Friday. Set an alarm.", "", "Fri 9:15", 2.1)}</div></div>
{at(3, icon("sp-check") + "<b>4 posts planned</b>", "rw-c rw-pill")}'''

talk = lambda who, f, name, text, t, on="", d=0: at(d, f'<span class="rw-who">{av(who)}{lg(f)}</span><span><b>{name}</b><small>{text}</small></span><small>{t}</small>', f"rw-talk {on}")
social_inbox = f'''<div class="rw-c rw-app">{bar("Inbox")}<div class="rw-split rw-split--in"><div class="rw-side rw-list"><p class="rw-tabs"><b>To answer <i>4</i></b><span>Done</span></p>
{talk("women-26", "instagram.svg", "Sara Ortiz", "Is the holiday blend decaf?", "2m", "is-on", .2)}{talk("men-46", "linkedin.svg", "Dev Patel", "Do you supply offices?", "14m", "", .35)}{talk("women-65", "facebook.svg", "Nina Ross", "Saturday opening hours?", "1h", "", .5)}{talk("men-75", "x.svg", "Omar Haddad", "Best one yet", "3h", "", .65)}</div>
<div class="rw-thread"><p class="rw-thread__p">{pic("cappuccino")}<span><small>Comment on your post</small><b>Orange peel. Dark chocolate. Friday.</b></span></p>
{at(.6, av("women-26") + "<span>Is the holiday blend decaf? Asking for my 4 PM self.</span>", "rw-said")}
{at(1.6, '<span>Hi Sara! There’s a decaf version too, in the green bag.</span>', "rw-said rw-said--me")}
<p class="rw-type">Reply to Sara<i>{icon("sp-send")}</i></p></div></div></div>'''

kpi = lambda k, v, c, d: at(d, f"<small>{k}</small><b>{v}</b><em>{c}</em>", "rw-c rw-kpi")
social_stats = f'''<div class="rw-kpis">{kpi("Reach", "48.2K", "+18%", .1)}{kpi("Engagements", "3,914", "+24%", .2)}{kpi("Posts", "26", "+4", .3)}{kpi("Sign-ups from social", "212", "+31%", .4)}</div>
<div class="rw-c rw-chart"><p class="rw-chart__h"><b>Sign-ups from social</b><small>Last 30 days</small></p>
<svg viewBox="0 0 600 170" preserveAspectRatio="none" aria-hidden="true"><path class="gr" d="M0 42H600M0 85H600M0 128H600"/><path class="ar" d="M0 146C50 140 70 120 120 124S190 96 240 100 320 70 360 78 440 40 480 48 560 20 600 14V170H0Z"/><path class="ln" d="M0 146C50 140 70 120 120 124S190 96 240 100 320 70 360 78 440 40 480 48 560 20 600 14"/></svg></div>
<div class="rw-c rw-top"><p class="rw-chart__h"><b>Top posts</b><small>Sign-ups</small></p>
{at(1, lg("linkedin.svg") + "<b>We started in a garage</b><span class='rw-m'><i style='--w:92%'></i></span><small>84</small>", "rw-row")}
{at(1.2, lg("instagram.svg") + "<b>Orange peel. Dark chocolate.</b><span class='rw-m'><i style='--w:66%'></i></span><small>61</small>", "rw-row")}
{at(1.4, lg("facebook.svg") + "<b>Who’s been asking?</b><span class='rw-m'><i style='--w:38%'></i></span><small>35</small>", "rw-row")}</div>'''

# ---------- Visitors ----------
co = lambda c, letter: f'<i class="rw-co" style="--c:{c}">{letter}</i>'
visit = lambda who, name, sub, page, src, when, d, cls="": at(d, f'<span class="rw-v">{who}<span><b>{name}</b><small>{sub}</small></span></span><span class="rw-pg">{page}</span><span class="rw-src">{src}</span><small>{when}</small>', f"rw-visit {cls}")
# Unknown visitors get the app's own silly names and faces (src/lib/visitors/names.ts there)
face = lambda e: f'<i class="rw-face">{e}</i>'
brand = lambda f: f'<i class="rw-co rw-co--l">{lg(f)}</i>'
views = lambda on: '<p class="rw-tabs rw-tabs--v">' + "".join(f"<b>{t}</b>" if t == on else f"<span>{t}</span>" for t in ("Visitors", "Companies")) + "</p>"
visit_live = f'''<div class="rw-c rw-app">{bar("Visitors", '<span class="rw-livedot"></span>Live')}{views("Visitors")}
<p class="rw-visit rw-visit--h"><span>Visitor</span><span class="rw-pg">Pages</span><span class="rw-src">Source</span><span>When</span></p>
{visit(face("🚀"), "Elon Musk " + tag("Form"), "Tesla", "Pricing, Pricing, Pricing", lg("x.svg") + "X", "Now", 1, "is-new")}
{visit(brand("openai.svg"), "OpenAI", "San Francisco, US", "Home, Pricing", lg("claude.svg") + "Claude", "1m", .2)}
{visit(face("🥔"), "Turbo Potato", "Germany", "Blog", icon("sp-link") + "Direct", "4m", .3)}
{visit(brand("claude.svg"), "Claude", "San Francisco, US", "Docs, Pricing", lg("openai.svg") + "ChatGPT", "6m", .4)}
{visit(brand("amazon.svg"), "Amazon", "Seattle, US", "Integrations, Pricing", icon("sp-search") + "Search", "9m", .5)}
{visit(face("🦦"), "Sleepy Otter", "Canada", "Home", icon("sp-link") + "Direct", "12m", .6)}</div>'''

step = lambda t, s, d, c="": at(d, f"<i></i><span><b>{t}</b><small>{s}</small></span>", f"rw-tl {c}")
visit_name = f'''<div class="rw-c rw-visitc"><div class="rw-swap"><div class="rw-swap__a">{face("🧦")}<span><b>Spicy Sock</b><small>Texas, 2:04 PM</small></span></div>
<div class="rw-swap__b">{face("🚀")}<span><b>Elon Musk {tag("Form")}</b><small>Tesla</small></span></div></div>
{step("Came from X", "2:04 PM", .2)}{step("Read Pricing", "3m 10s", .5)}{step("Read Pricing again", "1m 45s", .8)}{step("Filled in Book a demo", "2:11 PM", 2.5, "is-on")}</div>
<div class="rw-c rw-form rw-form--v"><h4>Book a demo</h4><div class="rw-f"><small>Name</small><span><span class="ty" style="--n:9;--d:1">Elon Musk</span></span></div><div class="rw-f"><small>Work email</small><span><span class="ty" style="--n:18;--d:1.5">elon@tesla.example</span></span></div><span class="rw-go">Book my demo</span></div>
{at(3.1, icon("sp-shield") + "No form filled in? Spicy Sock it is.", "rw-c rw-pill rw-wide")}'''

acct = lambda f, n, s, t, tc, d, on="": at(d, f'{brand(f)}<span><b>{n}</b><small>{s}</small></span>{tag(t, tc)}', f"rw-row rw-acct {on}")
visit_act = f'''<div class="rw-c rw-app rw-app--s">{bar("Visitors", "")}{views("Companies")}
{acct("tesla.svg", "Tesla", "3 people, 11 visits", "Ready to buy", "g", .2, "is-on")}{acct("openai.svg", "OpenAI", "2 people, 5 visits", "Engaged", "b", .3)}{acct("claude.svg", "Claude", "4 visits", "Engaged", "b", .4)}{acct("amazon.svg", "Amazon", "1 visit", "Aware", "x", .5)}</div>
{at(1, f'<p class="rw-menu__h">Elon Musk at Tesla</p><p class="is-on">{icon("sp-flow")}Add to workflow</p><p>{icon("sp-users")}Open in Audiences</p>', "rw-c rw-menu")}
<svg class="rw-w rw-w--x" viewBox="0 0 100 2" preserveAspectRatio="none" aria-hidden="true"><path d="M0 1H100"/><path class="go" d="M0 1H100"/></svg><div class="rw-flow rw-flow--s">{at(1.8, node(icon("sp-users"), "Elon Musk added", "From Visitors", "rw-n--s"))}<svg class="rw-w" viewBox="0 0 2 30" aria-hidden="true"><path d="M1 0V30"/><path class="go" d="M1 0V30"/></svg>{at(2.2, node(icon("sp-mail"), "Send email", "Questions about pricing?"))}<svg class="rw-w" viewBox="0 0 2 30" aria-hidden="true"><path d="M1 0V30"/><path class="go" d="M1 0V30"/></svg>{at(2.6, node(lg("slack.svg"), "Slack message", "Tell Maya in #sales"))}</div>'''

# ---------- The section ----------
PRODUCTS = [
    ("email", "Email", "sp-mail", "/platform/email/", "See Email", [
        ("sp-spark", "Agentic Email", "Say what you want to send. Claritia writes it and designs it in your brand, and you change anything right on the canvas.", email_ai, "ai"),
        ("sp-bolt", "Transactional Email", "Receipts, sign-in codes and shipping updates. Design them here, then your app sends each one with a single call.", email_tx, "tx"),
        ("sp-repost", "Sync", "Change a contact in HubSpot or Salesforce and it changes here too. It works the other way as well.", email_sync, "sync"),
    ]),
    ("forms", "Forms", "sp-form", "/platform/forms/", "See Forms", [
        ("sp-spark", "Agentic form building", "Describe the form and it's ready to share. Would you rather do it by hand? Drag the pieces into place.", form_ai, "fai"),
        ("sp-link", "65 integrations", "Every answer goes where your team already works, like HubSpot, Slack or Google Sheets, as soon as it comes in.", form_tools, "tools"),
        ("sp-flow", "Workflows for everything after", "Send big leads to sales and follow up with everyone else. You draw the path once and it runs on every answer.", form_flow, "flow"),
    ]),
    ("social", "Social", "sp-social", "/platform/social/", "See Social", [
        ("sp-spark", "Post everywhere, from AI", "Start with one idea. Claritia writes a post for LinkedIn, Instagram, X and Facebook, each in the way people talk there.", social_post, "post"),
        ("sp-chat", "One inbox", "Comments from all your accounts land in one list, so nobody waits on a reply you didn't see.", social_inbox, "inbox"),
        ("sp-chart", "Analytics", "See your reach, your best posts and how many people signed up because of them.", social_stats, "stats"),
    ]),
    ("visitors", "Visitors", "sp-users", "", "", [
        ("sp-globe", "Live visits", "See who's on your site right now and what they're reading. If we can't tell who it is, they get a funny name.", visit_live, "live"),
        ("sp-pen", "Names from your forms", "Spicy Sock fills in your form, and now you know who it is, along with every page they read that day.", visit_name, "name"),
        ("sp-send", "Follow up while it's warm", "See who's ready to buy, then add them to a workflow in one click.", visit_act, "act"),
    ]),
]


def item(p, k, card):
    ic, name, text, win, key = card
    on = " is-on" if k == 0 else ""
    return (f'<li class="rc-wi{on}"><button type="button" class="rc-wi__h" aria-expanded="{"true" if k == 0 else "false"}" aria-controls="ws-{p}-{k}">{icon(ic)}<span>{name}</span></button>'
            f'<div class="rc-wi__m" id="ws-{p}-{k}"><p>{text}</p></div><i class="rc-wi__bar" aria-hidden="true"></i>'
            f'<div class="rc-st" aria-hidden="true"><div class="rw rw--{key}">{win}</div></div></li>')


tabs = "".join(f'<button type="button" role="tab" id="wt-{p}" aria-controls="wp-{p}" aria-selected="{"true" if n == 0 else "false"}"{"" if n == 0 else " tabindex=\"-1\""}>{icon(ic)}{name}</button>' for n, (p, name, ic, *_) in enumerate(PRODUCTS))
panels = "".join(
    f'<div class="rc-wp{" is-on" if n == 0 else ""}" id="wp-{p}" role="tabpanel" aria-labelledby="wt-{p}"><ol>' + "".join(item(p, k, c) for k, c in enumerate(cards)) + "</ol>"
    + (f'<a class="rc-wp__go" href="{href}">{more}{icon("sp-arrow")}</a>' if href else '<p class="rc-wp__note">Sample data. These people and companies aren’t Claritia customers.</p>') + "</div>"
    for n, (p, name, ic, href, more, cards) in enumerate(PRODUCTS))

SECTION = f'''<section class="sp-sec rc-ws" id="workspace" aria-labelledby="all-h"><div class="sp-frame">
<div class="sp-head"><h2 class="sp-h2" id="all-h">One workspace <span class="sp-tone">to rule it all</span></h2>
<p class="sp-lead">Your email, forms, social posts and website visitors live together, so each one knows what the others are doing.</p></div>
</div><div class="rc-wbox"><div class="rc-wt" role="tablist" aria-label="Claritia products">{tabs}</div>{panels}</div></section>
'''
