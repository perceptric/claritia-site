"""The five cards every Solutions page and the home page show: a campaign timeline to approve, emails with their logic,
posts, a form and a report. Each page fills them with its own brand and words (tools/solution_uses/, tools/home_modules.py),
so nothing in a picture is shared between pages. Everything stacks in normal flow and reads complete with no JavaScript.
Styles: assets/solutions.css (raise SU_V after a change)."""
import datetime
import subprocess

import shell
from home_workspace import at, tag
from integration_art import CL, IC, lg, two

SU_V = 1
CSS = f'<link rel="stylesheet" href="/assets/solutions.css?v={SU_V}">\n'
YEAR = 2027  # the year of the sample dates, so each day of the week is right

# Photos the page animations already use (assets/heroes/v/img)
V = {"dashboard": "u1460925895917-afdab827c52f", "bouquet": "u1487530811176-3780de880c2d", "children": "u1488521787991-ed7bbaae773c", "poppies": "u1490750967868-88aa4486c946",
     "laptop-code": "u1498050108023-c5249f4df085", "plates": "u1504674900247-0877df9cc836", "barbell": "u1517836357463-d25dfeac3438", "makeup": "u1522335789203-aabd1fc54bc9",
     "at-work": "u1531482615713-2afd69097998", "coins": "u1532629345422-7515f3d16bb6", "gym": "u1534438327276-14e5300c3a48", "yoga": "u1544367567-0f2fcb009e0b",
     "charts": "u1551288049-bebda4e38f71", "volunteer": "u1559027615-cd4628902d4a", "tulips": "u1561181286-d3fee7d55364", "sit-ups": "u1571019613454-1cb2f99b2d8b",
     "food-boxes": "u1593113598332-cd288d649433", "singing-bowl": "u1593811167562-9cef47bfc4d7", "candle": "u1602874801007-bd458bb1b8b6", "candle-lit": "u1603006905003-be475563bc59",
     "serum": "u1608571423902-eed4a5ad8108", "cream": "u1620916566398-39f1143ab7be"}

KIND = {"blog": (IC["page"], "Blog post"), "mail": (IC["mail"], "Email"), "flow": (IC["flow"], "Email workflow"), "form": (IC["form"], "Form"), "page": (IC["globe"], "Landing page"),
        "ig": (lg("instagram.svg"), "Instagram"), "li": (lg("linkedin.svg"), "LinkedIn"), "x": (lg("x.svg"), "X"), "fb": (lg("facebook.svg"), "Facebook"),
        "search": (IC["search"], "Search"), "link": (IC["link"], "Direct")}


def pic(name: str, cls: str = "su-pic") -> str:
    if name in V:
        src = f"/assets/heroes/v/img/{V[name]}.jpg"
    elif name.startswith("w-"):  # the home page's own
        src = f"/assets/recook/photos/{name}.webp"
    else:
        sm, big = shell.ROOT / f"assets/photos/sm/{name}.webp", shell.ROOT / f"assets/photos/{name}.webp"
        if not sm.exists():
            subprocess.run(["convert", str(big), "-resize", "600x>", "-quality", "80", str(sm)], check=True)
        src = f"/assets/photos/sm/{name}.webp"
    return f'<img class="{cls}" src="{src}" alt="" loading="lazy">'


def ask(d, words, by=None):
    """What the person typed. by="chatgpt": what they brought from ChatGPT instead."""
    if by == "chatgpt":
        return at(d, f'{lg("openai.svg")}{two("Brought from ChatGPT", words)}', "rw-c su-ask su-ask--gpt")
    return at(d, f'{IC["spark"]}<span>{words}</span>', "rw-c su-ask")


def day(when: str) -> str:
    m, n = map(int, when.split("/"))
    t = datetime.date(YEAR, m, n)
    return f'<span class="su-day"><small>{t:%b}</small><b>{n}</b><small>{t:%a}</small></span>'


def camp(request, name, items):
    """A request becomes a dated plan, and each piece waits for a yes."""
    out = ""
    for k, (when, kind, title) in enumerate(items):
        done = k < len(items) - 2
        state = at(1.6 + k * .3, IC["check"] + "Scheduled", "su-ok", "span") if done else tag("Draft", "b")
        out += at(.6 + k * .16, f'{day(when)}<i class="su-k">{KIND[kind][0]}</i>{two(title, KIND[kind][1])}{state}', "su-piece")
    n = len(items)
    return (ask(.1, request) + at(.45, f'<p class="su-bar">{CL}<b>{name}</b><span>{n} pieces</span></p>{out}<p class="su-acts"><span class="su-btn">Schedule the rest</span><span class="su-btn su-btn--o">Ask for a change</span></p>', "rw-c su-win"))


def letter(brand, photo, head, text, btn, d=.2, serif=False):
    return at(d, f'<p class="su-brand">{brand}</p>{pic(photo)}<div><h4>{head}</h4><p>{text}</p><span class="su-btn su-btn--b">{btn}</span></div>', f'rw-c su-mail{" su-mail--s" if serif else ""}')


_W = '<svg class="su-w" viewBox="0 0 2 20" aria-hidden="true"><path d="M1 0V20"/><path class="go" d="M1 0V20"/></svg>'
_Y = ('<svg class="su-w su-w--y" viewBox="0 0 200 26" preserveAspectRatio="none" aria-hidden="true"><path d="M100 0V6Q100 13 92 13H58Q50 13 50 20V26M100 0V6Q100 13 108 13H142Q150 13 150 20V26"/>'
      '<path class="go" d="M100 0V6Q100 13 92 13H58Q50 13 50 20V26"/><path class="go" d="M100 0V6Q100 13 108 13H142Q150 13 150 20V26"/></svg>')


def logic(trigger, first, question, yes, no):
    """What starts it, the first email, the question it asks, and the two ways it can go. Each is (words, when)."""
    ic, a, b = trigger
    step = "Wait for event" if question.startswith("Clicked") else "If/else branch"  # only a wait can ask about a click
    n = lambda d, i, t, s, c="": at(d, f"<i>{i}</i>{two(t, s)}", f"rw-c su-n {c}")
    leg = lambda d, k, x: f'<div>{at(d, tag(k, "g" if k == "Yes" else "x"), "su-leg")}{at(d + .15, two(*x), "rw-c su-n su-n--e")}</div>'
    return (f'<div class="su-flow">{n(.4, IC.get(ic) or lg(ic), a, b)}{_W}{n(.8, IC["mail"], *first)}{_W}{n(1.2, IC["flow"], question, step, "su-n--q")}{_Y}'
            f'<div class="su-legs">{leg(1.6, "Yes", yes)}{leg(1.8, "No", no)}</div></div>')


def social(photo, posts):
    """One idea, written for each network. posts: (network, words, day and time); the first one is already out."""
    li = "".join(at(.6 + k * .3, f'{KIND[n][0]}<span>{w}</span><em>{IC["check"] if k == 0 else IC["clock"]}{t}</em>', "su-post") for k, (n, w, t) in enumerate(posts))
    return at(.2, f"{pic(photo)}{li}", "rw-c su-win su-soc")


def form(request, title, fields, btn, path, by=None):
    f = "".join(at(.8 + k * .16, f"<small>{a}</small><span>{b}</span>", "su-f", "p") for k, (a, b) in enumerate(fields))
    return (ask(.1, request, by) + at(.5, f'<p class="su-url"><i></i><i></i><i></i><span>{path}</span></p><div class="su-form"><h4>{title}</h4>{f}<span class="su-btn su-btn--b">{btn}</span></div>', "rw-c su-win")
            + at(1.7, f'{IC["check"]}<span>Live on your site</span>', "rw-c su-live"))


def report(note, stats, bars):
    """Tia's note first, then the numbers behind it. bars: (kind, name, number)."""
    top = max(v for *_, v in bars)
    s = "".join(f"<div><small>{a}</small><b>{b}</b></div>" for a, b in stats)
    b = "".join(at(.9 + k * .16, f'{KIND[n][0]}<b>{t}</b><span class="su-m"><i style="--w:{v / top * 100:.0f}%;--d:{1 + k * .16:.2f}"></i></span><em>{v:,}</em>', "su-bar2") for k, (n, t, v) in enumerate(bars))
    return at(.1, f"{CL}<p>{note}</p>", "rw-c su-note") + at(.5, f'<div class="su-stats">{s}</div>{b}', "rw-c su-win")


CARD = {"C": ("campaigns", "Campaigns"), "E": ("email", "Email"), "S": ("social", "Social"), "F": ("forms", "Forms"), "R": ("campaigns", "Campaigns")}
SPREAD = (0, 40, -40, 85, -85)


def cards(x: dict, hues=None) -> str:
    """The grid. x: a page's entry; x["order"] says which card comes first, and the first two are wide."""
    out = ""
    for k, key in enumerate(x["order"]):
        bold, rest, *a = x[key]
        if key == "C":
            art = camp(*a)
        elif key == "E":
            art = f'<div class="su-pair">{letter(x["brand"], *a[:4], serif=x.get("serif", False))}{logic(*a[4:])}</div>'
        elif key == "S":
            art = social(*a)
        elif key == "F":
            art = form(*a)
        else:
            art = report(*a)
        to, name = CARD[key]
        hue = hues[key] if hues else (x["hue"] + SPREAD[k]) % 360
        out += (f'<a class="su-c su-c--{key.lower()}{" su-c--w" if k < 2 else ""}" href="/platform/{to}/"><div class="su-t"><h3>{bold} <span>{rest}</span></h3>'
                f'<i aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M7 17 17 7M8 7h9v9"/></svg></i></div>'
                f'<div class="su-s rc-live" style="--h:{hue}" aria-hidden="true"><div class="rw"><div class="su-a">{art}</div></div></div></a>')
    return f'<div class="su-g" style="--br:{x["color"]}">{out}</div>'
