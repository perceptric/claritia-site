"""Small drawings of the Claritia app, written in HTML: the pictures in the home page's "One workspace" grid and in the
"Also in" cards of the Platform pages. Each one is a scene from ART, keyed by name. Styled by assets/ui-art.css (every
class starts with ua-). The people are sample people with photos from /assets/demo; names and numbers are samples
(BRAND.md). The icons come from the page's sprite (sample.ICONS)."""

PEOPLE = {
    "maya": ("Maya Chen", "women-44"), "leo": ("Leo Park", "men-32"), "sara": ("Sara Ortiz", "women-26"),
    "dev": ("Dev Patel", "men-46"), "nina": ("Nina Ross", "women-65"), "omar": ("Omar Haddad", "men-75"),
    "ivy": ("Ivy Lee", "women-68"), "ruth": ("Ruth Ade", "women-90"),
}


def i(name: str, cls: str = "i") -> str:
    return f'<svg class="{cls}" aria-hidden="true"><use href="#sp-{name}"/></svg>'


def av(who: str, cls: str = "") -> str:
    name, img = PEOPLE[who]
    return f'<img class="ua-av {cls}" src="/assets/demo/{img}.jpg" alt="" width="24" height="24" loading="lazy" title="{name}">'


def avs(*who: str, more: str = "") -> str:
    plus = f'<span class="ua-av ua-av--more">{more}</span>' if more else ""
    return '<span class="ua-avs">' + "".join(av(w) for w in who) + plus + "</span>"


def first(who: str) -> str:
    return PEOPLE[who][0].split()[0]


def lg(name: str, ext: str = "svg", cls: str = "ua-lg") -> str:
    return f'<img class="{cls}" src="/assets/logos/{name}.{ext}" alt="" width="16" height="16" loading="lazy">'


def tag(text: str, tone: str = "g") -> str:
    return f'<span class="ua-tag ua-tag--{tone}">{text}</span>'


def tile(icon: str, tone: str = "g") -> str:
    return f'<span class="ua-tile ua-tile--{tone}">{i(icon)}</span>'


def frame(inner: str, cls: str = "") -> str:
    return f'<div class="ua {cls}" aria-hidden="true">{inner}</div>'


# ---------- Campaigns ----------
def cal() -> str:
    days = [("Mon", "7", [("linkedin", "Teaser: it's coming", "9:00", "leo")]),
            ("Tue", "8", [("mail", "Pre-orders open", "8:30", "maya"), ("instagram", "Behind the roast", "12:30", "sara")]),
            ("Wed", "9", [("x", "3 days to go", "10:00", "dev")]),
            ("Thu", "10", [("mail", "It's here", "7:00", "maya"), ("facebook", "Launch day", "11:00", "nina"), ("form", "Pre-order page", "All day", "omar")]),
            ("Fri", "11", [("linkedin", "Thank you, 300 of you", "9:30", "leo")])]
    def chip(k, t, tm, who):
        mark = i(k) if k in ("mail", "form") else lg(k)
        return f'<span class="ua-ev ua-ev--{k}">{mark}<span><b>{t}</b><small>{tm}</small></span>{av(who, "ua-av--xs")}</span>'
    cols = "".join(f'<div class="ua-day{" is-today" if d == "Thu" else ""}"><p><small>{d}</small><b>{n}</b></p>{"".join(chip(*c) for c in evs)}</div>' for d, n, evs in days)
    return frame(f"""<div class="ua-c ua-cal"><p class="ua-bar"><b>Holiday Blend launch</b><span class="ua-seg"><span>Day</span><span class="is-on">Week</span><span>Month</span></span>{avs("maya", "leo", "sara", more="+4")}</p>
<div class="ua-week">{cols}</div></div>
<span class="ua-float ua-float--br">{i("check")}<b>8 pieces</b> across 5 channels</span>""", "ua--tall")


def team() -> str:
    return frame(f"""<div class="ua-c ua-pad">
<p class="ua-msg">{av("maya")}<span><b>Maya</b> <small>2m</small><br>Can we lead with the 15% off? <em>@Leo</em></span></p>
<p class="ua-msg ua-msg--in">{av("leo")}<span><b>Leo</b> <small>now</small><br>Yes. Changed the subject line.</span></p>
<p class="ua-react"><span>{i("heart")}3</span><span>{i("check")}Resolved</span></p>
</div>
<span class="ua-float ua-float--bl">{avs("sara", "dev", "nina", "omar", "ivy", more="+12")}<b>Unlimited teammates</b></span>""")


def tasks() -> str:
    rows = [("Write the launch email", "maya", "Done", "g", True), ("Book the roaster interview", "leo", "Today", "o", False),
            ("Shoot bag photos", "sara", "Dec 8", "gr", False), ("Write the pre-order page", "dev", "Dec 9", "gr", False)]
    body = "".join(f'<p class="ua-task{" is-done" if done else ""}"><span class="ua-box">{i("check") if done else ""}</span><b>{t}</b>{tag(d, tone)}{av(w)}</p>' for t, w, d, tone, done in rows)
    return frame(f'<div class="ua-c"><p class="ua-bar"><b>Tasks</b><small>1 of 4 done</small></p>{body}</div>')


def views() -> str:
    cols = [("To do", "gr", [("Teaser", "leo", "linkedin"), ("Gifts", "ivy", "mail")]),
            ("In progress", "o", [("Launch", "maya", "mail"), ("Reel", "sara", "instagram")]),
            ("Done", "g", [("Page", "omar", "form")])]
    def card(t, w, k):
        mark = i(k) if k in ("mail", "form") else lg(k)
        return f'<span class="ua-kc">{mark}<b>{t}</b>{av(w, "ua-av--xs")}</span>'
    board = "".join(f'<div class="ua-col"><p>{tag(n, tone)}<small>{len(cs)}</small></p>{"".join(card(*c) for c in cs)}</div>' for n, tone, cs in cols)
    return frame(f"""<div class="ua-c"><p class="ua-bar"><span class="ua-seg"><span>{i("list")}Table</span><span class="is-on">{i("grid")}Board</span><span>{i("flow")}Timeline</span><span>{i("cal")}Calendar</span></span></p>
<div class="ua-board">{board}</div></div>""")


def template() -> str:
    pieces = "".join(f'<span class="ua-pc">{i(k) if k in ("mail", "form", "page") else lg(k)}{t}</span>' for k, t in [
        ("mail", "3 emails"), ("linkedin", "2 posts"), ("instagram", "1 reel"), ("form", "Pre-order form")])
    return frame(f"""<div class="ua-stack"><div class="ua-c ua-c--ghost"></div><div class="ua-c ua-c--ghost2"></div>
<div class="ua-c ua-pad ua-tpl"><p class="ua-tpl__h">{tile("layers")}<span><b>Product launch</b><small>From Holiday Blend launch</small></span></p>
<div class="ua-pcs">{pieces}</div>
<p class="ua-tpl__f">{avs("maya", "leo", "dev")}<small>Used 12 times</small><span class="ua-btn">Use template</span></p></div></div>""")


def comments() -> str:
    return frame(f"""<div class="ua-c ua-pad">
<p class="ua-doc">{i("mail")}<b>It's here: Holiday Blend</b>{tag("In review", "o")}</p>
<p class="ua-line ua-line--hl">Pre-orders ship on <mark>Dec 10</mark>, roasted the same week.</p>
<p class="ua-line"></p><p class="ua-line ua-line--s"></p>
</div>
<div class="ua-pop">{av("nina")}<span><b>Nina</b> <small>1m</small><br><em>@Maya</em> should this say Dec 12?</span></div>
<span class="ua-bell">{i("bell")}<i>2</i></span>""")


def ga() -> str:
    rows = [("form_view", "1,204", 92), ("form_start", "612", 52), ("generate_lead", "286", 26)]
    body = "".join(f'<p class="ua-evrow"><code>{n}</code><span class="ua-meter"><i style="width:{w}%"></i></span><b>{c}</b></p>' for n, c, w in rows)
    return frame(f"""<div class="ua-c"><p class="ua-bar">{lg("googleanalytics")}<b>Events</b><small>GA4 · last 7 days</small></p>{body}
<p class="ua-note">{i("check")}Sent from <b>Pre-order form</b></p></div>""")


def brand() -> str:
    sw = "".join(f'<span class="ua-sw" style="--c:{c}"><i></i><small>{h}</small></span>' for c, h in [("#3a2216", "#3A2216"), ("#d9702b", "#D9702B"), ("#f6eddf", "#F6EDDF")])
    return frame(f"""<div class="ua-c ua-pad ua-brand">
<p class="ua-url">{i("globe")}northwindcoffee.com<span class="ua-spin2"></span>{tag("38 pages read", "g")}</p>
<div class="ua-brand__g"><div><small>Colors</small><div class="ua-sws">{sw}</div></div><div><small>Fonts</small><p class="ua-font"><b>Aa</b><span>Georgia<br><small>Inter</small></span></p></div></div>
<p class="ua-voice"><small>Voice</small><span>Warm</span><span>Short sentences</span><span>No hype</span></p>
</div>""")


# ---------- Email ----------
def flow() -> str:
    return frame(f"""<div class="ua-flow">
<span class="ua-node ua-node--start">{i("bolt")}Signs up on the site</span><i class="ua-wire"></i>
<span class="ua-node">{tile("mail")}<span><b>Welcome, here's 15% off</b><small>Right away</small></span>{tag("62% open", "g")}</span><i class="ua-wire"></i>
<span class="ua-node ua-node--wait">{i("cal")}Wait 2 days</span><i class="ua-wire"></i>
<span class="ua-node">{tile("mail")}<span><b>Still thinking it over?</b><small>If no order</small></span>{tag("9% click", "g")}</span>
</div>""", "ua--tall")


def clicks() -> str:
    rows = [("Shop coffee", 412, 100), ("Brew guide", 188, 46), ("Gift cards", 96, 24)]
    body = "".join(f'<p class="ua-link">{i("link")}<b>{t}</b><span class="ua-meter"><i style="width:{w}%"></i></span><em>{c}</em></p>' for t, c, w in rows)
    return frame(f"""<div class="ua-c"><p class="ua-bar"><b>Clicks by link</b></p>{body}
</div>
<span class="ua-float ua-float--br">{i("up")}<b>$4,820</b> in sales from this email</span>""")


def checks() -> str:
    rows = [("maya", "maya@northwind.co", "Valid", "g"), ("leo", "leo@gmial.com", "Typo fixed", "b"), ("dev", "old@acme.io", "Bounced", "r"), ("nina", "nina@brightline.com", "Unsubscribed", "gr")]
    body = "".join(f'<p class="ua-person">{av(w)}<span>{e}</span>{tag(s, t)}</p>' for w, e, s, t in rows)
    return frame(f'<div class="ua-c"><p class="ua-bar"><b>List check</b><small>4,812 contacts</small></p>{body}</div>')


def triggers() -> str:
    items = [(i("form"), "A form is filled"), (i("link"), "A link is clicked"), (i("users"), "Joins a list"),
             (lg("shopify"), "A Shopify order"), (lg("stripe"), "A Stripe payment"), (lg("calendly"), "A call is booked")]
    body = "".join(f'<span class="ua-trig{" is-on" if n == 3 else ""}">{m}{t}</span>' for n, (m, t) in enumerate(items))
    return frame(f'<div class="ua-c ua-pad"><p class="ua-bar ua-bar--flat"><b>Start this workflow when…</b></p><div class="ua-trigs">{body}</div></div>')


def more() -> str:
    steps = [(tile("mail"), "Send the welcome email", "Right away"), (f'<span class="ua-tile ua-tile--w">{lg("slack")}</span>', "Post in #new-customers", "Slack"),
             (f'<span class="ua-tile ua-tile--w">{lg("twilio")}</span>', "Text a 10% code", "SMS"), (tile("link", "b"), "Call a webhook", "POST /orders")]
    body = "".join(f'<p class="ua-step">{t}<span><b>{a}</b><small>{b}</small></span></p>' for t, a, b in steps)
    return frame(f'<div class="ua-c ua-steps">{body}</div>')


def mail_brand() -> str:
    return frame(f"""<div class="ua-mail">
<p class="ua-mail__top">FREE SHIPPING OVER $40</p><p class="ua-mail__logo">NORTHWIND</p>
<img src="/assets/art/pour.jpg" alt="" loading="lazy" width="320" height="120">
<p class="ua-mail__h">Here's 15% off your first bag.</p><span class="ua-mail__btn">Shop coffee</span></div>
<span class="ua-float ua-float--tr">{i("pen")}Your colors, fonts and voice</span>""")


def health() -> str:
    rows = [("gmail", "svg", "Gmail", "0.4%", "g", 96), ("outlook", "jpg", "Outlook", "0.7%", "g", 92), ("mail", "", "Yahoo", "1.9%", "o", 74)]
    body = "".join(f'<p class="ua-hrow">{lg(k, e) if e else i(k)}<b>{n}</b><span class="ua-meter"><i style="width:{w}%"></i></span>{tag(b + " bounce", t)}</p>' for k, e, n, b, t, w in rows)
    spark = '<svg class="ua-spark" viewBox="0 0 120 30" preserveAspectRatio="none"><path d="M0 22 L15 20 L30 21 L45 16 L60 18 L75 12 L90 13 L105 8 L120 9"/></svg>'
    return frame(f'<div class="ua-c"><p class="ua-bar"><b>Inbox health</b><small>Last 30 days</small>{spark}</p>{body}</div>')


# ---------- Social ----------
def versions() -> str:
    return frame(f"""<div class="ua-c"><p class="ua-bar ua-tabs"><span class="is-on">{lg("linkedin")}LinkedIn<small>612/3000</small></span><span>{lg("instagram")}Instagram</span><span>{lg("x")}X<small>244/280</small></span></p>
<div class="ua-post"><p class="ua-post__who">{av("leo")}<span><b>Northwind Coffee</b><small>Scheduled · Tue 9:00 AM</small></span></p>
<p class="ua-post__t">Our Holiday Blend is back. Roasted the week you order it, with notes of cherry and dark chocolate.</p>
<img src="/assets/art/cups.jpg" alt="" loading="lazy" width="320" height="110"></div></div>""")


def queue() -> str:
    rows = [("Mon 9:00", "linkedin", "Teaser: it's coming", "leo"), ("Tue 12:30", "instagram", "Behind the roast", "sara"), ("Wed 10:00", None, "", None), ("Thu 9:00", None, "", None)]
    def r(n, t, k, txt, w):
        if k:
            return f'<p class="ua-slot"><small>{t}</small><span class="ua-slot__p">{lg(k)}{txt}{av(w, "ua-av--xs")}</span></p>'
        cls = " is-next" if n == 2 else ""
        return f'<p class="ua-slot{cls}"><small>{t}</small><span class="ua-slot__e">{i("plus")}{"Next free slot" if n == 2 else "Open"}</span></p>'
    return frame(f'<div class="ua-c"><p class="ua-bar"><b>Queue</b><small>4 slots a week</small></p>{"".join(r(n, *x) for n, x in enumerate(rows))}</div>')


def signups() -> str:
    rows = [("linkedin", 128, 100), ("instagram", 86, 67), ("x", 41, 32), ("facebook", 22, 17)]
    body = "".join(f'<p class="ua-net">{lg(k)}<span class="ua-meter ua-meter--lg"><i style="width:{w}%"></i></span><b>{c}</b></p>' for k, c, w in rows)
    return frame(f"""<div class="ua-c"><p class="ua-bar"><b>Sign-ups by network</b></p>{body}</div>
<span class="ua-float ua-float--tr">{i("up")}277 new subscribers</span>""")


def retry() -> str:
    return frame(f"""<div class="ua-c">
<p class="ua-prow">{lg("instagram")}<b>Behind the roast</b>{tag("Posted", "g")}</p>
<p class="ua-prow is-bad">{lg("x")}<b>3 days to go</b>{tag("Failed", "r")}<span class="ua-btn ua-btn--sm">{i("repost")}Retry</span></p>
<p class="ua-prow">{lg("linkedin")}<b>Teaser: it's coming</b>{tag("Posted", "g")}</p>
<p class="ua-prow">{lg("facebook")}<b>Launch day</b>{tag("Scheduled", "b")}</p></div>
<span class="ua-float ua-float--bl">{av("dev")}<span><b>Dev</b> retried the X post</span></span>""")


def camp_link() -> str:
    days = [("Tue 8", [("mail", "Pre-orders", True), ("instagram", "Reel", True)]),
            ("Wed 9", [("x", "3 days to go", True), ("linkedin", "Hiring", False)]), ("Thu 10", [("facebook", "Launch", True)])]
    def chip(k, t, on):
        mark = i(k) if k == "mail" else lg(k)
        return f'<span class="ua-ev{"" if on else " ua-ev--off"}">{mark}<b>{t}</b></span>'
    cols = "".join(f'<div class="ua-day"><p><small>{d}</small></p>{"".join(chip(*c) for c in evs)}</div>' for d, evs in days)
    return frame(f"""<div class="ua-c ua-cal"><p class="ua-bar"><span class="ua-camp">{i("flag")}Holiday Blend launch</span><small>6 pieces</small></p><div class="ua-week ua-week--3">{cols}</div></div>""")


def inbox() -> str:
    rows = [("omar", "instagram", "Does the decaf ship Monday too?", True), ("ruth", "linkedin", "Loved the roast video. Where do I order?", False), ("nina", "facebook", "Gift cards for the team?", False)]
    body = "".join(f'<p class="ua-cm{" is-on" if on else ""}">{av(w)}<span><b>{PEOPLE[w][0]}</b><small>{t}</small></span>{lg(k)}</p>' for w, k, t, on in rows)
    return frame(f"""<div class="ua-c"><p class="ua-bar"><b>Inbox</b>{tag("3 new", "g")}</p>{body}
<p class="ua-reply">{av("leo")}<span>Yes, it ships Monday too.<i class="ua-caret"></i></span><span class="ua-btn ua-btn--sm">{i("send")}</span></p></div>""")


def social_cal() -> str:
    days = [("Mon", "7", [("linkedin", "Spring blend is back", "9:00", "leo")]),
            ("Tue", "8", [("instagram", "The pour, up close", "12:30", "sara"), ("x", "Three days to go", "4:00", "dev")]),
            ("Wed", "9", [("facebook", "Meet the roaster", "11:00", "nina")]),
            ("Thu", "10", [("linkedin", "Why we roast to order", "9:00", "leo"), ("instagram", "Launch day", "12:00", "sara")]),
            ("Fri", "11", [("x", "Thank you, 300 of you", "10:00", "dev")])]
    def chip(k, t, tm, who):
        return f'<span class="ua-ev ua-ev--{k}">{lg(k)}<span><b>{t}</b><small>{tm}</small></span>{av(who, "ua-av--xs")}</span>'
    cols = "".join(f'<div class="ua-day{" is-today" if d == "Tue" else ""}"><p><small>{d}</small><b>{n}</b></p>{"".join(chip(*c) for c in evs)}</div>' for d, n, evs in days)
    return frame(f"""<div class="ua-c ua-cal"><p class="ua-bar"><b>March 7 to 11</b><span class="ua-seg"><span>Month</span><span class="is-on">Week</span></span>{avs("leo", "sara", "dev")}</p>
<div class="ua-week">{cols}</div></div>""")


def crosspost() -> str:
    nets = "".join(f'<span class="ua-net2 is-on">{lg(k)}<b>{n}</b><i class="ua-sw2"></i></span>' for k, n in [("linkedin", "LinkedIn"), ("instagram", "Instagram"), ("x", "X"), ("facebook", "Facebook")])
    return frame(f"""<div class="ua-c ua-pad"><p class="ua-post__who">{av("sara")}<span><b>One post</b><small>Northwind Coffee</small></span></p>
<p class="ua-post__t">Spring blend is back. Roasted the week you order it.</p>
<div class="ua-nets2">{nets}</div>
<p class="ua-tpl__f"><small>4 networks · Tue 9:00 AM</small><span class="ua-btn">Schedule all 4</span></p></div>""")


def besttime() -> str:
    heat = [[1, 2, 4, 2, 1], [2, 4, 3, 2, 1], [1, 3, 2, 4, 2], [2, 4, 3, 2, 1], [1, 2, 2, 3, 1]]
    rows = "".join(f'<div class="ua-hm__r"><small>{d}</small>' + "".join(f'<i class="ua-h{v}">{lg("linkedin") if (r, c) in ((1, 1), (3, 1)) else ""}</i>' for c, v in enumerate(heat[r])) + "</div>"
                   for r, d in enumerate(["Mon", "Tue", "Wed", "Thu", "Fri"]))
    return frame(f"""<div class="ua-c ua-pad"><p class="ua-bar ua-bar--flat"><b>When your followers are online</b></p>
<div class="ua-hm"><div class="ua-hm__r ua-hm__h"><small></small><small>8 AM</small><small>9 AM</small><small>12 PM</small><small>3 PM</small><small>6 PM</small></div>{rows}</div></div>
<span class="ua-float ua-float--br">{i("spark")}Posts go out at the best hour</span>""")


def social_stats() -> str:
    kpis = "".join(f'<p class="ua-kpi"><small>{a}</small><b>{b}</b><em>{i("up")}{c}</em></p>' for a, b, c in [("Followers", "+312", "14%"), ("Reach", "24.8k", "22%"), ("Engagement", "4.6%", "0.8")])
    line = '<svg class="ua-line2" viewBox="0 0 300 70" preserveAspectRatio="none"><path class="a" d="M0 60 L30 56 L60 52 L90 44 L120 47 L150 36 L180 30 L210 33 L240 20 L270 16 L300 8 L300 70 L0 70Z"/><path d="M0 60 L30 56 L60 52 L90 44 L120 47 L150 36 L180 30 L210 33 L240 20 L270 16 L300 8"/></svg>'
    return frame(f"""<div class="ua-c ua-pad"><p class="ua-bar ua-bar--flat">{av("leo")}<b>@northwind</b><span class="ua-nets3">{lg("linkedin")}{lg("instagram")}{lg("x")}{lg("facebook")}</span></p>
<div class="ua-kpis ua-kpis--row">{kpis}</div>{line}</div>""")


def ai_week() -> str:
    posts = "".join(f'<p class="ua-prow">{lg(k)}<b>{t}</b><small>{d}</small></p>' for k, t, d in [("linkedin", "Why we roast to order", "Mon 9:00"), ("instagram", "The pour, up close", "Tue 12:30"), ("x", "Three days to go", "Wed 4:00"), ("facebook", "Meet the roaster", "Thu 11:00")])
    return frame(f"""<div class="ua-c"><p class="ua-ask">{av("maya")}<span>Plan next week's posts for the spring launch.</span></p>
<p class="ua-said"><span class="ua-mk">{i("spark")}</span>Done. 4 posts, one for each network, at your best hours.</p>{posts}</div>""")


def workspace() -> str:
    brands = [("Northwind Coffee", "#3a2216", "NW", ("leo", "sara", "dev"), "12 posts this week"),
              ("Brightline Studio", "#1d5fb8", "BS", ("nina", "omar"), "8 posts this week"),
              ("Fieldnote", "#0a7a52", "FN", ("ivy", "ruth", "maya"), "5 posts this week")]
    rows = "".join(f'<p class="ua-ws{" is-on" if n == 0 else ""}"><span class="ua-wsl" style="background:{c}">{ab}</span><span><b>{name}</b><small>{sub}</small></span>{avs(*who)}</p>' for n, (name, c, ab, who, sub) in enumerate(brands))
    return frame(f"""<div class="ua-c"><p class="ua-bar"><b>Workspaces</b><small>Unlimited teammates</small></p>{rows}</div>""")


def prompt_email() -> str:
    return frame(f"""<p class="ua-ask ua-ask--top">{av("maya")}<span>A spring sale email, 20% off all bags.</span></p>
<div class="ua-mail ua-mail--low">
<p class="ua-mail__top">SPRING SALE · THIS WEEK ONLY</p><p class="ua-mail__logo">NORTHWIND</p>
<img src="/assets/art/cups.jpg" alt="" loading="lazy" width="320" height="120">
<p class="ua-mail__h">20% off every bag, all week.</p><span class="ua-mail__btn">Shop the sale</span></div>
<span class="ua-float ua-float--br">{i("spark")}Ready in 12 seconds</span>""")


def gallery() -> str:
    cards = [("pour", "New arrivals", "#3a2216"), ("cups", "Welcome", "#0a7a52"), ("pour", "Last chance", "#d9702b")]
    th = "".join(f'<span class="ua-th"><i style="background:{c}"></i><img src="/assets/art/{img}.jpg" alt="" loading="lazy" width="120" height="60"><b>{t}</b><em></em><em class="s"></em><u style="background:{c}"></u></span>' for img, t, c in cards)
    return frame(f"""<div class="ua-c ua-pad"><p class="ua-bar ua-bar--flat"><b>Start from a design</b><span class="ua-seg"><span class="is-on">Sales</span><span>Launches</span><span>News</span></span></p>
<div class="ua-ths">{th}</div></div>""")


def engaged() -> str:
    rows = [("maya", "Maya Chen", "Replied", "g"), ("leo", "Leo Park", "Bought", "o"), ("sara", "Sara Ortiz", "Clicked", "b"), ("dev", "Dev Patel", "Opened", "gr")]
    body = "".join(f'<p class="ua-person">{av(w)}<span>{n}</span>{tag(t, c)}</p>' for w, n, t, c in rows)
    return frame(f"""<div class="ua-c"><p class="ua-bar"><b>Spring sale</b><small>Sent to 4,812</small></p>{body}</div>
<span class="ua-float ua-float--br">{i("heart")}<b>38 replies</b> today</span>""")


def inbox_land() -> str:
    rows = [("NORTHWIND", "20% off every bag, all week", "9:00 AM", True), ("Dana Wu", "Lunch on Friday?", "8:42 AM", False), ("Kelso Shoes", "Your order shipped", "Yesterday", False)]
    body = "".join(f'<p class="ua-mrow{" is-new" if n else ""}"><b>{f}</b><span>{t}</span><small>{w}</small></p>' for f, t, w, n in rows)
    return frame(f"""<div class="ua-c"><p class="ua-bar">{lg("gmail")}<b>Inbox</b><span class="ua-seg"><span class="is-on">Primary</span><span>Promotions</span></span></p>{body}</div>
<span class="ua-float ua-float--br">{i("check")}Sent from northwindcoffee.com</span>""")


# ---------- Forms ----------
def siteform() -> str:
    return frame(f"""<div class="ua-c ua-site"><p class="ua-browser"><i></i><i></i><i></i><span>{i("lock")}northwindcoffee.com/tasting</span></p>
<div class="ua-site__b"><div class="ua-site__t"><small>LIVE TASTING</small><b>Brewing at home</b><span>Dec 14 · 6 PM</span></div>
<div class="ua-form"><p><small>Name</small><span>Jamie Lee</span></p><p><small>Email</small><span>jamie@acme.co<i class="ua-caret"></i></span></p><span class="ua-btn ua-btn--full">Save my seat</span></div></div></div>
<span class="ua-float ua-float--bl">{lg("wordpress")}{lg("webflow")}{lg("framer")}{lg("shopify")}<b>Any site</b></span>""")


def prompt_form() -> str:
    return frame(f"""<p class="ua-ask ua-ask--top">{av("nina")}<span>A sign-up form for our coffee tasting.</span></p>
<div class="ua-c ua-pad ua-pf"><p class="ua-pf__h"><span class="ua-wsl" style="background:#3a2216">NW</span><b>Book a coffee tasting</b></p>
<p class="ua-field"><small>Date</small><span>{i("cal")}Sat, Dec 14</span></p>
<span class="ua-btn ua-btn--full ua-btn--brand">Save my seat</span></div>
<span class="ua-float ua-float--br">{i("spark")}Live in 20 seconds</span>""")


def form_stats() -> str:
    steps = [("Visits", "4,120", 100), ("Started", "1,486", 36), ("Leads", "612", 15)]
    bars = "".join(f'<p class="ua-fun"><small>{a}</small><span class="ua-meter"><i style="width:{w}%"></i></span><b>{b}</b></p>' for a, b, w in steps)
    return frame(f"""<div class="ua-c ua-pad"><p class="ua-bar ua-bar--flat">{i("form")}<b>Book a demo</b><small>Last 30 days</small></p>{bars}
<p class="ua-kpi ua-kpi--big"><small>Visitors who became leads</small><b>14.9%</b><em>{i("up")}3.2</em></p></div>""")


def leads() -> str:
    tools = [("hubspot", "Added to HubSpot"), ("salesforce", "New lead in Salesforce"), ("slack", "Posted in #leads")]
    out = "".join(f'<p class="ua-dest">{lg(k)}<span>{t}</span>{i("check")}</p>' for k, t in tools)
    return frame(f"""<div class="ua-route">
<div class="ua-c ua-lead">{av("ivy", "ua-av--lg")}<b>Ivy Lee</b><small>Head of Growth, Fieldnote</small>{tag("Requested a demo", "b")}</div>
<svg class="ua-wires" viewBox="0 0 40 120" preserveAspectRatio="none"><path d="M0 60 C20 60 20 18 40 18"/><path d="M0 60 H40"/><path d="M0 60 C20 60 20 102 40 102"/></svg>
<div class="ua-dests">{out}</div></div>""")


def logic() -> str:
    return frame(f"""<div class="ua-logic">
<div class="ua-c ua-q"><small>Question 2</small><b>How big is your team?</b><p class="ua-opts"><span>Just me</span><span class="is-on">2 to 50</span><span>50+</span></p></div>
<svg class="ua-wires ua-wires--down" viewBox="0 0 200 30" preserveAspectRatio="none"><path d="M100 0 C100 15 40 15 40 30"/><path d="M100 0 C100 15 160 15 160 30"/></svg>
<div class="ua-ifs"><span class="ua-if">{i("chev")}<b>Just me</b><small>Skip to page 4</small></span><span class="ua-if is-on">{i("chev")}<b>2 to 50</b><small>Show team questions</small></span></div></div>""")


def payments() -> str:
    return frame(f"""<div class="ua-c ua-pad ua-pay"><p class="ua-pay__h"><b>Tasting kit</b><em>$49.00</em></p>
<p class="ua-field"><small>Card</small><span>{i("lock")}4242 4242 4242 4242<em>12/28</em></span></p>
<span class="ua-btn ua-btn--full">Pay $49.00</span>
<p class="ua-pay__l">{lg("stripe")}{lg("paypal")}{lg("square")}</p></div>
<span class="ua-float ua-float--br">{i("check")}Paid · Jamie Lee</span>""")


def spam() -> str:
    return frame(f"""<div class="ua-c ua-pad">
<p class="ua-field is-bad"><small>Email</small><span>free4you@mailinator.com</span></p>
<p class="ua-warn">{i("shield")}Fake email. Kept off your list.</p>
<p class="ua-field is-good"><small>Email</small><span>sara@brightline.com{i("check")}</span></p></div>
<span class="ua-float ua-float--br">{i("shield")}<b>212</b> spam sign-ups stopped</span>""")


def tracking() -> str:
    dests = [("googleanalytics", "Analytics"), ("googleads", "Google Ads"), ("meta", "Meta")]
    out = "".join(f'<p class="ua-dest">{lg(k)}<span>{t}</span>{i("check")}</p>' for k, t in dests)
    return frame(f"""<div class="ua-route">
<div class="ua-c ua-evs"><code>form_view</code><code>form_start</code><code class="is-on">generate_lead</code></div>
<svg class="ua-wires" viewBox="0 0 40 120" preserveAspectRatio="none"><path d="M0 60 C20 60 20 18 40 18"/><path d="M0 60 H40"/><path d="M0 60 C20 60 20 102 40 102"/></svg>
<div class="ua-dests">{out}</div></div>""")


def imports() -> str:
    src = "".join(f'<span class="ua-src">{lg(k, e)}{n}</span>' for k, e, n in [("typeform", "svg", "Typeform"), ("tally", "png", "Tally"), ("webflow", "svg", "Webflow"), ("googleforms", "svg", "Google Forms")])
    rows = "".join(f'<p class="ua-person">{av(w)}<span>{PEOPLE[w][0]}</span>{lg(k, e)}</p>' for w, k, e in [("omar", "typeform", "svg"), ("ruth", "tally", "png"), ("nina", "googleforms", "svg")])
    return frame(f"""<div class="ua-srcs">{src}</div>
<div class="ua-c ua-c--low"><p class="ua-bar"><b>Answers</b><small>3 new</small></p>{rows}</div>""")


def followup() -> str:
    return frame(f"""<div class="ua-c ua-pad ua-fu">
<p class="ua-fu__r">{tile("form")}<span><b>Jamie Lee filled the tasting form</b><small>6:02:11 PM</small></span></p>
<i class="ua-wire ua-wire--s"></i>
<p class="ua-fu__r">{tile("mail")}<span><b>"Your seat is saved, Jamie"</b><small>Sent 6:02:13 PM</small></span>{tag("2 sec", "g")}</p>
</div>
<span class="ua-float ua-float--br">{av("maya")}<span>Jamie opened it</span></span>""")


def results() -> str:
    kpis = "".join(f'<p class="ua-kpi"><small>{a}</small><b>{b}</b><em>{i("up")}{c}</em></p>' for a, b, c in [("Site visits", "3,412", "38%"), ("New leads", "286", "22%"), ("Sales", "$14.2k", "31%")])
    rows = [("mail", "It's here email", 112, 100), ("linkedin", "LinkedIn teaser", 74, 66), ("instagram", "Behind the roast", 51, 46), ("form", "Pre-order page", 49, 44)]
    body = "".join(f'<p class="ua-net">{i(k) if k in ("mail", "form") else lg(k)}<span>{t}</span><span class="ua-meter"><i style="width:{w}%"></i></span><b>{c}</b></p>' for k, t, c, w in rows)
    return frame(f'<div class="ua-c ua-res"><div class="ua-kpis">{kpis}</div><div><p class="ua-bar ua-bar--flat"><b>Pre-orders by piece</b></p>{body}</div></div>', "ua--tall")


ART = {
    "cal": cal, "team": team, "tasks": tasks, "views": views, "template": template, "comments": comments, "ga": ga, "brand": brand,
    "flow": flow, "clicks": clicks, "checks": checks, "triggers": triggers, "more": more, "mail_brand": mail_brand, "health": health,
    "versions": versions, "queue": queue, "signups": signups, "retry": retry, "camp_link": camp_link, "inbox": inbox, "social_cal": social_cal, "crosspost": crosspost, "besttime": besttime, "social_stats": social_stats, "ai_week": ai_week, "workspace": workspace, "prompt_email": prompt_email, "gallery": gallery, "inbox_land": inbox_land, "engaged": engaged, "prompt_form": prompt_form, "form_stats": form_stats,
    "siteform": siteform, "leads": leads, "logic": logic, "payments": payments, "spam": spam, "tracking": tracking, "imports": imports,
    "followup": followup, "results": results,
}
