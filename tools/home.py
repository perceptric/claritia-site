"""The second half of the home page build: takes the page tools/sample.py puts together and adds the people, the moving
drawings, Before and after, the "One workspace" cards (tools/home_modules.py) and the closing envelope. Its styles and
scripts are in assets/recook/. Used by tools/sample.py; there is nothing to run here."""
import re

import solution_art

from home_modules import SECTION as WORKSPACE
from shell import RC_V as V

HOME_V = 17  # assets/recook/recook.css, which only the home page loads: raise it when that file changes

h = ""
icon = lambda n: f'<svg class="i" aria-hidden="true"><use href="#{n}"/></svg>'
photo = lambda n, alt, eager=False: f'<img src="/assets/recook/photos/{n}.webp" alt="{alt}" loading="{"eager" if eager else "lazy"}">'
fig = lambda n, cls="": f'<div class="rc-fig {cls}" data-fig="{n}" aria-hidden="true"></div>'
logo = lambda n: f'<img src="/assets/logos/{n}" alt="" width="18" height="18">'


def swap(old, new, count=1):
    global h
    assert h.count(old) >= 1, f"not found: {old[:80]}"
    h = h.replace(old, new, count)


def section(label):
    """The whole <section> whose heading id is `label`."""
    m = re.search(rf'<section[^>]*aria-labelledby="{label}".*?</section>\n?', h, re.S)
    assert m, label
    return m.group(0)


def build(page: str) -> str:
    """The finished home page from the one tools/sample.py put together."""
    global h
    h = page
    steps()
    return h


def steps() -> None:
    global h
    # ---------- Head ----------
    swap("</head>", f'<link rel="stylesheet" href="/assets/recook/recook.css?v={HOME_V}">\n<link rel="stylesheet" href="/assets/recook/workspace.css?v={V}">\n{solution_art.CSS}</head>')
    swap("</body>", f'<script src="/assets/recook/recook.js?v={V}" defer></script>\n</body>')

    # ---------- Hero ----------
    floor = '<div class="rc-floor" aria-hidden="true"><div><div class="rc-floor__t">' + "".join(
        f'<i style="--x:{x};--y:{y + 12 * k}"></i>'
        for k in (0, 1)
        for x, y in [(3, 1), (13, 2), (5, 6), (11, 8), (2, 10)]
    ) + "</div></div></div>"
    sides = f'''<div class="rc-people">
<div class="rc-side rc-side--l"><div class="rc-ph">{photo("heroL", "A woman with a big smile", True)}<span class="rc-note"><span class="rc-note__i">{icon("sp-check")}</span><span><b>Campaign ready</b><small>6 drafts to review</small></span></span></div></div>
<div class="rc-side rc-side--r"><div class="rc-ph">{photo("heroR", "A woman smiling over her shoulder at her desk", True)}<span class="rc-note"><span class="rc-note__l">{logo("linkedin.svg")}{logo("instagram.svg")}{logo("x.svg")}</span><span><b>3 posts planned</b><small>Tue, Wed and Thu</small></span></span></div></div>
</div>'''
    swap('<section class="sp-hero" aria-labelledby="hero-h">\n<div class="sp-frame">', f'<section class="sp-hero" aria-labelledby="hero-h">\n{floor}\n<div class="sp-frame">\n{sides}')
    swap("|Market-leading|", "|")
    swap("|Email Marketers|", "|Email Teams|")
    swap('<p class="sp-lead">One platform for all Email, Social, Forms and Campaigns.</p>', '<p class="sp-lead">Tell Claritia what you\'re launching. It plans the campaign and writes the emails, the posts and the form, so you can review them all in one place.</p>')

    # ---------- Who it's for ----------
    WHO = [
        ("founders", "A smiling woman in a dark jacket", "Founders", "You're the whole marketing team for now. Describe a launch, and you'll have a first plan to react to.", "/solutions/founders/"),
        ("teams", "Four people talking around a low table", "Marketing teams", "Everyone sees the same calendar, so nobody has to ask what goes out on Thursday.", "/solutions/marketing-teams/"),
        ("agency", "A woman presenting while her team claps", "Agencies", "Each client keeps its own voice, colors and results, so work never sounds like someone else's.", "/solutions/agencies/"),
        ("shop", "A smiling shop owner in a blue apron", "Small businesses", "Put a form on your site and the follow-up emails go out by themselves while you're busy with customers.", "/solutions/small-business/"),
        ("social", "Three women laughing as they walk down a street", "Social teams", "Start with one idea and turn it into a week of posts, each written for the place it's going.", "/solutions/social-teams/"),
        ("consult", "A woman explaining a plan at a whiteboard", "Consultants", "Share what you know, collect the people who want more, and see which piece brought them in.", "/solutions/consulting/"),
    ]
    who = '<section class="sp-sec rc-who" aria-labelledby="who-h"><div class="sp-frame"><div class="sp-head"><h2 class="sp-h2" id="who-h">Made for people <span class="sp-tone">with a lot to launch</span></h2><p class="sp-lead">Whether marketing is your whole job or the thing you do after dinner, you\'ll find a way in here.</p></div><div class="rc-cards">' + "".join(
        f'<a class="rc-card" href="{u}"><span class="rc-card__p">{photo(p, a)}</span><h3>{n}</h3><p>{t}</p><span class="rc-card__go">How it helps {n.lower()}{icon("sp-arrow")}</span></a>'
        for p, a, n, t, u in WHO) + "</div></div></section>\n"
    price = section("price-h")
    swap(price, who + price)

    # ---------- Connect your agent: the plug beside the heading; each step is one animated scene ----------
    swap('<section class="sp-sec sp-agents" id="mcp" aria-labelledby="mcp-h">\n<div class="sp-frame">', f'<section class="sp-sec sp-agents" id="mcp" aria-labelledby="mcp-h">\n<div class="sp-frame rc-agents">{fig("plug")}')
    # The animated scenes stand where the small icons were; the product windows beside them stay as they are.
    scenes = iter(["learn", "plan", "attract", "collect", "nurture", "measure"])
    h, count = re.subn(r'<span class="sp-step__ic">.*?</span>', lambda _: f'<span class="rc-ico">{fig(next(scenes))}</span>', h, flags=re.S)
    assert count == 6, count

    # ---------- Before and after, side by side ----------
    # Every tool has two lines, one each way, with its arrow at the end it runs to. The lines are drawn from where they
    # start, so the moving signals (assets/sample.js) run the right way; the way out comes first, then the way back.
    def wires(on: bool) -> str:
        out, back, tips = "", "", ""
        for k in range(4):
            y, z = 22 + 44 * k, 88 + (k - 1.5) * 26  # at the tool, at Claritia
            out += f'<path d="M0 {z - 5} C60 {z - 5} 60 {y - 5} 120 {y - 5}"/>'
            back += f'<path class="is-back" d="M120 {y + 5} C60 {y + 5} 60 {z + 5} 0 {z + 5}"/>'
            tips += f'<i class="rc-tip" style="top:{y - 5}px"></i><i class="rc-tip rc-tip--back" style="top:{z + 5}px"></i>'
        return f'<div class="rc-two" aria-hidden="true"><svg class="sp-wires sp-wires--{6 if on else 3}" viewBox="0 0 120 176" preserveAspectRatio="none">{out}{back}</svg>{tips if on else ""}</div>'

    way = lambda back, words: f'<li{" class=is-back" if back else ""}><svg viewBox="0 0 28 10" aria-hidden="true"><path d="M1 5H26M22 1l4 4-4 4"/></svg>{words}</li>'
    to = lambda items: '<div class="sp-tos">' + "".join(f'<span class="sp-to"><img class="sp-lg" src="/assets/logos/{f}" alt="" width="18" height="18" loading="lazy"> {n}</span>' for f, n in items) + "</div>"
    AIS = [("claude.svg", "Claude"), ("openai.svg", "ChatGPT"), ("slack.svg", "Slack"), ("salesforce.svg", "Salesforce")]
    swap(section("diff-h"), f'''<section class="sp-sec rc-ba" aria-labelledby="diff-h"><div class="sp-frame">
<div class="sp-head"><h2 class="sp-h2" id="diff-h">The truly Agentic Marketing <span class="sp-tone">platform for your team</span></h2></div>
<div class="sp-diff">
<div class="sp-diffbox sp-diffbox--old"><p class="rc-ba__l">Before</p><h3>Your data sits in five places</h3>
<div class="sp-diffrow"><div class="rc-five">{"".join(f"<span>{icon(i)}{n}</span>" for i, n in [("sp-mail", "Email"), ("sp-social", "Social"), ("sp-form", "Forms"), ("sp-flag", "Campaigns"), ("sp-chart", "Results")])}</div>{wires(False)}<span class="sp-block" aria-hidden="true">{icon("sp-x")}</span>{to(AIS)}</div><ul class="rc-ways">{way(0, "You copy the results out")}{way(1, "You paste the answers back in")}</ul></div>
<div class="sp-diffbox"><p class="rc-ba__l rc-ba__l--on">After</p><h3>One place your AI can read and work in</h3>
<div class="sp-diffrow"><div class="rc-one"><svg aria-hidden="true"><use href="#mark"/></svg><b>Claritia</b></div>{wires(True)}{to(AIS)}</div><ul class="rc-ways">{way(0, "Results, answers and new leads go out")}{way(1, "Drafts, forms and contacts come back")}</ul></div>
</div></div></section>
''')

    # ---------- One workspace comes first, then "Connect" ----------
    swap(section("all-h"), "")
    swap("Run it in Claritia, or connect", "Connect")
    mcp = section("mcp-h")
    swap(mcp, WORKSPACE + mcp)

    # ---------- The green band ----------
    band = f'''<section class="rc-bandwrap" aria-labelledby="band-h"><div class="rc-band">
<div class="rc-band__t"><h2 id="band-h">No marketing team yet? Start with one sentence.</h2>
<p>Type what you're launching the way you'd tell a friend. Claritia turns it into a plan, and nothing goes out until you say so.</p>
<a class="rc-ask" href="https://app.tryclaritia.com/signup"><span class="rc-ask__t" data-asks="Launch our spring menu to past customers|Turn my report into a week of LinkedIn posts|Follow up with everyone who asked for a quote|Fill 40 seats for our March webinar">Launch our spring menu to past customers</span><span class="rc-ask__b">Try it free{icon("sp-arrow")}</span></a></div>
<div class="rc-band__p">{photo("band", "Four friends laughing together outside")}</div>
</div></section>
'''
    stack = section("stack-h")
    swap(stack, "")
    mcp = section("mcp-h")
    swap(mcp, mcp + band + stack)


    # ---------- Blog covers ----------
    h = re.sub(r'<a class="sp-post" href="(/blog/[^"]+/)">', r'<a class="sp-post" href="\1"><img class="rc-cover" src="\1cover.png" alt="" loading="lazy" width="1200" height="630">', h)
    swap('<body class="home sp-page">', '<body class="home sp-page rc">')
