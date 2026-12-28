"""Builds /privacy/index.html and /terms/index.html from the text below. Run: python3 tools/legal.py"""
import html, re, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
UPDATED = {"privacy": "December 28, 2026", "terms": "December 28, 2026"}

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import kit  # noqa: E402
import shell  # noqa: E402

STYLE = """<style>
.legal{width:calc(var(--frame) - 2 * var(--frame-pad));max-width:720px;margin-inline:auto;padding:72px 0 120px;color:var(--ink-2);line-height:1.65}
.legal h1{margin:20px 0 6px}
.legal .upd{color:var(--meta);font-size:14px;margin:0 0 32px}
.legal h2{color:var(--ink);font-size:20px;font-weight:500;letter-spacing:-.01em;margin:40px 0 10px}
.legal p,.legal li{font-size:16px}
.legal p+p{margin-top:12px}
.legal ul{padding-left:20px;list-style:disc;display:flex;flex-direction:column;gap:6px;margin:8px 0}
.legal a{color:var(--ink);text-decoration:underline;text-underline-offset:3px;text-decoration-color:var(--line-strong)}
.legal table{width:100%;border-collapse:collapse;font-size:14px;margin:8px 0}
.legal th,.legal td{text-align:left;padding:8px 10px;border-bottom:1px solid var(--line);vertical-align:top}
.legal th{color:var(--meta);font-weight:500}
.legal .tbl{overflow-x:auto;border-radius:12px;background:var(--surface);box-shadow:var(--sh-rest);margin:12px 0}
.legal .note{border-radius:12px;padding:14px 16px;background:var(--surface);box-shadow:var(--sh-rest);margin:12px 0}
</style>
"""


def legal_page(slug, title, desc, updated, body):
    main = f"""<div class="legal">

<h1 class="h2">{title}</h1>
<p class="upd">Last updated: {updated}</p>
{body}
</div>"""
    return shell.head(title, desc, f"/{slug}", STYLE, og=False) + "\n" + shell.body(main)

def md(text: str) -> str:
    """A tiny Markdown: ## headings, - lists, | tables |, > notes, **bold**, [links](url), paragraphs."""
    out, lines, i = [], text.strip().split("\n"), 0
    def inline(s):
        s = html.escape(s, quote=False)
        s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
        return re.sub(r"\[(.+?)\]\((.+?)\)", r'<a href="\2">\1</a>', s)
    while i < len(lines):
        l = lines[i]
        if not l.strip(): i += 1; continue
        if l.startswith("## "):
            slug = re.sub(r"[^a-z0-9]+", "-", l[3:].lower()).strip("-")
            out.append(f'<h2 id="{slug}">{inline(l[3:])}</h2>'); i += 1; continue
        if l.startswith("- "):
            items = []
            while i < len(lines) and lines[i].startswith("- "): items.append(f"<li>{inline(lines[i][2:])}</li>"); i += 1
            out.append("<ul>" + "".join(items) + "</ul>"); continue
        if l.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"): rows.append([c.strip() for c in lines[i].strip("|").split("|")]); i += 1
            head, body = rows[0], [r for r in rows[2:]]
            out.append('<div class="tbl"><table><thead><tr>' + "".join(f"<th>{inline(c)}</th>" for c in head) + "</tr></thead><tbody>" + "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in body) + "</tbody></table></div>"); continue
        if l.startswith("> "): out.append(f'<p class="note">{inline(l[2:])}</p>'); i += 1; continue
        para = []
        while i < len(lines) and lines[i].strip() and not lines[i].startswith(("## ", "- ", "|", "> ")): para.append(lines[i]); i += 1
        out.append(f"<p>{inline(' '.join(para))}</p>")
    return "\n".join(out)

PRIVACY = """
This policy explains what personal data Claritia collects, why, and what you can do about it. Claritia is a product of Perceptric ("Claritia", "we", "us"). Questions go to [hello@tryclaritia.com](mailto:hello@tryclaritia.com).

## Who this covers

- **Customers and their team members** who use the Claritia app at app.tryclaritia.com.
- **Visitors** to tryclaritia.com.
- **Contacts and visitors of our customers**: people who fill in a customer's Claritia form, get a customer's emails or texts, or visit a customer's website where the customer installed the Claritia script. For that data, our customer is the controller and we are the processor.

## What we collect

**Account data.** Your name, email address and profile picture when you sign in with Google or Microsoft, or your email address when you sign in by email, and your workspace and team settings.

**Workspace content.** What you and your team add to Claritia: forms, workflows, emails, campaigns, social posts, routing rules, contacts, audiences, files, and the answers people send through your forms.

**Chats with Tia.** What you write to Tia, our AI assistant, and what she makes for you.

**Connected tools.** When you connect a tool, such as a CRM, Google, Microsoft, Slack, Stripe or an ads account, we keep the access it gives us in encrypted form, or our connection provider Composio keeps it for us. We use it only for the features you turn on, such as copying contacts, adding a row to a spreadsheet or posting an alert.

**Form answers.** What people type, choose or upload in a customer's form, with the page they came from, the browser they used and a scrambled (hashed) form of their IP address to stop spam.

**Email and text activity.** Which messages were sent, delivered, opened, clicked, bounced or unsubscribed from.

**Website visits.** Where a customer installs the Claritia script and turns on visits: the pages read, the site the visitor came from, approximate location, and the company behind the visit when it can be found from the IP address. We don't keep the IP address itself, only a hashed form of it, and we don't identify a visitor by name unless they fill in a form.

**Billing data.** Your plan and invoices. Card details go straight to Stripe. We never see or store your full card number.

**Usage data.** Actions you take in the app, errors, browser type and IP address, used to run, secure and improve the service.

## Google user data

Signing in with Google gives Claritia your name, email address and profile picture. We use them to create your account and show who you are to your team.

Everything else is optional. Claritia asks for more access only when you connect one of these Google products, and only for that product:

| What you connect | Permission | What Claritia does with it |
| --- | --- | --- |
| Gmail | Send email on your behalf (gmail.send) | Sends the emails you set up to go out from your own address. Claritia can't read your inbox. |
| Google Sheets | See and edit your spreadsheets (spreadsheets) | Makes a spreadsheet, or opens the one you choose, and adds a row for each form answer. It reads the header row and the answer IDs in that spreadsheet so answers land in the right columns and only once. |
| Google Docs | See and edit your documents (documents), and files Claritia makes or you open with it (drive.file) | Reads the template document you choose and makes a new document from it for each form answer. |
| Google Drive | Files Claritia makes or you open with it (drive.file) | Saves files people upload in your forms to a folder in your Drive. |
| Google Forms | See your forms (forms.body.readonly) | Reads the form you choose, once, to make a copy of it in Claritia. It doesn't read the form's responses. |
| Google Ads | Manage your campaigns (adwords) and audiences (datamanager) | Shows your campaigns' names, spend, impressions, clicks and conversions, reports conversions from your forms, and keeps the audiences you choose up to date. Email addresses are hashed before they are sent to Google. |

Each of these also asks to see your email address (userinfo.email), so Claritia can show which Google account is connected.

**How we use it.** We use Google user data only to provide the features above to you. We do not sell it, do not use it to show ads or to build profiles for other purposes, and do not use it to train AI or machine learning models. People at Claritia do not read it, except with your permission, when needed for security, or to comply with the law.

**Who gets it.** We share Google user data only with the providers that run these features for us: OVHcloud, which hosts Claritia, and Composio, which keeps the sign-in and passes on our requests for some connected tools. We don't send it to AI providers, with one exception you control: a Google Form you import becomes a Claritia form, and Tia reads that form when you ask her to change it.

> Claritia's use and transfer of information received from Google APIs will adhere to the [Google API Services User Data Policy](https://developers.google.com/terms/api-services-user-data-policy), including the Limited Use requirements.

**How to stop it.** You can disconnect any Google product in Claritia at any time, and we then delete the access we stored for it. You can also remove Claritia's access at [myaccount.google.com/permissions](https://myaccount.google.com/permissions). To have anything else we got from Google deleted, email [hello@tryclaritia.com](mailto:hello@tryclaritia.com).

Claritia no longer offers meeting scheduling, and no longer asks for or reads calendars. If you connected a calendar before, you can remove that access at the same Google page, or email us to delete what was stored.

## Why we use data

| Purpose | Legal basis (GDPR) |
| --- | --- |
| Run your account and the features you use | Contract |
| Collect form answers, send your emails and run your workflows | Contract |
| Charge for your plan and send invoices | Contract, legal obligation |
| Keep the service safe and fix errors | Legitimate interest |
| Send service emails (sign-in, alerts you turn on, receipts) | Contract |
| Send product news, if you opt in | Consent |

We do not sell personal data.

## AI features

Some features, such as Tia, writing emails and building forms, send the relevant workspace content to Anthropic, our AI provider, under its commercial terms, which do not allow it to train on that data.

## Connecting Claude, ChatGPT and other AI apps

You can connect your own AI app to Claritia. You sign in to Claritia and approve it first.

- The app can then do what you ask it to in your workspace: read your forms, form answers, emails, email results, routing and workflows, make and change them, and send or schedule emails.
- What it reads goes to the company that makes the app, such as Anthropic or OpenAI, and is handled under your agreement with that company, not under this policy.
- We receive only the requests the app sends us. We don't see the rest of your conversation.
- To stop it, remove Claritia in the AI app, or email us and we will end its access.

## Who we share data with

We use these service providers (sub-processors) to run Claritia:

| Provider | What they do | Location |
| --- | --- | --- |
| OVHcloud | Servers and database | Canada |
| Amazon Web Services | Sending emails | United States |
| Resend | Sending and receiving emails | United States |
| Anthropic | AI features | United States |
| Stripe | Payments | United States |
| Composio | Keeps the sign-in for some connected tools | United States |
| Twilio | Text messages and phone codes | United States |
| Capybaroar (also by Perceptric) | Publishes social posts to the accounts you connect | Canada |
| MoltSets | Finds the company behind a website visit from its IP address | United States |
| Mapbox | Address suggestions in forms | United States |
| Cloudflare | Spam protection on forms | United States |
| Google and Microsoft | Sign-in, and the products you connect | United States |

We also share data with tools you connect yourself (such as your CRM, ads account or Slack), and when the law requires it.

## International transfers

Some providers are outside your country. When personal data leaves the EU, UK or Switzerland, we rely on an adequacy decision, the EU Standard Contractual Clauses (and the UK addendum) or another approved transfer tool.

## How long we keep data

- Account and workspace data: while your account is open. When you ask us to delete your account or workspace, we delete its data within 30 days, and backups roll off within a further 30 days.
- Access to connected tools: until you disconnect the tool.
- Form answers: as long as your workspace keeps them. You can set a shorter period for each form.
- Website visits: 90 days.
- Billing records: as long as tax law requires.
- Error and security logs: up to 90 days.

## Your rights

Depending on where you live, you can ask to see, correct, delete or export your data, object to some uses, or withdraw consent. Email [hello@tryclaritia.com](mailto:hello@tryclaritia.com) and we answer within 30 days. If your data came to us through one of our customers, contact that customer first; we will help them answer. You can also complain to your local data protection authority.

## Cookies

This website always sets one cookie of its own, `cl_consent`, which remembers your cookie choice for 12 months. If you accept and you came from a partner's link, a cookie named aff_ref also remembers which partner recommended us, for up to 60 days, so we can pay them. The app keeps the same cookie for a day while you sign up, then saves the partner's name with your new workspace. Analytics tools only load after you say yes, and you can change your answer any time with Cookie settings at the bottom of every page. The Claritia app uses your browser's storage to keep you signed in and remember your choices. We do not use advertising cookies.

## Security

Data is encrypted while it travels (HTTPS). Access to connected tools is also encrypted where we store it. Access inside the company is limited to people who need it.

## Children

Claritia is for businesses. It is not meant for anyone under 16.

## Changes

If we make important changes, we will tell you by email or in the app before they apply.

## Contact

Perceptric, the company behind Claritia. Email: [hello@tryclaritia.com](mailto:hello@tryclaritia.com).
"""

TERMS = """
These terms are an agreement between you and Perceptric, the company behind Claritia ("Claritia", "we", "us"). By creating an account or using Claritia, you agree to them. If you use Claritia for a company, you agree for that company.

## The service

Claritia is a marketing platform: forms, emails, workflows, campaigns and the tools around them, at app.tryclaritia.com.

## Your account

- Keep your sign-in safe. You are responsible for what happens in your account.
- You must be at least 16 and able to enter a contract.
- Give us accurate details and keep them up to date.

## Your data

- You own the content you and your team put in Claritia, including your contacts and the answers people send through your forms.
- You give us permission to store and process it only to run Claritia for you, as described in our [Privacy Policy](/privacy).
- For personal data about your leads and website visitors, you are the controller and we are the processor. You are responsible for having the right to collect it and for telling people how you use it.
- When you connect a tool or an AI app, you authorize Claritia to use it for the features you turn on. You can disconnect at any time.

## Acceptable use

Don't use Claritia to:

- send spam or messages people did not agree to receive;
- break the law or anyone's rights, including privacy and anti-spam laws;
- make, store or share sexual or intimate images of anyone, real or AI-made, above all without their consent, or any sexual content involving minors;
- upload malware or try to break into the service or other accounts;
- resell or copy the service without our written permission.

We may suspend accounts that break these rules, and we will tell you why when we can.

## Plans and payment

- Paid plans are billed in advance through Stripe and renew until you cancel.
- You can cancel at any time; your plan stays active until the end of the paid period.
- Prices can change. We will tell you at least 30 days before a change applies to you.

## Third-party services

Claritia works with services such as Google, Microsoft, Stripe, HubSpot, Salesforce and Slack. Their own terms apply to your use of them, and we are not responsible for them.

## Availability and changes

We work to keep Claritia running and your data safe, but the service is provided "as is", without warranties of any kind. We may change or remove features; if we remove something important to a paid plan, we will tell you first.

## Liability

To the extent the law allows, we are not liable for indirect or lost-profit damages, and our total liability for any claim is limited to what you paid us in the 12 months before the claim.

## Ending

You can delete your account at any time. We can end these terms if you break them, with notice when we can. When an account is deleted, we delete its data as described in the Privacy Policy.

## Changes to these terms

If we make important changes, we will tell you by email or in the app before they apply. Using Claritia after that means you accept the new terms.

## Contact

Email [hello@tryclaritia.com](mailto:hello@tryclaritia.com).
"""

for slug, title, desc, text in [("privacy", "Privacy Policy", "How Claritia collects, uses and protects personal data, including Google user data.", PRIVACY), ("terms", "Terms of Service", "The terms for using Claritia.", TERMS)]:
    (ROOT / slug / "index.html").write_text(legal_page(slug, title, desc, UPDATED[slug], md(text)))
    print("wrote", slug)

# Page not found
NOT_FOUND = kit.hero("This page got", "lost in the mail", "The link may be old. Start from the home page or browse the form templates.",
                     before=f'<div class="rc-lost">{kit.fig("envelope", "rc-env")}</div>', cta=kit.buttons(("Go home", "/"), ("Browse form templates", "/templates"), more=kit.own_ai(label=kit.USE_OWN))) + kit.end()
(ROOT / "404.html").write_text(shell.head("Page not found", "This page isn't here.", "/404", '<meta name="robots" content="noindex">\n', og=False) + "\n" + shell.body(NOT_FOUND))
print("wrote 404")
