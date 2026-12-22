"""Builds the "recook" demo of the home page (sample/recook/) from the live index.html, so the product screens, prices,
questions, header and footer stay the real ones. Run: python3 tools/recook.py. Nothing live is changed."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
V = 1
h = (ROOT / "index.html").read_text()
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


# ---------- Head ----------
swap("<title>Claritia: The Agentic Marketing Platform</title>", "<title>Claritia homepage recook</title>\n<meta name=\"claude:search\" content=\"A working demo of a new Claritia home page: a marketing platform's landing page with smiling people, moving line drawings, a tabbed product demo, photo cards, pricing and questions. White and green, with a slanted moving calendar behind the headline.\">")
h = re.sub(r'<link rel="canonical".*?>\n', '<meta name="robots" content="noindex">\n', h)
h = re.sub(r'<script defer src="https://app\.tryclaritia\.com/f/embed\.js".*?</script>\n', "", h)
swap("</head>", f'<link rel="stylesheet" href="/assets/recook/recook.css?v={V}">\n</head>')
swap("</body>", f'<script src="/assets/recook/recook.js?v={V}" defer></script>\n</body>')

# ---------- Hero ----------
floor = '<div class="rc-floor" aria-hidden="true"><div><div class="rc-floor__t">' + "".join(
    f'<i class="{c}" style="--x:{x};--y:{y + 12 * k}"></i>'
    for k in (0, 1)
    for x, y, c in [(1, 1, "a"), (4, 0, "b"), (6, 3, "a"), (11, 1, "b"), (14, 2, "a"), (2, 5, "b"), (9, 5, "a"), (12, 7, "b"), (15, 6, "a"), (0, 8, "a"), (5, 9, "b"), (7, 7, "a"), (10, 10, "b"), (13, 11, "a"), (3, 11, "a"), (8, 2, "b")]
) + "</div></div></div>"
sides = f'''<div class="rc-people">
<div class="rc-side rc-side--l"><div class="rc-ph">{photo("heroL", "A woman with a big smile", True)}<span class="rc-note"><span class="rc-note__i">{icon("sp-check")}</span><span><b>Campaign ready</b><small>6 drafts to review</small></span></span></div>{fig("mailbox")}</div>
<div class="rc-side rc-side--r"><div class="rc-ph">{photo("heroR", "A woman smiling over her shoulder at her desk", True)}<span class="rc-note"><span class="rc-note__l">{logo("linkedin.svg")}{logo("instagram.svg")}{logo("x.svg")}</span><span><b>3 posts planned</b><small>Tue, Wed and Thu</small></span></span></div>{fig("planner")}</div>
</div>'''
swap('<section class="sp-hero" aria-labelledby="hero-h">\n<div class="sp-frame">', f'<section class="sp-hero" aria-labelledby="hero-h">\n{floor}\n<div class="sp-frame">\n{sides}')
swap("|Market-leading|", "|")
swap("|Email Marketers|", "|Email Teams|")
swap('<p class="sp-lead">One platform for all Email, Social, Forms and Campaigns.</p>', '<p class="sp-lead">Tell Claritia what you\'re launching. It plans the campaign and writes the emails, the posts and the form, so you can review them all in one place.</p>')
swap('<div class="sp-dtabs" role="group" aria-label="What Claritia does">', '<div class="sp-dtabs" role="group" aria-label="What Claritia does"><button type="button" class="rc-pause" aria-pressed="false" aria-label="Pause motion" title="Pause motion"><svg viewBox="0 0 24 24" aria-hidden="true"><path class="rc-pause__a" d="M9 6v12M15 6v12"/><path class="rc-pause__b" d="M8.5 5.8v12.4L18.5 12z"/></svg></button>')

# ---------- What it works with ----------
names = [("linkedin.svg", "LinkedIn"), ("instagram.svg", "Instagram"), ("gmail.svg", "Gmail"), ("hubspot.svg", "HubSpot"), ("salesforce.svg", "Salesforce"), ("slack.svg", "Slack"), ("claude.svg", "Claude"), ("openai.svg", "ChatGPT"), ("shopify.svg", "Shopify"), ("wordpress.svg", "WordPress"), ("webflow.svg", "Webflow"), ("facebook.svg", "Facebook")]
row = lambda hide: "".join(f'<span{" aria-hidden=true" if hide else ""}><img src="/assets/logos/{f}" alt="" width="26" height="26">{n}</span>' for f, n in names)
strip = f'<section class="rc-strip" aria-label="Tools Claritia works with"><p>Works with the tools you already have open</p><div class="rc-mq"><div>{row(False)}{row(True)}</div></div></section>\n'

# ---------- Who it's for ----------
WHO = [
    ("founders", "A smiling woman in a dark jacket", "sp-bolt", "Founders", "You're the whole marketing team for now. Describe a launch, and you'll have a first plan to react to.", "/solutions/founders/", "Launch plan, ready to edit"),
    ("teams", "Four people talking around a low table", "sp-users", "Marketing teams", "Everyone sees the same calendar, so nobody has to ask what goes out on Thursday.", "/solutions/marketing-teams/", "One calendar for everyone"),
    ("agency", "A woman presenting while her team claps", "sp-flag", "Agencies", "Each client keeps its own voice, colors and results, so work never sounds like someone else's.", "/solutions/agencies/", "A brand for every client"),
    ("shop", "A smiling shop owner in a blue apron", "sp-form", "Small businesses", "Put a form on your site and the follow-up emails go out by themselves while you're busy with customers.", "/solutions/small-business/", "Follow-up sent for you"),
    ("social", "Three women laughing as they walk down a street", "sp-social", "Social teams", "Start with one idea and turn it into a week of posts, each written for the place it's going.", "/solutions/social-teams/", "One idea, a week of posts"),
    ("consult", "A woman explaining a plan at a whiteboard", "sp-chart", "Consultants", "Share what you know, collect the people who want more, and see which piece brought them in.", "/solutions/consulting/", "See where leads came from"),
]
who = '<section class="sp-sec rc-who" aria-labelledby="who-h"><div class="sp-frame"><div class="sp-head"><h2 class="sp-h2" id="who-h">Made for people <span class="sp-tone">with a lot to launch</span></h2><p class="sp-lead">Whether marketing is your whole job or the thing you do after dinner, you\'ll find a way in here.</p></div><div class="rc-cards">' + "".join(
    f'<a class="rc-card" href="{u}"><span class="rc-card__p">{photo(p, a)}<span class="rc-card__n">{icon("sp-check")}{note}</span></span><h3><span class="rc-tile">{icon(ic)}</span>{n}</h3><p>{t}</p><span class="rc-card__go">How it helps {n.lower()}{icon("sp-arrow")}</span></a>'
    for p, a, ic, n, t, u, note in WHO) + "</div></div></section>\n"
swap(section("diff-h"), strip + who + section("diff-h"))

# ---------- Connect your agent: the plug beside the heading; a drawing under each step ----------
swap('<section class="sp-sec sp-agents" id="mcp" aria-labelledby="mcp-h">\n<div class="sp-frame">', f'<section class="sp-sec sp-agents" id="mcp" aria-labelledby="mcp-h">\n<div class="sp-frame rc-agents">{fig("plug")}')
steps = iter(["fan", "launch", "planner", "clipboard", "mailbox", "bars"])
h = re.sub(r'<div class="sp-shot">(?=<div class="sp-win">)', lambda m: f'<div class="sp-shot">{fig(next(steps), "rc-fig--step")}', h)

# ---------- The green band ----------
band = f'''<section class="rc-bandwrap" aria-labelledby="band-h"><div class="rc-band">
<div class="rc-band__t"><h2 id="band-h">No marketing team yet? Start with one sentence.</h2>
<p>Type what you're launching the way you'd tell a friend. Claritia turns it into a plan, and nothing goes out until you say so.</p>
<a class="rc-ask" href="https://app.tryclaritia.com/signup"><span class="rc-ask__t" data-asks="Launch our spring menu to past customers|Turn my report into a week of LinkedIn posts|Follow up with everyone who asked for a quote|Fill 40 seats for our March webinar">Launch our spring menu to past customers</span><span class="rc-ask__b">Try it free{icon("sp-arrow")}</span></a></div>
{fig("megaphone", "rc-fig--green")}
<div class="rc-band__p">{photo("band", "Four friends laughing together outside")}</div>
</div></section>
'''
stack = section("stack-h")
bento = section("all-h")
swap(stack, "")
swap(bento, band + bento + stack)

# ---------- Blog covers, questions with a face, the last screen ----------
h = re.sub(r'<a class="sp-post" href="(/blog/[^"]+/)">', r'<a class="sp-post" href="\1"><img class="rc-cover" src="\1cover.png" alt="" loading="lazy" width="1200" height="630">', h)
swap('<div><h2 class="sp-h2" id="faq-h">Still have questions?</h2>', f'<div class="rc-faq"><div class="rc-faq__p">{photo("faq", "A woman in a green sweater smiling at her laptop")}</div><h2 class="sp-h2" id="faq-h">Still have questions?</h2>')
swap('<div class="sp-frame"><div class="sp-end">', f'<div class="sp-frame"><div class="sp-end"><div class="rc-end rc-end--l">{photo("endL", "A woman in glasses laughing")}</div><div class="rc-end rc-end--r">{photo("endR", "A man in glasses with a wide smile")}</div>')
swap('Try Claritia <span class="sp-tone">for free.</span>', 'Your next launch <span class="sp-tone">could start today</span>')
swap("&copy; 2026 Perceptric. Claritia is a Perceptric product.", "&copy; 2026 Perceptric. Claritia is a Perceptric product. Photos from Burst, Nappy and StockSnap; the people in them aren't Claritia customers.")

out = ROOT / "sample/recook/index.html"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(h)
print("wrote", out.relative_to(ROOT), len(h))
