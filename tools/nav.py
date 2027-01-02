"""The site header (Platform, Solutions, Templates, Integrations and Resources menus), the phone menu and the footer.
They are written into index.html, and tools/shell.py copies them from there into every other page. Run this first,
then every page generator (see AGENTS.md).

Each menu link names the page it is meant for. Until that page exists, the link goes to the closest page that does
(a part of the home page, a template group, an integration), so no link leads to a missing page. As pages from
docs/nav-plan.md are built, the links move to them on the next run."""
import html, json, pathlib, re

import kit

ROOT = pathlib.Path(__file__).resolve().parent.parent
esc = lambda s: html.escape(s, quote=True)
SIGNUP = "https://app.tryclaritia.com/signup"
SIGNIN = "https://app.tryclaritia.com/signin"
DEMO = "mailto:hello@tryclaritia.com?subject=Claritia%20demo"

# Icons the menus use. Same 24px stroke style as the rest of the site sprite.
ICONS = {
    "n-flag": '<path d="M5 21V4M5 4h11l-2 4 2 4H5"/>',
    "n-cal": '<rect x="4" y="5" width="16" height="15" rx="2.5"/><path d="M4 10h16M9 3v4M15 3v4"/>',
    "n-pen": '<path d="M4 20h4L19 9l-4-4L4 16z"/><path d="M13.5 6.5l4 4"/>',
    "n-check": '<circle cx="12" cy="12" r="8.5"/><path d="M8.5 12.2l2.4 2.4 4.6-5"/>',
    "n-chart": '<path d="M4 20h16"/><path d="M7 16v-4M12 16V7M17 16v-7"/>',
    "n-flow": '<circle cx="6" cy="6" r="2.5"/><circle cx="18" cy="18" r="2.5"/><path d="M8.5 6H14a4 4 0 0 1 4 4v5.5"/>',
    "n-ab": '<rect x="3.5" y="5" width="7" height="14" rx="2"/><rect x="13.5" y="5" width="7" height="14" rx="2"/>',
    "n-link": '<path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1"/><path d="M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/>',
    "n-clean": '<path d="M4 7h16M7 12h10M10 17h4"/>',
    "n-shield": '<path d="M12 3l7 3v5c0 4.5-3 8-7 10-4-2-7-5.5-7-10V6z"/><path d="M9 12l2 2 4-4"/>',
    "n-social": '<circle cx="6.5" cy="12" r="2.5"/><circle cx="17.5" cy="6" r="2.5"/><circle cx="17.5" cy="18" r="2.5"/><path d="M8.7 10.8l6.6-3.6M8.7 13.2l6.6 3.6"/>',
    "n-chat": '<path d="M5 5h14a1.5 1.5 0 0 1 1.5 1.5v9A1.5 1.5 0 0 1 19 17h-8l-4.5 3.5V17H5a1.5 1.5 0 0 1-1.5-1.5v-9A1.5 1.5 0 0 1 5 5z"/>',
    "n-ads": '<path d="M4 10v4a1 1 0 0 0 1 1h2l6 4V5L7 9H5a1 1 0 0 0-1 1z"/><path d="M17 9a4 4 0 0 1 0 6"/>',
    "n-form": '<rect x="5" y="3" width="14" height="18" rx="2.5"/><path d="M8.5 8h7M8.5 12h7M8.5 16h4"/>',
    "n-page": '<rect x="3.5" y="4.5" width="17" height="15" rx="2.5"/><path d="M3.5 9h17M7 13h6M7 16h4"/>',
    "n-route": '<path d="M5 12h9M10 7l5 5-5 5"/><path d="M19 5v14"/>',
    "n-users": '<circle cx="9" cy="8.5" r="3.5"/><path d="M3 20c.6-3.4 3-5.5 6-5.5s5.4 2.1 6 5.5"/><path d="M16 5.2a3.5 3.5 0 0 1 0 6.6M18 14.6c1.6.8 2.7 2.6 3 5.4"/>',
    "n-grid": '<rect x="4" y="4" width="7" height="7" rx="1.5"/><rect x="13" y="4" width="7" height="7" rx="1.5"/><rect x="4" y="13" width="7" height="7" rx="1.5"/><rect x="13" y="13" width="7" height="7" rx="1.5"/>',
    "n-spark": '<path d="M12 3.5l1.9 5.1 5.1 1.9-5.1 1.9L12 17.5l-1.9-5.1-5.1-1.9 5.1-1.9z"/><path d="M18.5 16l.7 1.8 1.8.7-1.8.7-.7 1.8-.7-1.8-1.8-.7 1.8-.7z"/>',
    "n-plug": '<path d="M9 3v5M15 3v5M7 8h10v3a5 5 0 0 1-10 0z"/><path d="M12 16v5"/>',
    "n-book": '<path d="M5 4.5h9a3 3 0 0 1 3 3V20H8a3 3 0 0 1-3-3z"/><path d="M5 17a3 3 0 0 1 3-3h9"/>',
    "n-file": '<path d="M7 3h7l4 4v14H7z"/><path d="M14 3v4h4M10 12h5M10 16h5"/>',
    "n-mail": '<rect x="3.5" y="5.5" width="17" height="13" rx="2.5"/><path d="M4 7l8 6 8-6"/>',
    "n-help": '<circle cx="12" cy="12" r="8.5"/><circle cx="12" cy="12" r="3.5"/><path d="M6 6l3.5 3.5M18 6l-3.5 3.5M6 18l3.5-3.5M18 18l-3.5-3.5"/>',
    "n-vs": '<path d="M7 7h10M7 7l3-3M7 7l3 3M17 17H7M17 17l-3-3M17 17l-3 3"/>',
    "n-rocket": '<path d="M12 15l-3-3c1-4 4-8 10-9-1 6-5 9-9 10z"/><path d="M9 12l-4-1 3-3h4M12 15l1 4 3-3v-4"/><path d="M6 17c-1 1-1.5 3-1.5 3s2-.5 3-1.5"/>',
    "n-user": '<circle cx="12" cy="8" r="3.5"/><path d="M5 20c.7-3.8 3.4-6 7-6s6.3 2.2 7 6"/>',
    "n-at": '<circle cx="12" cy="12" r="3.5"/><path d="M15.5 12v1.5a2.5 2.5 0 0 0 5 0V12a8.5 8.5 0 1 0-3.4 6.8"/>',
    "n-trend": '<path d="M4 17l5-5 4 4 7-7"/><path d="M15 9h5v5"/>',
    "n-brief": '<rect x="3.5" y="7" width="17" height="12" rx="2.5"/><path d="M9 7V5.5A1.5 1.5 0 0 1 10.5 4h3A1.5 1.5 0 0 1 15 5.5V7M3.5 12h17"/>',
    "n-code": '<rect x="3.5" y="4.5" width="17" height="15" rx="2.5"/><path d="M9.5 10l-2 2 2 2M14.5 10l2 2-2 2"/>',
    "n-cart": '<path d="M3.5 4.5h2.2l2 10.5h10.3l2-7.5H7"/><circle cx="9" cy="19" r="1.5"/><circle cx="17" cy="19" r="1.5"/>',
    "n-heart": '<path d="M12 20s-7.5-4.6-7.5-10.2A4.3 4.3 0 0 1 12 7a4.3 4.3 0 0 1 7.5 2.8C19.5 15.4 12 20 12 20z"/><path d="M8 12h2l1-2 2 4 1-2h2"/>',
    "n-home": '<path d="M4 11l8-6.5 8 6.5"/><path d="M6 9.5V20h12V9.5M10 20v-5h4v5"/>',
    "n-cap": '<path d="M2.5 9.5L12 5l9.5 4.5L12 14z"/><path d="M6.5 11.5V16c1.5 1.5 3.5 2 5.5 2s4-.5 5.5-2v-4.5M21.5 9.5v5"/>',
    "n-scale": '<path d="M12 4v16M7 20h10M5 7h14"/><path d="M5 7l-2.5 6a2.5 2.5 0 0 0 5 0zM19 7l-2.5 6a2.5 2.5 0 0 0 5 0z"/>',
    "n-dumb": '<path d="M6.5 8v8M17.5 8v8M3.5 10v4M20.5 10v4M6.5 12h11"/>',
    "n-build": '<rect x="5" y="3.5" width="14" height="17" rx="1.5"/><path d="M9 7.5h2M13 7.5h2M9 11h2M13 11h2M9 14.5h2M13 14.5h2M10.5 20.5v-3h3v3"/>',
    "n-hand": '<path d="M12 20s-6-3.6-6-8.2A3.3 3.3 0 0 1 12 10a3.3 3.3 0 0 1 6 1.8C18 16.4 12 20 12 20z"/><path d="M12 6.5V3M8.5 7L7 4.5M15.5 7L17 4.5"/>',
    "n-fork": '<path d="M7 3v7a2 2 0 0 0 4 0V3M9 10v11M16.5 21V3c-2 1-3 3.5-3 7h3"/>',
    "n-video": '<rect x="3.5" y="6" width="12" height="12" rx="2.5"/><path d="M15.5 10.5l5-3v9l-5-3z"/>',
    "n-back": '<path d="M9 7L4.5 11.5 9 16"/><path d="M4.5 11.5H14a5.5 5.5 0 0 1 0 11h-2" transform="translate(0 -3)"/>',
    "n-swap": '<path d="M7 7h12M15 3l4 4-4 4M17 17H5M9 13l-4 4 4 4"/>',
    "n-store": '<path d="M4 9l1.5-4.5h13L20 9"/><path d="M4 9a2.7 2.7 0 0 0 5.3 0 2.7 2.7 0 0 0 5.4 0A2.7 2.7 0 0 0 20 9M5.5 11.5V20h13v-8.5M10 20v-4.5h4V20"/>',
    "n-star": '<path d="M12 4l2.5 5 5.5.8-4 3.9 1 5.5-5-2.6-5 2.6 1-5.5-4-3.9 5.5-.8z"/>',
    "n-news": '<path d="M4 5h13v13a2 2 0 0 0 2 2H6a2 2 0 0 1-2-2z"/><path d="M17 9h3v9a2 2 0 0 1-2 2M7.5 9h6M7.5 12.5h6M7.5 16h3.5"/>',
    "n-smile": '<circle cx="12" cy="12" r="8.5"/><path d="M8.5 14a4.2 4.2 0 0 0 7 0M9 9.5v.4M15 9.5v.4"/>',
    "n-tag": '<path d="M4 5.5A1.5 1.5 0 0 1 5.5 4H12l8 8-7.5 7.5L4 11.5z"/><path d="M8.3 8.3v.1"/>',
    "n-layers": '<path d="M12 4l8.5 4.5L12 13 3.5 8.5z"/><path d="M3.5 12.5L12 17l8.5-4.5M3.5 16.5L12 21l8.5-4.5"/>',
}
SPRITE_ADD = "".join(f'<symbol id="{k}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">{v}</symbol>' for k, v in ICONS.items())


def exists(path: str) -> bool:
    clean = path.split("#")[0].strip("/")
    return bool(clean) and (ROOT / clean / "index.html").exists()


def go(page: str, fallback: str | None) -> str | None:
    """The page if it is built, else the fallback. None hides the link."""
    return page if exists(page) else fallback


def i(name: str) -> str:
    return f'<svg class="i" aria-hidden="true"><use href="#{name}"/></svg>'


CHEV = '<svg class="nav__chev" aria-hidden="true"><use href="#i-chev"/></svg>'
ARROW = '<svg class="i" aria-hidden="true"><use href="#arrow"/></svg>'

# ---------- Platform: the product pages, (name, icon, page, one line) ----------
PLATFORM = [
    ("Campaigns", "n-flag", "/platform/campaigns", "Your whole launch, planned in minutes"),
    ("Email", "n-mail", "/platform/email", "On-brand emails from one prompt"),
    ("Social", "n-social", "/platform/social", "Run every social account in one place"),
    ("Forms and pages", "n-form", "/platform/forms", "Forms that turn visitors into leads"),
]
TIA = ("Claritia AI", "/platform/ai")

# ---------- Solutions: (column, [(name, page, fallback)]) ----------
WHO = [("Marketing teams", "marketing-teams"), ("Founders", "founders"), ("Agencies", "agencies"), ("Content teams", "content-teams"),
       ("Social media teams", "social-teams"), ("Email marketers", "email-marketers"), ("Growth teams", "growth-teams"),
       ("Freelancers and consultants", "freelancers")]
INDUSTRY = [("SaaS", "saas", "saas"), ("Ecommerce", "ecommerce", "ecommerce"), ("Agencies", "agency", "agency"), ("Consulting", "consulting", "consulting"),
            ("Healthcare", "healthcare", "healthcare"), ("Real estate", "real-estate", "real-estate"), ("Education", "education", "education"),
            ("Legal", "legal", "legal"), ("Fitness", "fitness", "fitness"), ("B2B services", "b2b-services", "professional-services"),
            ("Nonprofits", "nonprofits", "nonprofit"), ("Restaurants", "restaurants", "restaurant")]
USES = [("Launch a report or a product", "launch"), ("Follow up every new lead", "lead-follow-up"), ("Plan a week of social posts", "social-week"),
        ("Grow your email list", "grow-your-list"), ("Run a webinar", "webinar"), ("Win back old leads", "win-back"),
        ("Show what marketing brings in", "marketing-results"), ("Move from Mailchimp or HubSpot", "switch")]
SIZE = [("Solo and small business", "small-business"), ("Growing teams", "growing-teams"), ("Enterprise", "enterprise")]
WORKS = [("WordPress", "wordpress", "svg"), ("Webflow", "webflow", "svg"), ("Shopify", "shopify", "svg"), ("HubSpot", "hubspot", "svg"),
         ("Salesforce", "salesforce", "svg"), ("Google Analytics", "google-analytics", "svg")]


# ---------- Templates: forms on the left, emails on the right, each by use case and by industry ----------
FORM_USES = [("Leads and sales", "group/leads"), ("Booking", "group/booking"), ("Orders and payments", "group/money"), ("Events", "group/events"),
             ("Feedback and surveys", "group/feedback"), ("Intake and onboarding", "group/intake"), ("Apply and join", "group/apply"), ("Consent and legal", "group/legal")]
FORM_INDUSTRIES = [("SaaS and software", "saas"), ("Agencies", "agency"), ("Consulting", "consulting"), ("Healthcare", "healthcare"),
                   ("Real estate", "real-estate"), ("Education and training", "education"), ("Fitness", "fitness"), ("Legal", "legal")]
EMAIL_USES = [("Newsletters", "newsletters"), ("Welcome and onboarding", "welcome"), ("Follow-up", "follow-up"), ("Launches and news", "launches"),
              ("Offers", "offers"), ("Orders and payments", "orders"), ("Events", "events"), ("Win-back and seasons", "win-back")]
EMAIL_INDUSTRIES = [("SaaS and software", "saas"), ("Ecommerce", "ecommerce"), ("Agencies", "agency"), ("Healthcare", "healthcare"),
                    ("Real estate", "real-estate"), ("Education and training", "education"), ("Restaurants and food", "food"), ("Nonprofits", "nonprofit")]
# Complete workflows, one for each kind of company and a few more
FLOWS = [("Trial to paid", "trial-to-paid"), ("Contract renewal", "contract-renewal"), ("Audit request", "ads-audit"),
         ("SOC 2 preparation", "soc2-readiness"), ("Quote to first order", "quote-first-order"), ("Trade show leads", "trade-show-leads")]
FLOWS_N = len(json.loads((ROOT / "tools" / "workflows.json").read_text())["workflows"])
EMAILS = len(json.loads((ROOT / "tools" / "emails.json").read_text())["templates"])


# One icon for each kind of thing, the same here and in the galleries' menus (tools/templates.py, tools/emails.py)
TMPL_ICON = {"group/leads": "n-trend", "group/booking": "clock", "group/money": "card", "group/events": "n-cal", "group/feedback": "n-star", "group/intake": "n-users",
             "group/apply": "n-user", "group/legal": "n-file", "saas": "n-code", "agency": "n-brief", "consulting": "n-chat", "healthcare": "n-heart",
             "real-estate": "n-home", "education": "n-cap", "fitness": "n-dumb", "legal": "n-scale", "ecommerce": "n-cart", "food": "n-fork", "nonprofit": "n-hand",
             "newsletters": "n-news", "welcome": "n-smile", "follow-up": "n-back", "launches": "n-rocket", "offers": "n-tag", "orders": "card", "events": "n-cal", "win-back": "n-swap",
             "trial-to-paid": "n-trend", "contract-renewal": "n-cal", "ads-audit": "n-ads", "soc2-readiness": "n-shield", "quote-first-order": "n-tag", "trade-show-leads": "n-flag"}


def templates_panel() -> str:
    def col(head: str, links: list[tuple[str, str]]) -> str:
        return f'<div class="mcol"><b class="mcol__h">{head}</b>' + "".join(f'<a href="{h}">{i(TMPL_ICON[re.sub(r"^/((email|workflow)-)?templates/(industry/)?", "", h)])}{esc(n)}</a>' for n, h in links) + "</div>"

    def half(name: str, icon: str, home: str, line: str, uses, industries) -> str:
        return (f'<div class="tmenu__half"><a class="menu__item" href="{home}"><span class="itile">{i(icon)}</span><span><b>{name}</b><small>{line}</small></span></a>'
                f'<div class="tmenu__cols">{col("By use case", uses)}{col("By industry", industries)}</div></div>')
    forms = half("Forms", "n-form", "/templates", f"See all {kit.FORMS_N:,} form templates", [(n, f"/templates/{h}") for n, h in FORM_USES], [(n, f"/templates/{h}") for n, h in FORM_INDUSTRIES])
    emails = half("Emails", "n-mail", "/email-templates", f"See all {EMAILS} email templates", [(n, f"/email-templates/{h}") for n, h in EMAIL_USES],
                  [(n, f"/email-templates/industry/{h}") for n, h in EMAIL_INDUSTRIES])
    links = "".join(f'<a href="/workflow-templates/{h}">{i(TMPL_ICON[h])}{esc(n)}</a>' for n, h in FLOWS)
    flows = (f'<div class="tmenu__row"><a class="menu__item" href="/workflow-templates"><span class="itile">{i("n-flow")}</span><span><b>Workflows</b><small>See all {FLOWS_N} for B2B teams</small></span></a>'
             f'<div class="mcol tmenu__flows">{links}</div></div>')
    return f'<div class="nav__panel nav__panel--tmpl"><div class="tmenu">{forms}{emails}{flows}</div></div>'


def tmpl_fallback(slug: str) -> str | None:
    return f"/templates/{slug}" if exists(f"/templates/{slug}") else None


def platform_panel() -> str:
    """A plain dropdown: Claritia AI, each product page and the MCP server, one line each."""
    rows = [("Claritia AI", "n-spark", go(TIA[1], "/#demo"), "Your AI marketing teammate")]
    rows += [(n, ic, p, s) for n, ic, p, s in PLATFORM if exists(p)]
    rows.append(("Claude and ChatGPT", "n-plug", go("/platform/mcp", "/#mcp"), "Use Claritia from your AI chat"))
    items = "".join(f'<a class="menu__item" href="{h}"><span class="itile">{i(ic)}</span><span><b>{esc(n)}</b><small>{esc(s)}</small></span></a>' for n, ic, h, s in rows)
    return f'<div class="nav__panel nav__panel--plat2"><div class="menu menu--one">{items}</div></div>'


SOL_ICON = {"marketing-teams": "n-flag", "founders": "n-rocket", "agencies": "n-users", "content-teams": "n-pen", "social-teams": "n-social",
            "email-marketers": "n-mail", "growth-teams": "n-trend", "freelancers": "n-user", "saas": "n-code", "ecommerce": "n-cart",
            "agency": "n-brief", "consulting": "n-chat", "healthcare": "n-heart", "real-estate": "n-home", "education": "n-cap",
            "legal": "n-scale", "fitness": "n-dumb", "b2b-services": "n-build", "nonprofits": "n-hand", "restaurants": "n-fork",
            "launch": "n-rocket", "lead-follow-up": "n-route", "social-week": "n-cal", "grow-your-list": "n-at", "webinar": "n-video",
            "win-back": "n-flow", "marketing-results": "n-chart", "switch": "n-swap", "small-business": "n-store",
            "growing-teams": "n-layers", "enterprise": "n-build"}


def solutions_panel() -> str:
    def a(n: str, h: str, s: str) -> str:
        return f'<a href="{h}">{i(SOL_ICON.get(s, "n-spark"))}{esc(n)}</a>'

    def col(head: str, links: list[tuple[str, str, str]]) -> str:
        return f'<div class="mcol"><b class="mcol__h">{head}</b>' + "".join(a(*l) for l in links) + "</div>"
    who = [(n, go(f"/solutions/{s}", "/#demo"), s) for n, s in WHO]
    ind = [(n, go(f"/solutions/{s}", tmpl_fallback(t)), s) for n, s, t in INDUSTRY]
    use = [(n, go(f"/solutions/{s}", "/#demo"), s) for n, s in USES]
    size = [(n, go(f"/solutions/{s}", "/pricing"), s) for n, s in SIZE]
    works = "".join(f'<a class="mtool" href="/integrations/{s}"><img src="/assets/logos/{s.replace("google-analytics", "googleanalytics")}.{e}" alt="" width="18" height="18">{n}</a>' for n, s, e in WORKS)
    works += f'<a class="mtool" href="{go("/platform/mcp", "/#mcp")}">{i("n-spark")}Claude, ChatGPT and Cursor</a>'
    size_works = (col("Company size", size)[:-6] + f'<b class="mcol__h mcol__h--gap">Works with</b>{works}</div>')
    return f"""<div class="nav__panel nav__panel--sol"><div class="scols">
{col("Who it's for", who)}
<div class="mcol mcol--wide"><b class="mcol__h">Industries</b><div class="mlinks2">{"".join(a(n, h, s) for n, h, s in ind if h)}</div></div>
{col("Use cases", use)}
{size_works}
</div></div>"""


# Every Compare page, in the order of tools/compare.json: the footer lists them all.
COMPARE = [(p["other"], p["slug"]) for g in json.loads((ROOT / "tools/compare.json").read_text()) for p in g["pages"]]


def resources_panel() -> str:
    rows = [("Blog", "n-book", "/blog", "Guides and news"), ("MCP server", "n-plug", go("/platform/mcp", "/#mcp"), "Use Claritia from Claude, ChatGPT or Cursor"),
            ("Templates", "n-grid", "/templates", "Forms, emails and workflows to start from"), ("llms.txt", "n-file", "/llms.txt", "Claritia in plain text for AI tools")]
    if exists("/compare"):
        rows.append(("Compare", "n-vs", "/compare", f"Claritia next to {len(COMPARE)} other tools"))
    items = "".join(f'<a class="menu__item" href="{h}"><span class="itile">{i(ic)}</span><span><b>{n}</b><small>{s}</small></span></a>' for n, ic, h, s in rows)
    return f'<div class="nav__panel nav__panel--res"><div class="menu">{items}</div></div>'


def group(label: str, panel: str) -> str:
    return f"""        <li class="nav__group">
          <button type="button" class="nav__trigger" aria-expanded="false">{label} {CHEV}</button>
          {panel}
        </li>"""


def header(old: str) -> str:
    # The Integrations panel stays as it is today: the last of the wide ones.
    integrations = re.findall(r'<div class="nav__panel nav__panel--mega">.*?</div>\n          </div>', old, re.S)[-1]
    return f"""<header class="site-header">
  <div class="site-header__bar">
    <a class="logo" href="/" aria-label="Claritia home"><svg aria-hidden="true"><use href="#mark"/></svg>Claritia</a>
    <nav class="site-nav" aria-label="Main">
      <ul class="nav">
{group("Platform", platform_panel())}
{group("Solutions", solutions_panel())}
{group("Templates", templates_panel())}
{group("Integrations", integrations)}
{group("Resources", resources_panel())}
        <li><a class="nav__link" href="/pricing">Pricing</a></li>
      </ul>
    </nav>
    <div class="site-actions">
      <a class="site-actions__signin" href="{SIGNIN}">Sign in</a>
      <a class="btn btn--outline site-actions__demo" href="{DEMO}">Book a demo</a>
      <a class="btn btn--primary" href="{SIGNUP}">Start free {ARROW}</a>
      <button type="button" class="menu-btn" aria-expanded="false" aria-label="Open menu">
        <svg class="i-open" viewBox="0 0 20 20" fill="none" aria-hidden="true"><path d="M3 6h14M3 10h14M3 14h14" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/></svg>
        <svg class="i-close" viewBox="0 0 20 20" fill="none" aria-hidden="true"><path d="m5 5 10 10M15 5 5 15" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/></svg>
      </button>
    </div>
  </div>
</header>"""


def sheet() -> str:
    plat = [(n, p) for n, _, p, _ in PLATFORM if exists(p)] + [("Claritia AI", go(TIA[1], "/#demo"))]
    links = "".join(f'<a href="{h}">{esc(n)}</a>' for n, h in plat)
    return f"""<div class="sheet">
  <div class="sheet__body">
    <span class="sheet__label">Platform</span>
    {links}
    <span class="sheet__label">Templates</span>
    <a href="/templates">Form templates</a>
    <a href="/email-templates">Email templates</a>
    <a href="/workflow-templates">Workflow templates</a>
    <span class="sheet__label">More</span>
    <a href="/integrations">Integrations</a>
    <a href="/pricing">Pricing</a>
    <a href="/blog">Blog</a>
    <a href="/compare">Compare</a>
    <a href="{DEMO}">Book a demo</a>
  </div>
  <div class="sheet__foot">
    <a class="btn btn--ghost btn--lg" href="{SIGNIN}">Sign in</a>
    <a class="btn btn--primary btn--lg" href="{SIGNUP}">Start free</a>
  </div>
</div>
"""


def footer() -> str:
    def col(head: str, links: list[tuple[str, str]], more: tuple[str, str] | None = None) -> str:
        items = "".join(f'<li><a href="{h}">{esc(n)}</a></li>' for n, h in links)
        if more:
            items += f'<li><a class="site-footer__more" href="{more[1]}">{more[0]}{ARROW}</a></li>'
        return f'      <div class="site-footer__col"><h2>{head}</h2><ul>{items}</ul></div>'
    plat = [(n, p) for n, _, p, _ in PLATFORM if exists(p)] + [("Claritia AI", go(TIA[1], "#demo"))]
    ix = [("HubSpot", "/integrations/hubspot"), ("Salesforce", "/integrations/salesforce"), ("Shopify", "/integrations/shopify"),
          ("WordPress", "/integrations/wordpress"), ("Webflow", "/integrations/webflow"), ("Google Analytics", "/integrations/google-analytics")]
    res = [("Blog", "/blog"), ("Form templates", "/templates"), ("Email templates", "/email-templates"), ("Workflow templates", "/workflow-templates"), ("MCP server", go("/platform/mcp", "#mcp")),
           ("llms.txt", "/llms.txt"), ("Pricing.md", "/pricing.md"), ("Sign in", SIGNIN)]
    company = [("Pricing", "/pricing"), ("Questions", "#faq"), ("Book a demo", DEMO), ("Privacy", "/privacy"), ("Terms", "/terms")]
    versus = [(f"{name} alternative", f"/compare/{slug}") for name, slug in COMPARE if exists(f"/compare/{slug}")]
    word = "".join(f'<span style="--i:{n}">{ch}</span>' for n, ch in enumerate("Claritia"))
    sales = "mailto:hello@tryclaritia.com?subject=Sales"
    support = "mailto:hello@tryclaritia.com?subject=Support"
    return f"""<footer class="site-footer">
  <div class="site-footer__frame">
    {kit.own_bar()}
    <div class="site-footer__in">
      <div class="site-footer__brand">
        <a class="logo" href="/" aria-label="Claritia home"><svg aria-hidden="true"><use href="#mark"/></svg>Claritia</a>
        <p>Email, social, forms and campaigns, in one workspace</p>
        <div class="site-footer__figure" aria-hidden="true"><div class="rc-fig rc-env rc-env--once" data-fig="envelope"></div></div>
      </div>
{col("Platform", plat)}
{col("Integrations", ix, ("See all 65", "/integrations"))}
{col("Resources", res)}
{col("Compare", versus, ("See all side by side", "/compare"))}
{col("Company", company)}
    </div>
    <div class="site-footer__base">
      <span>&copy; 2026 Perceptric. Claritia is a Perceptric product.</span>
      <div class="site-footer__contact"><span>Contact us:</span><a class="site-footer__pill" href="{sales}">{i("n-mail")}Sales</a><a class="site-footer__pill" href="{support}">{i("n-help")}Support</a></div>
    </div>
    <p class="site-footer__word" aria-hidden="true">{word}</p>
  </div>
</footer>"""


def replace(s: str, start: str, end: str, new: str) -> str:
    a = s.index(start)
    b = s.index(end, a) + len(end)
    return s[:a] + new + s[b:]


def main() -> None:
    index = ROOT / "index.html"
    s = index.read_text()
    old_header = s[s.index('<header class="site-header">'):s.index("</header>") + len("</header>")]
    s = replace(s, '<header class="site-header">', "</header>", header(old_header))
    s = replace(s, '<div class="sheet">', "</div>\n</div>\n", sheet())
    s = replace(s, '<footer class="site-footer">', "</footer>", footer())
    # The menu icons join the site sprite once.
    s = re.sub(r'<symbol id="n-[a-z]+".*?</symbol>', "", s)
    s = s.replace('<symbol id="mark"', SPRITE_ADD + '<symbol id="mark"', 1)
    index.write_text(s)
    print("wrote header, phone menu and footer into index.html")


if __name__ == "__main__":
    main()
