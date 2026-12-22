"""Builds the "recook" demo of the home page (sample/recook/) from the live index.html, so the product screens, prices,
questions, header and footer stay the real ones. Run: python3 tools/recook.py. Nothing live is changed."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
V = 3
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
swap('<div class="sp-dtabs" role="group" aria-label="What Claritia does">', '<div class="sp-dtabs" role="group" aria-label="What Claritia does"><button type="button" class="rc-pause" aria-pressed="false" aria-label="Pause motion" title="Pause motion"><svg viewBox="0 0 24 24" aria-hidden="true"><path class="rc-pause__a" d="M9 6v12M15 6v12"/><path class="rc-pause__b" d="M8.5 5.8v12.4L18.5 12z"/></svg></button>')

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
wires = lambda n: f'<svg class="sp-wires sp-wires--{6 if n == 4 else 3}" viewBox="0 0 120 {n * 44}" preserveAspectRatio="none" aria-hidden="true">' + "".join(f'<path d="M0 {n * 22} C60 {n * 22} 60 {22 + 44 * k} 120 {22 + 44 * k}"/>' for k in range(n)) + "</svg>"
to = lambda items: '<div class="sp-tos">' + "".join(f'<span class="sp-to"><img class="sp-lg" src="/assets/logos/{f}" alt="" width="18" height="18" loading="lazy"> {n}</span>' for f, n in items) + "</div>"
AIS = [("claude.svg", "Claude"), ("openai.svg", "ChatGPT"), ("slack.svg", "Slack"), ("hubspot.svg", "HubSpot")]
swap(section("diff-h"), f'''<section class="sp-sec rc-ba" aria-labelledby="diff-h"><div class="sp-frame">
<div class="sp-head"><h2 class="sp-h2" id="diff-h">Five tools <span class="sp-tone">become one</span></h2></div>
<div class="sp-diff">
<div class="sp-diffbox sp-diffbox--old"><p class="rc-ba__l">Before</p><h3>Your data sits in five places</h3>
<div class="sp-diffrow"><div class="rc-five">{"".join(f"<span>{icon(i)}{n}</span>" for i, n in [("sp-mail", "Email"), ("sp-social", "Social"), ("sp-form", "Forms"), ("sp-flag", "Campaigns"), ("sp-chart", "Results")])}</div>{wires(4).replace("wires--6", "wires--3")}<span class="sp-block" aria-hidden="true">{icon("sp-x")}</span>{to(AIS)}</div></div>
<div class="sp-diffbox"><p class="rc-ba__l rc-ba__l--on">After</p><h3>One place your AI can read</h3>
<div class="sp-diffrow"><div class="rc-one"><svg aria-hidden="true"><use href="#mark"/></svg><b>Claritia</b></div>{wires(4)}{to(AIS)}</div></div>
</div></div></section>
''')

# ---------- The green band ----------
band = f'''<section class="rc-bandwrap" aria-labelledby="band-h"><div class="rc-band">
<div class="rc-band__t"><h2 id="band-h">No marketing team yet? Start with one sentence.</h2>
<p>Type what you're launching the way you'd tell a friend. Claritia turns it into a plan, and nothing goes out until you say so.</p>
<a class="rc-ask" href="https://app.tryclaritia.com/signup"><span class="rc-ask__t" data-asks="Launch our spring menu to past customers|Turn my report into a week of LinkedIn posts|Follow up with everyone who asked for a quote|Fill 40 seats for our March webinar">Launch our spring menu to past customers</span><span class="rc-ask__b">Try it free{icon("sp-arrow")}</span></a></div>
<div class="rc-band__p">{photo("band", "Four friends laughing together outside")}</div>
</div></section>
'''
stack = section("stack-h")
bento = section("all-h")
swap(stack, "")
swap(bento, band + bento + stack)


def drop(label, start, names):
    """Takes whole blocks out of one section: every block opens with `start`, and goes if it holds one of `names`."""
    old = section(label)
    head, *blocks = re.split(f"(?={re.escape(start)})", old)
    last, tail = re.match(r"(.*?</p>\s*</div>|.*?</a>)(.*)", blocks[-1], re.S).groups()
    blocks[-1] = last
    kept = [b for b in blocks if not any(n in b for n in names)]
    assert len(blocks) - len(kept) == len(names), (label, len(blocks), len(kept))
    swap(old, head + "".join(kept) + tail)


# Fewer cards: the six steps already show forms and brand
drop("all-h", '<div class="sp-box', ["Your whole team <", "Forms on <", "Everything <"])

# ---------- Blog covers, the last screen and the footer: an envelope ----------
h = re.sub(r'<a class="sp-post" href="(/blog/[^"]+/)">', r'<a class="sp-post" href="\1"><img class="rc-cover" src="\1cover.png" alt="" loading="lazy" width="1200" height="630">', h)
swap('<div class="sp-frame"><div class="sp-end">', f'<div class="sp-frame"><div class="sp-end"><div class="rc-end rc-end--l">{photo("endL", "A woman in glasses laughing")}</div><div class="rc-end rc-end--r">{photo("endR", "A man in glasses with a wide smile")}</div>')
end = re.search(r'<div class="sp-end__orbits">.*?</div><i class="sp-end__glow"></i><div class="sp-end__figure" data-slot-figure></div>', h).group(0)
swap(end, f'<div class="sp-end__orbits"></div><i class="sp-end__glow"></i><div class="sp-end__figure">{fig("envelope", "rc-env")}</div>')
swap('<div class="site-footer__figure" data-slot-figure aria-hidden="true"></div>', f'<div class="site-footer__figure">{fig("envelope", "rc-env rc-env--once")}</div>')
h = re.sub(r'\s*<p class="site-footer__slot".*?</p>', "", h)
swap('Try Claritia <span class="sp-tone">for free.</span>', 'Your next launch <span class="sp-tone">could start today</span>')
swap("&copy; 2026 Perceptric. Claritia is a Perceptric product.", "&copy; 2026 Perceptric. Claritia is a Perceptric product. Photos from Burst, Nappy and StockSnap; the people in them aren't Claritia customers.")

out = ROOT / "sample/recook/index.html"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(h)
print("wrote", out.relative_to(ROOT), len(h))
