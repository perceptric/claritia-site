"""Builds /pricing/index.html and pricing.md: a free plan, three flat plans, extra usage, every feature side by side, a calculator
(assets/pricing.js) and questions. The plans, limits and extra usage prices below feed all of them. Run: python3 tools/pricing.py"""
import json, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import kit  # noqa: E402
import shell  # noqa: E402
import sample  # noqa: E402

esc = shell.esc
PRICE_V = 1  # raise after changing assets/pricing.css or assets/pricing.js

# The plans. Prices are dollars per month for the whole workspace; yearly is the monthly price with 20% off, billed once
# a year. Teammates are free and unlimited on every paid plan. Enterprise has no list price (m and y are None).
# Limits are per month (None: no limit). pack: dollars for 10,000 more emails and the most packs a plan can add;
# credit: dollars for 1,000 more AI credits. The home page cards (PLANS in tools/sample.py) show the same numbers.
SIGNUP = "https://app.tryclaritia.com/signup"
DEMO = "mailto:hello@tryclaritia.com?subject=Claritia%20demo"
PLANS = [
    {"id": "free", "name": "Free", "for": "For trying Claritia on your own", "m": 0, "y": 0,
     "emails": 500, "credits": 100, "forms": 100, "social": 1, "users": 1, "btn": ("Start for free", SIGNUP, "ghost"),
     "line": "500 emails, 100 AI credits and 100 form submissions a month, for one person. Every form template is included. No card needed."},
    {"id": "growth", "name": "Growth", "for": "For a small team that sends every week", "m": 59, "y": 47,
     "emails": 10000, "credits": 2000, "forms": 2500, "social": 5, "users": None, "pack": (15, 3), "credit": 25,
     "btn": ("Start free trial", SIGNUP, "ghost"), "plus": "Free",
     "top": [("users", "Unlimited teammates"), ("repost", "Leads synced to your CRM"), ("shield", "No Claritia badge on forms"),
             ("pen", "Payments and e-signatures on forms"), ("star", "Your own brand on every form")]},
    {"id": "pro", "name": "Pro", "for": "For a team running campaigns every week", "m": 199, "y": 159, "pick": True,
     "emails": 50000, "credits": 7500, "forms": 10000, "social": 15, "users": None, "pack": (10, 5), "credit": 22,
     "btn": ("Start free trial", SIGNUP, "primary"), "plus": "Growth",
     "top": [("mail", "Follow-ups from your own domain"), ("link", "Your own domain on tracked links"), ("chart", "Inbox health, so you know emails land"),
             ("list", "Half-finished answers, saved"), ("chat", "Priority email help")]},
    {"id": "scale", "name": "Scale", "for": "For big lists and a sales team", "m": 499, "y": 399,
     "emails": 200000, "credits": 20000, "forms": None, "social": 50, "users": None, "pack": (7, None), "credit": 18,
     "btn": ("Start free trial", SIGNUP, "ghost"), "plus": "Pro",
     "top": [("repost", "Salesforce, synced both ways"), ("globe", "Forms on your own domain"), ("form", "No limit on form submissions"),
             ("chat", "Chat with our team")]},
    {"id": "enterprise", "name": "Enterprise", "for": "For large teams", "m": None, "y": None,
     "btn": ("Book a demo", DEMO, "ghost"), "plus": "Scale",
     "line": "Everything in Scale, with emails, AI credits and social accounts set to what you need, and an account manager you know by name."},
]
PLAN = {p["id"]: p for p in PLANS}

Y, N = True, False
SOON = "soon"
CRMS = ["hubspot.svg", "pipedrive.png", "attio.png"]

# Every feature, by group. A row is (icon, label, [free, growth, pro, scale, enterprise]): the icon is a name in sample.ICONS or
# a list of logos, and a value is True, False or a few words. Add SOON as a fourth item for a feature that isn't built yet.
# Groups in MORE stay folded until someone asks for every feature.
GROUPS = [
    ("Included each month", [
        ("mail", "Emails sent", ["500", "10,000", "50,000", "200,000", "Custom"]),
        ("spark", "AI credits", ["100", "2,000", "7,500", "20,000", "Custom"]),
        ("form", "Form submissions", ["100", "2,500", "10,000", "Unlimited", "Unlimited"]),
        ("plus", "10,000 more emails", [N, "$15, up to 3 times", "$10, up to 5 times", "$7, no limit", "Custom"]),
        ("bolt", "1,000 more AI credits", [N, "$25", "$22", "$18", "Custom"]),
    ]),
    ("Your workspace", [
        ("users", "Teammates", ["1", "Unlimited", "Unlimited", "Unlimited", "Unlimited"]),
        ("list", "Contacts", ["Unlimited", "Unlimited", "Unlimited", "Unlimited", "Unlimited"]),
        ("social", "Social accounts", ["1", "5", "15", "50", "Custom"]),
        ("cal", "Social calendar, posts, inbox and analytics", [Y, Y, Y, Y, Y]),
        ("flow", "Email workflows and campaigns", [Y, Y, Y, Y, Y]),
        ("list", "Audiences", [Y, Y, Y, Y, Y]),
        ("page", "Landing pages", [Y, Y, Y, Y, Y]),
        (["claude.svg", "openai.svg", "cursor.svg"], "Use it from Claude, ChatGPT or Cursor", [Y, Y, Y, Y, Y]),
    ]),
    ("Forms", [
        ("form", "Unlimited forms, 36 field types", [Y, Y, Y, Y, Y]),
        ("grid", "1,000 templates and 108 styles", [Y, Y, Y, Y, Y]),
        ("flow", "Conditional logic and page skips", [Y, Y, Y, Y, Y]),
        ("shield", "No Claritia badge", [N, Y, Y, Y, Y]),
        ("star", "Custom brand", [N, Y, Y, Y, Y]),
        ("pen", "e-Signatures", [N, Y, Y, Y, Y]),
        (["stripe.svg", "paypal.svg", "square.svg"], "Payments", [N, Y, Y, Y, Y]),
        ("list", "Partial answers, with the question each person stopped on", [N, N, Y, Y, Y]),
        ("globe", "Your own domain for forms", [N, N, N, Y, Y]),
    ]),
    ("Email", [
        ("send", "Follow-up emails after each submission", [Y, Y, Y, Y, Y]),
        (["gmail.svg", "outlook.jpg"], "Emails from your own Gmail or Outlook", [Y, Y, Y, Y, Y]),
        ("pen", "Your own wording and times", [N, Y, Y, Y, Y]),
        ("mail", "Follow-up emails from your own domain", [N, N, Y, Y, Y]),
        ("link", "Custom tracking domain", [N, N, Y, Y, Y]),
        ("chart", "Inbox health", [N, N, Y, Y, Y]),
    ]),
    ("Connections", [
        (["slack.svg", "teams.png", "discord.svg"], "Slack, Teams and Discord", [Y, Y, Y, Y, Y]),
        (["googlesheets.svg", "airtable.svg", "notion.svg"], "Sheets, Airtable and Notion", [Y, Y, Y, Y, Y]),
        (CRMS, "CRM sync", [N, Y, Y, Y, Y]),
        (["salesforce.svg"], "Salesforce two-way sync", [N, N, N, Y, Y]),
    ]),
    ("Help from our team", [
        ("search", "Help center", [Y, Y, Y, Y, Y]),
        ("mail", "Email help", [Y, "In 1 business day", "Priority", "Priority", "Priority"]),
        ("chat", "Chat help", [N, N, N, Y, Y]),
        ("users", "A named account manager", [N, N, N, N, Y]),
    ]),
]
MORE = [
    ("More for forms", [
        ("layers", "Multi-page forms with a progress bar", [Y, Y, Y, Y, Y]),
        ("up", "File uploads", [Y, Y, Y, Y, Y]),
        ("plus", "Calculations and formulas", [Y, Y, Y, Y, Y]),
        ("search", "Hidden fields (UTM tags, page, referrer)", [Y, Y, Y, Y, Y]),
        ("link", "Pre-fill from the link", [Y, Y, Y, Y, Y]),
        ("check", "Checks on every field", [Y, Y, Y, Y, Y]),
        ("cal", "Thank-you screen with a button to your booking page", [Y, Y, Y, Y, Y]),
        ("save", "Save and finish later", [Y, Y, Y, Y, Y]),
        ("chart", "Where people leave, page by page", [Y, Y, Y, Y, Y]),
        ("heart", "Works on phones and by keyboard", [Y, Y, Y, Y, Y]),
        ("arrow", "Redirect on completion", [N, Y, Y, Y, Y]),
        ("globe", "Form translation", [N, N, Y, Y, Y], SOON),
        ("shield", "Block duplicate answers", [N, N, Y, Y, Y], SOON),
        ("flow", "A/B testing", [N, N, N, Y, Y], SOON),
        ("flag", "Ad pixels", [N, N, N, Y, Y], SOON),
    ]),
    ("Sharing", [
        ("link", "Share form by link", [Y, Y, Y, Y, Y]),
        ("page", "Embed form with one script tag", [Y, Y, Y, Y, Y]),
        ("layers", "Popup embed", [Y, Y, Y, Y, Y]),
        ("grid", "QR code", [Y, Y, Y, Y, Y]),
        (["wordpress.svg", "webflow.svg", "framer.svg"], "Embeds on WordPress, Webflow, Framer, Shopify and Squarespace", [Y, Y, Y, Y, Y]),
    ]),
    ("Claritia AI", [
        ("spark", "Build a form from one plain sentence", [Y, Y, Y, Y, Y]),
        ("pen", "Add and fix questions", [Y, Y, Y, Y, Y]),
        ("check", "Draft emails and posts that wait for your approval", [Y, Y, Y, Y, Y]),
    ]),
    ("More connections", [
        ("bolt", "API, MCP server and webhooks", [Y, Y, Y, Y, Y]),
        ("down", "CSV export", [Y, Y, Y, Y, Y]),
        (["googleanalytics.svg", "meta.svg", "googleads.svg"], "Google Analytics, Google Tag Manager, Meta Pixel and Google Ads tags", [Y, Y, Y, Y, Y]),
        (["googleforms.svg"], "Google Forms import", [Y, Y, Y, Y, Y]),
        (["typeform.svg", "tally.png", "webflow.svg"], "Answers from Typeform, Tally and Webflow", [Y, Y, Y, Y, Y]),
        (CRMS, "HubSpot, Pipedrive, Attio, Close, Zoho CRM, Dynamics 365, GoHighLevel, Freshsales, Copper, Keap and monday CRM", [N, Y, Y, Y, Y]),
        (["omniscient.svg"], "Omniscient", [N, Y, Y, Y, Y]),
        (["excel.png", "postgresql.svg", "mysql.svg"], "Excel Online, PostgreSQL and MySQL", [Y, Y, Y, Y, Y]),
        (["mailchimp.svg", "klaviyo.png", "brevo.svg"], "Mailchimp, Klaviyo, ActiveCampaign, Brevo, Kit and MailerLite", [Y, Y, Y, Y, Y]),
        (["linear.svg", "trello.svg", "intercom.svg"], "Linear, Trello, ClickUp, monday.com, SmartSuite, Zendesk, Freshdesk and Intercom", [Y, Y, Y, Y, Y]),
        (["googledocs.svg", "docusign.png", "pandadoc.png"], "Google Docs, DocuSign and PandaDoc", [Y, Y, Y, Y, Y]),
        (["googledrive.svg", "dropbox.svg", "box.svg"], "Files to Google Drive, OneDrive, Dropbox, Box and Amazon S3", [Y, Y, Y, Y, Y]),
        (["segment.png", "posthog.svg", "mixpanel.svg"], "Segment, PostHog, Mixpanel and Amplitude", [Y, Y, Y, Y, Y]),
        (["meta.svg", "googleads.svg"], "Meta Conversions API and Google Ads offline conversions", [Y, Y, Y, Y, Y]),
        (["twilio.svg"], "Text and WhatsApp messages on your own Twilio", [Y, Y, Y, Y, Y]),
    ]),
    ("Security and results", [
        ("shield", "Cloudflare spam protection", [Y, Y, Y, Y, Y]),
        ("lock", "Honeypot and rate limit", [Y, Y, Y, Y, Y]),
        ("mail", "Disposable email blocking", [Y, Y, Y, Y, Y]),
        ("page", "GDPR wording", [Y, Y, Y, Y, Y]),
        ("save", "Every answer saved", [Y, Y, Y, Y, Y]),
        ("users", "Repeat people merged by email", [Y, Y, Y, Y, Y]),
        ("chart", "Views, starts and answers for each form", [Y, Y, Y, Y, Y]),
    ]),
]

# The fine print: what usually goes wrong with a pricing page, and what happens here.
PROMISES = [
    ("users", "Everyone gets a seat", "Marketing, sales, your agency. Every paid plan has unlimited teammates, so nobody shares a login to save money."),
    ("shield", "You never lose a lead", "Go past your form submissions and we still save every answer. Move up a plan when you want to see more."),
    ("list", "Bring your whole list", "We don't count contacts on any plan. Your list can double and your price stays the same until you send more."),
]

FAQ = [
    ("How does the free trial work?", "You get 14 days of Pro and no card is needed. The trial includes 1,000 emails, 100 AI credits, 250 form submissions and 3 social accounts, and you can connect your tools, such as HubSpot, Slack and Google Sheets. Salesforce is on Scale."),
    ("What happens when the trial ends?", "You move to the Free plan. Your forms keep working and saving every answer. Pick a paid plan any time to get the rest back."),
    ("Do teammates cost extra?", "No. Every paid plan has unlimited teammates. Free is for one person."),
    ("Do you charge for contacts?", "No. Contacts are unlimited on every plan, Free included. You pay for the emails you send."),
    ("What if we need more emails?", "Add 10,000 more for the month. It's $15 on Growth (up to 3 times), $10 on Pro (up to 5 times) and $7 on Scale (as many as you need). Need more than your plan can add? Move up a plan."),
    ("What is an AI credit?", "One thing Claritia AI does for you, like writing a form or drafting an email. A small change is 1 credit and a whole new form is 10."),
    ("What happens when AI credits run out?", "AI writing waits for the next month, or you can add 1,000 credits for $25 on Growth, $22 on Pro or $18 on Scale. Your forms and workflows keep running either way."),
    ("What if a plan passes its form submissions?", "Every submission is saved, so no lead is lost. Move up a plan for more room. Scale and Enterprise have no limit."),
    ("How does yearly billing work?", "Pay for the year up front and save 20%. Monthly plans renew each month."),
    ("Can I change or cancel my plan?", "Yes, any time from Settings. An upgrade starts right away. A cancel takes effect at the end of the period you paid for."),
    ("What does Enterprise add?", "Email volume, AI credits and social accounts set to what your team needs, and a named account manager. Book a demo and we will work out the price with you."),
    ("What does Soon mean?", "The feature is being built. It joins your plan when it ships, at no extra cost."),
]

CSS = f'<link rel="stylesheet" href="/assets/pricing.css?v={PRICE_V}">\n'
JS = f'<script src="/assets/pricing.js?v={PRICE_V}" defer></script>'

# Where the calculator starts: (id, label, note, stops, the stop it opens on). assets/pricing.js moves them.
SLIDERS = [
    ("emails", "Emails a month", "Every newsletter, campaign and follow-up you send.", [500, 1000, 2500, 5000, 10000, 15000, 20000, 30000, 50000, 70000, 100000, 150000, 200000, 300000], 6),
    ("credits", "AI credits a month", "A small change is 1 credit. A whole new form is 10.", [100, 250, 500, 1000, 2000, 3000, 5000, 7500, 10000, 15000, 20000, 30000], 3),
    ("forms", "Form submissions a month", "Answers people send you.", [100, 250, 500, 1000, 2500, 5000, 10000, 25000, 50000], 3),
    ("social", "Social accounts", "LinkedIn, Instagram, X and Facebook pages.", [1, 2, 3, 5, 8, 10, 15, 25, 50], 2),
    ("users", "Teammates", "Free on every paid plan.", [1, 2, 3, 5, 8, 12, 20, 35, 50], 4),
]


def price(m, y):
    if m is None:
        return "Custom"
    if m == y:
        return f"${m}"
    return f'<span data-monthly>${m}</span><span data-yearly>${y}</span>'


def short(n):
    """2500 as 2.5k."""
    if n is None:
        return "Unlimited"
    return f"{n / 1000:g}k" if n >= 1000 else str(n)


def ic(name):
    """The colored tile with an icon, or the logos of the tools a row is about."""
    if isinstance(name, list):
        return '<span class="pz-lg">' + "".join(f'<img src="/assets/logos/{f}" alt="" width="18" height="18" loading="lazy">' for f in name) + "</span>"
    return f'<span class="pz-ic pz-ic--{name}">{sample.i(name)}</span>'


def slots(n):
    """The mark's time slots, more of them booked on each bigger plan."""
    return f'<span class="pz-slots" aria-hidden="true">{"".join('<i class="on"></i>' if k < n else "<i></i>" for k in range(12))}</span>'


def card(p, n):
    pick = p.get("pick")
    label, href, kind = p["btn"]
    use = [("mail", "Emails", p["emails"], "/mo"), ("spark", "AI credits", p["credits"], "/mo"), ("form", "Submissions", p["forms"], "/mo"), ("social", "Social accounts", p["social"], "")]
    cells = "".join(f'<li>{ic(i)}<span><small>{a}</small><b>{short(v)}</b>{f"<em>{per}</em>" if v and per else ""}</span></li>' for i, a, v, per in use)
    items = "".join(f"<li>{ic(i)}{esc(t)}</li>" for i, t in p["top"])
    tag = '<span class="tag tag--green">Best for most teams</span>' if pick else ""
    return f"""<div class="pz-card{' pz-card--pick' if pick else ''}" data-plan="{p['id']}">
          <div class="pz-card__top">{slots(n)}{tag}</div>
          <h2>{p['name']}</h2>
          <p class="pz-card__for">{esc(p['for'])}</p>
          <p class="pz-card__price"><b>{price(p['m'], p['y'])}</b><small>/month<span data-yearly>, billed yearly</span></small></p>
          <a class="btn btn--{kind} btn--lg" href="{href}">{label}</a>
          <ul class="pz-use">{cells}</ul>
          <h3>Everything in {p['plus']}, plus</h3>
          <ul class="pz-list">{items}</ul>
        </div>"""


def side(p, n):
    label, href, kind = p["btn"]
    return f"""<div class="pz-side" data-plan="{p['id']}">{slots(n)}
          <div><h2>{p['name']} <small>{price(p['m'], p['y'])}</small></h2><p>{esc(p['line'])}</p></div>
          <a class="btn btn--{kind}" href="{href}">{label}</a></div>"""


def cell(v, pick):
    cls = ' class="pick"' if pick else ""
    if v is True:
        return f'<td{cls}><span class="pz-yes"><svg aria-hidden="true"><use href="#i-check"/></svg></span><span class="sr-only">Included</span></td>'
    if v is False:
        return f'<td{cls}><span class="no" aria-hidden="true">–</span><span class="sr-only">Not included</span></td>'
    return f"<td{cls}>{esc(v)}</td>"


def rows(groups):
    out = []
    for name, items in groups:
        out.append(f'<tr class="grp"><th colspan="{len(PLANS) + 1}" scope="colgroup">{esc(name)}</th></tr>')
        for icon, label, vals, *soon in items:
            tag = ' <span class="tag">Soon</span>' if soon else ""
            out.append(f'<tr><th scope="row"><span class="pz-row">{ic(icon)}<span>{esc(label)}{tag}</span></span></th>' + "".join(cell(v, PLANS[k].get("pick")) for k, v in enumerate(vals)) + "</tr>")
    return "\n".join(out)


def table():
    heads = "".join(
        f'<th scope="col"{" class=pick" if p.get("pick") else ""}>{p["name"]}<small>{price(p["m"], p["y"])}{"/mo" if p["m"] else ""}</small></th>'
        for p in PLANS)
    return f"""<div class="ftable"><table>
<caption class="sr-only">Every feature in each Claritia plan</caption>
<thead><tr><th scope="col"><span class="sr-only">Feature</span></th>{heads}</tr></thead>
<tbody>
{rows(GROUPS)}
</tbody>
<tbody id="more-features" data-more>
{rows(MORE)}
</tbody></table></div>
<p class="pz-more js-only"><button type="button" class="btn btn--ghost btn--lg" data-more-btn aria-expanded="false" aria-controls="more-features">Show {sum(len(x) for _, x in MORE)} more features{sample.i("down")}</button></p>"""


def bill(want):
    """The cheapest way to cover a month: (plan, email packs, credit packs, dollars). assets/pricing.js does the same sum."""
    best = None
    for p in PLANS:
        if p["m"] is None or any(p[k] is not None and want[k] > p[k] for k in ("forms", "social", "users")):
            continue
        packs = max(0, -(-(want["emails"] - p["emails"]) // 10000))
        cr = max(0, -(-(want["credits"] - p["credits"]) // 1000))
        if "pack" not in p and (packs or cr):
            continue
        if packs and p["pack"][1] is not None and packs > p["pack"][1]:
            continue
        total = p["m"] + (packs * p["pack"][0] + cr * p["credit"] if packs or cr else 0)
        if best is None or total < best[3]:
            best = (p, packs, cr, total)
    return best


def calculator():
    want = {k: stops[at] for k, _, _, stops, at in SLIDERS}
    p, packs, cr, total = bill(want)
    data = json.dumps({"plans": [{k: x.get(k) for k in ("name", "m", "emails", "credits", "forms", "social", "users", "pack", "credit")} for x in PLANS if x["m"] is not None],
                       "stops": {k: stops for k, _, _, stops, _ in SLIDERS}}, separators=(",", ":"))
    fields = "".join(f"""<div class="pz-f">{ic({"emails": "mail", "credits": "spark", "forms": "form", "social": "social", "users": "users"}[k])}<div>
<p class="pz-f__t"><label for="pz-{k}">{label}</label><output for="pz-{k}" data-out="{k}">{want[k]:,}</output></p>
<input type="range" id="pz-{k}" data-in="{k}" min="0" max="{len(stops) - 1}" value="{at}" step="1" aria-valuetext="{want[k]:,}" aria-describedby="pz-{k}-n" style="--p:{at / (len(stops) - 1):.3f}">
<p class="pz-f__n" id="pz-{k}-n">{note}</p></div></div>""" for k, label, note, stops, at in SLIDERS)
    return f"""<div class="pz-calc js-only" data-calc>
<div class="pz-calc__in">{fields}</div>
<div class="pz-bill"><p class="pz-bill__h">Your monthly bill</p>
<p class="pz-bill__p"><small>Your best fit</small><b data-b="name">{p["name"]}</b></p>
<dl><div><dt data-b="plan">{p["name"]} plan</dt><dd data-b="base">${p["m"]}</dd></div>
<div data-row="packs"{"" if packs else " hidden"}><dt data-b="packs">{packs * 10000:,} more emails</dt><dd data-b="packsd">${packs * p["pack"][0]}</dd></div>
<div data-row="cr"{"" if cr else " hidden"}><dt data-b="cr">{cr * 1000:,} more AI credits</dt><dd data-b="crd">${cr * p["credit"]}</dd></div>
<div><dt data-b="users">{want["users"]} teammates</dt><dd>$0</dd></div>
<div class="pz-bill__t"><dt>Total</dt><dd><span data-b="total" aria-live="polite">${total}</span>/month</dd></div></dl>
<a class="btn btn--primary btn--lg" href="{SIGNUP}" data-b="go">Start with {p["name"]}</a>
<p class="pz-bill__n">Billed monthly. Pay yearly and the plan costs 20% less.</p></div>
<script type="application/json" data-calc-data>{data}</script>
</div>"""


def faq():
    plus = '<svg aria-hidden="true"><use href="#i-plus"/></svg>'
    return "".join(f"<details><summary>{esc(q)} {plus}</summary><p>{esc(a)}</p></details>" for q, a in FAQ)


def page():
    switch = """<div class="pr-tools">
        <div class="bill js-only" data-bill role="group" aria-label="Billing period">
          <button type="button" data-bill-to="monthly" aria-pressed="true">Monthly</button>
          <button type="button" data-bill-to="yearly" aria-pressed="false">Yearly <em>Save 20%</em></button>
        </div>
      </div>"""
    plans = f"""<div class="pz-plans">
        {card(PLAN["growth"], 4)}
        {card(PLAN["pro"], 8)}
        {card(PLAN["scale"], 12)}
      </div>
      <div class="pz-sides">
        {side(PLAN["free"], 1)}
        {side(PLAN["enterprise"], 12)}
      </div>"""
    promises = "".join(f"<li>{ic(i)}<h3>{esc(a)}</h3><p>{esc(b)}</p></li>" for i, a, b in PROMISES)
    main = f"""<div id="pricing" class="pz">
{kit.hero("One price", "for your whole team", "Forms, email, social, landing pages and AI in one place. Pay for what you send, not for how many people help you send it.", cta=switch, after=plans, id="price-h")}
<section class="sp-sec" id="features" aria-labelledby="feat-h"><div class="sp-frame">
<div class="sp-head"><h2 class="sp-h2" id="feat-h">Compare plans <span class="sp-tone">line by line</span></h2></div>
{table()}
</div></section>
<section class="sp-sec pz-dark" aria-labelledby="fine-h"><div class="sp-frame">
<div class="sp-head"><h2 class="sp-h2" id="fine-h">The fine print, <span class="sp-tone">in big print</span></h2></div>
<ul class="pz-prom">{promises}</ul>
</div></section>
<section class="sp-sec js-only" id="calculator" aria-labelledby="calc-h"><div class="sp-frame">
<div class="sp-head"><h2 class="sp-h2" id="calc-h">Work out <span class="sp-tone">your bill</span></h2><p class="sp-lead">Set a normal month. We'll find the cheapest plan that covers it, extras included.</p></div>
{calculator()}
</div></section>
  <div class="frame">
    <section class="pr-sec" id="faq" aria-labelledby="faq-h">
      <div class="faq">
        <div class="faq__head">
          <h2 class="h2" id="faq-h">Questions</h2>
          <p class="lead">Something else? <a href="mailto:hello@tryclaritia.com">hello@tryclaritia.com</a></p>
        </div>
        <div class="qa">{faq()}</div>
      </div>
    </section>
  </div>
</div>

{kit.end()}
{JS}"""
    title = "Pricing and Plans, Start for Free"
    g, r, c = PLAN["growth"], PLAN["pro"], PLAN["scale"]
    desc = f"Start for free. Growth is ${g['m']}, Pro ${r['m']} and Scale ${c['m']} a month, with forms, email, social and AI in one place and unlimited teammates on every paid plan."
    return shell.head(title, desc, "/pricing", CSS) + "\n" + shell.body(sample.ICONS + main)


def md_cell(v):
    return "Yes" if v is True else "–" if v is False else str(v)


def markdown():
    """pricing.md, the plain-text copy of this page, from the same data."""
    cost = [f"${p['m']}/month (${p['y']}/month yearly)" if p["m"] else "$0" if p["m"] == 0 else "Custom" for p in PLANS]
    lines = [
        "# Claritia pricing", "",
        "Claritia is one platform for email, social, forms and campaigns. It plans, writes, posts and sends every piece from one workspace.", "",
        "There is a Free plan, and three paid plans by how much you send. Forms and social come with every plan, and teammates are free and unlimited on every paid plan.", "",
        "| | " + " | ".join(p["name"] for p in PLANS) + " |",
        "|---|" + "---|" * len(PLANS),
        "| Price | " + " | ".join(cost) + " |",
    ]
    for name, items in GROUPS + MORE:
        lines.append(f"| **{name}** |" + " |" * len(PLANS))
        for _, label, vals, *soon in items:
            lines.append(f"| {label}{' (soon)' if soon else ''} | " + " | ".join(md_cell(v) for v in vals) + " |")
    lines += [
        "",
        "- Free trial: 14 days of Pro, no card needed, with 1,000 emails, 100 AI credits, 250 form submissions and 3 social accounts. Salesforce is on Scale. When it ends, the team moves to the Free plan.",
        "- Billed monthly. Pay yearly and save 20%. Change or cancel any time from Settings.",
        "- An AI credit is one thing Claritia AI does: a small change is 1 credit, a whole new form is 10.",
        "- Enterprise: custom volume, custom social accounts and a named account manager. Book a demo: hello@tryclaritia.com",
        '- "Soon" features join the plan when they ship, at no extra cost.',
        "- Suite bundle: run two or more of Arrowsterr, Claritia and Omniscient and save 20%.",
        "",
        "Full page: https://tryclaritia.com/pricing",
        "Start for free: https://app.tryclaritia.com/signup",
        "",
    ]
    (ROOT / "pricing.md").write_text("\n".join(lines))


if __name__ == "__main__":
    markdown()
    out = ROOT / "pricing" / "index.html"
    out.parent.mkdir(exist_ok=True)
    out.write_text(page())
    print("wrote", out.relative_to(ROOT))
