"""The "One workspace" cards on the home page: one card for each core part of Claritia, with one line and one drawn
window. The windows are made of the app's own parts (tools/app_ui.py) and show what it does today, with sample data.
tools/home.py puts them on the page; the products page keeps the longer version (tools/home_workspace.py).
Styles: assets/recook/modules.css."""
from app_ui import TIA_S, ic, tia, tile

pic = lambda n: f'<img class="rc-m-pic" src="/assets/recook/photos/w-{n}.webp" alt="" loading="lazy">'
lg = lambda n: f'<img class="rc-m-lg" src="/assets/logos/{n}.svg" alt="" width="18" height="18" loading="lazy">'
av = lambda n: f'<img class="rc-m-av" src="/assets/demo/{n}.jpg" alt="" width="30" height="30" loading="lazy">'
tag = lambda t, c: f'<span class="au-tag au-tag--{c}">{t}</span>'
# k: when this part arrives, counted from the card's first part
part = lambda k, html, cls: f'<div class="rc-m-k {cls}" style="--k:{k}">{html}</div>'

EMAIL = f'''<div class="rc-m-chat">{part(0, "Announce our January roast. Warm and short.", "rc-m-me")}
{part(2, tia(26, "happy") + "<p>Written in your voice, with a photo from your library.</p>", "rc-m-tia")}</div>
{part(1, f'<p class="rc-m-brand">Northwind Coffee</p>{pic("cappuccino")}<div class="rc-m-sel"><i>Heading</i><h4>The January roast is here</h4></div><p>Orange peel, dark chocolate and a slow roast. We only make it once a year.</p><span class="rc-m-btn">Save me a bag</span>', "rc-m-mail")}'''


def piece(k: int, icon: str, name: str, kind: str, date: str, state: str, tone: str, by: bool = True) -> str:
    return part(k, f'{icon}<span><b>{name}{TIA_S if by else ""}</b><small>{kind}</small></span><em>{date}</em>{tag(state, tone)}', "rc-m-row")


CAMPAIGNS = f'''<div class="rc-m-win"><div class="au-head">{tile("megaphone", "pink", "au-tile--lg")}<span class="au-head__c">Campaigns /</span><b>January roast</b><span class="au-gap"></span>{ic("star")}{ic("dots")}</div>
<p class="rc-m-tabs"><span>{ic("home")}Overview</span><span class="is-on">{ic("layers")}Pieces</span><span>{ic("calendar")}Calendar</span><span>{ic("chart")}Results</span></p>
{piece(0, ic("form"), "Tasting sign-up", "Form", "Jan 11", "Live", "green")}
{piece(1, ic("mail"), "The January roast is here", "Email", "Jan 12", "Scheduled", "blue")}
{piece(2, lg("instagram"), "Orange peel. Dark chocolate.", "Instagram post", "Jan 13", "Ready", "lilac")}
{piece(3, ic("book"), "How we roast in small batches", "Blog post", "Jan 14", "Draft", "gray", False)}</div>'''

FORMS = f'''<div class="rc-m-win rc-m-form">{part(0, "<h4>Save your seat</h4><p>Coffee tasting, Jan 14 at 6 PM</p>", "")}
{part(1, "<small>Name</small><span>Jamie Lee</span>", "rc-m-f")}{part(2, "<small>Email</small><span>jamie@example.com</span>", "rc-m-f")}
{part(3, "Save my seat", "rc-m-btn")}</div>
{part(5, f"{ic('checks')}<span>New lead sent to</span>{lg('hubspot')}{lg('slack')}{lg('googlesheets')}", "rc-m-win rc-m-sent")}'''


def post(k: int, net: str, words: str, when: str) -> str:
    return part(k, f'{lg(net)}<span>{words}</span><em>{when}</em>', "rc-m-post")


SOCIAL = f'''<div class="rc-m-win rc-m-soc">{part(0, pic("cafe-desserts"), "")}
{post(1, "instagram", "Orange peel. Dark chocolate. Friday.", "12:30")}
{post(2, "linkedin", "Nine winters ago we roasted this in a garage.", "09:00")}
{post(3, "x", "The January roast is back. Set an alarm.", "10:15")}</div>'''


def visit(k: int, face: str, name: str, page: str, when: str) -> str:
    return part(k, f'{face}<span><b>{name}</b><small>{page}</small></span><em>{when}</em>', "rc-m-visit")


face = lambda e: f'<i class="rc-m-face">{e}</i>'
VISITORS = f'''<div class="rc-m-win"><div class="au-head"><b>Visitors</b><span class="au-gap"></span><span class="rc-m-live"><i></i>Live</span></div>
{visit(0, av("women-68"), "Ivy Lee " + tag("Form", "green"), "Pricing, Book a tasting", "Now")}
{visit(1, face("🧦"), "Spicy Sock", "Home, Pricing", "1m")}
{visit(2, face("🥔"), "Turbo Potato", "Blog", "4m")}
{visit(3, face("🦦"), "Sleepy Otter", "Home", "12m")}</div>'''

# key, name, the rest of the line, where it goes, its window
MODULES = [
    ("email", "Email", "written and designed in your brand.", "/platform/email/", EMAIL),
    ("campaigns", "Campaigns", "with every piece in one plan.", "/platform/campaigns/", CAMPAIGNS),
    ("forms", "Forms", "that feed your CRM.", "/platform/forms/", FORMS),
    ("social", "Social", "posts for each network.", "/platform/social/", SOCIAL),
    ("visitors", "Visitors", "you can put a name to.", "/products#workspace", VISITORS),
]

SECTION = '''<section class="sp-sec rc-mods" id="workspace" aria-labelledby="all-h"><div class="sp-frame">
<div class="sp-head"><h2 class="sp-h2" id="all-h">One workspace <span class="sp-tone">to rule it all</span></h2></div>
</div><div class="rc-mods__g">''' + "".join(
    f'<a class="rc-mod rc-mod--{key}" href="{href}"><div class="rc-mod__t"><h3>{name} <span>{line}</span></h3><i aria-hidden="true"><svg><use href="#arrow-up"/></svg></i></div>'
    f'<div class="rc-mod__s" aria-hidden="true"><div class="rc-mod__w">{win}</div></div></a>'
    for key, name, line, href, win in MODULES) + "</div></section>\n"
