"""The pictures a blog post can draw from a few lines of text. tools/blog.py turns each ":::name" block into one of these;
blog/BRIEF.md ("Visuals") shows how to write them. Styles are at the end of assets/blog.css, and assets/blog.js starts each
one when it comes on screen. Without JavaScript, or with "Reduce motion" on, every picture shows finished.

  figure    one of the site's moving line drawings, alone or beside a few words
  window    a Claritia app window that plays (tools/windows.py)
  photo     a photo with a small card on it
  steps     a path with an icon for each step and a light that travels along it
  workflow  how an AI agent runs a campaign: who does what, with the loops back for changes and for the next goal
  compare   two cards: the way that loses people, and the way that works
  stats     two to four big numbers
  form      a form that fills itself in
  email     an email with its subject and button, and a photo at the top if it has one
  post      a social post as people see it, with its network, words and photo
  week      a week's plan: a day, where it goes and what it is
  chat      a few messages between two people
  board     a filled-in screen: a title, columns, rows, colored statuses and bars
  score     points that add up to a lead score
  banner    a banner to click: drawing, photo, prompt or picture"""
import html
import re

import kit
import windows

esc = lambda s: html.escape(str(s), quote=True)
icon = lambda n, c="i": f'<svg class="{c}" viewBox="0 0 24 24" aria-hidden="true"><use href="#sp-{n}"/></svg>'
X, TICK = (f'<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="{d}"/></svg>' for d in ("M5 5l14 14M19 5L5 19", "M4 12.5l5.5 5.5L20 6.5"))
SIGNUP = kit.APP + "/signup"

FIGURES = ("plug", "learn", "plan", "attract", "collect", "nurture", "measure", "envelope")  # assets/recook/figures.js
FORM_FIGURES = ("build", "logic", "pages", "score", "sign", "book", "consent", "contact", "guard", "golive", "connect", "share")  # assets/recook/forms.js
# "flow" shows a lead sent to a named person, which the app no longer does, so posts can't use it.
WINDOWS = tuple(k for k in windows.WIN if k != "flow")
ICONS = ("mail", "form", "check", "cal", "users", "flow", "spark", "chart", "pen", "search", "send", "bolt", "flag", "lock", "page", "link", "globe", "star",
         "heart", "bell", "chat", "gear", "grid", "home", "layers", "list", "shield", "save", "social", "down", "up", "x", "plus", "like")


def pick(kind: str, name: str, names) -> str:
    if name not in names:
        raise SystemExit(f":::{kind} {name}: pick one of {', '.join(names)}")
    return name


def parts(block: list, keys: tuple):
    """The "key: value" lines whose key we know, and every other line as it is."""
    meta, rest = {}, []
    for line in block:
        k, sep, v = line.partition(":")
        if sep and k.strip() in keys:
            meta[k.strip()] = v.strip()
        elif k.strip() == "note":
            raise SystemExit(f"no captions, so put this in the text: {line[:80]}")
        else:
            rest.append(line)
    return meta, rest


cells = lambda line: [c.strip() for c in line.split("|")]


def wrap(kind: str, inner: str, extra: str = "") -> str:
    return f'<figure class="bl-vis bl-v-{kind}{extra}">{inner}</figure>'


def bare(name: str, left: list):
    """Pictures have no captions: what a picture shows goes in the paragraph above it."""
    if left:
        raise SystemExit(f":::{name}: no captions, so take this line out: {left[0][:70]}")


def drawing(name: str) -> str:
    more = ' data-figs="forms"' if name in FORM_FIGURES else ""
    return f'<div class="rc-fig" data-fig="{pick("figure", name, FIGURES + FORM_FIGURES)}"{more} aria-hidden="true"></div>'


def figure(name, block, inline):
    meta, rest = parts(block, ("title",))
    if meta.get("title"):
        words = "".join(f"<p>{inline(r)}</p>" for r in rest)
        return f'<figure class="bl-vis bl-v-scene">{drawing(name)}<div class="bl-v-scene__t"><p class="bl-v-h">{inline(meta["title"])}</p>{words}</div></figure>'
    bare(f"figure {name}", rest)
    return wrap("figure", f'<div class="bl-v-figure__d">{drawing(name)}</div>')


def window(name, block, inline):
    bare(f"window {name}", block)
    w = windows.window(pick("window", name, WINDOWS))
    return wrap("window", w, " bl-v-window--fit" if "rw-stack" in w else "")


def pop(meta, inline) -> str:
    """The small card that pops out of a screen to point at the one detail that matters: "pop: icon | bold | small"."""
    if not meta.get("pop"):
        return ""
    ic, bold, small = (cells(meta["pop"]) + [""])[:3]
    warn = " bl-pop--warn" if ic in ("x", "flag", "bell") else ""
    return (f'<div class="bl-note bl-pop{warn}"><span class="bl-note__i">{icon(pick("pop", ic, ICONS))}</span>'
            f'<span><b>{inline(bold)}</b>{f"<small>{inline(small)}</small>" if small else ""}</span></div>')


def photo(name, block, inline):
    meta, rest = parts(block, ("note",))
    bare(f"photo {name}", rest)
    note = ""
    if meta.get("note"):
        ic, bold, small = cells(meta["note"])
        note = f'<div class="bl-note"><span class="bl-note__i">{icon(pick("photo note", ic, ICONS))}</span><span><b>{inline(bold)}</b><small>{inline(small)}</small></span></div>'
    return wrap("photo", f'<div class="bl-v-photo__p">{kit.photo(name, big=True)}{note}</div>')


def steps(name, block, inline):
    meta, rows = parts(block, ("title",))
    li = ""
    for n, row in enumerate(rows):
        ic, bold, small = (cells(row) + [""])[:3]
        li += f'<li style="--i:{n}"><span class="bl-v-ic">{icon(pick("steps", ic, ICONS))}</span><span><b>{inline(bold)}</b>{f"<small>{inline(small)}</small>" if small else ""}</span></li>'
    head = f'<p class="bl-v-h">{inline(meta["title"])}</p>' if meta.get("title") else ""
    return wrap("steps", f'{head}<ol style="--n:{len(rows)}">{li}</ol>', " bl-v-steps--row" if len(rows) <= 4 else "")


def workflow(name, block, inline):
    """A goal goes to the agent, which reads, plans and makes; you check it; it goes out; what you learn starts the next goal.
    "read", "make" and "out" lines repeat: icon or network | bold | detail. The rest come once."""
    many, one = {"read": [], "make": [], "out": []}, {}
    for line in block:
        k, _, v = line.partition(":")
        k, v = k.strip(), v.strip()
        if k in many:
            many[k].append((cells(v) + [""])[:3])
        elif k in ("title", "goal", "agent", "plan", "check", "back", "yes", "learn"):
            one[k] = (cells(v) + [""])[:2]
        else:
            raise SystemExit(f":::workflow: this line isn't one it knows: {line[:70]}")
    gone = [k for k in ("title", "goal", "agent", "plan", "check", "back", "yes", "learn") if k not in one] + [k for k in many if not many[k]]
    if gone:
        raise SystemExit(f":::workflow: add {', '.join(gone)}")
    mark = lambda ic: f'<span class="bl-v-wk">{network(ic) if ic in NETWORKS else icon(pick("workflow", ic, ICONS))}</span>'
    small = lambda t: f"<small>{inline(t)}</small>" if t else ""
    words = lambda pair: f"<b>{inline(pair[0])}</b>{small(pair[1])}"
    who = lambda c, t: f'<span class="wf-who wf-who--{c}">{t}</span>'
    line = lambda c, t: f'<i class="wf-l wf-l--{c}" style="--t:{t}" aria-hidden="true"></i>'  # --t: when the light runs along it, in seconds
    rows = lambda k, t: "".join(f"<li>{mark(ic)}<span>{words((b, d))}</span>{line('arm', t)}</li>" for ic, b, d in many[k])
    return wrap("flow", f'''<div class="bl-stage"><p class="bl-v-h">{inline(one["title"][0])}</p><div class="wf">
<div class="wf-n wf-goal" style="--i:0;--t:0">{who("you", "You")}<span>{small("You type one goal")}<b>{inline(one["goal"][0])}</b></span><span class="wf-send">{icon("send")}</span></div>
{line("down", .6)}
<div class="wf-n wf-agent" style="--i:2;--t:1.4"><div class="wf-top">{who("agent", "Agent")}<span>{words(one["agent"])}</span></div>
<div class="wf-in"><div class="wf-col wf-col--read"><p>Reads</p><ul>{rows("read", 1.8)}</ul></div>{line("down", 2.2)}
<div class="wf-col wf-col--plan"><p>Plans</p><div class="wf-plan">{line("arm", 2.5)}<span class="bl-v-ic">{icon("list")}</span><span>{words(one["plan"])}</span>{line("arm", 3.1)}</div></div>{line("down", 3.1)}
<div class="wf-col wf-col--make"><p>Makes</p><ul>{rows("make", 3.6)}</ul></div></div></div>
{line("down", 4.4)}
<div class="wf-n wf-check" style="--i:4;--t:5.2">{line("back", 5.8)}{who("you", "You")}<span>{words(one["check"])}</span><div class="wf-pick"><span class="wf-no">{icon("pen")}{inline(one["back"][0])}</span><span class="wf-yes">{icon("check")}{inline(one["yes"][0])}</span></div></div>
{line("down", 6.8)}
<div class="wf-n wf-out" style="--i:6;--t:7.6">{who("them", "Your customers")}<ul>{"".join(f"<li>{mark(ic)}<span>{words((b, d))}</span></li>" for ic, b, d in many["out"])}</ul></div>
{line("down", 8.2)}
<div class="wf-n wf-learn" style="--i:8;--t:9">{who("you", "You")}<span>{words(one["learn"])}</span><span class="wf-tail">{icon("chart")}</span></div>
{line("again", 9.6)}</div></div>''')


def compare(name, block, inline):
    meta, rows = parts(block, ("left", "right"))
    rows = [cells(r) for r in rows]
    side = lambda c, i, h, k: (f'<div class="bl-v-side bl-v-side--{c}"><p class="bl-v-h">{k}{inline(h)}</p><ul>'
                               + "".join(f'<li style="--i:{n * 2 + i}">{inline(r[i])}</li>' for n, r in enumerate(rows) if len(r) > i and r[i]) + "</ul></div>")
    return wrap("compare", f'<div class="bl-v-sides">{side("no", 0, meta["left"], X)}{side("yes", 1, meta["right"], TICK)}</div>')


def stats(name, block, inline):
    meta, rows = parts(block, ("title",))
    head = f'<p class="bl-v-h">{inline(meta["title"])}</p>' if meta.get("title") else ""
    items = "".join(f'<li style="--i:{n}"><b data-count>{inline(c[0])}</b><span>{inline(c[1])}</span></li>' for n, c in enumerate(map(cells, rows)))
    return wrap("stats", f'{head}<ul style="--n:{len(rows)}">{items}</ul>')


def form(name, block, inline):
    """Rows: "Name | Dana Reyes", or "Budget | $10k / *$25k* / $50k" for choices with one picked."""
    meta, rows = parts(block, ("title", "text", "button", "pop"))
    out = ""
    for n, row in enumerate(rows):
        label, val = cells(row)[:2]
        opts = [o.strip() for o in val.split(" / ")]
        if len(opts) > 1:
            body = '<span class="bl-v-opts">' + "".join(f'<i class="{"is-on" if o.startswith("*") else ""}">{esc(o.strip("*"))}</i>' for o in opts) + "</span>"
        else:
            body = f'<span class="bl-v-in"><i class="bl-ty" style="--c:{max(len(val), 1)}">{esc(val)}</i></span>'
        out += f'<div class="bl-v-row" style="--i:{n}"><small>{inline(label)}</small>{body}</div>'
    text = f'<p class="bl-v-sub">{inline(meta["text"])}</p>' if meta.get("text") else ""
    card = f'<div class="bl-v-card"><p class="bl-v-h">{inline(meta["title"])}</p>{text}{out}<span class="bl-v-btn" style="--i:{len(rows)}">{esc(meta.get("button", "Send"))}</span></div>'
    return wrap("form", f'<div class="bl-stage">{card}{pop(meta, inline)}</div>')


def email(name, block, inline):
    meta, rows = parts(block, ("from", "subject", "photo", "button", "pop"))
    who = meta.get("from", "You")
    btn = f'<span class="bl-v-btn" style="--i:{len(rows) + 1}">{esc(meta["button"])}</span>' if meta.get("button") else ""
    pic = f'<div class="bl-v-pic" style="--i:0">{kit.photo(meta["photo"])}</div>' if meta.get("photo") else ""
    body = pic + "".join(f'<p style="--i:{n + 1}">{inline(r)}</p>' for n, r in enumerate(rows))
    card = (f'<div class="bl-v-card"><div class="bl-v-mailh"><span class="bl-v-ic">{icon("mail")}</span><span><b>{inline(meta["subject"])}</b><small>From {inline(who)}</small></span></div>'
            f'<div class="bl-v-mailb">{body}{btn}</div></div>')
    return wrap("email", f'<div class="bl-stage">{card}{pop(meta, inline)}</div>')


NETWORKS = {"linkedin": "LinkedIn", "instagram": "Instagram", "facebook": "Facebook", "x": "X", "tiktok": "TikTok", "youtube": "YouTube", "threads": "Threads", "pinterest": "Pinterest"}
NETWORKS = {k: v for k, v in NETWORKS.items() if (kit.ROOT / "assets" / "logos" / f"{k}.svg").exists()}
network = lambda n: f'<img src="/assets/logos/{n}.svg" alt="{NETWORKS[n]}" width="20" height="20" loading="lazy">'


def post(name, block, inline):
    """:::post linkedin, then from, when, photo (all optional but from) and the post's own lines."""
    pick("post", name, NETWORKS)
    meta, rows = parts(block, ("from", "when", "photo", "pop"))
    when = f'<span class="bl-v-when">{icon("cal")}{inline(meta["when"])}</span>' if meta.get("when") else ""
    pic = f'<div class="bl-v-pic" style="--i:{len(rows)}">{kit.photo(meta["photo"])}</div>' if meta.get("photo") else ""
    card = (f'<div class="bl-v-card"><div class="bl-v-mailh"><span class="bl-v-ic">{network(name)}</span><span><b>{inline(meta["from"])}</b><small>{NETWORKS[name]}</small></span>{when}</div>'
            f'<div class="bl-v-mailb">{"".join(f'<p style="--i:{n}">{inline(r)}</p>' for n, r in enumerate(rows))}{pic}</div></div>')
    return wrap("post", f'<div class="bl-stage">{card}{pop(meta, inline)}</div>')


def week(name, block, inline):
    """Rows: "Mon | linkedin | How the menu started | 9:00": a day, a network or an icon, what it is, and a time or detail."""
    meta, rows = parts(block, ("title", "pop"))
    li = ""
    for n, row in enumerate(rows):
        day, ic, bold, small = (cells(row) + [""])[:4]
        mark = network(ic) if ic in NETWORKS else icon(pick("week", ic, ICONS))
        li += f'<li><small>{inline(day)}</small><div style="--i:{n}"><span class="bl-v-wk">{mark}</span><b>{inline(bold)}</b>{f"<i>{inline(small)}</i>" if small else ""}</div></li>'
    head = f'<p class="bl-v-h">{inline(meta["title"])}</p>' if meta.get("title") else ""
    return wrap("week", f'<div class="bl-stage">{head}<ol style="--n:{len(rows)}">{li}</ol>{pop(meta, inline)}</div>', " bl-v-week--row" if len(rows) <= 5 else "")


def chat(name, block, inline):
    """Lines: "Dana: Hi, how much is…" for them, "You: …" for the reader's side."""
    meta, rows = parts(block, ())
    li = ""
    for n, r in enumerate(rows):
        who, _, said = r.partition(":")
        li += f'<li class="{"is-you" if who.strip() == "You" else ""}" style="--i:{n * 2}"><small>{esc(who.strip())}</small><span>{inline(said.strip())}</span></li>'
    return wrap("chat", f'<div class="bl-stage"><ul>{li}</ul></div>')


def score(name, block, inline):
    meta, rows = parts(block, ("title", "verdict"))
    rows = [cells(r) for r in rows]
    total = sum(int(re.sub(r"[^\d-]", "", r[1].replace("−", "-"))) for r in rows)
    li = "".join(f'<li style="--i:{n}"><span>{inline(r[0])}</span><b class="{"is-minus" if "-" in r[1] or "−" in r[1] else ""}">{esc(r[1])}</b></li>' for n, r in enumerate(rows))
    end = f'<p class="bl-v-total" style="--i:{len(rows)}"><span><small>Score</small><b data-count>{total}</b></span><em>{inline(meta.get("verdict", ""))}</em></p>'
    card = f'<div class="bl-v-card"><p class="bl-v-h">{inline(meta["title"])}</p><ul>{li}</ul>{end}</div>'
    return wrap("score", f'<div class="bl-stage">{card}</div>')


def board(name, block, inline):
    """A filled-in screen. Rows: "Sam Reed | Classics | +Subscribed". A cell can open with + (good), - (needs a look), ~ (waiting) or
    # (a tag) for a colored label, be a bar ("60%", or "14 of 30"), or open with a network ("instagram: The red machine").
    "group: This week" starts a new part."""
    groups, one = [["", []]], {}
    for line in block:
        k, sep, v = line.partition(":")
        if sep and k.strip() in ("title", "columns", "pop"):
            one[k.strip()] = v.strip()
        elif sep and k.strip() == "group":
            groups.append([v.strip(), []])
        else:
            groups[-1][1].append(cells(line))
    groups = [g for g in groups if g[1]]
    rows = [row for _, g in groups for row in g]
    head = cells(one["columns"])
    if any(len(row) != len(head) for row in rows):
        raise SystemExit(f":::board {one['title']}: every row needs {len(head)} cells, like the columns")
    tone = {"+": "good", "-": "look", "~": "wait", "#": "tag"}

    def cell(c):
        n = re.fullmatch(r"(\d+)%", c) or re.fullmatch(r"(\d+) of (\d+)", c)
        if n:
            part = int(n[1]) if c.endswith("%") else round(100 * int(n[1]) / int(n[2]))
            return f'<span class="bl-b-bar"><i style="--w:{min(part, 100)}%"></i></span><em>{esc(c)}</em>'
        if c[:1] in tone and len(c) > 1:
            return "".join(f'<span class="bl-b-tag bl-b-tag--{tone[c[0]]}">{inline(x.strip())}</span>' for x in c[1:].split(" / "))
        net, sep, said = c.partition(":")
        return f"{network(net)}<span>{inline(said.strip())}</span>" if sep and net in NETWORKS else f"<span>{inline(c)}</span>"

    # A phone has no room for the line of column names, so there each value carries its own (assets/blog.css).
    named = lambda n: f' data-h="{esc(head[n])}"' if n and len(head) > 2 else ""
    bar = lambda n: any(re.fullmatch(r"\d+(%| of \d+)", row[n]) for row in rows)
    width = lambda n: min(max(max(len(row[n]) for row in rows), len(head[n]), 20 if bar(n) else 11), 34)
    out, i = f'<li class="bl-b-head" aria-hidden="true">{"".join(f"<small>{inline(h)}</small>" for h in head)}</li>', 0
    for g, rs in groups:
        if g:
            out += f'<li class="bl-b-group">{inline(g)}</li>'
        for row in rs:
            out += f'<li class="bl-b-row" style="--i:{i}">{"".join(f"<div{named(n)}>{cell(c)}</div>" for n, c in enumerate(row))}</li>'
            i += 1
    cols = " ".join(f"minmax(0, {width(n)}fr)" for n in range(len(head)))
    card = f'<div class="bl-b"><div class="bl-b-bar3" aria-hidden="true"><i></i><i></i><i></i></div><p class="bl-v-h">{inline(one["title"])}</p><ul style="--cols:{cols}">{out}</ul></div>'
    return wrap("board", f'<div class="bl-stage">{card}{pop(one, inline)}</div>')


# Banners ---------------------------------------------------------------------------------------------------------

PEOPLE = ("woman-laptop-smile", "two-women-red-laptop", "man-big-laugh", "man-smiling-office", "woman-scarf-phone", "team-lunch", "two-men-cafe", "woman-laughing-laptop",
          "man-plants-desk", "consult", "shop", "man-denim-shirt", "woman-glasses-laptop", "teams")
FORM_ASKS = ("A quote form for kitchen remodels", "A demo request form with 4 questions", "A sign-up form for our spring class", "An intake form for new clients",
             "A feedback form for our cafe", "A short survey for new customers", "A short contact form in our brand", "A waitlist form for our launch")
ALL_ASKS = ("Write a welcome email for new subscribers", "Plan a week of LinkedIn posts for us", "A form for our spring tasting night", "Write an email that wins back quiet customers",
            "Turn our launch into five social posts", "Plan a campaign for our summer sale")


def banner(style: str, title: str, text: str, label: str, href: str, inline, what: str = "", asks=FORM_ASKS[:3]) -> str:
    """what: the drawing, photo or picture on it."""
    out = "" if re.match(r"(/|https://(app\.)?tryclaritia\.com)", href) else ' target="_blank" rel="noopener"'
    arrow = icon("arrow", "i s14 arr")
    if style == "prompt":
        go = (f'<a class="bl-ask" href="{esc(href)}" aria-label="{esc(label)}"><span class="bl-ask__t" data-asks="{esc("|".join(asks))}" aria-hidden="true">{esc(asks[0])}</span>'
              f'<span class="bl-ask__b">{esc(label)}{arrow}</span></a>')
        pic = ""
    else:
        go = f'<a class="btn {"btn--primary" if style in ("drawing", "picture") else "bl-white"} btn--lg" href="{esc(href)}"{out}>{esc(label)}{arrow}</a>'
        pic = {"drawing": lambda: drawing(what), "photo": lambda: kit.photo(what), "picture": lambda: f'<img src="{esc(what)}" alt="" loading="lazy">'}[style]()
        pic = f'<div class="bl-ban__p"{"" if style == "photo" else " aria-hidden=true"}>{pic}</div>'
    return (f'<aside class="bl-vis bl-ban bl-ban--{style}" aria-label="{esc(label)}"><div class="bl-ban__t"><p class="bl-ban__h">{inline(title)}</p>'
            f'<p class="bl-ban__s">{inline(text)}</p>{go}</div>{pic}</aside>')


def written_banner(name, block, inline):
    meta, rest = parts(block, ("title", "text", "button", "link", "show", "asks"))
    pick("banner", name, ("drawing", "photo", "prompt", "picture"))
    if name == "photo":
        kit.source(meta["show"])
    return banner(name, meta["title"], meta.get("text", ""), meta.get("button", "Try Claritia free"), meta.get("link", SIGNUP), inline, meta.get("show", "envelope"),
                  tuple(cells(meta["asks"])) if meta.get("asks") else FORM_ASKS[:3])


turn = lambda asks, seed: tuple((asks * 2)[seed % len(asks):][:3])  # three ideas, starting at a different one in each post


def auto_banner(n: int, seed: int, title: str, text: str, label: str, href: str, inline, forms: bool) -> str:
    """The "Try Claritia free" line in a post: the first is a drawing, the second a photo, the third a prompt that types."""
    style = ("drawing", "photo", "prompt")[n % 3]
    draw = (("build", "golive", "collect", "contact") if forms else ("envelope", "plan", "nurture", "attract"))[seed % 4]
    return banner(style, title, text, label, href, inline, draw if style == "drawing" else PEOPLE[seed % len(PEOPLE)], turn(FORM_ASKS if forms else ALL_ASKS, seed))


BLOCKS = {"figure": figure, "window": window, "photo": photo, "steps": steps, "workflow": workflow, "compare": compare, "stats": stats, "form": form, "email": email, "post": post, "week": week,
          "chat": chat, "board": board, "score": score, "banner": written_banner}
