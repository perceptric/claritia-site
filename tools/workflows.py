"""Builds the workflow gallery: /workflow-templates and one page per complete workflow (a form, its emails and its alerts).

The third part of the template gallery, beside forms (tools/templates.py) and emails (tools/emails.py), with their layout
and cards. The workflows come from the app (src/lib/workflows/recipes). After changing one there, run in the app:
  node --conditions=react-server scripts/export-workflows.ts ../claritia-site
then here:
  node tools/email-pictures.js --workflows && python3 tools/workflows.py

Every page works without JavaScript: the form and each email's picture show one under the other. assets/workflows.js puts
them behind tabs, with the live emails, and ties the days beside them to the tabs.
"""
import json, pathlib, re, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import kit  # noqa: E402
import shell  # noqa: E402
import templates as tpl  # noqa: E402
from faces import FACES, face  # noqa: E402
from templates import APP, SITE, crumbs, dropdown, esc, faq_block, frame, glue, line_icon  # noqa: E402

ROOT = shell.ROOT
W = json.loads((ROOT / "tools" / "workflows.json").read_text())["workflows"]
CSS_V, JS_V = 2, 2
B2B_STYLES = sum(bool(x.get("b2b")) for x in tpl.THEMES)
HOME = "/workflow-templates"
icon = kit.icon

WHO = list(dict.fromkeys(w["who"] for w in W))
WHO_ID = {x: re.sub(r"[^a-z0-9]+", "-", x.lower()).strip("-") for x in WHO}
WHO_ICON = {"Software companies": "n-code", "Agencies": "n-brief", "Consulting firms": "n-chat", "IT and security providers": "n-shield", "Manufacturers": "g-factory", "Recruiting firms": "n-user", "Any B2B team": "n-users"}
START = {"form": ("A form", "n-form"), "list": ("A contact list", "n-users"), "event": ("Your own system", "n-code")}
BELL = '<path d="M6 16.5V11a6 6 0 0 1 12 0v5.5l1.5 2h-15zM10 21h4"/>'
STOP = '<circle cx="12" cy="12" r="8.500"/><path d="M6 6l12 12"/>'.replace("500", "5")
LIST = '<circle cx="9" cy="8.5" r="3.5"/><path d="M3 20c.6-3.4 3-5.5 6-5.5s5.4 2.1 6 5.5M16.500 8h4.500M16.500 12h4.500"/>'.replace("500", "5")
FORM = '<rect x="5" y="3" width="14" height="18" rx="2.5"/><path d="M8.5 8h7M8.5 12h7M8.5 16h4"/>'
CODE = '<rect x="3.5" y="4.5" width="17" height="15" rx="2.5"/><path d="M9.5 10l-2 2 2 2M14.5 10l2 2-2 2"/>'
MAIL = tpl.ROW_ICON["email"]
START_ICON = {"form": FORM, "list": LIST, "event": CODE}


def path_of(w) -> str:
    return f"{HOME}/{w['key']}"


def picture(w, i: int) -> str:
    return f"/assets/workflow-templates/{w['key']}-{i + 1}.webp"


def days(n: int) -> str:
    return "Day 0" if not n else f"Day {n}"


def when(m) -> str:
    """Its day, or how far it is from an event's date."""
    return m.get("when") or days(m["day"])


def low(s: str) -> str:
    """A name inside a sentence: its first letter small, unless it's initials."""
    return s if s[:2].isupper() else s[0].lower() + s[1:]


def starts_on(w) -> str:
    s = w["starts"][0]
    return {"form": "Form submitted", "list": f"Added to {s.get('name')}", "event": f"Event {s.get('name')}"}[s["kind"]]


def ends_on(w) -> str:
    booked, paid = "booked" in w["stops"], "paid" in w["stops"]
    return "Ends on a booking or a payment" if booked and paid else "Ends on a booked meeting" if booked else "Ends on a Stripe payment" if paid else "Ends after the last email"


def card(w) -> str:
    words = " ".join([w["name"], w["who"], w["line"], *(e["subject"] for e in w["emails"]), w["form"]["name"] if w["form"] else ""]).lower()
    first = w["starts"][0]["kind"]
    trail = f'<i>{line_icon(START_ICON[first])}</i>' + "".join(f'<i class="is-mail">{line_icon(MAIL)}</i>' for _ in w["emails"])
    return (f'<a class="tcard ecard wcard" href="{path_of(w)}" data-who="{WHO_ID[w["who"]]}" data-start="{" ".join(s["kind"] for s in w["starts"])}" data-words="{esc(words)}">'
            f'<span class="ecard__pic"><img src="{picture(w, 0)}" alt="" width="600" height="720" loading="lazy"></span>'
            f'<span class="tcard__body"><span class="wcard__trail" aria-hidden="true">{trail}</span><b class="tcard__name">{esc(w["name"])}</b><span class="tcard__blurb">{glue(w["line"])}</span>'
            f'<span class="tcard__meta"><span>{esc(w["who"])}</span><span class="tcard__pg">{len(w["emails"])} emails</span></span></span></a>')


def opt(m: str, v: str, label: str) -> str:
    n = sum(v in ([WHO_ID[w["who"]]] if m == "who" else [s["kind"] for s in w["starts"]]) for w in W)
    return f'<button type="button" class="tdd__opt" data-m="{m}" data-v="{v}" aria-pressed="false"><span>{esc(label)}</span><small>{n}</small></button>'


def by_turns():
    """One from each kind of company in turn, so the first screen shows the range."""
    lists = [[w for w in W if w["who"] == x] for x in WHO]
    return [l[n] for n in range(max(map(len, lists))) for l in lists if n < len(l)]


def page(path: str, title: str, desc: str, body: str, ld: list, extra: str = "", scripts: str = "") -> None:
    links = (extra + f'<link rel="stylesheet" href="/assets/forms.css?v={tpl.CSS_V}">\n<link rel="stylesheet" href="/assets/emails.css?v={EMAIL_CSS_V}">\n<link rel="stylesheet" href="/assets/workflows.css?v={CSS_V}">\n'
             + "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>\n' for x in ld))
    out = shell.head(title, desc, path, links) + "\n" + shell.body(body, f'<script src="/assets/forms.js?v={tpl.JS_V}" defer></script>\n{scripts}').replace(shell.SPRITE, tpl.SPRITE, 1)
    dest = ROOT / path.strip("/") / "index.html"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(out)


EMAIL_CSS_V = int(re.search(r"^CSS_V, JS_V = (\d+)", (ROOT / "tools" / "emails.py").read_text(), re.M)[1])


def faq_ld(qa):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qa]}


def close(line: str, box: str, go) -> str:
    return kit.end(line, box, "Every workflow comes as a draft in your brand, so nothing is sent until you publish it. The first 30 days are free, with no card.", go, ("woman-glasses-laptop", "man-explaining"))


# The gallery -------------------------------------------------------------------------------------------------------

QA = [
    ("What's in a workflow template?", "Everything for one follow-up: the form it starts with (or a contact list), three to five designed emails, the days between them, an alert for whoever looks after the contact, and what ends it early. It all arrives as drafts, so you can read every word before anything goes out."),
    ("Are the workflow templates free?", "Yes. They come with every plan and with the 30-day free trial, which doesn't ask for a card."),
    ("Can they use my own booking calendar?", "Yes. Paste a link or an embed code from Calendly, Cal.com, HubSpot, Google Calendar or another tool, and it goes behind the buttons in the emails. With Calendly, Cal.com and HubSpot, Claritia also hears when someone books, so the rest of the follow-ups can stop by themselves."),
    ("Can I change the emails?", "Yes, every word, picture and button. Your brand's colors, fonts and logo go on when you pick your brand, and you can change the days and add steps too."),
]


def run_picture() -> str:
    """How any of them runs: four stops on a line that fills in."""
    steps = [(FORM, "Start", "A form answer, a new name on a list or an event from your own system"), (BELL, "Alert", "The person in charge hears about it in Slack or by email"),
             (MAIL, "Emails", "Three to five, on working mornings, in your brand"), (tpl.ROW_ICON["date"], "Booking", "A time in your own calendar, and the follow-ups end")]
    return '<ol class="wrun reveal">' + "".join(f'<li style="--i:{i}"><span class="wrun__i">{line_icon(d)}</span><h3 class="h3">{h}</h3><p>{p}</p></li>' for i, (d, h, p) in enumerate(steps)) + "</ol>"


def index_page() -> None:
    items = by_turns()
    lead = f"{len(W)} complete follow-ups for B2B companies: the form, the emails, the alerts and the timing. Open one in your own brand and it's ready to read in a few minutes."
    who = (("two-women-red-laptop", "clock", "Demo booked", "Follow-ups ended"), ("man-in-suit", "mail", "Email 2 sent", "Two days later"))
    menus = dropdown("Built for", [opt("who", WHO_ID[x], x) for x in WHO], True) + dropdown("Starts with", [opt("start", k, v[0]) for k, v in START.items()], True)
    grid = f'<div class="tgrid" data-grid data-noun="workflow template">{"".join(card(w) for w in items)}</div>'
    body = f"""{kit.hero("Workflow templates", "for B2B teams", lead, who, cta=kit.buttons(("Browse workflow templates", "#all"), ("Start free", APP + "/signup")))}
  {frame("workflows", menus, "Search workflow templates", "", grid, "workflow template", len(items))}
  <section class="section section--tint">
    <div class="wrap">
      <div class="sec-head reveal"><h2 class="h2">From first answer to booked meeting</h2></div>
      {run_picture()}
    </div>
  </section>
  {faq_block(QA)}
  {close("Your next follow-up", "is already written", ("Start free trial", APP + "/signup"))}"""
    page(HOME, "Free B2B workflow templates with forms and emails", f"{len(W)} free workflow templates for B2B teams: demo follow-up, trials, renewals, proposals and more. Each one has its form, emails, alerts and timing.", body,
         [crumbs([("Workflow templates", HOME)]), faq_ld(QA)])


# One workflow ------------------------------------------------------------------------------------------------------


def plan(w) -> str:
    """The days beside the pictures. An email's row opens it."""
    first = w["starts"][0]["kind"]
    has_form = bool(w["form"]) and w["form"]["trigger"]
    row = lambda i, ic, day, label, to="", cls="": (f'<li class="{cls}" style="--i:{i}">' + (f'<button type="button" data-open="{to}">' if to else '<span class="wplan__r">')
                                                   + f'<span class="wplan__i">{line_icon(ic)}</span><span class="wplan__t"><small>{esc(day)}</small><b>{esc(label)}</b></span>' + ("</button>" if to else "</span>") + "</li>")
    rows = [row(0, START_ICON[first], "Day 0", starts_on(w), "the-form" if has_form else "", "is-start")]
    for n, m in enumerate(w["moments"], 1):
        some = " · some contacts" if m.get("some") else ""
        rows.append(row(n, MAIL, when(m) + some, m["label"], f"mail-{m['email'] + 1}", "is-mail") if m["kind"] == "mail" else row(n, BELL, when(m), m["label"] + " in Slack or by email"))
    rows.append(row(len(rows), STOP, "Any day", ends_on(w), "", "is-end"))
    return f'<div class="tbox ebox wplan" data-wplan><h2 class="tbox__t">Schedule</h2><ol class="wplan__l">{"".join(rows)}</ol></div>'


def mail_panel(w, i: int) -> str:
    e = w["emails"][i]
    who = face(list(FACES)[(W.index(w) * 5 + 3) % len(FACES)])
    return f"""<div class="wpane" id="mail-{i + 1}" data-pane="mail-{i + 1}">
          <div class="email">
            <div class="email__top"><img class="email__who" src="{who}" alt="" width="40" height="40"><div><b>{esc(e["subject"])}</b><small>{esc(w["sender"])}</small><small class="email__pre">{esc(e["preheader"])}</small></div></div>
            <div class="email__in" data-mail="/assets/workflow-templates/{w["key"]}-{i + 1}.html"><img src="{picture(w, i)}" alt="{esc(e["subject"])}, an email in this workflow" width="600" height="720"{"" if i == 0 else ' loading="lazy"'}></div>
          </div>
        </div>"""


def form_panel(w) -> str:
    return f'<div class="wpane" id="the-form" data-pane="the-form">{tpl.stage(w["form"], w["style"]["id"])}</div>'


# What the team chooses when it sets one up, each as a small working scene. The pickers are plain radio buttons, and the CSS
# shows what each one picks, so they work without JavaScript; workflows.js only plays the styles through once.

GLOBE = '<circle cx="12" cy="12" r="8.5"/><path d="M3.5 12h17M12 3.500c2.500 2.500 3.500 5.500 3.500 8.500s-1 6-3.500 8.500c-2.500-2.500-3.500-5.500-3.500-8.500s1-6 3.500-8.500z"/>'.replace("500", "5")
TICK = '<path d="M5 12.500l4.500 4.500L19 7.500"/>'.replace("500", "5")
SWATCHES = '<circle cx="9" cy="9" r="5"/><circle cx="15" cy="9" r="5"/><circle cx="12" cy="14.5" r="5"/>'

# The meeting on each workflow's calendar, in two or three words.
MEETING = {
    "demo-committee": "Product demo", "trial-to-paid": "Setup call", "customer-onboarding": "Team training", "usage-recovery": "Reset call", "failed-payment": "Billing call", "contract-renewal": "Contract review",
    "canceled-return": "Short call", "ads-audit": "Audit walkthrough", "retainer-proposal": "Planning call", "client-kickoff": "Kickoff call", "project-testimonial": "Results call", "fractional-cfo": "Introductory call",
    "scorecard-review": "Results review", "proposal-signature": "Proposal review", "past-clients": "Catch-up call", "it-switch": "Planning call", "soc2-readiness": "Scoping call", "downtime-review": "Recovery review",
    "quote-first-order": "Engineering call", "trade-show-leads": "Follow-up demo", "missed-meeting": "New meeting time", "lost-deal": "Comparison call",
    "webinar-to-meeting": "Working session", "guide-to-call": "First call", "calculator-to-quote": "Quote call", "after-sales-call": "Next call", "overdue-invoice": "Accounts call", "placement-check-ins": "Placement check",
}
# The team's own page some workflows open, and how its address looks.
PAGE = {"Product": ("The page your customers use", "app.yourcompany.com"), "Billing": ("The page where customers change how they pay", "yourcompany.com/billing"), "Webinar": ("The page people join on", "zoom.us/j/123456789"),
        "Guide": ("The page or file with your guides", "yourcompany.com/guides"), "Payment": ("The page where customers pay an invoice", "yourcompany.com/invoices")}
# Calendars, and whether each one tells Claritia about a booking (src/lib/studio/calendar.ts in the app).
CALENDARS = (("Calendly", "calendly.svg", True), ("Cal.com", "calcom.svg", True), ("HubSpot", "hubspot.svg", True), ("Google", "calendar.svg", False))
SLOTS = ("9:00", "10:30", "1:00", "2:30", "3:00", "4:30")
TEAM = (("Dana Reed", "woman-curls"), ("Sam Ortiz", "man-beard"), ("Priya Shah", "woman-long-hair"))


def picks(name: str, label: str, items, cls: str = "", more: str = "") -> str:
    """Radio buttons as pills: (picture, words) for each, the first one picked. `more` is a link after them."""
    return (f'<fieldset class="wpick {cls}"><legend class="sr-only">{label}</legend>'
            + "".join(f'<label><input type="radio" name="{name}" value="{i}"{" checked" if not i else ""}><span>{pic}<b>{esc(words)}</b></span></label>' for i, (pic, words) in enumerate(items)) + more + "</fieldset>")


def setup_style(w) -> str:
    looks = [w["style"], *w["others"]]
    first = picture(w, 0)
    mails = "".join(f'<span class="wlook" data-n="{i}" style="--soft:{x["soft"]}"><img src="{first if not i else f"/assets/workflow-templates/styles/{w["key"]}-{x["id"]}.webp"}" alt="{esc(w["emails"][0]["subject"]) + ", the first email, in " + esc(x["name"])}" width="600" height="720" loading="lazy"></span>'
                    for i, x in enumerate(looks))
    pills = picks("wset-style", "Style", [(f'<i style="--c:{x["accent"]}"></i>', x["name"]) for x in looks], more=f'<a class="wpick__own" href="#brand">{line_icon(GLOBE)}Your brand</a>')
    what = "The form and every email share" if w["form"] else "Every email shares"
    return f"""<li class="wset__card wset__card--style" data-wstyle>
          <div class="wset__t"><span class="wset__i">{line_icon(SWATCHES)}</span><h3 class="h3">Style</h3><p>{what} one design: your own brand, or any of {B2B_STYLES} finished styles.</p></div>
          {pills}
          <div class="wset__stage wset__stage--mail">{mails}</div>
        </li>"""


def setup_calendar(w) -> str:
    opens = low(MEETING[w["key"]])
    booked = "booked" in w["stops"]
    # Cal.com's logo is its name, so its pill has no second one to read.
    logo = lambda f: f'<img{" class=is-word" if f == "calcom.svg" else ""} src="/assets/logos/{f}" alt="" width="20" height="20">'
    line = lambda ok: ("Follow-ups end on a booking" if ok else "You end the follow-ups") if booked else "Behind the email buttons"
    slots = "".join(f'<i{" class=is-on" if i == 1 else ""} style="--i:{i}">{t}</i>' for i, t in enumerate(SLOTS))
    week = "".join(f'<i{" class=is-on" if d == "Thu" else ""}><small>{d}</small>{n}</i>' for d, n in (("Mon", 12), ("Tue", 13), ("Wed", 14), ("Thu", 15), ("Fri", 16)))
    product = f'<div class="wcal__site">{line_icon(GLOBE)}<span>{PAGE.get(w["address"], PAGE["Product"])[1]}</span></div>' if w["product"] else ""
    words = PAGE.get(w["address"], PAGE["Product"])[0] + ", and the booking link you already have. Both open from the emails." if w["product"] else "The booking link you already use, behind the buttons in the emails. You can also add it later."
    return f"""<li class="wset__card wset__card--cal">
          <div class="wset__t"><span class="wset__i">{line_icon(tpl.ROW_ICON["date"])}</span><h3 class="h3">{w["address"] + " and calendar" if w["product"] else "Calendar"}</h3><p>{words}</p></div>
          {picks("wset-cal", "Calendar", [(logo(f), n) for n, f, _ in CALENDARS])}
          <div class="wset__stage"><div class="wcal" role="img" aria-label="A booking calendar for a {esc(opens)}, with 10:30 on Thursday picked">{product}
            <div class="wcal__top"><b>{esc(MEETING[w["key"]])}</b><span class="wcal__logo">{"".join(f'<img data-n="{i}"{" class=is-word" if f == "calcom.svg" else ""} src="/assets/logos/{f}" alt="" width="24" height="24">' for i, (_, f, _r) in enumerate(CALENDARS))}</span></div>
            <div class="wcal__week">{week}</div>
            <div class="wcal__slots">{slots}</div>
            <div class="wcal__end">{"".join(f'<span data-n="{i}"{"" if ok or not booked else " class=is-hand"}>{line_icon(TICK if ok or not booked else tpl.STEP_ICON["person"])}{line(ok)}</span>' for i, (_, _f, ok) in enumerate(CALENDARS))}</div>
          </div></div>
        </li>"""


def setup_owner(w) -> str:
    who = "Account owner" if w["clients"] else "Lead owner"
    words = "The teammate who hears about each client, in Slack or by email, so nothing slips by." if w["clients"] else "The teammate who hears about each new lead, in Slack or by email, so nobody waits for a reply."
    # A workflow that can end early has the two buttons in its alert (worker-intel/jobs/workflows.ts in the app).
    acts = '<div class="wmsg__acts"><i>Open lead</i><i>Stop follow-ups</i></div>' if w["stops"] else ""
    to = "".join(f'<span data-n="{i}"><img src="{face(f)}" alt="" width="28" height="28">{n}</span>' for i, (n, f) in enumerate(TEAM))
    return f"""<li class="wset__card wset__card--who">
          <div class="wset__t"><span class="wset__i">{line_icon(tpl.STEP_ICON["person"])}</span><h3 class="h3">{who}</h3><p>{words}</p></div>
          {picks("wset-who", who, [(f'<img src="{face(f)}" alt="" width="28" height="28">', n) for n, f in TEAM], "wpick--who")}
          <div class="wset__stage"><div class="wmsg" role="img" aria-label="A Slack message to the owner: {esc(w["alert"])}, Maya Patel at Northwind">
            <div class="wmsg__top"><img src="/assets/logos/slack.svg" alt="" width="20" height="20"><div class="wmsg__to">{to}</div></div>
            <div class="wmsg__in"><img src="/assets/brand/claritia-mark.svg" alt="" width="40" height="40"><div><p class="wmsg__from"><b>Claritia</b><small>10:24</small></p><p>{esc(w["alert"])}</p><p>Maya Patel at Northwind</p>{acts}</div></div>
          </div></div>
        </li>"""


def setup(w) -> str:
    return f'<ul class="wset" data-wset>{setup_style(w)}{setup_calendar(w)}{setup_owner(w)}</ul>'


def faqs(w):
    n = len(w["emails"])
    first = w["starts"][0]
    also = next((s for s in w["starts"] if s is not first), None)
    begins = {
        "form": f"It starts when someone sends the {w['form']['name'].lower() if w['form'] and not w['form']['name'][:2].isupper() else (w['form'] or {}).get('name', '')} form, which comes with it.",
        "list": f"It starts when you add someone to the list {first.get('name')}, by hand, from a file or from a connected tool.",
        "event": f"It starts when your own system sends the event {first.get('name')} for a contact. Claritia can't see that by itself, so someone on your team sets it up once.",
    }[first["kind"]]
    if also:
        begins += {"list": f" You can also start it by adding people to the list {also.get('name')}, with nothing to set up.", "event": f" Your own system can start it too, by sending the event {also.get('name')}."}[also["kind"]]
    booked = "When someone books through Calendly, Cal.com or HubSpot, Claritia hears about it and the rest of the emails stop. Other calendars don't report bookings, so there you stop them from the contact or from the Slack alert."
    paid = "A payment in Stripe ends it, once Stripe is connected. If people pay you another way, you can stop it from the contact or from the Slack alert."
    stops = " ".join(([booked] if "booked" in w["stops"] else []) + ([paid] if "paid" in w["stops"] else [])) or "It runs to its last email, because these are for people who already work with you. You can stop it for anyone from the contact or from the Slack alert."
    nm = low(w["name"])
    return [
        (f"What starts the {nm} workflow?", begins),
        ("What ends it early?", stops),
        ("Does anything go out before I'm ready?", f"No. The {n} emails{' and the form' if w['form'] else ''} arrive as drafts, with a short checklist of what's left, such as your own numbers and names. Nothing is sent until you publish."),
        ("Is it free to use?", "Yes. It comes with every plan and with the 30-day free trial, which doesn't ask for a card."),
    ]


def workflow_page(w) -> None:
    path, nm, n = path_of(w), w["name"], len(w["emails"])
    use = f"{APP}/emails/automations/new?use={w['key']}"
    brand = lambda i: kit.brand_box("/emails/automations/new", i, use=w["key"], style="own")
    h = f"{nm} workflow template"
    panes = [(f"mail-{i + 1}", f"Email {i + 1}", mail_panel(w, i)) for i in range(n)]
    if w["form"]:
        panes.insert(0 if w["form"]["trigger"] else n, ("the-form", "Form", form_panel(w)))
    tabs = "".join(f'<button type="button" role="tab" id="tab-{k}" data-tab="{k}" aria-controls="{k}" aria-selected="{"true" if i == 0 else "false"}" tabindex="{0 if i == 0 else -1}">{icon("n-form" if k == "the-form" else "n-mail")}{lab}</button>' for i, (k, lab, _) in enumerate(panes))
    qa = faqs(w)
    others = [x for x in W if x is not w and x["who"] == w["who"]] + [x for x in by_turns() if x["who"] != w["who"]]
    formpage = f"/templates/{w['form']['slug']}" if w["form"] else ""
    formlink = f'<a class="more" href="{formpage}">{esc(w["form"]["name"])} form{icon("arrow", "i s14 arr")}</a>' if formpage and (ROOT / formpage.strip("/") / "index.html").exists() else ""
    tags = [f"{n} emails"] + ([("Form included")] if w["form"] else []) + [f"{w['days']} days"]
    body = f"""<section class="thero thero--tpl">
    <div class="wrap">
      <nav class="tcrumb" aria-label="Breadcrumb"><a href="{HOME}">Workflow templates</a><span aria-hidden="true">/</span><span>{esc(nm)}</span></nav>
      <div class="tpl__top">
        <div class="tpl__copy">
          <h1 class="h2">{esc(h)}</h1>
          <p class="lead">{esc(w["line"])}.</p>
          <div class="tpl__tags"><span class="tag tag--sig">Free</span><span class="tag">{esc(w["who"])}</span>{"".join(f'<span class="tag">{esc(x)}</span>' for x in tags)}</div>
        </div>
        <div class="tpl__ctas">{brand("bb-top")}<a class="btn btn--outline btn--lg" href="{use}">Use this template</a></div>
      </div>
    </div>
  </section>
  <section class="tpl" id="workflow">
    <div class="wrap tpl__in">
      <div class="tpl__main" data-wflow>
        <div class="tbar tbar--tpl wbar"><div class="wtabs" role="tablist" aria-label="Parts of the workflow">{tabs}</div></div>
        {"".join(p for _, _, p in panes)}
        <p class="email__note">Shown in {esc(w["style"]["name"])}, one of {B2B_STYLES} styles. Yours takes its place.</p>
      </div>
      <aside class="tpl__side">
        {plan(w)}
        <a class="btn btn--primary tbox__cta" href="#brand">{kit.BRAND_CTA}{icon("arrow", "i s14 arr")}</a>
      </aside>
    </div>
  </section>
  {kit.brand_band(brand("bb-band"), "workflow", f'<img src="{picture(w, 0)}" alt="" width="600" height="720" loading="lazy">')}
  <section class="section">
    <div class="wrap">
      <div class="sec-head reveal"><h2 class="h2">Your style, calendar and team</h2></div>
      {setup(w)}
    </div>
  </section>
  {faq_block(qa)}
  <section class="section section--tint">
    <div class="wrap">
      <div class="trel__head"><h2 class="h2">Related workflow templates</h2><span class="trel__more">{formlink}<a class="more" href="{HOME}">All {len(W)} workflows{icon("arrow", "i s14 arr")}</a></span></div>
      <div class="tgrid tgrid--3">{"".join(card(x) for x in others[:3])}</div>
    </div>
  </section>
  {close("This workflow", "in your own brand", (kit.BRAND_CTA, use + "&style=own"))}"""
    fonts = f'<link rel="stylesheet" href="{tpl.theme_fonts_url(w["style"]["id"])}">\n<link rel="stylesheet" href="/assets/themes.css?v={tpl.CSS_V}">\n' if w["form"] else ""
    who = "B2B teams" if w["who"].startswith("Any") else w["who"] if w["who"].startswith("IT") else low(w["who"])
    page(path, [f"{h} for {who} (free)", f"{h} for {who}", f"{h} (free)", h],
         f"{w['line']}. {n} emails over {w['days']} days{', with the form' if w['form'] else ''}. Free to use in your own brand.", body, [crumbs([("Workflow templates", HOME), (nm, path)]), faq_ld(qa)], fonts,
         f'<script src="/assets/workflows.js?v={JS_V}" defer></script>\n')


def sitemap() -> None:
    sm = ROOT / "sitemap.xml"
    text = re.sub(r"\s*<!-- workflows:start -->.*?<!-- workflows:end -->", "", sm.read_text(), flags=re.S)
    lines = "\n".join(f"  <url><loc>{SITE}{u}</loc></url>" for u in [HOME] + [path_of(w) for w in W])
    sm.write_text(text.replace("</urlset>", f"  <!-- workflows:start -->\n{lines}\n  <!-- workflows:end -->\n</urlset>"))


def main() -> None:
    missing = [picture(w, i) for w in W for i in range(len(w["emails"])) if not (ROOT / picture(w, i).strip("/")).exists()]
    assert not missing, f"no picture for {missing}: run node tools/email-pictures.js --workflows"
    index_page()
    for w in W:
        workflow_page(w)
    sitemap()
    print(f"wrote {HOME} and {len(W)} workflows")


if __name__ == "__main__":
    main()
