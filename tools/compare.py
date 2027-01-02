"""The Compare pages at /compare/<slug>/ and their hub at /compare/, from tools/compare.json. tools/pages.py runs this.

What each side of a page comes from:
- Claritia's side of every table is US below, once for all pages. It follows tools/facts/claritia.md.
- The other tool's side is in compare.json, from that company's own pages (tools/facts/). A feature nobody could
  confirm there is left out of `them`, and its row then isn't on the page. Never write a guess, or "check their site".
- Claritia's prices are worked out from tools/pricing.py, so they can't go stale. The other tool's are in `price`.
When the other tool does something better, the page says so: that's what `pick_them` and `short` are for.
The sections that compare in depth (basis, how, plans, billing, work, ai, short, final) take the other side from
compare.json and ours from the US_ lists below. The sums in `work` are added up here, never typed in."""
import html
import json

import app_ui
import kit
import people
import pricing
import sample
import shell
import windows

ROOT = shell.ROOT
CMP_V = 2  # compare.css and compare.js
GROUPS = json.loads((ROOT / "tools/compare.json").read_text())
PAGES = [p for g in GROUPS for p in g["pages"]]
CHECKED = "January 2, 2027"
i = sample.i
esc = lambda s: html.escape(str(s), quote=True)
PLAN = {p["name"]: p for p in pricing.PLANS}

# Claritia's side: (group, [(key, row, mark, words)]). Marks: y yes, p partly, n no, "" only words.
US = [
    ("Price and plans", [
        ("payfor", "What you pay for", "", "Emails sent each month. Contacts are never counted"),
        ("free", "Free plan", "y", "500 emails, 100 form answers and 1 social account a month, for one person"),
        ("trial", "Free trial", "y", "14 days of Pro, no card"),
        ("seats", "Teammates", "y", "Unlimited on every paid plan"),
    ]),
    ("Campaigns", [
        ("plan", "Campaign planning", "y", "One sentence becomes a brief, dates, tasks and drafts"),
        ("calendar", "One calendar", "y", "Emails, posts and forms together. Drag to move"),
        ("approve", "Approvals", "y", "One approver for each piece, on every plan"),
    ]),
    ("Email", [
        ("auto", "Automations", "y", "On every plan, with waits, branches and up to 50 steps"),
        ("ab", "A/B tests", "y", "Up to 4 versions on every plan. The winner goes out by itself"),
        ("tx", "Transactional email", "y", "Included, and counted apart from your campaigns"),
        ("etemplates", "Email templates", "y", "112, each in your colors and logo"),
        ("sms", "Text messages", "p", "As a workflow step, through your own Twilio account"),
        ("revenue", "Store revenue reports", "n", "Clicks and sign-ups, but no revenue"),
    ]),
    ("Social", [
        ("post", "Social posts", "y", "LinkedIn, Instagram, X and Facebook"),
        ("video", "Video posts", "n", "Text and pictures only"),
        ("inbox", "Inbox for comments", "y", "Reply as your account, with a suggested answer"),
        ("listen", "Social listening", "n", "Not in Claritia"),
    ]),
    ("Forms", [
        ("forms", "Forms", "y", "77 field types, one question at a time or all at once"),
        ("logic", "Logic", "y", "Show, skip or end by answer, on every plan"),
        ("pay", "Payments in forms", "y", "Stripe, PayPal or Square from Growth. One-time payments only"),
        ("files", "File uploads", "y", "Up to 20 MB a file"),
        ("sign", "Signatures", "p", "Drawn and saved with the answer, from Growth. No signing certificate"),
        ("ftemplates", "Form templates", "y", "Over 1,000"),
        ("follow", "Follow-up after a form", "y", "Each form gets its own workflow, with emails and alerts"),
        ("landing", "Landing pages", "p", "Written from a description, with your form in it. No layout editor"),
    ]),
    ("AI and other tools", [
        ("agent", "AI agent", "y", "Tia plans campaigns and writes emails, posts and forms in your voice"),
        ("mcp", "Claude and ChatGPT", "y", "Make forms and emails, and read results, from your AI chat"),
        ("crm", "Built-in CRM", "n", "Form answers go to 12 CRMs, such as HubSpot and Pipedrive"),
        ("salesforce", "Salesforce", "y", "Two-way sync, on Scale"),
        ("app", "Phone app", "n", "Works in your phone's browser"),
    ]),
]
KEYS = [k for _, rows in US for k, *_ in rows]
WORDS = {"y": "Yes", "p": "Partly", "n": "No"}

# Claritia's side of the plain two-column tables: (key, row, words). The other side is in compare.json under the same key.
US_BASIS = [
    ("what", "What it is", "One place to plan, write and send a campaign: emails, social posts and forms"),
    ("use", "How you work in it", "Describe a campaign to Tia, the AI agent, then edit the drafts. Or start each piece yourself"),
    ("unit", "What raises the bill", "Sending more emails. Contacts and teammates don't"),
    ("entry", "First paid plan", f'Growth, ${PLAN["Growth"]["m"]} a month, or ${PLAN["Growth"]["y"]} billed yearly'),
    ("contract", "Contract", "None on monthly plans. Cancel in Settings, and the plan runs to the end of the paid period"),
    ("help", "Help from people", "Email on paid plans, answered in 1 business day on Growth and sooner from Pro. Chat on Scale"),
    ("best", "Best for", "Small marketing teams that run launches, events and newsletters together"),
]
US_HOW = [
    ("Campaigns", "One sentence becomes a goal, dates, a brief, tasks and a first draft of every piece."),
    ("Email", "A visual editor with 112 templates, A/B tests with up to 4 versions, and sending at each person's usual hour."),
    ("Workflows", "28 ready workflows, or describe one. Up to 50 steps, with waits, branches, Slack messages and texts through your Twilio account."),
    ("Social", "Posts for LinkedIn, Instagram, X and Facebook on the same calendar, and an inbox for comments."),
    ("Forms", "77 field types, logic on every plan, and a follow-up workflow made with every new form."),
]
US_BILL = [
    ("counts", "What's counted", "Campaign and workflow emails sent. Contacts are free, and unsubscribed people never cost anything"),
    ("limit", "At the limit", "Marketing emails wait for next month, or you add 10,000 for $15 on Growth, $10 on Pro or $7 on Scale. You aren't moved to a bigger plan"),
    ("people", "Adding a teammate", "$0. Paid plans have unlimited people"),
    ("yearly", "Paying yearly", "20% less"),
    ("leave", "Leaving", "Cancel in Settings. The plan runs to the end of the period you paid for, and contacts and answers export as CSV"),
    ("extras", "Costs extra", "More emails and more AI credits. Payments on forms go through your own Stripe, PayPal or Square account"),
]
US_AI = [
    ("own", "Its own AI", "Tia. She plans campaigns, writes emails, posts and forms, makes segments and reads results"),
    ("plans", "Plans and cost", "Every plan. 100 credits on Free, 2,000 on Growth, 7,500 on Pro, 20,000 on Scale. A chat step costs 1, a whole form about 10"),
    ("apps", "Works from", "Claude, ChatGPT, Cursor, Claude Code and Codex"),
    ("can", "What your AI can do there", "Make and publish forms, read answers, write, test and schedule emails, and read results. Not campaigns, social posts or segments"),
    ("guard", "Before it sends", "A send to more than 500 people has to be confirmed in the app. In Claritia's own chat, only an owner can confirm"),
    ("code", "For developers", "A REST API, signed webhooks, and templates your app can send by ID"),
]
# Where Claritia falls short. Each page names the three that matter most next to that tool, in short.us.
US_SHORT = {
    "small": ("A small list costs more here", f'The first paid plan is ${PLAN["Growth"]["m"]} a month, whether you have 200 contacts or 20,000. If you only send a newsletter to a few hundred people, you will pay more than you need to.'),
    "often": ("Writing often costs more", "You pay for emails sent, so a daily newsletter to a big list adds up fast. A tool that charges by contact suits that better."),
    "store": ("No store reports", "Shopify orders and abandoned checkouts can start a workflow, but Claritia doesn't read order history and can't tell you what an email earned."),
    "depth": ("Workflows stop at the message", "A workflow can send, wait, branch and alert your team. It can't change a contact's field, add them to a list or write to a CRM, and it can't start from a page visit."),
    "crm": ("No CRM of its own", "Form answers go to 12 CRMs, but there is no pipeline in Claritia. Only Salesforce syncs both ways, and that needs the Scale plan."),
    "networks": ("Four networks, and no video", "You can post text and pictures to LinkedIn, Instagram, X and Facebook. There is no TikTok, YouTube, Pinterest or Threads, and no video upload."),
    "listen": ("No listening and no message routing", "The inbox holds comments on your own accounts. You can't follow a keyword, watch a competitor or give a message to a teammate."),
    "reports": ("Light social reports", "You get reach, engagements, top posts and sign-ups for up to 90 days. There is no follower growth and no report to export."),
    "phone": ("No phone app", "Claritia runs in your phone's browser. It won't send a notification to your lock screen."),
    "dropoff": ("Drop-off by page, not by question", "You can see which page of a form people leave on. You can't see the exact question, or a chart for each one."),
    "sign": ("Signatures are simple", "A signature is drawn and saved with the answer. There is no signing certificate, so use a signing tool for contracts."),
    "integrations": ("Fewer integrations", "There are 65, and no app store to browse. Most send form answers one way, and later changes there don't come back."),
    "sell": ("Nothing to sell with", "No digital products, paid newsletters or sponsorships. Forms can take a one-time payment, and that's all."),
    "pages": ("No website builder", "Claritia makes a simple landing page from a description, with your form in it. There's no layout editor and no full website."),
}


def money(n) -> str:
    return "—" if n is None else f"${n:,.0f}" if float(n).is_integer() else f"${n:,.2f}"


def logo(p: dict, size: int = 24) -> str:
    """The other tool's logo, or its first letter when the site has no logo file."""
    for e in ("svg", "png", "jpg"):
        if p["slug"] != "typeform" and (ROOT / f'assets/logos/{p["slug"]}.{e}').exists():
            return f'<img src="/assets/logos/{p["slug"]}.{e}" alt="" width="{size}" height="{size}" loading="lazy">'
    if p["slug"] == "typeform":  # the logo file is a word, which nobody can read this small
        return f'<svg viewBox="0 0 24 24" width="{size}" height="{size}" fill="#262627" aria-hidden="true"><rect x="2" y="5" width="5" height="14" rx="2.5"/><rect x="9" y="5" width="13" height="14" rx="4.5"/></svg>'
    return f'<span class="cv-mono" style="width:{size}px;height:{size}px" aria-hidden="true">{esc(p["other"][0])}</span>'


def our_logo(size: int = 24) -> str:
    return f'<img src="/assets/brand/claritia-mark.svg" alt="" width="{size}" height="{size}">'


def bill(need: dict, yearly: bool) -> tuple[int, str]:
    """The cheapest Claritia plan, with email packs, that covers a month. `need` has emails, forms, social and people."""
    best = None
    for p in pricing.PLANS:
        if p["m"] is None or any(p.get(k) is not None and need.get(k, 0) > p[k] for k in ("forms", "social", "users")):
            continue
        packs = max(0, -(-(need.get("emails", 0) - p["emails"]) // 10000))
        if packs and ("pack" not in p or (p["pack"][1] is not None and packs > p["pack"][1])):
            continue
        cost = p["y" if yearly else "m"] + (packs * p["pack"][0] if packs else 0)
        if best is None or cost < best[0]:
            best = (cost, p["name"] + (f", {packs} email pack{'s' if packs > 1 else ''}" if packs else ""))
    return best


def sec(id: str, h: str, tone: str, body: str, lead: str = "", cls: str = "") -> str:
    sub = f'<p class="sp-lead">{esc(lead)}</p>' if lead else ""
    return f"""<section class="sp-sec {cls}" id="{id}" aria-labelledby="{id}-h"><div class="sp-frame">
<div class="sp-head"><h2 class="sp-h2" id="{id}-h">{esc(h)} <span class="sp-tone">{esc(tone)}</span></h2>{sub}</div>
{body}
</div></section>"""


def glance(p: dict) -> str:
    """Under the headline: the two tools next to each other in four lines."""
    us = [("Made for", "Whole campaigns: email, social and forms"), ("You pay for", "Emails sent"), ("Paid plans from", f'${PLAN["Growth"]["m"]} a month'), ("Teammates", "Unlimited on paid plans")]
    side = lambda mark, name, rows, cls: (f'<div class="cv-g {cls}"><p class="cv-g__n">{mark}<b>{esc(name)}</b></p><dl>'
                                          + "".join(f"<div><dt>{esc(a)}</dt><dd>{esc(b)}</dd></div>" for a, b in rows) + "</dl></div>")
    them = list(zip((a for a, _ in us), p["glance"], strict=True))
    jump = "".join(f'<a href="#{a}">{b}</a>' for a, b in [("verdict", "Which to pick"), ("difference", "The difference"), ("price", "Price"), ("billing", "Billing"), ("work", "Worked examples"), ("features", "Features"), ("ai", "Claude and ChatGPT"), ("short", "Weak spots"), ("move", "Moving over"), ("faq", "Questions")])
    return f'<div class="cv-glance">{side(our_logo(28), "Claritia", us, "cv-g--us")}{side(logo(p, 28), p["other"], them, "")}</div><nav class="cv-jump" aria-label="On this page">{jump}</nav>'


def hero(p: dict, me: dict) -> str:
    crumb = f'<p class="pg-crumb"><a href="/compare/">Compare</a><span aria-hidden="true">/</span>{esc(p["name"])}</p>'
    return kit.hero(p["h1"], p["tone"], p["lead"], me["who"], crumb,
                    kit.buttons(("Start free trial", sample.SIGNUP), ("Book a demo", sample.DEMO), more=kit.own_ai(label=kit.USE_OWN)), glance(p))


def verdict(p: dict) -> str:
    box = lambda mark, h, items, cls: f'<div class="cv-pick {cls}"><h3>{mark}{esc(h)}</h3><ul>' + "".join(f"<li>{i('check')}<span>{esc(t)}</span></li>" for t in items) + "</ul></div>"
    return sec("verdict", "Which one", "should you pick?", f'<div class="cv-picks">{box(our_logo(), "Pick Claritia if", p["pick_us"], "cv-pick--us")}{box(logo(p), "Pick " + p["other"] + " if", p["pick_them"], "")}</div>', p["short_answer"], "sp-sec--bg")


def price(p: dict) -> str:
    """A row per size with a bar for each price, and (with JavaScript) a slider that shows one size large."""
    x = p["price"]
    yearly = x["billing"] == "yearly"
    cols = ["Claritia", *x["cols"]]
    rows, data = "", []
    for r in x["rows"]:
        cost, plan = bill(r["need"], yearly)
        vals = [cost, *r["them"]]
        if len(vals) != len(cols):
            raise SystemExit(f'compare.json: {p["slug"]} price row "{r["label"]}" needs {len(cols) - 1} prices')
        top = max(v for v in vals if v is not None) or 1
        cells = ""
        for n, v in enumerate(vals):
            note = plan if n == 0 else (r.get("notes") or [""] * len(x["cols"]))[n - 1]
            bar = "" if v is None else f'<i class="cv-bar" style="--w:{v / top * 100:.1f}%"></i>'
            cells += f'<td data-col="{esc(cols[n])}"><b>{"Not offered" if v is None else money(v)}</b>{bar}<small>{esc(note)}</small></td>'
        rows += f'<tr><th scope="row">{esc(r["label"])}</th>{cells}</tr>'
        data.append({"l": r["label"], "v": [None if v is None else money(v) for v in vals], "w": [0 if v is None else round(v / top * 100, 1) for v in vals], "p": plan})
    start = min(x.get("start", 2), len(data) - 1)
    d = data[start]
    big = "".join(f'<div class="cv-big{" cv-big--us" if n == 0 else ""}"><p>{our_logo(20) if n == 0 else logo(p, 20)}<span>{esc(c if n == 0 else p["other"] + " " + c)}</span></p>'
                  f'<b data-v>{d["v"][n] or "Not offered"}</b><i class="cv-bar" data-w style="--w:{d["w"][n]}%"></i></div>' for n, c in enumerate(cols))
    slide = f"""<div class="cv-calc" data-calc="{esc(json.dumps(data))}">
<label for="cv-size">{esc(x["ask"])} <output for="cv-size" data-l>{esc(d["l"])}</output></label>
<input id="cv-size" type="range" min="0" max="{len(data) - 1}" step="1" value="{start}" aria-valuetext="{esc(d["l"])}">
<div class="cv-bigs" aria-live="polite">{big}</div></div>"""
    head = "".join(f'<th scope="col">{esc(c if n == 0 else p["other"] + " " + c)}</th>' for n, c in enumerate(cols))
    table = f'<div class="cv-tw"><table class="cv-price"><caption class="sr-only">Price a month in US dollars, billed {x["billing"]}</caption><thead><tr><th scope="col">{esc(x["unit"])}</th>{head}</tr></thead><tbody>{rows}</tbody></table></div>'
    return sec("price", x["h"][0], x["h"][1], f'{slide}{table}<p class="pg-cmp-note">{esc(x["note"])} Prices are in US dollars a month, billed {x["billing"]}, before tax and sales.</p>', x["lead"])


def features(p: dict) -> str:
    """Every row both sides can answer, in groups. A tick, a half or a dash, always with words."""
    them, other = p["them"], esc(p["other"])
    if bad := set(them) - set(KEYS):
        raise SystemExit(f'compare.json: {p["slug"]} has unknown features {bad}')
    def cell(m: str, t: str, who: str) -> str:
        mark = f'<i class="cv-m cv-m--{m}" aria-hidden="true">{i("check") if m == "y" else ""}</i><span class="sr-only">{WORDS[m]}. </span>' if m else ""
        return f'<td data-col="{who}"><span class="cv-c">{mark}<span>{esc(t)}</span></span></td>'
    body = ""
    for g, rows in US:
        rows = [(r, them[r[0]]) for r in rows if r[0] in them]
        if rows:
            body += f'<tbody><tr class="cv-gh"><th scope="colgroup" colspan="3">{g}</th></tr>' + "".join(
                f'<tr><th scope="row">{esc(r[1])}</th>{cell(r[2], r[3], "Claritia")}{cell(*t, other)}</tr>' for r, t in rows) + "</tbody>"
    key = "".join(f'<span><i class="cv-m cv-m--{m}" aria-hidden="true">{i("check") if m == "y" else ""}</i>{w}</span>' for m, w in WORDS.items())
    return sec("features", "Feature by feature,", "with the gaps left in", f"""<p class="cv-key" aria-hidden="true">{key}</p>
<div class="cv-fw"><table class="cv-feat">{head3(p, "Feature")}{body}</table></div>
<p class="pg-cmp-note">{esc(p["other"])}'s side comes from its own website, last checked on {CHECKED}. Plans change, so look at <a href="{esc(p["source"])}" rel="nofollow noopener" target="_blank">{other}'s pricing page</a> before you decide. {other} is a trademark of its owner.</p>""")


def head3(p: dict, first: str) -> str:
    return f'<thead><tr><th scope="col"><span class="sr-only">{first}</span></th><th scope="col"><span>{our_logo(20)}Claritia</span></th><th scope="col"><span>{logo(p, 20)}{esc(p["other"])}</span></th></tr></thead>'


def duo(p: dict, ours: list, theirs: dict, first: str) -> str:
    """A plain table with both tools' words next to each other. A row the other side has no confirmed answer for isn't shown."""
    if bad := set(theirs) - {k for k, *_ in ours}:
        raise SystemExit(f'compare.json: {p["slug"]} has unknown rows {bad}')
    rows = "".join(f'<tr><th scope="row">{esc(h)}</th><td data-col="Claritia">{esc(t)}</td><td data-col="{esc(p["other"])}">{esc(theirs[k])}</td></tr>' for k, h, t in ours if k in theirs)
    return f'<div class="cv-fw"><table class="cv-feat cv-duo">{head3(p, first)}<tbody>{rows}</tbody></table></div>'


def basis(p: dict) -> str:
    return sec("glance", f'Claritia vs {p["other"]}', "in one table", duo(p, US_BASIS, p["basis"], "What to compare"))


def difference(p: dict) -> str:
    """How each tool works, in five named parts."""
    box = lambda mark, name, items, cls: f'<div class="cv-pick {cls}"><h3>{mark}How {esc(name)} works</h3><dl class="cv-parts">' + "".join(f"<div><dt>{esc(a)}</dt><dd>{esc(b)}</dd></div>" for a, b in items) + "</dl></div>"
    return sec("difference", "What is the difference", f'between Claritia and {p["other"]}?', f'<div class="cv-picks">{box(our_logo(), "Claritia", US_HOW, "cv-pick--us")}{box(logo(p), p["other"], p["how"]["items"], "")}</div>', p["how"]["lead"], "sp-sec--bg")


def plans(p: dict) -> str:
    """Every plan of both tools: its price and what you get."""
    def row(mark, name, cards, cls):
        li = "".join(f'<li><h4>{esc(n)}</h4><p class="cv-plan__p"><b>{esc(c)}</b><small>{esc(u)}</small></p><ul>' + "".join(f"<li>{esc(t)}</li>" for t in items) + "</ul></li>" for n, c, u, items in cards)
        return f'<h3 class="cv-plans__h">{mark}{esc(name)} plans</h3><ol class="cv-plans {cls}" style="--n:{len(cards)}">{li}</ol>'
    num = lambda n, what: f"{n:,} {what}" if n else f"Unlimited {what}"
    ours, yearly = [], p["price"]["billing"] == "yearly"  # the large number on both sides is for the same billing
    for x in pricing.PLANS:
        if x["m"] is not None:
            big, other = ("y", "m") if yearly else ("m", "y")
            ours.append((x["name"], f'${x[big]}', f'a month, or ${x[other]} billed {"monthly" if yearly else "yearly"}' if x["m"] else "No card needed",
                         [num(x["emails"], "emails a month"), num(x["forms"], "form answers a month"), f'{x["social"]} social account{"s" if x["social"] > 1 else ""}', "One person" if x["users"] == 1 else "Unlimited people", *[t for _, t in x.get("top", []) if t != "Unlimited teammates"][:2]]))
    return sec("plans", f'{p["other"]} pricing', "next to Claritia's", row(logo(p, 20), p["other"], p["plans"]["list"], "") + row(our_logo(20), "Claritia", ours, "cv-plans--us") + f'<p class="pg-cmp-note">{esc(p["plans"]["note"])}</p>', p["plans"]["lead"])


def billing(p: dict) -> str:
    return sec("billing", "How each one", "bills you", duo(p, US_BILL, p["billing"], "Billing") + f'<p class="pg-cmp-note">From {esc(p["other"])}\'s pricing and help pages, last checked on {CHECKED}.</p>', p["billing_lead"], "sp-sec--bg")


def work(p: dict) -> str:
    """Real jobs priced on both sides, line by line. The totals are added up here."""
    yearly = p["price"]["billing"] == "yearly"
    out = ""
    for w in p["work"]:
        ours, plan = bill(w["need"], yearly)
        base = PLAN[plan.split(",")[0]]["y" if yearly else "m"]
        lines = [(f'Claritia {plan.split(",")[0]}', base)] + ([(plan.split(", ")[1], ours - base)] if ours > base else [])
        total = sum(v for _, v in w["them"])
        low = ours <= total
        bill_ = lambda mark, name, rows, sum_, cls: f'<div class="cv-bill {cls}"><h4>{mark}{esc(name)}</h4><dl>' + "".join(f"<div><dt>{esc(a)}</dt><dd>{money(v)}</dd></div>" for a, v in rows) + f'<div class="cv-bill__t"><dt>A month</dt><dd>{money(sum_)}</dd></div></dl></div>'
        say = w["take"].replace("{us}", money(ours)).replace("{them}", money(total)).replace("{gap}", money(abs(total - ours)))
        if (w["cheaper"] == "us") != low:
            raise SystemExit(f'compare.json: {p["slug"]} "{w["who"]}" says {w["cheaper"]} is cheaper, but it is {ours} against {total}')
        out += f'<article class="cv-job"><div class="cv-job__t"><h3>{esc(w["who"])}</h3><ul>{"".join(f"<li>{i("check")}{esc(t)}</li>" for t in w["needs"])}</ul></div><div class="cv-bills">{bill_(our_logo(20), "Claritia", lines, ours, "cv-bill--us")}{bill_(logo(p, 20), w.get("with", p["other"]), w["them"], total, "")}</div><p class="cv-job__s">{esc(say)}</p></article>'
    return sec("work", "Two examples,", "worked out line by line", f'<div class="cv-jobs">{out}</div><p class="pg-cmp-note">List prices a month in US dollars, billed {p["price"]["billing"]}, before tax and sales. Other tools\' prices come from their own pricing pages and our other comparisons.</p>', p["work_lead"])


def ai(p: dict) -> str:
    return sec("ai", "Can Claude or ChatGPT", f'use {p["other"]}?', duo(p, US_AI, p["ai"], "AI"), p["ai_lead"], "sp-sec--bg")


def short(p: dict) -> str:
    """Three weak spots on each side."""
    col = lambda mark, name, items, cls: f'<div class="cv-weak {cls}"><h3>{mark}{esc(name)}</h3>' + "".join(f"<div><h4>{esc(h)}</h4><p>{esc(t)}</p></div>" for h, t in items) + "</div>"
    return sec("short", "Where does", "each fall short?", f'<div class="cv-picks">{col(our_logo(), "Claritia", [US_SHORT[k] for k in p["short"]["us"]], "cv-pick--us")}{col(logo(p), p["other"], p["short"]["them"], "")}</div>', p["short"]["lead"])


def final(p: dict) -> str:
    return sec("final", f'Is Claritia a good {p["other"]} alternative?', "Our verdict", f'<div class="cv-final">{"".join(f"<p>{esc(t)}</p>" for t in p["final"])}{kit.buttons(("Start free trial", sample.SIGNUP), ("Book a demo", sample.DEMO))}</div>')


def move(p: dict) -> str:
    li = "".join(f'<li><b aria-hidden="true">{n}</b><h3>{esc(h)}</h3><p>{esc(t)}</p></li>' for n, (h, t) in enumerate(p["move"]["steps"], 1))
    stay = f'<p class="cv-stay"><b>What stays behind</b>{esc(p["move"]["stays"])}</p>'
    return sec("move", p["move"]["h"][0], p["move"]["h"][1], f'<ol class="cv-steps">{li}</ol>{stay}', cls="sp-sec--bg")


def faq(p: dict) -> str:
    items = "".join(f'<div class="sp-faq__i"><h3><button type="button" class="sp-faq__q" aria-expanded="false">{esc(q)}{i("down")}</button></h3><p class="sp-faq__a">{esc(a)}</p></div>' for q, a in p["faq"])
    return f"""<section class="sp-sec" id="faq" aria-labelledby="faq-h">
<div class="sp-frame sp-faq">
<div><h2 class="sp-h2" id="faq-h">Questions about <span class="sp-tone">Claritia and {esc(p["other"])}</span></h2><p class="sp-lead">We are happy to show you Claritia on your own brand.</p><p class="sp-cta sp-cta--left"><a class="btn btn--outline" href="{sample.DEMO}">Book a demo</a></p></div>
<div class="sp-faq__list">{items}</div>
</div>
</section>"""


def card(p: dict) -> str:
    return f'<a class="cv-card" href="/compare/{p["slug"]}/"><span class="cv-card__l">{our_logo(28)}<i>vs</i>{logo(p, 28)}</span><b>{esc(p["other"])} alternative</b><small>{esc(p["short"])}</small></a>'


def others(p: dict, group: dict) -> str:
    """Six more comparisons, the same kind of tool first, and the blog's articles about this one."""
    near = [x for x in group["pages"] if x is not p]
    more = (near + [x for x in PAGES if x is not p and x not in near])[:6]
    posts = [(t, s) for t, s in p.get("read", []) if (ROOT / "blog" / s / "index.html").exists()]
    read = f'<p class="cv-read"><span>From the blog</span>{"".join(f"""<a href="/blog/{s}/">{esc(t)}{i("arrow")}</a>""" for t, s in posts)}</p>' if posts else ""
    return sec("more", "More", "comparisons", f'<div class="cv-cards">{"".join(card(x) for x in more)}</div>{read}<p class="sp-more"><a href="/compare/">See all {len(PAGES)} comparisons{i("arrow")}</a></p>')


def ld(*items) -> str:
    return "".join(f'<script type="application/ld+json">{json.dumps({"@context": "https://schema.org", **x})}</script>\n' for x in items)


def crumbs(*items) -> dict:
    return {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": n, "name": a, "item": shell.SITE + b} for n, (a, b) in enumerate(items, 1)]}


CSS = f'<link rel="stylesheet" href="/assets/compare.css?v={CMP_V}">\n'
JS = f'<script src="/assets/compare.js?v={CMP_V}" defer></script>\n'


def page(p: dict, group: dict, css: str, js: str, more) -> str:
    me = people.COMPARE[p["slug"]]
    main = f"""{sample.ICONS}{app_ui.SYMBOLS}
<div class="sp">
{hero(p, me)}
{verdict(p)}
{basis(p)}
{difference(p)}
{price(p)}
{plans(p)}
{billing(p)}
{work(p)}
{features(p)}
{ai(p)}
{windows.rows(me["rows"], "Claritia at work", more(me["rows"]))}
{short(p)}
{move(p)}
{kit.band(*me["band"])}
{final(p)}
{faq(p)}
{others(p, group)}
{kit.end("Try both", "and keep the one you like", who=(me["who"][0][0], me["who"][1][0]))}
</div>"""
    data = ld({"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p["faq"]]},
              crumbs(("Home", "/"), ("Compare", "/compare"), (p["name"], f'/compare/{p["slug"]}')))
    return shell.head([f'{p["other"]} Alternative: Claritia vs {p["other"]}', f'{p["other"]} Alternative: Features and Pricing'], p["desc"], f'/compare/{p["slug"]}', css + CSS + data) + shell.body(main, js + JS, cls="home sp-page")


def hub(css: str, js: str) -> str:
    """/compare/: every comparison, by kind of tool, and a table of what each one charges for."""
    kinds = "".join(sec(g["id"], g["h"][0], g["h"][1], f'<div class="cv-cards">{"".join(card(p) for p in g["pages"])}</div>', g["lead"], "" if n % 2 else "sp-sec--bg") for n, g in enumerate(GROUPS))
    row = lambda mark, name, cells: f'<tr><th scope="row"><span class="cv-hn">{mark}{name}</span></th>' + "".join(f'<td data-col="{h}">{esc(c)}</td>' for h, c in zip(("Made for", "You pay for", "Paid plans from"), cells)) + "</tr>"
    rows = row(our_logo(20), "Claritia", ("Whole campaigns: email, social and forms", "Emails sent", f'${PLAN["Growth"]["m"]} a month')) + "".join(
        row(logo(p, 20), f'<a href="/compare/{p["slug"]}/">{esc(p["other"])}</a>', p["glance"][:3]) for p in PAGES)
    table = f'<div class="cv-tw"><table class="cv-price cv-hub"><thead><tr><th scope="col">Tool</th><th scope="col">Made for</th><th scope="col">You pay for</th><th scope="col">Paid plans from</th></tr></thead><tbody>{rows}</tbody></table></div><p class="pg-cmp-note">From each company’s own website, last checked on {CHECKED}. Names and logos belong to their owners.</p>'
    main = f"""{sample.ICONS}{app_ui.SYMBOLS}
<div class="sp">
{kit.hero("Claritia next to", "the tools you know", f"{len(PAGES)} comparisons: what each tool costs at your size, what it does, and when it’s the better pick.", (("two-women-red-laptop", "check", "Prices checked", "On each company’s site"), ("man-keyboard", "mail", "Gaps included", "On both sides")), "", kit.buttons(("Start free trial", sample.SIGNUP), ("See pricing", "/pricing/")))}
{kinds}
{sec("all", "All of them", "in one table", table)}
{kit.end("Try it next to", "the tool you have now", who=("two-women-red-laptop", "man-keyboard"))}
</div>"""
    desc = f"Compare Claritia with {len(PAGES)} email, social and form tools, such as Mailchimp, HubSpot, Buffer and Typeform. Prices at your size, features, and who each one is for."
    data = ld(crumbs(("Home", "/"), ("Compare", "/compare")), {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": n, "name": p["name"], "url": f'{shell.SITE}/compare/{p["slug"]}'} for n, p in enumerate(PAGES, 1)]})
    return shell.head("Compare Claritia With Other Marketing Tools", desc, "/compare", css + CSS + data) + shell.body(main, js + JS, cls="home sp-page")
