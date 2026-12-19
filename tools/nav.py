"""The site header (Platform, Solutions, Templates, Integrations and Resources menus), the phone menu and the footer.
They are written into index.html, and tools/shell.py copies them from there into every other page. Run this first,
then every page generator (see AGENTS.md).

Each menu link names the page it is meant for. Until that page exists, the link goes to the closest page that does
(a part of the home page, a template group, an integration), so no link leads to a missing page. As pages from
docs/nav-plan.md are built, the links move to them on the next run."""
import html, pathlib, re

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

# ---------- Platform: (column, [(name, icon, page, fallback)]) ----------
PLATFORM = [
    ("Campaigns", [
        ("Campaign planner", "n-flag", "/platform/campaigns", "/#campaigns"),
        ("Content calendar", "n-cal", "/platform/calendar", "/#campaigns"),
        ("Brand voice", "n-pen", "/platform/brand-voice", "/#brand"),
        ("Approvals", "n-check", "/platform/approvals", "/#campaigns"),
        ("Results and Google Analytics", "n-chart", "/platform/results", "/#results"),
    ]),
    ("Email", [
        ("Email workflows", "n-flow", "/platform/email-workflows", "/#workflows"),
        ("A/B tests", "n-ab", "/platform/ab-tests", "/#workflows"),
        ("Link tracking", "n-link", "/platform/link-tracking", "/#workflows"),
        ("List cleaning", "n-clean", "/platform/list-cleaning", "/#workflows"),
        ("Sending domain", "n-shield", "/platform/sending-domain", "/#workflows"),
    ]),
    ("Social", [
        ("Post writer", "n-pen", "/platform/post-writer", "/#social"),
        ("Social calendar", "n-cal", "/platform/social-calendar", "/#social"),
        ("Social inbox", "n-chat", "/platform/social-inbox", "/#social"),
        ("Social analytics", "n-chart", "/platform/social-analytics", "/#social"),
    ]),
    ("Forms and pages", [
        ("Forms", "n-form", "/platform/forms", "/products/forms"),
        ("Landing pages", "n-page", "/platform/landing-pages", "/#forms"),
        ("Send leads to your CRM", "n-route", "/platform/crm-sync", "/#forms"),
        ("Audiences", "n-users", "/platform/audiences", "/#forms"),
        ("Form templates", "n-grid", "/templates", "/templates"),
    ]),
]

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


def tmpl_fallback(slug: str) -> str | None:
    return f"/templates/{slug}" if exists(f"/templates/{slug}") else None


def platform_panel() -> str:
    cols = []
    for head, items in PLATFORM:
        rows = "".join(f'<a class="pitem" href="{go(p, f)}"><span class="ptile">{i(ic)}</span>{esc(n)}</a>' for n, ic, p, f in items if go(p, f))
        cols.append(f'<div class="pcol"><b class="mcol__h">{head}</b>{rows}</div>')
    tia = go("/platform/tia", "/#demo")
    mcp = go("/platform/mcp", "/#mcp")
    card = f"""<div class="pcol pcol--tia"><b class="mcol__h">Tia</b>
<a class="pitem" href="{tia}"><span class="ptile">{i("n-spark")}</span>Tia, the AI agent</a>
<a class="pitem" href="{mcp}"><span class="ptile">{i("n-plug")}</span>MCP server</a>
<a class="tia-card" href="{tia}"><span class="tia-card__mark">{i("n-spark")}</span><b>Meet Tia</b><span>The AI agent in Claritia. It plans campaigns, email workflows and posts, and waits for your approval.</span><em>See what Tia does{ARROW}</em></a></div>"""
    return f'<div class="nav__panel nav__panel--plat"><div class="pcols">{"".join(cols)}{card}</div></div>'


def solutions_panel() -> str:
    def col(head: str, links: list[tuple[str, str]]) -> str:
        return f'<div class="mcol"><b class="mcol__h">{head}</b>' + "".join(f'<a href="{h}">{esc(n)}</a>' for n, h in links) + "</div>"
    who = [(n, go(f"/solutions/{s}", "/#demo")) for n, s in WHO]
    ind = [(n, go(f"/solutions/{s}", tmpl_fallback(t))) for n, s, t in INDUSTRY]
    use = [(n, go(f"/solutions/{s}", "/#demo")) for n, s in USES]
    size = [(n, go(f"/solutions/{s}", "/pricing")) for n, s in SIZE]
    works = "".join(f'<a class="mtool" href="/integrations/{s}"><img src="/assets/logos/{s.replace("google-analytics", "googleanalytics")}.{e}" alt="" width="18" height="18">{n}</a>' for n, s, e in WORKS)
    works += f'<a class="mtool" href="{go("/platform/mcp", "/#mcp")}">{i("n-spark")}Claude, ChatGPT and Cursor</a>'
    size_works = (col("Company size", size)[:-6] + f'<b class="mcol__h mcol__h--gap">Works with</b>{works}</div>')
    return f"""<div class="nav__panel nav__panel--sol"><div class="scols">
{col("Who it's for", who)}
<div class="mcol mcol--wide"><b class="mcol__h">Industries</b><div class="mlinks2">{"".join(f'<a href="{h}">{esc(n)}</a>' for n, h in ind if h)}</div></div>
{col("Use cases", use)}
{size_works}
</div></div>"""


def resources_panel() -> str:
    rows = [("Blog", "n-book", "/blog", "Guides and news"), ("MCP server", "n-plug", go("/platform/mcp", "/#mcp"), "Use Claritia from Claude, ChatGPT or Cursor"),
            ("Form templates", "n-grid", "/templates", "840 forms to start from"), ("llms.txt", "n-file", "/llms.txt", "Claritia in plain text for AI tools")]
    for name, slug in [("Claritia vs Mailchimp", "mailchimp"), ("Claritia vs HubSpot", "hubspot"), ("Claritia vs Buffer", "buffer"), ("Claritia vs Typeform", "typeform")]:
        if exists(f"/compare/{slug}"):
            rows.append((name, "n-vs", f"/compare/{slug}", "How they differ"))
    items = "".join(f'<a class="menu__item" href="{h}"><span class="itile">{i(ic)}</span><span><b>{n}</b><small>{s}</small></span></a>' for n, ic, h, s in rows)
    return f'<div class="nav__panel nav__panel--res"><div class="menu">{items}</div></div>'


def group(label: str, panel: str) -> str:
    return f"""        <li class="nav__group">
          <button type="button" class="nav__trigger" aria-expanded="false">{label} {CHEV}</button>
          {panel}
        </li>"""


def header(old: str) -> str:
    # The Templates and Integrations panels stay as they are today.
    panels = re.findall(r'<div class="nav__panel nav__panel--mega">.*?</div>\n          </div>', old, re.S)
    templates, integrations = panels[0], panels[1]
    return f"""<header class="site-header">
  <div class="site-header__bar">
    <a class="logo" href="/" aria-label="Claritia home"><svg aria-hidden="true"><use href="#mark"/></svg>Claritia</a>
    <nav class="site-nav" aria-label="Main">
      <ul class="nav">
{group("Platform", platform_panel())}
{group("Solutions", solutions_panel())}
{group("Templates", templates)}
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
    plat = [(n, go(p, f)) for _, items in PLATFORM for n, _, p, f in items[:1]] + [("Tia, the AI agent", go("/platform/tia", "/#demo"))]
    links = "".join(f'<a href="{h}">{esc(n)}</a>' for n, h in plat)
    return f"""<div class="sheet">
  <div class="sheet__body">
    <span class="sheet__label">Platform</span>
    {links}
    <span class="sheet__label">More</span>
    <a href="/templates">Templates</a>
    <a href="/integrations">Integrations</a>
    <a href="/pricing">Pricing</a>
    <a href="/blog">Blog</a>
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
    plat = [(n, go(p, f)) for n, p, f in [
        ("Campaign planner", "/platform/campaigns", "#campaigns"), ("Brand voice", "/platform/brand-voice", "#brand"),
        ("Email workflows", "/platform/email-workflows", "#workflows"), ("A/B tests", "/platform/ab-tests", "#workflows"),
        ("Post writer", "/platform/post-writer", "#social"), ("Social inbox", "/platform/social-inbox", "#social"),
        ("Forms", "/platform/forms", "/products/forms"), ("Landing pages", "/platform/landing-pages", "#forms"),
        ("Tia, the AI agent", "/platform/tia", "#demo")]]
    ix = [("HubSpot", "/integrations/hubspot"), ("Salesforce", "/integrations/salesforce"), ("Shopify", "/integrations/shopify"),
          ("WordPress", "/integrations/wordpress"), ("Webflow", "/integrations/webflow"), ("Google Analytics", "/integrations/google-analytics")]
    res = [("Blog", "/blog"), ("Form templates", "/templates"), ("MCP server", go("/platform/mcp", "#mcp")),
           ("llms.txt", "/llms.txt"), ("Pricing.md", "/pricing.md"), ("Sign in", SIGNIN)]
    company = [("Pricing", "/pricing"), ("Questions", "#faq"), ("Book a demo", DEMO), ("Privacy", "/privacy"), ("Terms", "/terms")]
    sales = "mailto:hello@tryclaritia.com?subject=Sales"
    support = "mailto:hello@tryclaritia.com?subject=Support"
    return f"""<footer class="site-footer">
  <div class="site-footer__frame">
    <div class="site-footer__in">
      <div class="site-footer__brand">
        <a class="logo" href="/" aria-label="Claritia home"><svg aria-hidden="true"><use href="#mark"/></svg>Claritia</a>
        <p>Email, social, forms and campaigns, planned by Tia</p>
      </div>
{col("Platform", plat)}
{col("Integrations", ix, ("See all 65", "/integrations"))}
{col("Resources", res)}
{col("Company", company)}
    </div>
    <div class="site-footer__base">
      <span>&copy; 2026 Perceptric. Claritia is a Perceptric product.</span>
      <div class="site-footer__contact"><span>Contact us:</span><a class="site-footer__pill" href="{sales}">{i("n-mail")}Sales</a><a class="site-footer__pill" href="{support}">{i("n-help")}Support</a></div>
    </div>
    <p class="site-footer__word" aria-hidden="true">Claritia</p>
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
