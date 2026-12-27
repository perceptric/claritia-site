"""Builds the integration pages: /integrations (the hub) and one page per tool at /integrations/<slug>. Each tool page
targets "<tool> form integration" and the searches around it (docs: the keyword
plan in the chat that started this, volumes from Arrowsterr). Every workflow on a page is one the app really does
today: check claritia/docs/integrations-plan.md and the code before adding a line. Plan tags follow docs/pricing.md in
the app repo. Uses the product pages' layout (tools/products.py: how, shelf, cta; assets/products.css) plus
assets/integrations.css. Run: python3 tools/integrations.py"""
import json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import kit  # noqa: E402
import shell  # noqa: E402
import windows  # noqa: E402
import templates as tpl  # noqa: E402
import products as px  # noqa: E402

IX_V = 5
LASTMOD = "2026-12-27"
esc, I, APP, frame = px.esc, px.I, px.APP, px.frame


def head_block(eyebrow, icon, title, sub, h_id):
    sub_p = f'<p class="sub">{esc(sub)}</p>' if sub else ""
    return f'<div class="pd-head"><h2 class="h2" id="{h_id}">{title}</h2>{sub_p}</div>'


def caps(items):
    out = []
    for ic, title, line, plan in items:
        tag = f'<span class="tag tag--green">{esc("Every plan" if plan == "Free" else plan)}</span>' if plan else ""
        out.append(f'<div class="ix-cap"><div class="ix-cap__top">{I(ic)}<h3>{esc(title)}</h3>{tag}</div><p>{esc(line)}</p></div>')
    return f'<div class="ix-caps">{"".join(out)}</div>'


def faq(items):
    plus = '<svg aria-hidden="true"><use href="#i-plus"/></svg>'
    qa = "".join(f"<details><summary>{esc(q)} {plus}</summary><p>{esc(a)}</p></details>" for q, a in items)
    return f"""  <div class="frame ix-faq">
    <section class="pd-sec" aria-labelledby="faq-h">
      <div class="faq">
        <div class="faq__head">
          <h2 class="h2" id="faq-h">Questions</h2>
          <p class="lead">Something else? <a href="mailto:hello@tryclaritia.com">hello@tryclaritia.com</a></p>
        </div>
        <div class="qa">{qa}</div>
      </div>
    </section>
  </div>
"""


SCRIPT_TAG = '<script src="https://app.tryclaritia.com/forms/v1.js" async></script>'
EMBED = '<claritia-form form-id="FORM_ID"></claritia-form>'
SITE = shell.SITE
CHEV = I("chev-r")
ARROW = I("arrow")

# Drawn product parts ---------------------------------------------------------------------------------------------

def seg(options, on):
    return '<span class="ix-seg">' + "".join(f'<span class="{"on" if o == on else ""}">{esc(o)}</span>' for o in options) + "</span>"


def tog(on=True):
    return f'<span class="ix-tog{"" if on else " off"}"></span>'


def val(text, icon=None):
    return f'<span class="ix-val">{I(icon) if icon else ""}{esc(text)}</span>'


def row(label, value, sub=None):
    s = f"<small>{esc(sub)}</small>" if sub else ""
    return f'<div class="ix-row"><span>{esc(label)}{s}</span>{value}</div>'


def maps(pairs):
    return "".join(f'<div class="ix-row"><div class="ix-map"><span>{esc(a)}</span>{ARROW}<span>{esc(b)}</span></div></div>' for a, b in pairs)


def panel(logo, title, note, inner):
    return f"""<div class="ix-panel">
        <div class="ix-panel__head"><img src="/assets/logos/{logo}" alt="" width="22" height="22"><b>{esc(title)}</b><small>{esc(note)}</small></div>
        <div class="ix-rows">{inner}</div>
      </div>"""


def crm_panel(name, logo, extra_first=""):
    return panel(logo, f"Send to {name}", "Demo request", extra_first
        + row(f"When the email is already in {name}", seg(["Update it", "Leave it"], "Update it"), "Matched by email")
        + row("Send email consent", tog())
        + maps([("Work email", "Email"), ("Full name", "First and last name"), ("Company", "Company"), ("Phone", "Phone")]))


# Pages -----------------------------------------------------------------------------------------------------------
# keys: name, logo, group, plan, h1, title, desc, sub, caps, steps, vis, faq, tpls, also

TOOLS = {
    "hubspot": {
        "name": "HubSpot", "logo": "hubspot.svg", "group": "CRM", "plan": "Growth",
        "h1": "HubSpot form integration",
        "desc": "Connect Claritia forms to HubSpot: each fill becomes a HubSpot contact with fields mapped and no duplicates, and your follow-up emails start on their own. On Growth and up, from $49/month.",
        "sub": "Send every form fill to HubSpot as a contact, with fields mapped and no duplicates. Your follow-up email workflow starts at the same time.",
        "caps": [
            ("user", "Create or update a contact", "Each fill makes a HubSpot contact, or updates the one with that email.", "Growth"),
            ("table", "Map every field", "Match each question to a HubSpot contact property, like email, phone, company or job title.", "Growth"),
            ("check", "Email consent", "When the consent box is on, the answer sets the contact's email subscription status in HubSpot.", "Growth"),
            ("form", "Keep your HubSpot forms", "Claritia hears your HubSpot form send and saves the answers, so your workflows run on them too.", None),
            ("clock", "Fills on the timeline", "Each fill shows on the contact's timeline in HubSpot, so your team sees what the lead asked for.", "Growth"),
            ("flow", "Follow-up emails", "Each fill can start an email workflow in Claritia at the same time.", None),
        ],
        "steps": [
            ("Connect HubSpot", "Go to Apps and sign in with HubSpot. No API keys."),
            ("Pick it on a form", "Open the form's Sync tab, add HubSpot and match each question to a property."),
            ("Publish", "New fills go to HubSpot as they come in. A send that fails tries again, and the sync log shows each one."),
        ],
        "vis": lambda: crm_panel("HubSpot", "hubspot.svg"),
        "faq": [
            ("Which plan has the HubSpot integration?", "Growth and up, from $49/month. On the free trial, fills can go out by webhook or CSV."),
            ("Does it make duplicate contacts?", "No. Claritia matches each fill to HubSpot by email. You pick whether a match is updated or left as it is."),
            ("Can I keep my HubSpot forms?", "Yes. Add the Claritia script to the page and point it at your HubSpot form. When the form sends, Claritia saves the answers and starts your workflows."),
            ("Does the consent box go to HubSpot?", "Yes. When it's on, the consent answer sets the contact's email subscription status in HubSpot."),
            ("What happens if HubSpot is down?", "Every fill is saved in Claritia first. The send to HubSpot tries again on its own with longer waits."),
        ],
        "tpls": ["saas-demo-request", "saas-contact-sales", "general-contact-us"],
    },
    "salesforce": {
        "name": "Salesforce", "logo": "salesforce.svg", "group": "CRM", "plan": "Scale",
        "h1": "Salesforce form integration",
        "desc": "Connect Claritia forms to Salesforce: each fill becomes a lead or contact, matched by email, with fields mapped and people kept in sync both ways. On Scale.",
        "sub": "Turn every form fill into a Salesforce lead or contact, matched by email, and keep your people in sync both ways.",
        "caps": [
            ("user", "Leads or contacts", "Pick what new people become. An email Salesforce already has links to that record.", "Scale"),
            ("table", "Map fields, custom ones too", "Match each question to a Salesforce field, including custom fields that end in __c.", "Scale"),
            ("refresh", "Sync both ways", "Leads, contacts and accounts come into Claritia every 5 minutes, and owner and lead status stay as Salesforce has them.", "Scale"),
            ("check", "Fills and emails as tasks", "Each fill and email shows as a completed task on the lead or contact.", "Scale"),
            ("grid", "Salesforce campaigns", "A form can add each person to a Salesforce campaign.", "Scale"),
            ("form", "More than web-to-lead", "Pages, logic and spam checks, with the same lead landing in Salesforce.", "Scale"),
        ],
        "steps": [
            ("Connect Salesforce", "Go to Apps and sign in with Salesforce. No API keys."),
            ("Pick it on a form", "Open the form's Sync tab, add Salesforce, pick leads or contacts and match each field."),
            ("Publish", "New fills go to Salesforce as they come in. A send that fails tries again, and the sync log shows each one."),
        ],
        "vis": lambda: crm_panel("Salesforce", "salesforce.svg", row("Make them as", seg(["Leads", "Contacts"], "Leads"))),
        "faq": [
            ("Which plan has the Salesforce integration?", "Scale and up, at $399/month, or $319/month billed yearly."),
            ("Can a Claritia form replace a Salesforce web-to-lead form?", "Yes. It sends the same lead to Salesforce, and adds pages, show-if logic and spam checks."),
            ("Does it make duplicate leads?", "No. When Salesforce already has the email, the fill links to that lead or contact. Only new emails make new records."),
            ("Does it use up my Salesforce API limit?", "Claritia shows how much of the daily limit it has used, and waits when the org gets close to it."),
            ("What happens if Salesforce is down?", "Every fill is saved in Claritia first. The send to Salesforce tries again on its own with longer waits."),
        ],
        "tpls": ["saas-enterprise-demo", "saas-demo-request", "saas-contact-sales"],
    },
    "slack": {
        "name": "Slack", "logo": "slack.svg", "group": "Chat", "plan": "Growth",
        "h1": "Slack form integration",
        "desc": "Connect Claritia to Slack: post each new form lead in a channel, and send Slack messages from any email workflow. On Growth and up, from $49/month.",
        "sub": "Post every new lead in a Slack channel, and message your team from any workflow.",
        "caps": [
            ("bolt", "New lead alerts", "A team channel gets each fill as it comes in, with the answers.", "Growth"),
            ("flow", "A Slack step in workflows", "Post to Slack from any workflow, like when someone fills a form or clicks a link.", "Growth"),
            ("user", "The answers that matter", "Pick which answers show in the message, so the team reads the lead at a glance.", "Growth"),
        ],
        "steps": [
            ("Add to Slack", "Go to Apps and click Add to Slack."),
            ("Pick what posts", "Turn on alerts for a form, or add a Slack step to a workflow."),
            ("Pick a channel", "Choose the channel each alert goes to."),
        ],
        "vis": lambda: f"""<div class="ix-panel">
        <div class="ix-panel__head"><img src="/assets/logos/slack.svg" alt="" width="22" height="22"><b># inbound-leads</b></div>
        <div class="ix-msg"><span class="av" style="background:var(--green-strong)">{I("mark")}</span><div>
          <b>Claritia<small>10:31 AM</small></b>
          <p>New fill on Demo request: Priya Raman, 2 to 10 people, Germany.</p>
          <div class="ix-btns"><span>Open fill</span></div>
        </div></div>
      </div>""",
        "faq": [
            ("Which plan has the Slack integration?", "Growth and up, from $49/month."),
            ("How do I connect Slack?", "One click: Add to Slack in Apps. No webhook addresses to paste."),
            ("Can a workflow post to Slack?", "Yes. Add a Slack step anywhere in a workflow and pick the channel."),
        ],
        "tpls": ["saas-demo-request", "general-contact-us", "general-callback-request"],
    },
    "webflow": {
        "name": "Webflow", "logo": "webflow.svg", "group": "Website", "plan": "Free",
        "h1": "Webflow form integration",
        "desc": "Add Claritia forms to Webflow with one Embed element, or keep your Webflow form and start follow-up emails the moment it's sent. Multi-page forms and logic with no custom code.",
        "sub": "Put a Claritia form on your Webflow site with one Embed element, or keep your Webflow form and start follow-up emails the moment it's sent.",
        "caps": [
            ("globe", "One embed", "Paste one snippet into a Webflow Embed element. It works on every page and on phones.", None),
            ("form", "Keep your Webflow form", "Claritia hears your Webflow form send and saves the answers in Claritia.", None),
            ("route", "Multi-page forms and logic", "Pages, show-if logic and prices, with no custom code.", None),
            ("type", "Your site's look", "Claritia reads your Webflow site and matches its fonts, colors and buttons.", "Pro"),
            ("hook", "Fills from Webflow forms", "Webflow form fills come into Claritia by webhook and start the same follow-ups.", "Growth"),
            ("eyeoff", "Spam stays out", "Cloudflare Turnstile and a hidden trap keep bots off your forms.", None),
        ],
        "steps": [
            ("Build or pick a form", "Describe it in a sentence, start from a template, or point Claritia at your Webflow form."),
            ("Add an Embed element", "In Webflow, drop an Embed element where the form goes and paste the snippet."),
            ("Publish your site", "Fills land in Claritia and go on to your CRM, sheets and Slack."),
        ],
        "vis": lambda: f'<pre class="ix-code"><code>{esc(SCRIPT_TAG + chr(10) + EMBED)}</code></pre>',
        "faq": [
            ("How do I add a Claritia form to Webflow?", "Drop an Embed element where the form goes, paste the snippet from the form's Share dialog, then publish."),
            ("Can I make a multi-page form in Webflow?", "Yes. Build the pages and show-if logic in Claritia and embed it. No custom code in Webflow."),
            ("Can I keep my Webflow form?", "Yes. Add the Claritia script and point it at your Webflow form. When the form sends, Claritia saves the answers and starts your workflows."),
            ("Will it slow my site down?", "No. The script loads after the page, so your Webflow page draws first."),
            ("Where do the answers go?", "Into Claritia first, then to the tools you connect: HubSpot, Salesforce, Google Sheets, Airtable, Notion, Slack, email lists and webhooks."),
        ],
        "tpls": ["saas-demo-request", "agency-project-inquiry", "general-contact-us"],
    },
    "stripe": {
        "name": "Stripe", "logo": "stripe.svg", "group": "Payments", "plan": "Growth",
        "h1": "Stripe form integration",
        "desc": "Connect Stripe to Claritia: take payments and deposits in forms, paid straight to your own Stripe account, and bring your Stripe customers in. On Growth and up, from $49/month.",
        "sub": "Take payments and deposits in your forms, with the money paid straight to your own Stripe account.",
        "caps": [
            ("card", "Payments in forms", "Take a full payment or a deposit at the end of a form.", "Growth"),
            ("grid", "Prices that add up", "Quotes and order totals work out from the answers, and Stripe charges that amount.", "Growth"),
            ("user", "Your own Stripe account", "People pay you directly. Stripe's fees are yours, and Claritia never holds the money.", "Growth"),
            ("users", "Stripe customers", "Bring your Stripe customers into Claritia, so you can email them.", "Growth"),
            ("flow", "Start workflows from Stripe", "A Stripe event can start an email workflow, like a thank-you after a payment.", "Growth"),
        ],
        "steps": [
            ("Connect Stripe", "Go to Apps and sign in with Stripe."),
            ("Add a price", "Add a payment block to a form."),
            ("Get paid", "Payments go to your Stripe account and show on each fill."),
        ],
        "vis": lambda: f"""<div class="ix-panel">
        <div class="ix-panel__head"><img src="/assets/logos/stripe.svg" alt="" width="22" height="22"><b>Catering quote</b></div>
        <div class="ix-rows">{row("40 guests, buffet", val("$1,520"))}{row("Open bar", val("$480"))}</div>
        <div class="ix-total"><span>Total</span><b>$2,000</b></div>
        <div class="ix-total" style="padding-top:0;border-top:0"><span>Deposit now, 20%</span><b style="font-size:20px">$400</b></div>
        <div class="ix-pay">Pay $400</div>
      </div>""",
        "faq": [
            ("Which plan has Stripe payments?", "Growth and up, from $49/month. Price calculations work on every plan, free trial included."),
            ("Who holds the money?", "You do. People pay your own Stripe account directly, and Stripe's fees are yours."),
            ("Can I take a deposit?", "Yes. Charge the full amount or a part of it, like 20% now."),
        ],
        "tpls": ["food-catering-calculator", "general-invoice-payment", "food-custom-cake-order"],
    },
}
FIRST = ["hubspot", "salesforce", "slack", "webflow", "stripe"]
import integrations_more as more  # noqa: E402
from integration_uses import USES  # noqa: E402
GROUPS = ["CRM", "Chat", "Email", "Sheets", "Work tools", "Documents", "Files", "Payments", "Texts", "Analytics", "Ads", "Forms", "Website", "Developers"]
GROUP_LINE = {
    "CRM": "Every fill becomes a contact, matched by email.",
    "Chat": "New leads where your team already talks.",
    "Email": "New leads join your lists, and emails go from your own inbox.",
    "Sheets": "A row for each fill, in the sheet or database you pick.",
    "Work tools": "Each fill becomes a ticket, task or card for your team.",
    "Documents": "Each fill makes a document from your template, or sends it to sign.",
    "Files": "Uploads copied into a folder for each fill.",
    "Payments": "Payments and deposits, paid to your own account.",
    "Texts": "Text and WhatsApp messages, only to people who said yes.",
    "Analytics": "Every fill as an event, tied to the person.",
    "Ads": "Fills counted in your ad and analytics tools.",
    "Forms": "Keep the form tools you have; their answers come in.",
    "Website": "Forms on your site with one line, or keep the ones you have.",
    "Developers": "A signed webhook for anything else.",
}
SHORT = {
    "hubspot": "Contacts and timeline",
    "salesforce": "Leads, contacts, sync both ways",
    "slack": "Lead alerts and workflow steps",
    "webflow": "Embeds and your own forms",
    "stripe": "Payments in forms",
}
# The rest of the tools, from tools/integrations_more.py: every page in one list, the first eight first.
TOOLS.update(more.build({"panel": panel, "row": row, "seg": seg, "tog": tog, "val": val, "maps": maps, "SCRIPT_TAG": SCRIPT_TAG, "EMBED": EMBED}))
for k, t in TOOLS.items():
    if "short" in t:
        SHORT[k] = t["short"]
ORDER = FIRST + [k for k in TOOLS if k not in FIRST]
# Zapier and Make get pages once their app listings are public.


def gid(g):
    return g.lower().replace(" ", "-")


def tool_link(k):
    t = TOOLS[k]
    return (f'<a class="ix-tool" href="/integrations/{k}"><span class="ix-logo"><img src="/assets/logos/{t["logo"]}" alt="" width="22" height="22" loading="lazy"></span>'
            f'<b>{esc(t["name"])}</b><span>{esc(SHORT[k])}</span></a>')


def ld(data) -> str:
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False).replace("</", "<\\/") + "</script>\n"


def crumbs_ld(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": n + 1, "name": name, "item": f"{SITE}{path}"} for n, (name, path) in enumerate(items)]}


def faq_ld(items):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}


def sample_icons() -> str:
    import sample  # it reads this file, so it waits until a page is built
    return sample.ICONS


def page(path, title, desc, main, extra_ld=""):
    extra = (f'<link rel="stylesheet" href="{tpl.FONTS_URL}">\n<link rel="stylesheet" href="/assets/forms.css?v={tpl.CSS_V}">\n'
             f'<link rel="stylesheet" href="/assets/themes.css?v={tpl.CSS_V}">\n<link rel="stylesheet" href="/assets/products.css?v={px.PX_V}">\n'
             f'<link rel="stylesheet" href="/assets/pages.css?v=14">\n<link rel="stylesheet" href="/assets/recook/workspace.css?v={shell.RC_V}">\n<link rel="stylesheet" href="/assets/integrations.css?v={IX_V}">\n' + extra_ld)
    return shell.head(title, desc, path, extra) + "\n" + shell.body(sample_icons() + main)


BANDS = ["three-laptops-sofa", "two-men-cafe", "team-lunch", "man-plants-desk", "yellow-chairs", "coffee-and-plant"]


# Tools whose forms go on a site for free, and whose own data needs a paid plan
SITE_TOOLS = {"webflow": "Hearing your Webflow forms", "framer": "Hearing your Framer forms", "shopify": "Hearing about orders and checkouts"}


def plan_words(k):
    """The plan, once and in plain words. Growth is the first paid plan, so "Growth and up" is every paid plan."""
    plan = TOOLS[k]["plan"]
    if k in SITE_TOOLS:
        return f"Forms on your site are on every plan, free trial included. {SITE_TOOLS[k]} is on every paid plan, from $49/month."
    if plan == "Free":
        return "On every plan, free trial included."
    if plan == "Scale":
        return "On the Scale plan, $399/month, or $319 billed yearly."
    return "On every paid plan, from $49/month, or $39 billed yearly."


def paid_words(text):
    for a, b in (("on Growth and up", "on every paid plan"), ("On Growth and up", "On every paid plan"), ("Growth and up", "Every paid plan"), ("Scale and up", "Scale")):
        text = text.replace(a, b)
    return text


def use_row(n, tool, label, h, text, art):
    copy = f'<div class="pr-copy"><p class="pr-label">{esc(label)}</p><h2 class="pr-h">{esc(h)}</h2><p class="pr-text">{esc(text)}</p></div>'
    pic = f'<div class="pr-pic"><div class="rc-live"><div class="rc-st" aria-hidden="true"><div class="rw">{art}</div></div></div></div>'
    return f'<div class="pr-row{" pr-row--flip" if n % 2 else ""}">{pic + copy if n % 2 else copy + pic}</div>'


def tool_page(k):
    """One tool: what it's for in a line, three uses drawn in the tool's own look, how to connect, and the plan."""
    t, u = TOOLS[k], USES[k]
    name = t["name"]
    crumb = f"""<nav class="ix-crumb" aria-label="Breadcrumb"><a href="/integrations">Integrations</a>{CHEV}<a href="/integrations#{gid(t["group"])}">{esc(t["group"])}</a>{CHEV}<span aria-current="page">{esc(name)}</span></nav>"""
    pair = f"""<div class="ix-pair" aria-hidden="true"><span class="itl"><img src="/assets/brand/claritia-mark.svg" alt="" width="34" height="34"></span>{kit.fig("plug", "ix-plug")}<span class="itl"><img src="/assets/logos/{t["logo"]}" alt="" width="34" height="34"></span></div>"""
    a, b = tpl.PAIRS[ORDER.index(k) % len(tpl.PAIRS)]
    who = ((a, f"logo:{t['logo']}", name, "Connected"), (b, "check", "All set", "In a few minutes"))
    h, cut, box = t["h1"].partition(name)  # "HubSpot form integration" puts the second half in the green box
    h, box = (name, box.strip()) if cut and not h.strip() and box.strip() else (t["h1"], "")
    if h.endswith(" to Claritia") and not box:
        h, box = h[:-12], "to Claritia"
    hero = kit.hero(h, box, u["sub"], who, crumb + pair, kit.buttons((f"Connect {name}", f"{APP}/signup"), ("All integrations", "/integrations"), more=kit.own_ai(label=kit.USE_OWN)), id="ix-h")
    uses = f'<section class="sp-sec pr-secs iv-secs" style="--iv:{u["color"]}" aria-label="What you can do with {esc(name)}"><div class="sp-frame">{"".join(use_row(n, k, *x) for n, x in enumerate(u["uses"]))}</div></section>'
    steps = "".join(f"<li><h3>{esc(x)}</h3><p>{esc(y)}</p></li>" for x, y in t["steps"])
    connect = f"""    <section class="pd-sec" aria-labelledby="how-h">
      <div class="pd-head"><h2 class="h2" id="how-h">Connect {esc(name)} in a few minutes</h2></div>
      <ol class="iv-steps">{steps}</ol>
      <p class="iv-note">{esc(plan_words(k))} <a href="/pricing">See pricing</a></p>
    </section>"""
    tpls = px.shelf("Forms to start with", "Fill one in now, then make it yours." if t["group"] == "Forms" or t["group"] == TOOLS["webflow"]["group"] else f"Fill one in now, then make it yours and connect it to {name}.", t["tpls"], f"See all {len(tpl.T):,} templates", "/templates")
    near = [o for o in ORDER if o != k and TOOLS[o]["group"] == t["group"]] + [o for o in FIRST if o != k and TOOLS[o]["group"] != t["group"]]
    others = "".join(tool_link(o) for o in near[:8])
    more = f"""    <section class="pd-sec" aria-labelledby="more-h">
      {head_block("Integrations", "plug", "Works with the rest of your tools", "", "more-h")}
      <div class="ix-tools">{others}</div>
    </section>"""
    asked = [(q, paid_words(x)) for q, x in t["faq"]]
    asked = [(q, x + (" On the free trial, answers can go out by webhook or CSV." if q.startswith("Which plan has the") and x == "Every paid plan, from $49/month." else "")) for q, x in asked]
    green = kit.band(*u["band"], BANDS[ORDER.index(k) % len(BANDS)])
    main = hero + f'<div class="sp">{uses}</div>' + green + frame(connect) + frame(tpls) + frame(more) + faq(asked) + kit.end(f"{name} and Claritia", "work well together", go=(f"Connect {name}", f"{APP}/signup"), who=(a, b))
    title = t.get("title") or t["h1"]
    lds = ld(crumbs_ld([("Integrations", "/integrations"), (name, f"/integrations/{k}")])) + ld(faq_ld(asked))
    return page(f"/integrations/{k}", title, paid_words(t["desc"]), main, lds)


POPULAR = ["hubspot", "salesforce", "slack", "google-sheets", "mailchimp", "stripe", "webflow", "typeform"]


def hub_page():
    """The hub: search and kinds on the left; popular tools, then each kind as an even grid of cards."""
    side = "".join(f'<a href="#{gid(g)}" data-ix-kind="{gid(g)}">{esc(g)}<span>{sum(1 for k in ORDER if TOOLS[k]["group"] == g)}</span></a>' for g in GROUPS)
    def card(k):
        t = TOOLS[k]
        return (f'<a class="ix-card" href="/integrations/{k}" data-ix-name="{esc(t["name"].lower())} {esc(t["group"].lower())}">'
                f'<span class="ix-logo"><img src="/assets/logos/{t["logo"]}" alt="" width="24" height="24" loading="lazy"></span>'
                f'<span class="ix-card__t"><b>{esc(t["name"])}</b><span>{esc(SHORT[k])}</span></span></a>')
    popular = f'<section class="ix-kind" id="popular" aria-labelledby="pop-h"><h2 id="pop-h">Popular</h2><div class="ix-grid">{"".join(card(k) for k in POPULAR)}</div></section>'
    kinds = "".join(
        f'<section class="ix-kind" id="{gid(g)}" aria-labelledby="k-{gid(g)}"><h2 id="k-{gid(g)}">{esc(g)}</h2><p>{esc(GROUP_LINE[g])}</p>'
        f'<div class="ix-grid">{"".join(card(k) for k in ORDER if TOOLS[k]["group"] == g)}</div></section>' for g in GROUPS)
    search = (f'<label class="ix-search">{I("search", "i s14")}<input type="search" placeholder="Search {len(ORDER)} integrations" aria-label="Search integrations" data-ix-q></label>')
    script = """<script>(function(){var q=document.querySelector('[data-ix-q]');if(!q)return;var pop=document.getElementById('popular');var none=document.querySelector('[data-ix-none]');
q.addEventListener('input',function(){var v=q.value.trim().toLowerCase(),any=false;pop.hidden=!!v;
document.querySelectorAll('.ix-kind:not(#popular)').forEach(function(sec){var n=0;sec.querySelectorAll('.ix-card').forEach(function(c){var ok=!v||c.getAttribute('data-ix-name').indexOf(v)>-1;c.hidden=!ok;if(ok)n++;});sec.hidden=!n;if(n)any=true;
var l=document.querySelector('[data-ix-kind="'+sec.id+'"]');if(l)l.hidden=!n;});none.hidden=any;});})();</script>"""
    who = (("heroR", "logo:slack.svg", "Posted in #leads", "A few seconds ago"), ("man-explaining", "logo:hubspot.svg+salesforce.svg", "Contact updated", "In both places"))
    pair = f'<div class="ix-hubfig" aria-hidden="true">{kit.fig("plug")}</div>'
    main = kit.hero("Connect Claritia", "to the tools you use", f"Send each lead to your CRM, follow up by email and tell your team where they already work. {len(ORDER)} tools, most of them one click.",
                    who, pair, kit.buttons(("Start free trial", f"{APP}/signup"), ("See pricing", "/pricing"), more=kit.own_ai(label=kit.USE_OWN)), id="ix-h") + frame(f"""    <div class="ix-dir">
      <aside class="ix-side" aria-label="Kinds of integrations">{search}<nav class="ix-kinds">{side}</nav></aside>
      <div class="ix-main">{popular}{kinds}<p class="ix-none" data-ix-none hidden>No integration by that name. <a href="mailto:hello@tryclaritia.com">Tell us what you use</a>.</p></div>
    </div>""") + f'<div class="sp">{windows.rows(["tools", "sync"], "Claritia with your tools")}</div>' + kit.end("Keep your tools.", "Add Claritia") + script
    desc = f"Claritia integrations: {len(ORDER)} tools, from HubSpot, Salesforce and Slack to Google Sheets, Mailchimp, Teams, Twilio and webhooks."
    lds = ld(crumbs_ld([("Integrations", "/integrations")]))
    return page("/integrations", f"Integrations With HubSpot, Slack and {len(ORDER) - 2} More", desc, main, lds)


def sitemap():
    """The integration pages go in their own block of sitemap.xml, right after /pricing."""
    sm = ROOT / "sitemap.xml"
    text = re.sub(r"\s*<!-- integrations:start -->.*?<!-- integrations:end -->", "", sm.read_text(), flags=re.S)
    lines = "\n".join(f"  <url><loc>{SITE}{u}</loc><lastmod>{LASTMOD}</lastmod></url>" for u in ["/integrations"] + [f"/integrations/{k}" for k in ORDER])
    anchor = f"<url><loc>{SITE}/pricing</loc>"
    i = text.index("\n", text.index(anchor))
    sm.write_text(text[:i] + f"\n  <!-- integrations:start -->\n{lines}\n  <!-- integrations:end -->" + text[i:])


if __name__ == "__main__":
    out = ROOT / "integrations"
    out.mkdir(exist_ok=True)
    (out / "index.html").write_text(hub_page())
    for k in ORDER:
        (out / k).mkdir(exist_ok=True)
        (out / k / "index.html").write_text(tool_page(k))
    sitemap()
    print("wrote integrations/ and", ", ".join(f"integrations/{k}" for k in ORDER))
