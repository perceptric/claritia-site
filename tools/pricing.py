"""Builds /pricing/index.html and pricing.md: flat plans sold by email volume, extra email packs, every feature side by side and questions. Teammates are free on every plan. Run: python3 tools/pricing.py"""
import pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import kit  # noqa: E402
import shell  # noqa: E402
import sample  # noqa: E402

esc = shell.esc

# The plans. Prices are dollars per month for the whole workspace; yearly is the monthly price with 20% off, billed once
# a year. Teammates are free and unlimited on every plan. Enterprise has no list price (m and y are None).
SIGNUP = "https://app.tryclaritia.com/signup"
DEMO = "mailto:hello@tryclaritia.com?subject=Claritia%20demo"
PLANS = [
    {"id": "trial", "name": "Free trial", "for": "Try all of Claritia for 14 days", "m": 0, "y": 0,
     "btn": ("Start free trial", SIGNUP, "ghost"),
     "top": ["1,000 emails in the 14 days", "100 AI credits in the 14 days", "250 form submissions in the 14 days", "3 social accounts", "Unlimited teammates", "Forms, social posts, email workflows and landing pages", "Claritia AI", "HubSpot, Slack, Google Sheets and your other tools", "API and MCP server"]},
    {"id": "growth", "name": "Growth", "for": "For small teams that send each week", "m": 49, "y": 39,
     "btn": ("Start free trial", SIGNUP, "ghost"), "plus": "the trial",
     "top": ["10,000 emails/month", "1,000 AI credits/month", "2,000 form submissions/month", "5 social accounts", "No Claritia badge on forms", "e-Signatures and Stripe payments", "Custom brand"]},
    {"id": "pro", "name": "Pro", "for": "For teams that send to bigger lists", "m": 149, "y": 119, "pick": True,
     "btn": ("Start free trial", SIGNUP, "primary"), "plus": "Growth",
     "top": ["50,000 emails/month", "5,000 AI credits/month", "10,000 form submissions/month", "15 social accounts", "Partial answers", "Custom tracking domain", "Inbox health", "Follow-up emails from your own domain"]},
    {"id": "scale", "name": "Scale", "for": "For teams with large lists", "m": 399, "y": 319,
     "btn": ("Start free trial", SIGNUP, "ghost"), "plus": "Pro",
     "top": ["200,000 emails/month", "15,000 AI credits/month", "Unlimited form submissions", "50 social accounts", "Your own domain for forms", "Salesforce two-way sync", "Chat help"]},
    {"id": "enterprise", "name": "Enterprise", "for": "For large teams that need more volume", "m": None, "y": None,
     "btn": ("Book a demo", DEMO, "ghost"), "plus": "Scale",
     "top": ["Custom email volume", "Custom AI credits", "Custom social accounts", "A named account manager"]},
]

# Extra email packs, on any paid plan, as many as you need: (emails, dollars per month).
PACKS = [("10,000", 10), ("50,000", 40), ("100,000", 70)]

Y, N = True, False
SOON = "soon"

# Every feature, by group. A row is (label, [trial, growth, pro, scale, enterprise]) with True, False or a short
# value; add SOON as a third item for a feature that isn't built yet.
GROUPS = [
    ("Plan", [
        ("Price", ["$0 for 14 days", ("$49/month", "$39/month"), ("$149/month", "$119/month"), ("$399/month", "$319/month"), "Custom"]),
        ("Emails", ["1,000 in 14 days", "10,000/month", "50,000/month", "200,000/month", "Custom"]),
        ("Extra email packs", [N, "From $10/month", "From $10/month", "From $10/month", "Custom"]),
        ("AI credits", ["100 in 14 days", "1,000/month", "5,000/month", "15,000/month", "Custom"]),
        ("Form submissions", ["250 in 14 days", "2,000/month", "10,000/month", "Unlimited", "Unlimited"]),
        ("Social accounts", ["3", "5", "15", "50", "Custom"]),
        ("Teammates", ["Unlimited", "Unlimited", "Unlimited", "Unlimited", "Unlimited"]),
        ("Claritia badge on forms", ["Shown", "Removed", "Removed", "Removed", "Removed"]),
    ]),
    ("On every plan", [
        ("Forms", [Y, Y, Y, Y, Y]),
        ("Social calendar, posts, inbox and analytics", [Y, Y, Y, Y, Y]),
        ("Email workflows and campaigns", [Y, Y, Y, Y, Y]),
        ("Audiences", [Y, Y, Y, Y, Y]),
        ("Landing pages", [Y, Y, Y, Y, Y]),
        ("Claritia AI", [Y, Y, Y, Y, Y]),
        ("API and MCP server", [Y, Y, Y, Y, Y]),
    ]),
    ("Forms", [
        ("Unlimited forms", [Y, Y, Y, Y, Y]),
        ("Multi-page forms + progress bar", [Y, Y, Y, Y, Y]),
        ("36 field types", [Y, Y, Y, Y, Y]),
        ("File uploads", [Y, Y, Y, Y, Y]),
        ("Conditional logic and page skips", [Y, Y, Y, Y, Y]),
        ("Calculations and formulas", [Y, Y, Y, Y, Y]),
        ("Hidden fields (UTM tags, page, referrer)", [Y, Y, Y, Y, Y]),
        ("Pre-fill from the link", [Y, Y, Y, Y, Y]),
        ("Checks on every field", [Y, Y, Y, Y, Y]),
        ("Thank-you screen with a button to your booking page", [Y, Y, Y, Y, Y]),
        ("Save and finish later", [Y, Y, Y, Y, Y]),
        ("Where people leave, page by page", [Y, Y, Y, Y, Y]),
        ("108 form styles", [Y, Y, Y, Y, Y]),
        ("1,000 form templates", [Y, Y, Y, Y, Y]),
        ("Works on phones and by keyboard", [Y, Y, Y, Y, Y]),
        ("e-Signatures", [N, Y, Y, Y, Y]),
        ("Stripe payment", [N, Y, Y, Y, Y]),
        ("Redirect on completion", [N, Y, Y, Y, Y]),
        ("Custom brand", [N, Y, Y, Y, Y]),
        ("Partial answers, with the question each person stopped on", [N, N, Y, Y, Y]),
        ("Form translation", [N, N, Y, Y, Y], SOON),
        ("Block duplicate answers", [N, N, Y, Y, Y], SOON),
        ("A/B testing", [N, N, N, Y, Y], SOON),
        ("Ad pixels", [N, N, N, Y, Y], SOON),
        ("Your own domain for forms", [N, N, N, Y, Y]),
    ]),
    ("Sharing", [
        ("Share form by link", [Y, Y, Y, Y, Y]),
        ("Embed form with one script tag", [Y, Y, Y, Y, Y]),
        ("Popup embed", [Y, Y, Y, Y, Y]),
        ("QR code", [Y, Y, Y, Y, Y]),
    ]),
    ("Email", [
        ("Follow-up emails after each submission", [Y, Y, Y, Y, Y]),
        ("Your own wording and times", [N, Y, Y, Y, Y]),
        ("Follow-up emails from your own domain", [N, N, Y, Y, Y]),
        ("Custom tracking domain", [N, N, Y, Y, Y]),
        ("Inbox health", [N, N, Y, Y, Y]),
    ]),
    ("Claritia AI", [
        ("Build a form from one plain sentence", [Y, Y, Y, Y, Y]),
        ("Add and fix questions", [Y, Y, Y, Y, Y]),
        ("Draft emails and posts that wait for your approval", [Y, Y, Y, Y, Y]),
    ]),
    ("Integrations", [
        ("Webhooks", [Y, Y, Y, Y, Y]),
        ("CSV export", [Y, Y, Y, Y, Y]),
        ("Embeds on WordPress, Webflow, Framer, Shopify and Squarespace", [Y, Y, Y, Y, Y]),
        ("Google Analytics, Google Tag Manager, Meta Pixel and Google Ads tags", [Y, Y, Y, Y, Y]),
        ("Google Forms import", [Y, Y, Y, Y, Y]),
        ("HubSpot", [Y, Y, Y, Y, Y]),
        ("Omniscient", [Y, Y, Y, Y, Y]),
        ("Pipedrive, Attio, Close, Zoho CRM, Dynamics 365, GoHighLevel, Freshsales, Copper, Keap and monday CRM", [Y, Y, Y, Y, Y]),
        ("Slack, Microsoft Teams and Discord", [Y, Y, Y, Y, Y]),
        ("Google Sheets, Airtable, Notion, Excel Online, PostgreSQL and MySQL", [Y, Y, Y, Y, Y]),
        ("Mailchimp, Klaviyo, ActiveCampaign, Brevo, Kit and MailerLite", [Y, Y, Y, Y, Y]),
        ("Emails from your own Gmail or Outlook", [Y, Y, Y, Y, Y]),
        ("Linear, Trello, ClickUp, monday.com, SmartSuite, Zendesk, Freshdesk and Intercom", [Y, Y, Y, Y, Y]),
        ("Google Docs, DocuSign and PandaDoc", [Y, Y, Y, Y, Y]),
        ("Files to Google Drive, OneDrive, Dropbox, Box and Amazon S3", [Y, Y, Y, Y, Y]),
        ("Segment, PostHog, Mixpanel and Amplitude", [Y, Y, Y, Y, Y]),
        ("Meta Conversions API and Google Ads offline conversions", [Y, Y, Y, Y, Y]),
        ("Text and WhatsApp messages on your own Twilio", [Y, Y, Y, Y, Y]),
        ("PayPal and Square payments", [N, Y, Y, Y, Y]),
        ("Answers from Typeform, Tally and Webflow", [Y, Y, Y, Y, Y]),
        ("Salesforce two-way sync", [N, N, N, Y, Y]),
    ]),
    ("Security & Compliance", [
        ("Cloudflare spam protection", [Y, Y, Y, Y, Y]),
        ("Honeypot and rate limit", [Y, Y, Y, Y, Y]),
        ("Disposable email blocking", [Y, Y, Y, Y, Y]),
        ("GDPR wording", [Y, Y, Y, Y, Y]),
    ]),
    ("Results", [
        ("Every answer saved", [Y, Y, Y, Y, Y]),
        ("Repeat people merged by email", [Y, Y, Y, Y, Y]),
        ("Views, starts and answers for each form", [Y, Y, Y, Y, Y]),
    ]),
    ("Help", [
        ("Help center", [Y, Y, Y, Y, Y]),
        ("Email help", [Y, "Within 1 business day", "Priority", "Priority", "Priority"]),
        ("Chat help", [N, N, N, Y, Y]),
        ("A named account manager", [N, N, N, N, Y]),
    ]),
]

FAQ = [
    ("How does the free trial work?", "You get 14 days with all of Claritia and no card. The trial includes 1,000 emails, 100 AI credits, 250 form submissions and 3 social accounts, and you can connect your tools, such as HubSpot, Slack and Google Sheets. Salesforce is on Scale."),
    ("What happens when the trial ends?", "Sending waits, AI writing stops, and new posts and new leads for your tools stop until your team picks a plan. Your tools stay connected, and your forms keep saving every answer, so no lead is lost. You'll see the new ones once you pick a plan."),
    ("Do I lose my free days if I pick a plan early?", "No. Your first payment is taken when the free days end. Until then you can send up to 10,000 emails, and extra email packs start with your first payment."),
    ("Do teammates cost extra?", "No. Every plan has unlimited teammates at no extra cost. You pay for the plan, and the plan sets how many emails you can send."),
    ("What if we need more emails?", "Add extra email packs to any paid plan, as many as you need. 10,000 more emails cost $10 a month, 50,000 cost $40 and 100,000 cost $70. You can also move up a plan."),
    ("What is an AI credit?", "One thing Claritia AI does for you, like writing a form or drafting an email. A small change is 1 credit and a whole new form is 10. When credits run out, AI writing waits for the next month. Your forms and workflows keep running."),
    ("What if a plan passes its form submissions?", "Every submission is saved, so no lead is lost. Move up a plan for more room. Scale and Enterprise have no limit."),
    ("How does yearly billing work?", "Pay for the year up front and save 20%. Monthly plans renew each month."),
    ("Can I change or cancel my plan?", "Yes, any time from Settings. An upgrade starts right away. A cancel takes effect at the end of the period you paid for."),
    ("What does Enterprise add?", "Email volume, AI credits and social accounts set to what your team needs, and a named account manager. Book a demo and we will work out the price with you."),
    ("What does Soon mean?", "The feature is being built. It joins your plan when it ships, at no extra cost."),
]

STYLE = """<style>
.pr-all{margin-top:48px;text-align:left}
.pr-tools{display:flex;flex-wrap:wrap;align-items:center;justify-content:center;gap:12px 20px;margin-top:32px}
#pricing .plans{margin-top:40px}
.plan-ent{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.6fr) auto;align-items:center;gap:16px 32px;margin-top:16px;padding:24px;border-radius:var(--r-lg);background:var(--surface);box-shadow:var(--sh-rest);text-align:left}
.plan-ent b{font-size:16px;font-weight:500;color:var(--ink)}
.plan-ent p{margin-top:4px;font-size:14px;color:var(--meta)}
.plan-ent ul{display:flex;flex-wrap:wrap;gap:8px 20px}
.plan-ent li{display:flex;align-items:center;gap:8px;font-size:14px;color:var(--text)}
.plan-ent li svg{width:16px;height:16px;flex:none;color:var(--green)}
.plan li,.plan-ent li{display:flex;align-items:center;gap:10px}
.plan ul{display:grid;gap:10px}
.sp-plan__ic{display:grid;place-items:center;flex:none;width:28px;height:28px;border-radius:8px;background:var(--green-50);box-shadow:inset 0 0 0 1px var(--green-200)}
.plan li .sp-plan__ic svg,.plan-ent li .sp-plan__ic svg{width:15px;height:15px;fill:none;stroke:currentColor;stroke-width:1.7;stroke-linecap:round;stroke-linejoin:round;color:var(--green-strong)}
.sp-plan__ic--mail{background:#fff3e8;box-shadow:inset 0 0 0 1px #fcd9b8}.plan li .sp-plan__ic--mail svg,.plan-ent li .sp-plan__ic--mail svg{color:#c2410c}
.sp-plan__ic--form{background:#f3effe;box-shadow:inset 0 0 0 1px #ddd3fc}.plan li .sp-plan__ic--form svg{color:#6d3ae0}
.sp-plan__ic--social{background:#eaf3fe;box-shadow:inset 0 0 0 1px #c9dffb}.plan li .sp-plan__ic--social svg,.plan-ent li .sp-plan__ic--social svg{color:#1d5fb8}
.sp-plan__ic--users,.sp-plan__ic--link,.sp-plan__ic--globe,.sp-plan__ic--repost{background:#f4f4f2;box-shadow:inset 0 0 0 1px #e4e4e0}
.plan li .sp-plan__ic--users svg,.plan li .sp-plan__ic--link svg,.plan li .sp-plan__ic--globe svg,.plan li .sp-plan__ic--repost svg,.plan-ent li .sp-plan__ic--users svg{color:#44443f}
.packs{display:grid;grid-template-columns:minmax(0,1.2fr) repeat(3,minmax(0,1fr));align-items:center;gap:16px;margin-top:16px;padding:24px;border-radius:var(--r-lg);background:var(--surface);box-shadow:var(--sh-rest);text-align:left}
.packs h2{font-size:16px;font-weight:500;color:var(--ink)}
.packs p{margin-top:4px;font-size:14px;line-height:20px;color:var(--meta)}
.pack{padding:16px;border-radius:var(--r-md,10px);box-shadow:0 0 0 1px var(--line)}
.pack b{display:block;font-size:15px;font-weight:500;color:var(--ink)}
.pack span{font-size:14px;color:var(--meta)}
.pr-sec{padding:96px var(--frame-pad) 40px}
.pr-sec .shead{margin-bottom:40px}
.ftable{border-radius:var(--r-lg);background:var(--surface);box-shadow:var(--sh-rest)}
.ftable table{width:100%;border-collapse:separate;border-spacing:0;font-size:14px}
.ftable thead th{position:sticky;top:76px;z-index:2;background:var(--surface);height:64px;padding:12px 16px;border-bottom:1px solid var(--line);text-align:left;vertical-align:bottom;font-weight:500;color:var(--ink)}
.ftable thead th:first-child{border-top-left-radius:var(--r-lg)}
.ftable thead th:last-child{border-top-right-radius:var(--r-lg)}
.ftable thead small{display:block;font-size:13px;font-weight:400;color:var(--meta)}
.ftable th[scope=row],.ftable td{padding:11px 16px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top;line-height:20px}
.ftable th[scope=row]{width:34%;font-weight:400;color:var(--text)}
.ftable td{width:13%;color:var(--text)}
.ftable .grp th{padding:28px 16px 10px;border-bottom:1px solid var(--line);font-size:13px;font-weight:500;color:var(--meta);text-align:left}
.ftable tbody tr:last-child>*{border-bottom:0}
.ftable td svg{width:16px;height:16px;color:var(--green);vertical-align:-3px}
.ftable .no{color:var(--line-strong)}
.ftable .pick{background:var(--surface);box-shadow:inset 0 0 0 999px rgba(12,140,94,.035)}
.ftable .tag{height:20px;margin-left:6px;padding:0 6px;font-size:12px;line-height:20px;vertical-align:1px}
#pricing .faq{grid-template-columns:minmax(0,1fr)}
@media (min-width:900px){#pricing .faq{grid-template-columns:minmax(0,1fr) minmax(0,1.6fr)}}
@media (max-width:1100px){#pricing .plans{grid-template-columns:repeat(2,minmax(0,1fr))}.plan-ent{grid-template-columns:minmax(0,1fr)}.packs{grid-template-columns:repeat(3,minmax(0,1fr))}.packs>div:first-child{grid-column:1/-1}}
@media (max-width:900px){
.ftable{overflow-x:auto}
.ftable table{min-width:760px}
.ftable thead th{position:static}
.ftable th[scope=row]{position:sticky;left:0;z-index:1;width:auto;min-width:150px;background:var(--surface);box-shadow:1px 0 0 var(--line)}
.ftable .grp th{position:sticky;left:0;background:var(--surface)}
#pricing .plans{grid-template-columns:minmax(0,1fr)}
.packs{grid-template-columns:minmax(0,1fr)}
}

</style>
"""

CHECK = '<svg aria-hidden="true"><use href="#i-check"/></svg>'


def price(m, y):
    if m is None:
        return "Custom"
    if m == y:
        return f"${m}"
    return f'<span data-monthly>${m}</span><span data-yearly>${y}</span>'


def per(p):
    if p["m"] is None:
        return ""
    return "/month" if p["m"] else "for 14 days"


def cell(v, pick):
    cls = ' class="pick"' if pick else ""
    if v is True:
        return f'<td{cls}>{CHECK}<span class="sr-only">Included</span></td>'
    if v is False or v == "–":
        return f'<td{cls}><span class="no" aria-hidden="true">–</span><span class="sr-only">Not included</span></td>'
    if isinstance(v, tuple):
        return f'<td{cls}><span data-monthly>{v[0]}</span><span data-yearly>{v[1]}</span></td>'
    return f"<td{cls}>{esc(v)}</td>"


def ic(line):
    """A colored tile with the icon for what the line is about (sample.plan_icon)."""
    name = sample.plan_icon(line)
    return f'<span class="sp-plan__ic sp-plan__ic--{name}">{sample.i(name)}</span>'


def card(p):
    pick = p.get("pick")
    label, href, kind = p["btn"]
    host = "No card needed." if p["m"] == 0 else "Unlimited teammates. Billed <span data-monthly>monthly</span><span data-yearly>yearly</span>."
    heading = f'<h3>Everything in {p["plus"]}, plus</h3>' if p.get("plus") else "<h3>What you get</h3>"
    items = "".join(f'<li>{ic(t)}{esc(t)}</li>' for t in p["top"])
    tag = '<span class="tag tag--green">Most picked</span>' if pick else ""
    return f"""<div class="plan{' plan--pick' if pick else ''}" data-plan="{p['id']}">
          <div class="plan__top"><b>{p['name']}</b>{tag}</div>
          <p class="plan__price"><b>{price(p['m'], p['y'])}</b><small>{per(p)}</small></p>
          <p class="plan__for">{esc(p['for'])}</p>
          <p class="plan__host">{host}</p>
          <a class="btn btn--{kind}" href="{href}">{label}</a>
          {heading}
          <ul>{items}</ul>
          <a class="plan__all" href="#features">See every feature</a>
        </div>"""


def enterprise(p):
    label, href, kind = p["btn"]
    items = "".join(f'<li>{ic(t)}{esc(t)}</li>' for t in p["top"])
    return f"""<div class="plan-ent" data-plan="{p['id']}">
        <div><b>{p['name']}</b><p>{esc(p['for'])}. Everything in {p['plus']}, plus:</p></div>
        <ul>{items}</ul>
        <a class="btn btn--{kind}" href="{href}">{label}</a>
      </div>"""


def packs():
    items = "".join(f'<div class="pack"><b>+{n} emails</b><span>${d}/month</span></div>' for n, d in PACKS)
    return f"""<div class="packs" aria-labelledby="packs-h">
        <div><h2 id="packs-h">Extra email packs</h2><p>Add them to any paid plan, as many as you need.</p></div>
        {items}
      </div>"""


def table():
    head = "".join(
        f'<th scope="col"{" class=\"pick\"" if p.get("pick") else ""}>{p["name"]}<small>{price(p["m"], p["y"])}{(" " if p["m"] == 0 else "") + per(p)}</small></th>'
        for p in PLANS)
    rows = []
    for name, items in GROUPS:
        rows.append(f'<tr class="grp"><th colspan="{len(PLANS) + 1}" scope="colgroup">{esc(name)}</th></tr>')
        for it in items:
            label, vals = it[0], it[1]
            # The tag stays on the line with the label's last word (.nw keeps them together).
            if len(it) > 2:
                first, _, last = label.rpartition(" ")
                text = (esc(first) + " " if first else "") + f'<span class="nw">{esc(last)} <span class="tag">Soon</span></span>'
            else:
                text = esc(label)
            rows.append(f'<tr><th scope="row">{text}</th>' + "".join(cell(v, PLANS[i].get("pick")) for i, v in enumerate(vals)) + "</tr>")
    return f"""<div class="ftable"><table>
<caption class="sr-only">Every feature in each Claritia plan</caption>
<thead><tr><th scope="col"><span class="sr-only">Feature</span></th>{head}</tr></thead>
<tbody>
{chr(10).join(rows)}
</tbody></table></div>"""


def faq():
    plus = '<svg aria-hidden="true"><use href="#i-plus"/></svg>'
    return "".join(f"<details><summary>{esc(q)} {plus}</summary><p>{esc(a)}</p></details>" for q, a in FAQ)


def cta():
    return kit.end()


def page():
    cards = "\n        ".join(card(p) for p in PLANS if p["m"] is not None)
    ent = next(p for p in PLANS if p["m"] is None)
    bill = """<div class="pr-tools">
        <div class="bill js-only" data-bill role="group" aria-label="Billing period">
          <button type="button" data-bill-to="monthly" aria-pressed="true">Monthly</button>
          <button type="button" data-bill-to="yearly" aria-pressed="false">Yearly <em>Save 20%</em></button>
        </div>
      </div>"""
    plans = f"""<div class="pr-all"><div class="plans">
        {cards}
      </div>
      {enterprise(ent)}
      {packs()}</div>"""
    who = (("teams", "users", "Everyone's in", "No extra seats to buy"), ("man-smiling-office", "card", "Free for 14 days", "No card needed"))
    main = f"""<div id="pricing">
{kit.hero("One price", "for your whole team", "Every plan has forms, social posts, email and AI. Pick a plan by how many emails you send. Teammates are free and unlimited.", who, cta=bill, after=plans, id="price-h")}
{kit.scenes("On every plan,", "even the trial", [("attract", "Get noticed", "Post to LinkedIn, Instagram, X and Facebook from one calendar."), ("collect", "Collect leads", "As many forms as you like, with 1,000 templates to start from."), ("nurture", "Follow up", "Emails that go out on their own when someone fills in a form."), ("measure", "See what worked", "Clicks, sign-ups and answers, all in one place.")])}
  <div class="frame">
    <section class="pr-sec" id="features" aria-labelledby="feat-h">
      <div class="shead">
        <h2 class="h2" id="feat-h">Compare every plan</h2>
        <p class="sub">Forms, social and unlimited teammates come with every plan.</p>
      </div>
      {table()}
    </section>
  </div>
{kit.band("Not sure which plan fits?", "Start with the trial and send something real. By the time it ends, you'll know how many emails you need.", ["Send our first newsletter", "A week of posts for the shop", "A form for new customers"], "two-ice-creams")}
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

{cta()}"""
    title = "Pricing and Plans, Free for 30 Days"
    desc = "Start with a 14-day free trial. Growth $49, Pro $149 and Scale $399 a month, with unlimited teammates, forms and social on every plan. Add email packs as you grow."
    return shell.head(title, desc, "/pricing", STYLE) + "\n" + shell.body(sample.ICONS + main)


def md_cell(v):
    if v is True:
        return "Yes"
    if v is False or v == "–":
        return "–"
    if isinstance(v, tuple):
        return f"{v[0]} ({v[1]} yearly)"
    return str(v)


def markdown():
    """pricing.md, the plain-text copy of this page, from the same data."""
    lines = [
        "# Claritia pricing", "",
        "Claritia is one platform for email, social, forms and campaigns. It plans, writes, posts and sends every piece from one workspace.", "",
        "Plans are priced by how many emails you send. Forms and social come with every plan, and teammates are free and unlimited on every plan.", "",
        "| | " + " | ".join(p["name"] for p in PLANS) + " |",
        "|---|" + "---|" * len(PLANS),
    ]
    for name, items in GROUPS:
        lines.append(f"| **{name}** |" + " |" * len(PLANS))
        for it in items:
            label = it[0] + (" (soon)" if len(it) > 2 else "")
            lines.append(f"| {label} | " + " | ".join(md_cell(v) for v in it[1]) + " |")
    lines += [
        "",
        "- Free trial: 14 days, no card needed. You can connect your tools, except Salesforce, which is on Scale. When it ends, sending waits, AI writing stops, and new social posts and new leads for your tools stop until the team picks a plan. Forms keep saving every answer, and the new ones show once a plan is picked. A plan picked during the trial is first paid when the free days end, and sends up to 10,000 emails until then.",
        "- Billed monthly. Pay yearly and save 20%. Change or cancel any time from Settings.",
        "- Extra email packs, on any paid plan, as many as you need: " + ", ".join(f"+{n} emails for ${d}/month" for n, d in PACKS) + ".",
        "- An AI credit is one thing Claritia AI does: a small change is 1 credit, a whole new form is 10.",
        "- Enterprise: custom volume, custom social accounts and a named account manager. Book a demo: hello@tryclaritia.com",
        '- "Soon" features join the plan when they ship, at no extra cost.',
        "- Suite bundle: run two or more of Arrowsterr, Claritia and Omniscient and save 20%.",
        "",
        "Full page: https://tryclaritia.com/pricing",
        "Start free trial: https://app.tryclaritia.com/signup",
        "",
    ]
    (ROOT / "pricing.md").write_text("\n".join(lines))


if __name__ == "__main__":
    markdown()
    out = ROOT / "pricing" / "index.html"
    out.parent.mkdir(exist_ok=True)
    out.write_text(page())
    print("wrote", out.relative_to(ROOT))
