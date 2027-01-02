"""The rest of the integration pages: one per tool the app connects to beyond the first eight (tools/integrations.py
holds those and the page layout). Tools of a kind share their workflows, steps and questions, written once per kind
from what the app does today (claritia/docs/integrations-plan.md, its Next steps 1 to 13); each tool adds its own
facts. Plan tags follow claritia/docs/pricing.md: CRMs and payments start on Growth, other connected tools are on every plan, Free included, Salesforce on Scale, and embeds,
webhooks, browser tags and the Google Forms import on every plan."""

import products as px  # noqa: E402

esc, I = px.esc, px.I


def _h(helpers):
    """The drawn parts from tools/integrations.py, passed in to keep one copy."""
    return helpers["panel"], helpers["row"], helpers["seg"], helpers["tog"], helpers["val"], helpers["maps"]


# Kinds -----------------------------------------------------------------------------------------------------------
# Each kind: hub group, what its page targets, its six workflows, three steps, questions and a picture. {n} is the
# tool's name; a tool's own "caps", "steps" or "faq" replace its kind's.

def crm(n, t):
    record = t.get("record", "contact")
    auth = t.get("auth", "sign")
    last = "job title"  # only HubSpot, Salesforce and Omniscient take the company and other answers
    link = f" Each fill in Claritia links to its {record}." if t.get("link", True) else ""
    connect = f"Go to Apps and sign in with {n}. No API keys." if auth == "sign" else f"Go to Apps and paste your {n} {t.get('key', 'API key')}."
    return {
        "group": "CRM", "plan": "Growth",
        "h1": f"{n} form integration",
        "desc": f"Connect Claritia forms to {n}: each fill becomes a {n} {record}, matched by email so there are no duplicates, and your follow-up emails start on their own. On every paid plan, from $59/month.",
        "sub": f"Send every form fill to {n} as a {record}, matched by email so there are no duplicates. Your follow-up email workflow starts at the same time.",
        "caps": [
            ("user", f"A {record} for each fill", f"Each fill makes a {n} {record}, or finds the one with that email first.", "Growth"),
            ("table", "The right fields", f"Name, email, phone and {last} go in the matching {n} fields.", "Growth"),
            ("check", "No duplicates", f"The same person filling twice is one {record} in {n}, and a send that runs again updates the one it made.", "Growth"),
            ("plug", "A link back", f"Each fill in Claritia links to its {record} in {n}.", "Growth") if link else ("clock", "Right away", f"The {record} is in {n} soon after the form is sent.", "Growth"),
            ("flow", "Follow-up emails", "Each fill can start an email workflow in Claritia at the same time.", None),
            ("refresh", "Never lost", f"Every fill is saved in Claritia first. If {n} is busy, the send tries again on its own.", "Growth"),
        ],
        "steps": [
            (f"Connect {n}", connect),
            ("Pick it on a form", f"Open the form's Settings, and add {n}. Contact details go in the matching fields."),
            ("Publish", f"New fills go to {n} as they come in, and Submissions shows each one."),
        ],
        "vis": lambda h: h["panel"](t["logo"], f"Send to {n}", "Demo request",
            h["row"](f"When the email is already in {n}", h["seg"](["Update it", "Leave it"], "Update it"), "Matched by email")
            + h["maps"]([("Work email", "Email"), ("Full name", "Name"), (last.capitalize(), last.capitalize()), ("Phone", "Phone")])),
        "faq": [
            (f"Which plan has the {n} integration?", "Every paid plan, from $59/month, and the 14-day free trial."),
            (f"Does it make duplicate {record}s?", f"No. Claritia looks for the email in {n} first, so the same person is one {record}."),
            (f"What does Claritia send to {n}?", f"Name, email, phone and {last}. Every other answer stays with the person in Claritia.{link}"),
            (f"What happens if {n} is down?", f"Every fill is saved in Claritia first. The send to {n} tries again on its own, and you can send it again from Submissions."),
        ],
        "tpls": ["saas-demo-request", "general-contact-us", "general-quote-request"],
        "short": f"A {record} for each fill",
    }


def email(n, t):
    where = t.get("list", "list")
    tags = t.get("tags", False)
    return {
        "group": "Email", "plan": "Free",
        "h1": f"{n} form integration",
        "desc": f"Connect Claritia forms to {n}: each fill joins the {where} you pick{', with tags,' if tags else ''} and only with consent when you ask for it. On every plan, Free included.",
        "sub": f"Add every new lead to a {n} {where}{', with tags' if tags else ''}. People who tick the consent box join; the rest stay out.",
        "caps": [
            ("mail", f"Join a {where}", f"Each fill adds the person to the {n} {where} you pick for the form.", "Free"),
            ("check", "Consent respected", "Turn on the consent box and only people who tick it join.", "Free"),
            ("type", "Tags" if tags else "Names and fields", f"Add tags in {n} to tell where each person came from." if tags else "Name and other answers go with the email.", "Free"),
            ("refresh", "Already there? Updated", f"Someone already in {n} is updated, never added twice.", "Free"),
            ("form", "Any form", "Newsletter sign-ups, waitlists, downloads and demo requests.", None),
            ("flow", "Then follow up", "Claritia's own workflows can send the first email right away, too.", None),
        ],
        "steps": [
            (f"Connect {n}", f"Go to Apps and {'sign in with ' + n if t.get('auth') == 'sign' else 'paste your ' + n + ' API key'}."),
            (f"Pick the {where}", f"Open the form's Settings, add {n} and pick the {where}{' and tags' if tags else ''}."),
            ("Publish", f"New sign-ups join {n} as they come in."),
        ],
        "vis": lambda h: h["panel"](t["logo"], f"Add to {n}", "Newsletter",
            h["row"](where.capitalize(), h["val"]("Monthly newsletter", "mail"))
            + (h["row"]("Tags", h["val"]("website, newsletter")) if tags else "")
            + h["row"]("Only with consent", h["tog"]())),
        "faq": [
            (f"Which plan has the {n} integration?", "Every plan, Free included. Paid plans start at $59/month."),
            (f"Does it add people without consent?", "Not when the consent box is on. Then only people who tick it join."),
            (f"What if the person is already in {n}?", "They're updated, never added a second time."),
        ],
        "tpls": ["general-newsletter", "general-waitlist", "general-report-download"],
        "short": "Lead joins " + ("an " if where[0] in "aeiou" else "a ") + where,
    }


def rows(n, t):
    unit = t.get("unit", "row")
    place = t.get("place", "sheet")
    return {
        "group": "Sheets", "plan": "Free",
        "h1": f"{n} form integration",
        "desc": f"Connect Claritia forms to {n}: each fill lands as a new {unit} in the {place} you pick, and new questions add their own {t.get('cols', 'columns')}. On every plan, Free included.",
        "sub": f"Every form fill lands as a new {unit} in {n}. Add a question later and its {t.get('col', 'column')} shows up on its own.",
        "caps": [
            ("table", f"A {unit} per fill", f"Each fill adds one {unit} to the {place} you pick.", "Free"),
            ("grid", f"New questions, new {t.get('cols', 'columns')}", t.get("grow", f"Add a question to the form and {n} gets its {t.get('col', 'column')}."), "Free"),
            ("check", "Never twice", f"A send that runs again finds its {unit} first, so nothing is added twice.", "Free"),
            ("clock", "When and which fill", "Each row starts with when it was sent, the fill's id and the form.", "Free"),
            ("refresh", "Never lost", f"Every fill is saved in Claritia first. If {n} is busy, the send tries again on its own.", "Free"),
            ("form", "Any form", "Registrations, orders, sign-ups and feedback all land the same way.", None),
        ],
        "steps": [
            (f"Connect {n}", t.get("connect", f"Go to Apps and sign in with {n}.")),
            (f"Pick the {place}", t.get("pick", f"Open the form's Settings, add {n} and pick a {place}, or make a new one.")),
            ("Publish", f"New fills land in {n} as they come in."),
        ],
        "vis": lambda h: h["panel"](t["logo"], f"Add to {n}", "Event registration",
            h["row"](place.capitalize(), h["val"](t.get("example", "Registrations"), "table"))
            + h["maps"]([("Name", "Name"), ("Email", "Email"), ("Session", "Session"), ("Sent at", "Sent at")])),
        "faq": [
            (f"Which plan has the {n} integration?", "Every plan, Free included. Paid plans start at $59/month."),
            (f"What happens when I add a question?", t.get("grow", f"{n} gets a new {t.get('col', 'column')} for it on the next fill.")),
            (f"Can I use a {place} I already have?", t.get("own", f"Yes. Pick it in the form's Settings.")),
        ],
        "tpls": ["events-registration", "general-contact-us", "general-customer-feedback"],
        "short": f"A {unit} per fill",
    }


def work(n, t):
    item = t["item"]
    place = t.get("place", "list")
    return {
        "group": "Work tools", "plan": "Free",
        "h1": f"{n} form integration",
        "desc": f"Connect Claritia forms to {n}: each fill becomes a {n} {item} in the {place} you pick, with every answer in it and a link back. On every plan, Free included.",
        "sub": f"Turn every form fill into a {n} {item}, with each answer in it, in the {place} your team already works from.",
        "caps": [
            ("check", f"A {item} per fill", f"Each fill becomes one {item} in the {place} you pick.", "Free"),
            ("type", "Every answer in it", f"The title names the form and the person. The {item} holds each answer and a link to the form.", "Free"),
            ("user", t.get("who_t", "From the person"), t.get("who", "The person's name and email come with it."), "Free"),
            ("refresh", "Never twice", f"A send that runs again finds its {item} first, so nothing is made twice.", "Free"),
            ("form", "Any request form", "Bug reports, support requests, briefs and onboarding forms.", None),
            ("flow", "Then follow up", "Claritia's workflows can email the person back.", None),
        ],
        "steps": [
            (f"Connect {n}", t.get("connect", f"Go to Apps and paste your {n} API key.")),
            (f"Pick the {place}", f"Open the form's Settings, add {n} and pick the {place}."),
            ("Publish", f"Each new fill shows up in {n} as a {item}."),
        ],
        "vis": lambda h: h["panel"](t["logo"], f"Send to {n}", "Support request",
            h["row"](place.capitalize(), h["val"](t.get("example", "Inbox"), "grid"))
            + h["row"]("Title", h["val"]("Support request from Ada Park"))
            + h["row"]("Body", h["val"]("Every answer and a link to the form"))),
        "faq": [
            (f"Which plan has the {n} integration?", "Every plan, Free included. Paid plans start at $59/month."),
            (f"What goes in the {item}?", f"The form's name and the person's in the title, then every answer, the fill's id and a link to it in Claritia."),
            (f"Can it make two {item}s for one fill?", f"No. A send that runs again looks for its {item} first."),
        ],
        "tpls": t.get("tpls", ["it-support-ticket", "saas-bug-report", "agency-client-intake"]),
        "short": f"A {item} per fill",
    }


def docs(n, t):
    return {
        "group": "Documents", "plan": "Free",
        "h1": t["h1"],
        "desc": f"Connect Claritia forms to {n}: each fill {t['makes']} from your own template, with the answers filled in. On every plan, Free included.",
        "sub": f"Each form fill {t['makes']} from your own template, with every answer in its place.",
        "caps": [
            ("sign", t["cap1_t"], t["cap1"], "Free"),
            ("type", t.get("tag_t", "Tags in your template"), t.get("tag", "Write {{Question label}} where an answer goes, plus {{name}}, {{email}} and {{date}}."), "Free"),
            ("check", "Never twice", "A send that runs again finds the document it made, so there's never a second one.", "Free"),
            ("plug", "A link on each fill", f"Each fill in Claritia links to its {n} document.", "Free"),
            ("form", "Any form", "Quotes, intakes, agreements and order forms.", None),
            ("refresh", "Never lost", f"Every fill is saved in Claritia first. If {n} is busy, the send tries again.", "Free"),
        ],
        "steps": [
            (f"Connect {n}", t["connect"]),
            ("Pick the template", t["pick"]),
            ("Publish", f"Each new fill {t['makes']}."),
        ],
        "vis": lambda h: h["panel"](t["logo"], f"Send to {n}", "Client agreement",
            h["row"]("Template", h["val"](t.get("example", "Service agreement"), "sign"))
            + h["maps"](t.get("maps", [("Full name", "{{name}}"), ("Email", "{{email}}"), ("Start date", "{{Start date}}")]))),
        "faq": t["faq"] + [(f"Which plan has the {n} integration?", "Every plan, Free included. Paid plans start at $59/month.")],
        "tpls": ["general-terms-agreement", "agency-client-intake", "general-quote-request"],
        "short": t["short"],
    }


def files(n, t):
    return {
        "group": "Files", "plan": "Free",
        "h1": f"{n} form integration",
        "desc": f"Connect Claritia forms to {n}: the files people upload in a form are copied into a {n} folder for each fill. On every plan, Free included.",
        "sub": f"Files people upload in your forms are copied into {n}, in a folder named after each fill.",
        "caps": [
            ("side", "A folder per fill", "Each fill's files go in a folder named for the form, the day and the fill.", "Free"),
            ("grid", "Inside the folder you pick", t["pick_line"], "Free"),
            ("check", "Never copied twice", "A copy that runs again finds each file by name first.", "Free"),
            ("refresh", "Big files too", t.get("big", "Large files go up in parts, and a part that fails is sent again from where it stopped."), "Free"),
            ("eyeoff", t.get("priv_t", "Only what it needs"), t.get("priv", f"Claritia only writes into the folder you pick in {n}."), "Free"),
            ("form", "Any upload form", "Job applications, briefs, claims and intake forms.", None),
        ],
        "steps": [
            (f"Connect {n}", t["connect"]),
            ("Pick the folder", f"Open the form's Settings, add {n} and pick the folder."),
            ("Publish", f"Each fill's uploads are copied to {n}."),
        ],
        "vis": lambda h: h["panel"](t["logo"], f"Copy to {n}", "Job application",
            h["row"]("Folder", h["val"]("Applications", "side"))
            + h["row"]("Each fill", h["val"]("Job application 2026-11-06 7f3a"))),
        "faq": [
            (f"Which plan has the {n} integration?", "Every plan, Free included. Paid plans start at $59/month."),
            ("Where do the files go?", f"Into a new folder for each fill, inside the one you pick in {n}."),
            ("Can a file be copied twice?", "No. A copy that runs again looks for each file by name first."),
        ],
        "tpls": ["hr-job-application", "agency-client-intake", "real-estate-rental-application"],
        "short": "Uploads in a folder",
    }


def analytics(n, t):
    return {
        "group": "Analytics", "plan": "Free",
        "h1": f"{n} form integration",
        "desc": f"Connect Claritia forms to {n}: each fill goes to {n} as a Form Submitted event, tied to the person, and workflows send any event you name. On every plan, Free included.",
        "sub": f"Send every form fill to {n} as an event, tied to the person by email, with their answers and where they came from.",
        "caps": [
            ("bolt", "Form Submitted events", "Each fill is one event with the form, the answers and the page, UTM and click ids.", "Free"),
            ("user", "Tied to the person", "The email is the person's id, with their name and company set on them.", "Free"),
            ("flow", "Any event from workflows", "A workflow's Analytics event step sends the name you pick, like Trial Started.", "Free"),
            ("check", "Counted once", f"Each event carries its own id, so {n} counts a send that ran again once.", "Free"),
            ("globe", "Your region", t.get("region", "US or EU, the one your project is in."), "Free"),
            ("refresh", "Never lost", f"If {n} is busy, the send tries again on its own.", "Free"),
        ],
        "steps": [
            (f"Connect {n}", f"Go to Apps and paste your {n} {t['key']}."),
            ("Turn it on for a form", f"Open the form's Settings and add {n}."),
            ("Publish", f"Each fill shows up in {n} as a Form Submitted event."),
        ],
        "vis": lambda h: h["panel"](t["logo"], f"Send to {n}", "Demo request",
            h["row"]("Event", h["val"]("Form Submitted", "bolt"))
            + h["row"]("Person", h["val"]("ada@acme.com", "user"))
            + h["row"]("With", h["val"]("Answers, page, UTM"))),
        "faq": [
            (f"Which plan has the {n} integration?", "Every plan, Free included. Paid plans start at $59/month."),
            ("What's in each event?", "The form, each answer by its label, and where the fill came from: the page, UTM tags and click ids."),
            ("Can a fill be counted twice?", f"No. Each event carries its own id, and {n} counts it once."),
        ],
        "tpls": ["saas-demo-request", "saas-onboarding-survey", "general-nps"],
        "short": "Form Submitted events",
    }


def files_like(kind):
    return {"crm": crm, "email": email, "rows": rows, "work": work, "docs": docs, "files": files, "analytics": analytics}[kind]


# One-off pages ---------------------------------------------------------------------------------------------------

def chat_page(n, t):
    return {
        "group": "Chat", "plan": "Free",
        "h1": f"{n} form integration",
        "desc": f"Connect Claritia to {n}: post each new form lead in a channel, and send {n} messages from any email workflow. On every plan, Free included.",
        "sub": f"Post every new lead in a {n} channel, and message the team from any workflow.",
        "caps": t["caps"],
        "steps": t["steps"],
        "vis": lambda h: h["panel"](t["logo"], f"Post to {n}", "Demo request",
            h["row"]("Channel", h["val"](t["channel"], "users"))
            + h["row"]("Message", h["val"]("New fill on Demo request: Ada Park"))
            + h["row"]("Pings", h["val"]("Off: an answer never pings anyone"))),
        "faq": t["faq"] + [(f"Which plan has the {n} integration?", "Every plan, Free included. Paid plans start at $59/month.")],
        "tpls": ["saas-demo-request", "general-contact-us", "general-callback-request"],
        "short": t["short"],
    }


def site_page(n, t):
    return {
        "group": "Website", "plan": "Free",
        "h1": f"{n} form integration",
        "desc": f"Add Claritia forms to {n} with one snippet: in the page, full page, popup or slider. Multi-page forms and logic with no code. On every plan, Free included.",
        "sub": f"Put a Claritia form on your {n} site with one snippet, in the page or as a popup, and start follow-up emails the moment it's sent.",
        "caps": [
            ("globe", "One snippet", t["where"], None),
            ("side", "Seven ways to show it", "In the page, full page, popup, slider, floating button, side tab or sticky bar.", None),
            ("route", "Multi-page forms and logic", "Pages, show-if logic and prices, with no custom code.", None),
            ("flow", "Follow-up emails", "Each fill can start an email workflow in Claritia at the same time.", None),
            ("type", "Your site's look", f"Claritia reads your {n} site and matches its fonts, colors and buttons.", None),
            ("eyeoff", "Spam stays out", "Cloudflare Turnstile and a hidden trap keep bots off your forms.", None),
        ],
        "steps": [
            ("Build or pick a form", "Describe it to Claritia or start from a template."),
            ("Copy the snippet", "Open the form's Share tab, pick how it shows and copy the code."),
            (f"Paste it in {n}", t["paste"]),
        ],
        "vis": lambda h: f'<pre class="ix-code"><code>{esc(h["SCRIPT_TAG"] + chr(10) + h["EMBED"])}</code></pre>',
        "faq": [
            (f"How do I add a Claritia form to {n}?", t["how"]),
            ("Will it slow my site down?", "No. The script loads after the page, so your page draws first."),
            ("Where do the answers go?", "Into Claritia first, then to the tools you connect: your CRM, sheets, Slack, email lists and webhooks."),
            ("Is it free?", "Yes. Embeds work on every plan, Free included."),
        ],
        "tpls": ["general-contact-us", "saas-demo-request", "general-quote-request"],
        "short": "Forms with one snippet",
    }


def intake_page(n, t):
    """Typeform and Tally: a form comes over from its link. By webhook only the person is saved, as a contact."""
    return {
        "group": "Forms", "plan": "Free",
        "h1": f"{n} integration",
        "desc": f"Import a {t['one']} into Claritia from its link: questions, options and required ones come over, ready for follow-up emails, your CRM and Slack. On every plan, Free included.",
        "sub": f"Paste your {t['one']}'s link and get its questions in Claritia, ready for follow-up emails, your CRM and your brand.",
        "caps": [
            ("form", "The questions come over", "Labels, options and required questions come in as a draft you can edit.", None),
            ("eyeoff", f"Your {t['one']} stays", f"Claritia only reads it. Nothing changes in {n}.", None),
            ("flow", "Workflows follow up", "Each answer to the new form can start an email workflow.", None),
            ("plug", "On to your tools", "Answers go to your sheets, Slack and email lists, and to your CRM from Growth.", None),
            ("type", "Your brand", "Claritia dresses the form in your site's look.", None),
            ("hook", "Or save contacts only", f"Connect {n} by webhook, and each person who answers is saved as a contact.", None),
        ],
        "steps": [
            (f"Copy your {n} link", "Use the link people open to fill in the form."),
            ("Import it", "In Claritia, go to Forms, pick Import your existing forms and paste the link."),
            ("Add what comes next", "Check the questions, add your logic and follow-up emails, then publish."),
        ],
        "vis": lambda h: h["panel"](t["logo"], f"Import from {n}", "Forms",
            h["row"]("Link", h["val"](t["link"]))
            + h["row"]("Opens as", h["val"]("A draft you can edit"))),
        "faq": [
            ("What doesn't come over?", "Logic, scores and payments. Claritia lists what it left out, so you can add it again."),
            (f"Can I keep my {t['one']}?", f"Yes. Importing doesn't change it. You can also connect it by webhook, and each person who answers is saved as a contact. Follow-up emails and sending answers to other tools need the Claritia form."),
            ("Do old answers come over?", "No. The questions come over, and new answers are saved in Claritia."),
            (f"Which plan has the {n} integration?", "Every plan, Free included. Paid plans start at $59/month."),
        ],
        "tpls": t["tpls"],
        "short": "Import a form from its link",
    }


def pay_page(n, t):
    return {
        "group": "Payments", "plan": "Growth",
        "h1": f"{n} form integration",
        "desc": f"Connect {n} to Claritia: take payments in forms, paid to your own {n} account. On Growth and up, from $59/month.",
        "sub": f"Take payments in your forms, with the money paid straight to your own {n} account.",
        "caps": [
            ("card", "Payments in forms", f"Pick {n} under Paid with in a form's payment block.", "Growth"),
            ("check", "The right amount", "The amount always comes from Claritia's own price, never from the page.", "Growth"),
            ("user", f"Your own {n} account", f"People pay you directly. {n}'s fees are yours, and Claritia never holds the money.", "Growth"),
            ("card", "Stripe too", f"Stripe stays the default; pick {n} where you want it.", "Growth"),
        ],
        "steps": [
            (f"Connect {n}", t["connect"]),
            ("Pick it", "Choose it under Paid with, in a form's payment block."),
            ("Get paid", f"Payments go to your {n} account and show on each fill."),
        ],
        "vis": lambda h: h["panel"](t["logo"], "Order form", "Payment block",
            h["row"]("Price", h["val"]("$120", "card")) + h["row"]("Paid with", h["seg"](["Stripe", n], n))),
        "faq": [
            (f"Which plan has {n} payments?", "Growth and up, from $59/month."),
            ("Who holds the money?", f"You do. People pay your own {n} account directly."),
            (f"Can I use {n} and Stripe?", f"Yes. Stripe is the default, and you pick {n} where you want it."),
        ],
        "tpls": ["general-invoice-payment", "saas-custom-integration-quote", "saas-annual-billing-savings-calculator"],
        "short": "Payments in forms",
    }


# The tools -------------------------------------------------------------------------------------------------------

KEYS = {"Pipedrive": "API token", "Close": "API key", "Freshsales": "address and API key", "Copper": "API key and email", "monday CRM": "API token"}

RAW = [
    # CRM
    ("pipedrive", "Pipedrive", "pipedrive.png", "crm", {"record": "person", "auth": "sign"}),
    ("attio", "Attio", "attio.png", "crm", {"record": "person", "auth": "sign"}),
    ("close", "Close", "close.png", "crm", {"record": "lead", "auth": "key", "key": "API key"}),
    ("zoho-crm", "Zoho CRM", "zoho.svg", "crm", {"record": "lead", "auth": "sign"}),
    ("dynamics-365", "Dynamics 365", "dynamics.png", "crm", {"record": "lead", "auth": "sign"}),
    ("gohighlevel", "GoHighLevel", "gohighlevel.png", "crm", {"record": "contact", "auth": "sign"}),
    ("freshsales", "Freshsales", "freshsales.png", "crm", {"record": "contact", "auth": "key", "key": "address and API key"}),
    ("copper", "Copper", "copper.png", "crm", {"record": "person", "auth": "key", "key": "API key and email"}),
    ("keap", "Keap", "keap.png", "crm", {"record": "contact", "auth": "sign", "link": False}),
    ("monday-crm", "monday CRM", "monday.png", "crm", {"record": "lead", "auth": "key", "key": "API token"}),
    # Email lists
    ("mailchimp", "Mailchimp", "mailchimp.svg", "email", {"list": "audience", "tags": True, "auth": "sign"}),
    ("klaviyo", "Klaviyo", "klaviyo.png", "email", {"list": "list"}),
    ("activecampaign", "ActiveCampaign", "activecampaign.png", "email", {"list": "list", "tags": True}),
    ("brevo", "Brevo", "brevo.svg", "email", {"list": "list"}),
    ("kit", "Kit", "kit.svg", "email", {"list": "form", "tags": True}),
    ("mailerlite", "MailerLite", "mailerlite.png", "email", {"list": "group"}),
    # Sheets and databases
    ("google-sheets", "Google Sheets", "googlesheets.svg", "rows", {"own": "Yes. Paste its link in the form's Settings, or make a new sheet there.", "example": "Registrations"}),
    ("airtable", "Airtable", "airtable.svg", "rows", {"unit": "record", "place": "table", "cols": "fields", "col": "field", "grow": "Fields a form needs that the table doesn't have yet are made for you."}),
    ("notion", "Notion", "notion.svg", "rows", {"unit": "database entry", "place": "database", "cols": "properties", "col": "property", "grow": "Each answer goes in as its property's type: text, number, date, select or checkbox."}),
    ("excel-online", "Excel Online", "excel.png", "rows", {"place": "workbook", "grow": "Each fill goes in a ClaritiaFills table on its own sheet, so your other sheets stay as they are.", "own": "Yes. Pick a workbook from the list or paste its link."}),
    ("postgresql", "PostgreSQL", "postgresql.svg", "rows", {"place": "table", "connect": "Go to Apps and add the database's address, name and a user.", "pick": "Open the form's Settings, add PostgreSQL and name the table. Claritia makes it if it's missing.", "grow": "A new question adds its column to the table on the next fill.", "own": "Yes. Name a table you have, or a new one and Claritia makes it."}),
    ("mysql", "MySQL", "mysql.svg", "rows", {"place": "table", "connect": "Go to Apps and add the database's address, name and a user.", "pick": "Open the form's Settings, add MySQL and name the table. Claritia makes it if it's missing.", "grow": "A new question adds its column to the table on the next fill.", "own": "Yes. Name a table you have, or a new one and Claritia makes it."}),
    # Work tools
    ("linear", "Linear", "linear.svg", "work", {"item": "issue", "place": "team", "connect": "Go to Apps and sign in with Linear.", "example": "Support", "tpls": ["saas-bug-report", "general-product-feedback", "it-support-ticket"]}),
    ("trello", "Trello", "trello.svg", "work", {"item": "card", "place": "list", "connect": "Go to Apps and paste your Trello API key and token.", "example": "New requests"}),
    ("clickup", "ClickUp", "clickup.svg", "work", {"item": "task", "place": "list", "connect": "Go to Apps and sign in with ClickUp.", "example": "Client requests"}),
    ("monday", "monday.com", "monday.png", "work", {"item": "item", "place": "board", "connect": "Go to Apps and paste your monday.com API token.", "example": "Requests"}),
    ("smartsuite", "SmartSuite", "smartsuite.png", "work", {"item": "record", "place": "table", "connect": "Go to Apps and paste your SmartSuite API key and workspace.", "example": "Intake"}),
    ("zendesk", "Zendesk", "zendesk.svg", "work", {"item": "ticket", "place": "group", "who_t": "From the person", "who": "The ticket comes from the person who filled the form, so replies reach them.", "connect": "Go to Apps and add your Zendesk subdomain, email and API token.", "example": "Support"}),
    ("freshdesk", "Freshdesk", "freshdesk.png", "work", {"item": "ticket", "place": "group", "who_t": "From the person", "who": "The ticket comes from the person who filled the form, so replies reach them.", "connect": "Go to Apps and add your Freshdesk address and API key.", "example": "Support"}),
    ("intercom", "Intercom", "intercom.svg", "work", {"item": "conversation", "place": "workspace", "who_t": "Found by email", "who": "Intercom finds the person by email, or makes a lead, and the conversation is from them.", "connect": "Go to Apps and paste your Intercom access token.", "example": "Inbox"}),
    # Documents
    ("google-docs", "Google Docs", "googledocs.svg", "docs", {"h1": "Google Docs form integration", "makes": "makes a Google Doc", "short": "A doc from your template",
        "cap1_t": "A doc per fill", "cap1": "Each fill makes a new Google Doc from your template, named for the form and the person.",
        "connect": "Go to Apps and sign in with Google.", "pick": "Open the form's Settings, add Google Docs and paste your template doc's link.",
        "faq": [("What stays from my template?", "The text with each paragraph's heading style, and bold, italic and underline. Tables, pictures, lists, colors and fonts are left out.")]}),
    ("docusign", "DocuSign", "docusign.png", "docs", {"h1": "DocuSign form integration", "makes": "sends a DocuSign envelope to sign", "short": "Send to sign",
        "tag_t": "Fields filled in", "tag": "Name a text field in your template after a question, and its answer goes in.", "maps": [("Full name", "Signer name"), ("Email", "Signer email"), ("Start date", "Start date field")],
        "cap1_t": "Sent to sign", "cap1": "Each fill sends an envelope from your template to the person as its first signer.",
        "connect": "Go to Apps and sign in with DocuSign.", "pick": "Open the form's Settings, add DocuSign and pick the template.",
        "faq": [("Who signs?", "The person who filled the form, as the template's first signer role.")]}),
    ("pandadoc", "PandaDoc", "pandadoc.png", "docs", {"h1": "PandaDoc form integration", "makes": "sends a PandaDoc document", "short": "A document sent to the person",
        "tag_t": "Variables filled in", "tag": "Name a variable in your template after a question, and its answer goes in.", "maps": [("Full name", "Recipient"), ("Email", "Recipient email"), ("Start date", "[Start date]")],
        "cap1_t": "Sent to the person", "cap1": "Each fill makes a PandaDoc document from your template and sends it to the person.",
        "connect": "Go to Apps and paste your PandaDoc API key.", "pick": "Open the form's Settings, add PandaDoc and pick the template.",
        "faq": [("Who gets the document?", "The person who filled the form, by the email they gave.")]}),
    # Files
    ("google-drive", "Google Drive", "googledrive.svg", "files", {"connect": "Go to Apps and sign in with Google.", "pick_line": "Claritia makes the folder for you in your Drive.", "priv_t": "Only its own folders", "priv": "Claritia asks only for the files it makes, so it never sees the rest of your Drive."}),
    ("onedrive", "OneDrive", "onedrive.svg", "files", {"connect": "Go to Apps and sign in with Microsoft.", "pick_line": "Pick a folder from the list, or make a new one."}),
    ("dropbox", "Dropbox", "dropbox.svg", "files", {"connect": "Go to Apps and sign in with Dropbox.", "pick_line": "Pick a folder from the list, or make a new one."}),
    ("box", "Box", "box.svg", "files", {"connect": "Go to Apps and sign in with Box.", "pick_line": "Pick a folder from the list, or make a new one.", "big": "Files up to the form's 20 MB limit go up in one piece."}),
    ("amazon-s3", "Amazon S3", "s3.png", "files", {"connect": "Go to Apps and add your bucket, region, folder and an access key.", "pick_line": "Files go in the bucket and folder your connection names.", "priv_t": "Your own key", "priv": "Claritia writes with the key you give it, into the folder you name."}),
    # Analytics
    ("segment", "Segment", "segment.png", "analytics", {"key": "write key", "region": "US or EU, the one your workspace is in."}),
    ("posthog", "PostHog", "posthog.svg", "analytics", {"key": "project API key", "region": "US, EU or your own PostHog address."}),
    ("mixpanel", "Mixpanel", "mixpanel.svg", "analytics", {"key": "project token"}),
    ("amplitude", "Amplitude", "amplitude.png", "analytics", {"key": "API key"}),
]

ONE_OFF = {
    "microsoft-teams": ("Microsoft Teams", "teams.png", chat_page, {
        "channel": "Sales / Leads", "short": "Lead alerts and workflow steps",
        "caps": [
            ("bolt", "New lead alerts", "Pick a team and channel, and each fill posts there with its answers.", "Free"),
            ("flow", "A Teams step in workflows", "Post to Teams from any workflow, like when someone fills a form.", "Free"),
            ("eyeoff", "Long answers cut short", "Long answers are cut to fit, with a link to the full fill in Claritia.", "Free"),
            ("check", "Clear when a channel's gone", "A deleted channel fails with what to do, never in silence.", "Free"),
            ("refresh", "Never lost", "If Teams is busy, the post tries again on its own.", "Free"),
        ],
        "steps": [("Connect Microsoft", "Go to Apps and sign in with Microsoft."), ("Pick the channel", "Open the form's Settings, add Teams and pick a team and channel."), ("Publish", "New fills post in the channel as they come in.")],
        "faq": [("Can an answer ping the whole channel?", "No. Alerts never mention anyone.")]}),
    "discord": ("Discord", "discord.svg", chat_page, {
        "channel": "#leads", "short": "Lead alerts in a channel",
        "caps": [
            ("bolt", "New lead alerts", "Each fill posts in the channel you pick, with its answers.", "Free"),
            ("plug", "Add to Discord", "Pick the server and channel while signing in. No webhook to copy.", "Free"),
            ("flow", "A Discord step in workflows", "Post to Discord from any workflow, like when someone fills a form.", "Free"),
            ("eyeoff", "No pings", "Mentions are off, so an answer can never ping a channel.", "Free"),
            ("clock", "Rate limits handled", "When Discord says slow down, Claritia waits and posts once.", "Free"),
            ("check", "Clear when a channel's gone", "A deleted channel or webhook fails with what to do.", "Free"),
        ],
        "steps": [("Add to Discord", "Go to Apps, click Add to Discord and pick the channel."), ("Turn it on for a form", "Open the form's Settings and add Discord."), ("Publish", "New fills post in the channel as they come in.")],
        "faq": [("Can an answer ping @everyone?", "No. Mentions are turned off on every post."), ("Can I post from workflows?", "Yes. Add a Discord message step to any workflow.")]}),
    "wordpress": ("WordPress", "wordpress.svg", site_page, {"where": "Paste one snippet into a Custom HTML block. It works on every page and on phones.", "paste": "In the block editor, add a Custom HTML block where the form goes and paste the snippet.", "how": "Open the form's Share tab, copy the snippet, then paste it into a Custom HTML block where the form goes."}),
    "framer": ("Framer", "framer.svg", site_page, {"where": "Paste one snippet into an Embed component. It works on every page and on phones.", "paste": "In Framer, add an Embed component where the form goes and paste the snippet.", "how": "Open the form's Share tab, copy the snippet, then paste it into an Embed component in Framer."}),
    "shopify": ("Shopify", "shopify.svg", site_page, {"where": "Paste one snippet into a Custom Liquid section. It works on every page and on phones.", "paste": "In your theme editor, add a Custom Liquid section where the form goes and paste the snippet.", "how": "Open the form's Share tab, copy the snippet, then paste it into a Custom Liquid section in your theme editor."}),
    "squarespace": ("Squarespace", "squarespace.svg", site_page, {"where": "Paste one snippet into a Code block. It works on every page and on phones.", "paste": "In Squarespace, add a Code block where the form goes and paste the snippet.", "how": "Open the form's Share tab, copy the snippet, then paste it into a Code block in Squarespace."}),
    "typeform": ("Typeform", "typeform.svg", intake_page, {"one": "Typeform", "link": "form.typeform.com/to/…", "tpls": ["saas-demo-request", "general-customer-feedback", "general-contact-us"]}),
    "tally": ("Tally", "tally.png", intake_page, {"one": "Tally form", "link": "tally.so/r/…", "tpls": ["general-contact-us", "general-waitlist", "general-customer-feedback"]}),
    "paypal": ("PayPal", "paypal.svg", pay_page, {"connect": "Go to Apps and add your PayPal REST app's Client ID, Secret and Webhook ID."}),
    "square": ("Square", "square.svg", pay_page, {"connect": "Go to Apps and add your Square access token, location and webhook signature key."}),
}

# Bigger one-offs, written in full.
FULL = {
    "omniscient": {"name": "Omniscient", "logo": "omniscient.svg", "group": "CRM", "plan": "Growth",
        "h1": "Omniscient form integration", "short": "A person for each fill",
        "desc": "Connect Claritia forms to Omniscient: each fill becomes an Omniscient person, matched by email. One click on Omniscient's approve page. On every paid plan, from $59/month.",
        "sub": "Send every form fill to Omniscient, Claritia's sister CRM, with one click to connect. Your follow-up emails start at the same time.",
        "caps": [("user", "A person for each fill", "Each fill makes an Omniscient person, or finds the one with that email.", "Growth"), ("plug", "One-click connect", "Approve Claritia on Omniscient's own page. No keys.", "Growth"), ("check", "No duplicates", "The same person filling twice is one record in Omniscient.", "Growth"), ("table", "Map the fields", "Match each question to an Omniscient field, custom ones too.", "Growth"), ("flow", "Follow-up emails", "Each fill can start an email workflow in Claritia at the same time.", None), ("refresh", "Never lost", "Every fill is saved in Claritia first. The send tries again on its own.", "Growth")],
        "steps": [("Connect Omniscient", "Go to Apps, click Connect Omniscient and approve."), ("Pick it on a form", "Open the form's Settings and add Omniscient."), ("Publish", "New fills go to Omniscient as they come in.")],
        "vis": lambda h: h["panel"]("omniscient.svg", "Send to Omniscient", "Demo request", h["row"]("When the email is already in Omniscient", h["seg"](["Update it", "Leave it"], "Update it"), "Matched by email") + h["maps"]([("Work email", "Email"), ("Full name", "Name"), ("Company", "Company")])),
        "faq": [("Which plan has the Omniscient integration?", "Every paid plan, from $59/month, and the 14-day free trial."), ("What is Omniscient?", "A CRM with deal rooms, made by the team behind Claritia, on the same look and sign-in.")],
        "tpls": ["saas-demo-request", "saas-contact-sales", "general-contact-us"]},
    "twilio": {"name": "Twilio", "logo": "twilio.svg", "group": "Texts", "plan": "Free",
        "h1": "Twilio SMS and WhatsApp integration", "short": "Text and WhatsApp steps",
        "desc": "Connect your own Twilio to Claritia: send SMS and WhatsApp follow-ups from workflows, only to people who said yes, with STOP handled. On every plan, Free included.",
        "sub": "Send text and WhatsApp follow-ups from Claritia's workflows, through your own Twilio number, only to people who said yes.",
        "caps": [("phone", "Text message steps", "Add a Text message step to any workflow, like a note right after a fill.", "Free"), ("phone", "WhatsApp steps", "Send the same from your WhatsApp sender.", "Free"), ("check", "Only with consent", "A text goes only to someone whose latest text consent is yes.", "Free"), ("eyeoff", "STOP handled", "Replies like STOP turn texts off for that number at once.", "Free"), ("mail", "Email when a text can't go", "Turn on the backup, and a text that can't go is sent as an email.", "Free")],
        "steps": [("Connect Twilio", "Go to Apps and add your account SID, auth token and number."), ("Ask for consent", "Add a Text consent box to a form."), ("Add a text step", "Add a Text message or WhatsApp step to a workflow.")],
        "vis": lambda h: h["panel"]("twilio.svg", "Text follow-up", "Workflow step", h["row"]("When", h["val"]("5 minutes after the fill", "clock")) + h["row"]("Message", h["val"]("Thanks for your request. We'll call you today. Reply STOP to opt out.")) + h["row"]("If it can't go", h["val"]("Send by email", "mail"))),
        "faq": [("Whose Twilio account is it?", "Yours. Texts go from your own Twilio number, and Twilio bills you for them."), ("Do people have to say yes first?", "Yes. A text goes only to someone whose latest text consent is yes."), ("What happens when someone replies STOP?", "Texts to that number stop at once."), ("Which plan has texts?", "Every plan, Free included. Paid plans start at $59/month.")],
        "tpls": ["general-callback-request", "events-registration", "general-contact-us"]},
    "meta": {"name": "Meta", "logo": "meta.svg", "group": "Ads", "plan": "Free",
        "h1": "Meta Pixel and Conversions API for forms", "short": "Pixel and Conversions API",
        "desc": "Send Claritia form views and fills to your Meta Pixel, and to the Conversions API from the server, after consent. On every plan, Free included.",
        "sub": "Send each form's views, starts and fills to your Meta Pixel, and to the Conversions API from the server, so ad reporting counts every lead.",
        "caps": [("bolt", "Pixel events", "Views, starts and fills go to your Meta Pixel.", None), ("globe", "Conversions API", "Fills go to Meta from the server too, so ad blockers don't lose them.", "Free"), ("check", "Counted once", "The browser and server events share an id, so Meta counts each one once.", "Free"), ("eyeoff", "After consent", "Nothing goes to Meta until the person agrees.", None), ("refresh", "Never lost", "Server events try again on their own.", "Free")],
        "steps": [("Add your Pixel", "Open the form's Settings, then Conversion tracking, and paste your Pixel ID."), ("Turn on Conversions API", "Connect Meta in Apps, then turn it on for the form."), ("Publish", "Each view and fill goes to Meta.")],
        "vis": lambda h: h["panel"]("meta.svg", "Tracking", "Form settings", h["row"]("Meta Pixel ID", h["val"]("1234567890")) + h["row"]("Conversions API", h["tog"]()) + h["row"]("After consent", h["tog"]())),
        "faq": [("Do I need the Conversions API?", "It's optional. It sends fills from the server, so Meta counts leads an ad blocker would hide."), ("Does it count a lead twice?", "No. The browser and server events share an id."), ("Which plan has it?", "Every plan, Free included. That covers the Pixel and the Conversions API.")],
        "tpls": ["saas-demo-request", "general-quote-request", "events-registration"]},
    "google-ads": {"name": "Google Ads", "logo": "googleads.svg", "group": "Ads", "plan": "Free",
        "h1": "Google Ads conversion tracking for forms", "short": "Conversions and offline uploads",
        "desc": "Track Claritia form fills as Google Ads conversions, in the browser and as offline conversions from the server, after consent. On every plan, Free included.",
        "sub": "Count each form fill as a Google Ads conversion, and send them from the server too so none are lost.",
        "caps": [("bolt", "The conversion tag", "Each fill fires your Google Ads conversion.", None), ("globe", "Offline conversions", "Fills go to Google Ads from the server, with the click id.", "Free"), ("grid", "Pick from your account", "Choose the Google Ads account and conversion action from lists.", "Free"), ("eyeoff", "After consent", "Nothing goes to Google until the person agrees, with Consent Mode.", None), ("refresh", "Never lost", "Offline uploads try again on their own.", "Free")],
        "steps": [("Add the tag", "Open the form's Settings, then Conversion tracking, and paste the conversion ID and label."), ("Turn on offline conversions", "Connect Google Ads in Apps and pick the account and action."), ("Publish", "Each fill counts in Google Ads.")],
        "vis": lambda h: h["panel"]("googleads.svg", "Tracking", "Form settings", h["row"]("Conversion ID", h["val"]("AW-123456789")) + h["row"]("Offline conversions", h["tog"]()) + h["row"]("Conversion action", h["val"]("Demo request"))),
        "faq": [("What's an offline conversion?", "A fill sent to Google Ads from the server with the ad click's id, so it counts even when the browser tag was blocked."), ("Which plan has it?", "Every plan, Free included. That covers the conversion tag and offline conversions.")],
        "tpls": ["saas-demo-request", "general-quote-request", "insurance-quote"]},
    "google-analytics": {"name": "Google Analytics", "logo": "googleanalytics.svg", "group": "Ads", "plan": "Free",
        "h1": "Google Analytics form tracking", "short": "GA4 and Tag Manager events",
        "desc": "Send Claritia form views, starts and fills to Google Analytics 4 and Google Tag Manager, after consent. On every plan, Free included.",
        "sub": "See each form's views, starts and fills in Google Analytics 4, or push them to Google Tag Manager.",
        "caps": [("bolt", "GA4 events", "Views, starts and fills go to your GA4 property.", None), ("grid", "Google Tag Manager", "Push the same events to your dataLayer for your own tags.", None), ("eyeoff", "After consent", "Consent Mode is on, so nothing counts until the person agrees.", None), ("route", "Where they came from", "UTM tags and the page travel with each fill.", None), ("check", "Every plan", "On every plan.", None)],
        "steps": [("Open Conversion tracking", "Open the form's Settings, then Conversion tracking."), ("Paste your ID", "Paste your GA4 measurement ID, or turn on Google Tag Manager."), ("Publish", "Each view, start and fill shows in Google Analytics.")],
        "vis": lambda h: h["panel"]("googleanalytics.svg", "Tracking", "Form settings", h["row"]("GA4 measurement ID", h["val"]("G-XXXXXXX")) + h["row"]("Google Tag Manager", h["tog"]()) + h["row"]("After consent", h["tog"]())),
        "faq": [("Is it free?", "Yes. Google Analytics and Tag Manager work on every plan."), ("Which events are sent?", "Views, starts and fills.")],
        "tpls": ["saas-demo-request", "general-contact-us", "general-newsletter"]},
    "google-forms": {"name": "Google Forms", "logo": "googleforms.svg", "group": "Forms", "plan": "Free",
        "h1": "Import Google Forms to Claritia", "title": "Google Forms Import and Integration", "short": "Import a form in one step",
        "desc": "Import a Google Form into Claritia in one step: questions, options and required ones come over, ready for pages, logic and follow-up emails. On every plan, Free included.",
        "sub": "Paste a Google Form's link and get the same form in Claritia, ready for pages, logic, your brand and follow-up emails.",
        "caps": [("form", "Every question comes over", "Short and long text, multiple choice, checkboxes, dropdowns, scales, dates and more.", None), ("check", "Kept as it was", "Labels, help text, options and required questions stay the same.", None), ("eyeoff", "Read-only", "Claritia only reads the form. Your Google Form isn't changed.", None), ("flow", "Follow-up emails", "Each fill can start an email workflow in Claritia.", None), ("type", "Your brand", "Claritia dresses the form in your site's look.", None), ("plug", "On to your tools", "Fills go to your sheets and Slack, and to your CRM from Growth.", "Free")],
        "steps": [("Open Forms", "In Claritia, go to Forms and pick Import your existing forms."), ("Paste the link", "Paste the form's edit link. The first time, sign in with Google."), ("Make it yours", "The form opens in Form Studio as a draft.")],
        "vis": lambda h: h["panel"]("googleforms.svg", "Import from Google Forms", "Forms", h["row"]("Edit link", h["val"]("docs.google.com/forms/d/…/edit")) + h["row"]("Opens as", h["val"]("A draft in Form Studio"))),
        "faq": [("Does it change my Google Form?", "No. Claritia only reads it."), ("Do answers come over?", "No. The questions come over, so new answers come to Claritia."), ("Is it free?", "Yes. The import works on every plan.")],
        "tpls": ["general-contact-us", "events-registration", "general-customer-feedback"]},
    "webhooks": {"name": "Webhooks", "logo": "webhooks.svg", "group": "Developers", "plan": "Free",
        "h1": "Form webhooks", "short": "A signed POST of each fill",
        "desc": "Send each Claritia form fill to any address as a signed webhook, from a form or a workflow step, with retries. On every plan, Free included.",
        "sub": "Send each form fill to your own address as a signed POST, from a form or from a workflow step, with retries when it fails.",
        "caps": [("hook", "A POST per fill", "Each fill goes to your address as JSON.", None), ("check", "Signed", "Each request is signed with your secret, so you know it's from Claritia.", None), ("refresh", "Retries", "A send that fails tries again with longer waits, and you can send it again.", None), ("flow", "From workflows", "A webhook step sends from any workflow, like when someone clicks a link.", None), ("table", "Each send in view", "Submissions shows whether each fill arrived, with Try again when it didn't.", None), ("check", "Every plan", "Webhooks work on every plan.", None)],
        "steps": [("Add the address", "Open the form's Settings and add a webhook with your address."), ("Check the signature", "Use your secret to check each request on your side."), ("Publish", "Each new fill goes to your address.")],
        "vis": lambda h: h["panel"]("webhooks.svg", "Webhook", "Demo request", h["row"]("Address", h["val"]("https://example.com/hooks/claritia", "hook")) + h["row"]("Signed", h["tog"]()) + h["row"]("Retries", h["val"]("On, with longer waits", "refresh"))),
        "faq": [("Is it free?", "Yes. Webhooks work on every plan, Free included."), ("Are requests signed?", "Yes. Each one carries a signature made with your secret."), ("What if my server is down?", "The send tries again with longer waits, and you can send it again from Submissions.")],
        "tpls": ["general-contact-us", "saas-demo-request", "general-quote-request"]},
    "gmail": {"name": "Gmail", "logo": "gmail.svg", "group": "Email", "plan": "Free",
        "h1": "Send from Gmail with Claritia", "title": "Gmail Integration for Sending Emails", "short": "Emails from your own Gmail",
        "desc": "Send Claritia workflow emails from your own Gmail, so replies land in your inbox. Held to Gmail's daily limit, with your team's domain as the fallback. On every plan, Free included.",
        "sub": "Send workflow follow-ups from your own Gmail, so people reply to you and it lands in your inbox.",
        "caps": [("mail", "From your Gmail", "Follow-ups from you go from your Gmail.", "Free"), ("clock", "Inside Gmail's limit", "Claritia keeps to the daily limit, and waits when it's reached.", "Free"), ("refresh", "A fallback that works", "If the sign-in is gone, emails go from your team's domain and you're told once.", "Free"), ("eyeoff", "Send only", "Claritia can send from your Gmail, never read it.", "Free"), ("check", "Never sent twice", "An email with no clear answer is never sent again.", "Free")],
        "steps": [("Open your profile", "Go to Settings, then Profile."), ("Connect Gmail", "Click Connect Gmail and sign in."), ("Done", "Your follow-ups now go from your Gmail.")],
        "vis": lambda h: h["panel"]("gmail.svg", "Email from you", "Profile", h["row"]("Sending from", h["val"]("ada@acme.com", "mail")) + h["row"]("Today", h["val"]("12 of 450 sent"))),
        "faq": [("Can Claritia read my email?", "No. It can only send."), ("What if I hit Gmail's limit?", "Emails wait until there's room, then go."), ("Does it work with Outlook?", "Yes. Connect Outlook the same way.")],
        "tpls": ["saas-demo-request", "general-contact-us", "general-quote-request"]},
}


def build(helpers):
    """Every page here, in the shape tools/integrations.py's TOOLS uses."""
    h = dict(helpers)
    out = {}
    for slug, name, logo, kind, facts in RAW:
        t = dict(facts, logo=logo)
        page = files_like(kind)(name, t)
        page.update(name=name, logo=logo)
        page["vis"] = (lambda f: (lambda: f(h)))(page["vis"])
        out[slug] = page
    for slug, (name, logo, make, facts) in ONE_OFF.items():
        t = dict(facts, logo=logo)
        page = make(name, t)
        page.update(name=name, logo=logo)
        page["vis"] = (lambda f: (lambda: f(h)))(page["vis"])
        out[slug] = page
    for slug, page in FULL.items():
        page = dict(page)
        page["vis"] = (lambda f: (lambda: f(h)))(page["vis"])
        out[slug] = page
    return out
