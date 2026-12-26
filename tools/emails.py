"""Builds the email template gallery: /email-templates, one page per use case, one per industry and one per email.

It's the other half of the form gallery (tools/templates.py) and shares its layout, cards and styles. The emails come
from the app (src/lib/design/email/gallery). After changing one there, run in the app:
  node scripts/export-emails.ts ../claritia-site
then here:
  node tools/email-pictures.js && python3 tools/emails.py

Every page works without JavaScript: each email shows as its picture. assets/emails.js puts the live email in its place,
with Phone and Dark, and copies its HTML with clear blanks.
"""
import json, pathlib, re, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import kit  # noqa: E402
import shell  # noqa: E402
import templates as tpl  # noqa: E402
from faces import FACES, face
from send_times import SEND, short
from templates import APP, SITE, crumbs, esc, faq_block, frame, glue, ind_slug, low  # noqa: E402

ROOT = shell.ROOT
DATA = json.loads((ROOT / "tools" / "emails.json").read_text())
CSS_V, JS_V = 3, 3
T = DATA["templates"]
USES = DATA["useCases"]
USE = {u["id"]: u for u in USES}
INDS = DATA["industries"]
IND = {i["value"]: i["label"] for i in INDS}
HOME = "/email-templates"
icon = kit.icon

# Each use case's headline: the words, then the ones in the green box.
USE_TITLE = {
    "newsletters": ("Newsletter", "templates"), "welcome": ("Welcome", "email templates"), "follow-up": ("Follow-up", "email templates"), "launches": ("Launch and news", "email templates"),
    "offers": ("Sale and offer", "email templates"), "orders": ("Order and payment", "email templates"), "bookings": ("Booking", "email templates"), "events": ("Event", "email templates"),
    "thanks": ("Thank-you and feedback", "email templates"), "win-back": ("Win-back and seasonal", "email templates"),
}
WHO_LINE = {"general": "for any business", "ecommerce": "for online stores", "agency": "for agencies", "legal": "for law firms", "construction": "for construction", "food": "for restaurants",
            "nonprofit": "for nonprofits", "saas": "for SaaS", "education": "for schools and courses", "consulting": "for consultants", "healthcare": "for clinics", "real_estate": "for real estate", "fitness": "for gyms and studios"}

# What each industry's page says under its headline.
IND_LINE = {
    "general": "Emails nearly any business sends, from a newsletter to a thank-you note.", "saas": "Trial, feature and renewal emails that help people get going and stay.",
    "ecommerce": "Cart, first order and reorder emails for online shops.", "agency": "Kickoffs, results and proposals, so clients always know where things stand.",
    "consulting": "Emails for first calls, proposals and wrapping up a project well.", "healthcare": "Welcome notes, visit details and checkup reminders for patients.",
    "real_estate": "New listings, open houses and market news for buyers and sellers.", "education": "Enrollment, course starts and school news for students and parents.",
    "legal": "Clear, careful emails from the first inquiry to a closed matter.", "fitness": "First classes, new schedules and renewals for members.",
    "nonprofit": "Thank people for their gifts, show what those gifts did and ask for help kindly.", "food": "New menus, tasting nights and holiday hours for your guests.",
    "construction": "Estimates, booked jobs and seasonal tune-ups for homeowners.",
}


def use_path(u: str) -> str:
    return f"{HOME}/{u}"


def ind_path(i: str) -> str:
    return f"{HOME}/industry/{ind_slug(i)}"


def path_of(t) -> str:
    return f"{use_path(t['useCase'])}/{t['slug']}"


def picture(t) -> str:
    return f"/assets/email-templates/{t['slug']}.webp"


def in_use(u: str):
    return [t for t in T if t["useCase"] == u]


def in_ind(i: str):
    return [t for t in T if t["industry"] == i]


def mixed(items):
    """Neighbors in different brands: takes the next email whose brand isn't the one before it."""
    left, out = list(items), []
    while left:
        at = next((n for n, t in enumerate(left) if not out or t["brand"]["name"] != out[-1]["brand"]["name"]), 0)
        out.append(left.pop(at))
    return out


def by_turns():
    """The whole gallery: one from each use case in turn, so the first screen shows the range."""
    lists = [in_use(u["id"]) for u in USES]
    return mixed([l[n] for n in range(max(map(len, lists))) for l in lists if n < len(l)])


def card(t) -> str:
    words = " ".join([t["name"], USE[t["useCase"]]["label"], t["industryLabel"], t["subject"], *t["alts"], t["blurb"]]).lower()
    return (f'<a class="tcard ecard" href="{path_of(t)}" data-words="{esc(words)}"><span class="ecard__pic"><img src="{picture(t)}" alt="" width="600" height="720" loading="lazy"></span>'
            f'<span class="tcard__body"><b class="tcard__name">{esc(t["name"])}</b><span class="tcard__blurb">{glue(t["blurb"])}</span>'
            f'<span class="tcard__meta"><span>{esc(t["industryLabel"])}</span></span></span></a>')


# Each use case's icon in the menu, as FAM_ICON is for forms
USE_ICON = {"newsletters": "n-news", "welcome": "n-smile", "follow-up": "n-back", "launches": "n-rocket", "offers": "n-tag", "orders": "card",
            "bookings": "clock", "events": "n-cal", "thanks": "g-love", "win-back": "n-swap"}


def menus(cur: str) -> str:
    """Use case and Industry; `cur` is the address of the page they're on."""
    u = next((u for u in USES if use_path(u["id"]) == cur), None)
    ind = next((i for i in INDS if ind_path(i["value"]) == cur), None)
    uses = [tpl.go_row("All use cases", HOME, len(T), "n-grid", cur == HOME)] + [tpl.go_row(x["label"], use_path(x["id"]), len(in_use(x["id"])), USE_ICON[x["id"]], x is u) for x in USES]
    inds = [tpl.go_row("All industries", HOME, len(T), "n-grid")] + [tpl.go_row(x["label"], ind_path(x["value"]), len(in_ind(x["value"])), tpl.IND_ICON[x["value"]], x is ind) for x in INDS]
    return (tpl.go_menu("Use case", uses, u["label"] if u else "", USE_ICON[u["id"]] if u else "")
            + tpl.go_menu("Industry", inds, ind["label"] if ind else "", tpl.IND_ICON[ind["value"]] if ind else ""))


def gallery(cur: str, items) -> str:
    grid = f'<div class="tgrid" data-grid data-noun="email template">{"".join(card(t) for t in items)}</div>'
    return frame("emails", menus(cur), "Search email templates", "", grid, "email template", len(items))


def crumb(*trail) -> str:
    links = "".join(f'<a href="{h}">{esc(n)}</a><span aria-hidden="true">/</span>' for n, h in trail[:-1])
    return f'<nav class="tcrumb" aria-label="Breadcrumb">{links}<span>{esc(trail[-1][0])}</span></nav>'


def close(h: str, box: str, go) -> str:
    return kit.end(h, box, "Claritia puts any of these emails in your own words, colors and logo. The first 30 days are free, with no card.", go, ("woman-laughing-laptop", "man-smiling-office"))


def page(path: str, title: str, desc: str, body: str, ld: list, scripts: str = "", og: str | None = None) -> None:
    extra = (f'<link rel="stylesheet" href="/assets/forms.css?v={tpl.CSS_V}">\n<link rel="stylesheet" href="/assets/emails.css?v={CSS_V}">\n'
             + "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>\n' for x in ld))
    out = shell.head(title, desc, path, extra, og_image=og) + "\n" + shell.body(body, f'<script src="/assets/forms.js?v={tpl.JS_V}" defer></script>\n{scripts}').replace(shell.SPRITE, tpl.SPRITE, 1)
    dest = ROOT / path.strip("/") / "index.html"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(out)


def faq_ld(qa):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qa]}


# The list pages ----------------------------------------------------------------------------------------------------

QA_FREE = ("Are the email templates free?", "Yes. You can copy the HTML of any email here without an account. In Claritia they come with every plan and with the 30-day free trial.")
QA_OWN = ("Can I change the words and the colors?", "Yes. When you use one in Claritia, it's rewritten for your business in your own colors, fonts and logo, and you can edit every part of it. In another tool, change the words and colors in the HTML.")
QA_TOOL = ("Will they work in the email tool I already have?", "Usually, yes. They're made of plain email HTML, so they fit tools that take your own code, such as Mailchimp and Klaviyo. Fill in the blanks for your company name, address, links and unsubscribe link before you send.")
QA_PHONE = ("How do they look on phones and in dark mode?", "Columns stack on a phone, and each email has its own colors for dark mode. Some inboxes change dark colors by themselves, so it helps to send yourself a test first.")
QA_PHOTO = ("Can I keep the photos?", "Yes, they're free to use under the Unsplash license. Your own photos usually do better, though, because people like to see the real you.")
QA = [QA_FREE, QA_OWN, QA_TOOL, QA_PHONE, QA_PHOTO]

FEATS = [
    ("Your brand, right away", "Claritia uses your logo, colors and fonts, and rewrites the words for your business."),
    ("Three subject lines", "Each email comes with one subject and two more to try, so you can test which one gets opened."),
    ("Good timing", "Every page says when to send the email, because timing often matters as much as the words."),
    ("Phones and dark mode", "Each email is made for small screens too, with colors of its own for dark mode."),
]


line_icon = tpl.line_icon
SEND_ICON = {
    "before": '<path d="M19 5v14M4 12h11M11 8l4 4-4 4"/>',
    "after": '<path d="M5 5v14M9 12h11M16 8l4 4-4 4"/>',
    "days": tpl.ROW_ICON["date"], "months": tpl.ROW_ICON["date"],
    "every": '<path d="M4.5 9.5a8 8 0 0 1 14-2.5M19.5 14.5a8 8 0 0 1-14 2.5M18.8 3.5V7h-3.5M5.2 20.5V17h3.5"/>',
}
MAIL, FLAG = tpl.ROW_ICON["email"], '<path d="M6 21V4M6 5h11.5l-2.500 4 2.500 4H6"/>'.replace("500", "5")


def send_pic(t) -> str:
    """The send time, drawn: a path between the event and the email, a week, a year or a repeat (tools/send_times.py)."""
    s = SEND.get(t["slug"])
    if not s:
        return ""
    if s[0] in ("before", "after"):
        mail = f'<span class="esend__n esend__n--mail">{line_icon(MAIL)}<small>Email</small></span>'
        event = f'<span class="esend__n">{line_icon(FLAG)}<small>{esc(s[2])}</small></span>'
        a, b = (mail, event) if s[0] == "before" else (event, mail)
        return f'<div class="esend esend--path">{a}<span class="esend__gap"><b>{esc(s[1])}</b></span>{b}</div>'
    if s[0] == "every":
        return f'<div class="esend"><b class="esend__h">{esc(s[1])}</b><div class="esend__loop" aria-hidden="true">' + "".join(f'<i style="--i:{i}">{line_icon(MAIL)}</i>' for i in range(4)) + "</div></div>"
    on = {int(x) for x in s[1].split(",")}
    names = "MTWTFSS" if s[0] == "days" else "JFMAMJJASOND"
    cells = "".join(f'<i{f""" class="is-on" style="--i:{sorted(on).index(n)}" """ if n in on else ""}>{line_icon(MAIL) if n in on else ""}<small>{c}</small></i>' for n, c in enumerate(names, 1))
    return f'<div class="esend"><b class="esend__h">{esc(s[2])}</b><div class="esend__cells esend__cells--{s[0]}" aria-hidden="true">{cells}</div></div>'


LOGO = '<rect x="4" y="4" width="16" height="16" rx="4"/><path d="M4.5 16l4.500-4.500 4 4 2.500-2.500 4 4"/><circle cx="14.500" cy="8.500" r="1.200"/>'.replace("500", "5").replace("200", "2")
WORDS = '<path d="M5 6h14M5 10.7h14M5 15.3h14M5 20h8"/>'
BRANDS = list(dict.fromkeys(t["brand"]["name"] for t in T))
TIP_PHOTOS = ["typing-above", "full-notebook", "woman-laptop-smile", "coffee-and-plant", "man-keyboard", "yellow-desk-set"]


def when_list(items) -> str:
    """When to send each one: the emails' own notes, side by side."""
    rows = "".join(f'<li class="reveal"><a href="{path_of(t)}"><img src="{picture(t)}" alt="" width="600" height="720" loading="lazy"><span class="ewhen__t"><b>{esc(t["name"])}</b><small>{esc(t["when"])}</small></span>'
                   + (f'<span class="ewhen__k">{line_icon(SEND_ICON[SEND[t["slug"]][0]])}{esc(short(t["slug"]))}</span>' if t["slug"] in SEND else "") + "</a></li>" for t in items)
    return f"""<section class="section">
    <div class="wrap">
      <div class="sec-head reveal"><h2 class="h2">Send schedule</h2></div>
      <ul class="ewhen">{rows}</ul>
    </div>
  </section>"""


def index_page() -> None:
    items = by_turns()
    lead = f"{len(T)} ready emails, from a first welcome to a friendly win-back. Use one in Claritia in your own brand, or copy the HTML into the tool you already have."
    who = (("woman-laughing-laptop", "mail", "Monthly newsletter", "In your own brand"), ("man-smiling-office", "clock", "Sent on Tuesday", "At 9 in the morning"))
    feats = '<div class="tfeats">' + "".join(f'<div class="tfeat"><h3 class="h3">{esc(a)}</h3><p>{esc(b)}</p></div>' for a, b in FEATS) + "</div>"
    body = f"""{kit.hero("Email templates", "for every moment", lead, who, cta=kit.buttons(("Browse email templates", "#all"), ("Start free", APP + "/signup"), more=kit.own_ai()))}
  {gallery(HOME, items)}
  <section class="section">
    <div class="wrap">
      <div class="sec-head reveal"><h2 class="h2">Included features</h2></div>
      {feats}
    </div>
  </section>
  {faq_block(QA)}
  {close("Your next email", "is half written", ("Start free trial", APP + "/signup"))}"""
    page(HOME, f"{len(T)} free email templates for every industry", f"{len(T)} free email templates: newsletters, welcome emails, follow-ups, offers, events and more. Use one in your brand, or copy the HTML.", body,
         [crumbs([("Email templates", HOME)]), faq_ld(QA)])


def list_page(path: str, label: str, h: str, box: str, line: str, items, title: str) -> None:
    pair = tpl.PAIRS[sum(map(ord, path)) % len(tpl.PAIRS)]
    who = ((pair[0], "mail", items[0]["name"] if len(items[0]["name"]) < 25 else "New email", "In your own brand"), (pair[1], "clock", "Sent on Tuesday", "At 9 in the morning"))
    body = f"""{kit.hero(h, box, line + " Use one in your own brand, or copy the HTML.", who, crumb(("Email templates", HOME), (label, path)), f'<p class="sp-cta">{kit.own_ai()}</p>')}
  {gallery(path, mixed(items))}
  {when_list(items)}
  {close("Your next email", "is half written", ("Start free trial", APP + "/signup"))}"""
    page(path, [f"Free {title}", title], f"{len(items)} free {title[0].lower() + title[1:] if not title.startswith('SaaS') else title}. {line} Use one in your brand, or copy the HTML.", body, [crumbs([("Email templates", HOME), (label, path)])])


# One email ---------------------------------------------------------------------------------------------------------


def heading(t) -> str:
    return f"{t['name']} An email template" if t["name"].endswith("?") else f"{t['name']} email template"


def switch2(name: str, opts) -> str:
    return f'<div class="tpgs" role="radiogroup" aria-label="{name}" data-view="{opts[0][0]}">' + "".join(
        f'<button type="button" role="radio" data-v="{v}" aria-checked="{"true" if n == 0 else "false"}" tabindex="{0 if n == 0 else -1}">{lab}</button>' for n, (v, lab) in enumerate(opts)) + "</div>"


def ol(*items: str) -> str:
    return "<ol>" + "".join(f"<li><span>{x}</span></li>" for x in items) + "</ol>"


def email_page(t) -> None:
    path = path_of(t)
    use = f"{APP}/templates/emails/{t['slug']}"
    u = USE[t["useCase"]]
    b = t["brand"]
    h = heading(t)
    brand = lambda i: kit.brand_box(f"/templates/emails/{t['slug']}", i)
    sends = "A workflow can send it for you" if t["sends"] == "auto" else "You send it yourself"
    copy = '<button type="button" class="btn {}" data-copy-html>{}<span>Copy HTML</span></button>'
    # A face for each subject line: a brand's emails start with the same one
    at = BRANDS.index(b["name"])
    people = [face(list(FACES)[(at + 7 * n) % len(FACES)]) for n in range(3)]
    subjects = "".join(f'<li{" class=is-on" if n == 0 else ""}><button type="button" class="esub__b" data-subject="{esc(s)}" aria-pressed="{"true" if n == 0 else "false"}"><img class="esub__w" src="{people[n]}" alt="" width="36" height="36">'
                       f'<span class="esub__t"><b>{esc(s)}</b><small>{len(s)} characters</small></span></button><button type="button" class="esub__c" data-copy="{esc(s)}" aria-label="Copy: {esc(s)}">{COPY}</button></li>' for n, s in enumerate([t["subject"], *t["alts"]]))
    tip_photo = TIP_PHOTOS[sum(map(ord, t["slug"])) % len(TIP_PHOTOS)]
    same = [x for x in in_use(t["useCase"]) if x is not t and x["industry"] == t["industry"]] + [x for x in in_use(t["useCase"]) if x is not t and x["industry"] != t["industry"]]
    near = [x for x in in_ind(t["industry"]) if x is not t and x not in same] if t["industry"] != "general" else []
    related = mixed((same[:3] + near[:3] + same[3:])[:6])
    last = "Turn it on in a workflow and it goes out by itself, or send it to a list whenever you like." if t["sends"] == "auto" else "Send yourself a test, pick who gets it and choose the time."
    qa = [(f"Is the {t['name'].rstrip('?').lower()} email template free?", QA_FREE[1].replace("any email here", "this email").replace("In Claritia they come", "In Claritia it comes")), (QA_OWN[0], QA_OWN[1].replace("use one in Claritia", "use it in Claritia")),
          ("Will it work in the email tool I already have?", QA_TOOL[1].replace("They're made of", "It's made of").replace("so they fit", "so it fits")), ("How does it look on phones and in dark mode?", "Columns stack on a phone, and it has its own colors for dark mode. Pick Phone or Dark above the email to see both. Some inboxes change dark colors by themselves, so it helps to send yourself a test first.")]
    body = f"""<section class="thero thero--tpl">
    <div class="wrap">
      {crumb(("Email templates", HOME), (u["label"], use_path(u["id"])), (t["name"], path))}
      <div class="tpl__top">
        <div class="tpl__copy">
          <h1 class="h2">{esc(h)}</h1>
          <p class="lead">{esc(t["blurb"])}</p>
          <div class="tpl__tags"><span class="tag tag--sig">Free</span><a class="tag tag--link" href="{use_path(u["id"])}">{esc(u["label"])}</a><a class="tag tag--link" href="{ind_path(t["industry"])}">{esc(t["industryLabel"])}</a><span class="tag">{sends}</span></div>
        </div>
        <div class="tpl__ctas">{brand("bb-top")}<a class="btn btn--outline btn--lg" href="{use}">Use this template</a>{copy.format("btn--outline btn--lg", COPY)}{kit.own_ai(t["name"])}</div>
      </div>
    </div>
  </section>
  <section class="tpl" id="email">
    <div class="wrap tpl__in">
      <div class="tpl__main">
        <div class="tbar tbar--tpl">{switch2("Screen", [("desktop", "Desktop"), ("phone", "Phone")])}{switch2("Colors", [("light", "Light"), ("dark", "Dark")])}</div>
        <div class="email" data-email="/assets/email-templates/{t["slug"]}.html" data-name="{esc(b["name"])}" data-address="{esc(b["address"])}">
          <div class="email__top"><img class="email__who" src="{people[0]}" alt="" width="40" height="40"><div><b>{esc(t["subject"])}</b><small>{esc(b["name"])}</small><small class="email__pre">{esc(t["preheader"])}</small></div></div>
          <div class="email__in"><img src="{picture(t)}" alt="{esc(t["name"])} email from {esc(b["name"])}, a made-up brand" width="600" height="720"></div>
        </div>
        <p class="email__note">Shown in the colors of {esc(b["name"])}, a made-up brand. Yours takes its place.</p>
      </div>
      <aside class="tpl__side">
        <div class="tbox ebox" data-go><h2 class="tbox__t">Subject line ideas</h2><ul class="esub">{subjects}</ul></div>
        <div class="tbox ebox" data-go><h2 class="tbox__t">Best send time</h2>{send_pic(t)}<p class="tbox__p">{esc(t["when"])}</p></div>
        <div class="tbox ebox etip" data-go><div class="etip__pic">{kit.photo(tip_photo)}<span class="etip__i">{line_icon('<path d="M4 20l1-4L16.5 4.500a2.100 2.100 0 0 1 3 3L8 19zM14.500 6.500l3 3"/>'.replace("500", "5").replace("100", "1"))}</span></div><h2 class="tbox__t">Writing tip</h2><p class="tbox__p">{esc(t["tip"])}</p></div>
        <a class="btn btn--primary tbox__cta" href="{use}">Use this template{icon("arrow", "i s14 arr")}</a>
      </aside>
    </div>
  </section>
  {kit.brand_band(brand("bb-band"), "email", f'<img src="{picture(t)}" alt="" width="600" height="720" loading="lazy">')}
  <section class="section">
    <div class="wrap">
      <div class="sec-head reveal"><h2 class="h2">Two ways to use it</h2></div>
      <div class="eways">
        <div class="eway" data-go><div class="eway__pic eway__pic--own" aria-hidden="true"><div class="eway__chips"><span class="eway__chip">{line_icon(LOGO)}Your logo</span><span class="eway__chip"><i style="--c:#0c8c5e"></i><i style="--c:#1e4f9a"></i><i style="--c:#e8590c"></i>Your colors</span><span class="eway__chip">{line_icon(WORDS)}Your words</span></div><img class="eway__mail" src="{picture(t)}" alt="" width="600" height="720" loading="lazy"></div><h3 class="h3">In Claritia</h3>{ol("Pick <b>Use this template</b>. Claritia rewrites it for your business, in your colors and with your logo.", "Read it through and change anything you like, so it sounds like you.", last)}<p><a class="btn btn--primary" href="{use}">Use this template{icon("arrow", "i s14 arr")}</a></p></div>
        <div class="eway" data-go><div class="eway__pic eway__pic--code" aria-hidden="true"><div class="eway__code"><b></b><b></b><b></b><code style="--i:0">&lt;h1&gt;<em>{esc(t["subject"])}</em>&lt;/h1&gt;</code><code style="--i:1">&lt;p&gt;<em>[Your company]</em>&lt;/p&gt;</code><code style="--i:2">&lt;a&gt;<em>[Unsubscribe link]</em>&lt;/a&gt;</code></div><span class="eway__logos"><img src="/assets/logos/mailchimp.svg" alt="" width="26" height="26"><img src="/assets/logos/klaviyo.png" alt="" width="26" height="26"></span></div><h3 class="h3">In another email tool</h3>{ol("Pick <b>Copy HTML</b> and paste it where your tool takes your own code.", "Fill in the blanks in square brackets, like [Your company], [Your address] and [Unsubscribe link]. Most tools have their own tag for the last one.", "Swap in your words and photos, then send yourself a test to see how it lands.")}<p>{copy.format("btn--outline", COPY)}</p></div>
      </div>
    </div>
  </section>
  {faq_block(qa)}
  <section class="section">
    <div class="wrap">
      <div class="trel__head"><h2 class="h2">Related email templates</h2><span class="trel__more"><a class="more" href="{use_path(u["id"])}">{esc(u["label"])}{icon("arrow", "i s14 arr")}</a><a class="more" href="{ind_path(t["industry"])}">{esc(t["industryLabel"])}{icon("arrow", "i s14 arr")}</a></span></div>
      <div class="tgrid tgrid--3">{"".join(card(x) for x in related)}</div>
    </div>
  </section>
  {close("This email", "in your own words", ("Use this template", use))}"""
    who = "" if t["industry"] == "general" else " " + WHO_LINE[t["industry"]]
    page(path, [f"{h}{who} (free)", h + who, f"{h} (free)", h], f"{t['blurb']} Free, with three subject lines and when to send it. Use it in your brand or copy the HTML.", body,
         [crumbs([("Email templates", HOME), (u["label"], use_path(u["id"])), (t["name"], path)]), faq_ld(qa)], f'<script src="/assets/emails.js?v={JS_V}" defer></script>\n')


COPY = '<svg class="i" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="9" y="9" width="11" height="11" rx="2.5"/><path d="M15 9V6.5A2.5 2.5 0 0 0 12.5 4h-6A2.5 2.5 0 0 0 4 6.5v6A2.5 2.5 0 0 0 6.5 15H9"/></svg>'


def sitemap() -> None:
    sm = ROOT / "sitemap.xml"
    text = re.sub(r"\s*<!-- emails:start -->.*?<!-- emails:end -->", "", sm.read_text(), flags=re.S)
    urls = [HOME] + [use_path(u["id"]) for u in USES] + [ind_path(i["value"]) for i in INDS] + [path_of(t) for t in T]
    lines = "\n".join(f"  <url><loc>{SITE}{u}</loc></url>" for u in urls)
    sm.write_text(text.replace("</urlset>", f"  <!-- emails:start -->\n{lines}\n  <!-- emails:end -->\n</urlset>"))


def main() -> None:
    missing = [t["slug"] for t in T if not (ROOT / picture(t).strip("/")).exists()]
    assert not missing, f"no picture for {missing}: run node tools/email-pictures.js"
    index_page()
    for u in USES:
        h, box = USE_TITLE[u["id"]]
        list_page(use_path(u["id"]), u["label"], h, box, u["blurb"], in_use(u["id"]), f"{h} {box}")
    for i in INDS:
        v = i["value"]
        list_page(ind_path(v), i["label"], "Email templates", WHO_LINE[v], IND_LINE[v], in_ind(v), f"Email templates {WHO_LINE[v]}")
    for t in T:
        email_page(t)
    sitemap()
    print(f"wrote {HOME}, {len(USES)} use cases, {len(INDS)} industries and {len(T)} emails")


if __name__ == "__main__":
    main()
