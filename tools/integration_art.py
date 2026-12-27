"""Drawn windows for the integration pages: each one looks like the tool it is about, with sample data in it.
tools/integration_uses/ puts these parts together, three pictures for every tool. All of it stacks in normal flow, so
words can't collide, and it reads complete with no JavaScript. Styles are the iv- parts of assets/integrations.css."""
import re

import home_workspace as ws
from home_workspace import at, tag

_i = lambda n: f'<svg class="i" aria-hidden="true"><use href="#sp-{n}"/></svg>'
_p = lambda d: f'<svg class="i" viewBox="0 0 24 24" aria-hidden="true">{d}</svg>'
IC = {n: _i(n) for n in ("mail", "form", "check", "cal", "users", "flow", "spark", "chart", "pen", "search", "send", "bolt", "flag", "lock", "page", "link", "globe", "star", "heart", "bell", "list", "plus", "chat", "layers", "grid")}
IC |= {
    "folder": _p('<path d="M3 7a2 2 0 0 1 2-2h4l2 2.5h8a2 2 0 0 1 2 2V17a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/>'),
    "file": _p('<path d="M7 3h7l5 5v11a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2zM14 3v5h5"/>'),
    "card": _p('<rect x="3" y="5" width="18" height="14" rx="2.5"/><path d="M3 10h18M7 15h4"/>'),
    "phone": _p('<path d="M5 4h4l1.6 4.2-2 1.6a12 12 0 0 0 5.6 5.6l1.6-2L20 15v4a1.6 1.6 0 0 1-1.7 1.6A15.6 15.6 0 0 1 3.4 5.7 1.6 1.6 0 0 1 5 4z"/>'),
    "bag": _p('<path d="M5 8h14l-1 12H6zM9 8V6.5a3 3 0 0 1 6 0V8"/>'),
    "eye": _p('<path d="M2.5 12S6 5.5 12 5.5 21.5 12 21.5 12 18 18.5 12 18.5 2.5 12 2.5 12z"/><circle cx="12" cy="12" r="2.8"/>'),
    "clock": _p('<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/>'),
    "db": _p('<ellipse cx="12" cy="6" rx="7" ry="3"/><path d="M5 6v12c0 1.7 3.1 3 7 3s7-1.3 7-3V6M5 12c0 1.7 3.1 3 7 3s7-1.3 7-3"/>'),
    "key": _p('<circle cx="8" cy="15" r="4"/><path d="M11 12l8-8M16 7l3 3"/>'),
}
CL = '<i class="iv-cl"><svg aria-hidden="true"><use href="#mark"/></svg></i>'
lg = lambda n, s=20: f'<img class="iv-lg" src="/assets/logos/{n}" alt="" width="{s}" height="{s}" loading="lazy">'
face = lambda n, c="": f'<img class="iv-av {c}" src="/assets/photos/faces/{n}.webp" alt="" width="32" height="32" loading="lazy">'
shot = lambda n, c="": f'<img class="iv-shot {c}" src="/assets/photos/sm/{n}.webp" alt="" loading="lazy">'
two = lambda b, s="": f"<span><b>{b}</b>" + (f"<small>{s}</small>" if s else "") + "</span>"


def scene(*parts, wide=False):
    return f'<div class="iv{" iv--w" if wide else ""}">{"".join(parts)}</div>'


def cap(d, text):
    """A small line over a card that says where you are."""
    return at(d, text, "iv-cap", "p")


def win(logo, title, *body, right="", cls="", d=None):
    top = f'<div class="iv-bar">{lg(logo) if logo else CL}<b>{title}</b><span>{right}</span></div>'
    html = f'{top}{"".join(body)}'
    return at(d, html, f"rw-c iv-win {cls}") if d is not None else f'<div class="rw-c iv-win {cls}">{html}</div>'


def wire(d):
    return at(d, '<svg viewBox="0 0 2 26" aria-hidden="true"><path d="M1 0V26"/><path class="go" d="M1 0V26"/></svg>', "iv-wire")


def said(d, mark, b, s=""):
    """What Claritia or the tool did, on its own line under the window."""
    return at(d, mark + two(b, s), "rw-c iv-said")


def form(d, title, fields, btn, right=""):
    """What the visitor fills in."""
    li = "".join(f"<p><small>{a}</small><span>{b}</span></p>" for a, b in fields)
    return at(d, f'<b class="iv-form__h">{title}</b><div class="iv-form__f">{li}</div><span class="iv-btn">{btn}</span>', "rw-c iv-form")


def rec(logo, who, name, sub, fields, feed=(), d=.2, right="", crumb="Contact"):
    """A record in a CRM: the person, their fields and what happened."""
    f = "".join(at(d + .5 + n * .16, f"<small>{a}</small><b>{b}</b>", "iv-kv") for n, (a, b) in enumerate(fields))
    t = "".join(at(d + 1.4 + n * .35, f"{ic}{two(b, s)}", "iv-ev") for n, (ic, b, s) in enumerate(feed))
    return win(logo, crumb, at(d, f"{face(who)}{two(name, sub)}", "iv-who"), f'<div class="iv-kvs">{f}</div>', f'<div class="iv-feed">{t}</div>' if t else "", right=right)


def board(logo, title, cols, col, new, d=1.1, right="", mark=""):
    """A board with its columns; the new card lands in column `col`."""
    _c = lambda c: f"<b>{c[0]}</b><small>{c[1]}</small>" + (f'<span class="iv-card__f">{c[2]}</span>' if len(c) > 2 else "")
    out = ""
    for n, (name, cards) in enumerate(cols):
        fresh = at(d, _c(new), "iv-card is-new") if n == col else ""
        out += f'<div class="iv-col"><p>{name}<small>{len(cards) + (n == col)}</small></p>{fresh}{"".join(f"""<div class="iv-card">{_c(c)}</div>""" for c in cards)}</div>'
    return win(logo, title, f'<div class="iv-board">{out}</div>', right=right, cls="iv-win--board")


def sheet(logo, title, cols, rows, new=1, d=.8, right="", w=None, letters=False, mono=False):
    """A sheet or table. The last `new` rows arrive one at a time."""
    w = w or " ".join(["minmax(0,1fr)"] * len(cols))
    head = ""
    if letters:
        head = f'<p class="iv-tr iv-tr--l">{"".join(f"<span>{chr(65 + n)}</span>" for n in range(len(cols)))}</p>'
    head += f'<p class="iv-tr iv-tr--h">{"".join(f"<span>{c}</span>" for c in cols)}</p>'
    body = ""
    for n, r in enumerate(rows):
        cells = "".join(f"<span>{c}</span>" for c in r)
        k = n - (len(rows) - new)
        body += at(d + k * .55, cells, "iv-tr is-new", "p") if k >= 0 else f'<p class="iv-tr">{cells}</p>'
    return win(logo, title, f'<div class="iv-sheet{" iv-sheet--m" if mono else ""}" style="--cols:{w}">{head}{body}</div>', right=right, cls="iv-win--sheet")


def chat(logo, team, rooms, on, msgs, skin="slack", hash="#"):
    """A team chat: rooms on the left, messages on the right. msgs: (delay, picture, name, time, html)."""
    side = "".join(f'<span class="{"on" if n == on else ""}">{hash} {r}</span>' for n, r in enumerate(rooms))
    m = "".join(at(d, f'{p}<div><p><b>{name}</b><small>{t}</small></p>{html}</div>', "iv-msg") for d, p, name, t, html in msgs)
    return f'<div class="rw-c iv-chat iv-chat--{skin}"><div class="iv-chat__s"><p>{lg(logo)}<b>{team}</b></p>{side}</div><div class="iv-chat__m"><p class="iv-chat__h"><b>{hash} {rooms[on]}</b></p>{m}</div></div>'


def quote(*pairs):
    """Answers inside a message."""
    return '<div class="iv-q">' + "".join(f"<p><small>{a}</small><b>{b}</b></p>" for a, b in pairs) + "</div>"


react = lambda d, *xs: at(d, "".join(f"<i>{x}</i>" for x in xs), "iv-react", "p")
line = lambda t: f"<p>{t}</p>"


def ticket(logo, subject, who, name, sub, body, answers, reply=None, d=.2, right=""):
    a = "".join(at(d + .6 + n * .2, f"<small>{x}</small><b>{y}</b>", "iv-kv") for n, (x, y) in enumerate(answers))
    r = at(d + 1.9, f'{face(reply[0])}<div><p><b>{reply[1]}</b><small>{reply[2]}</small></p><p>{reply[3]}</p></div>', "iv-msg iv-msg--r") if reply else ""
    return win(logo, subject, at(d, f'{face(who)}<div><p><b>{name}</b><small>{sub}</small></p><p>{body}</p></div>', "iv-msg"), f'<div class="iv-kvs">{a}</div>', r, right=right)


def phone(name, sub, msgs, skin="sms", pic=None):
    """A phone's messages. msgs: (delay, "in" or "out", words); "out" is from the business and sits on the left."""
    b = "".join(at(d, t, f"iv-b iv-b--{side}") for d, side, t in msgs)
    return f'<div class="rw-c iv-phone iv-phone--{skin}"><p class="iv-phone__h">{pic or CL}{two(name, sub)}</p><div class="iv-phone__b">{b}</div></div>'


def paper(logo, crumb, title, lines, sign=None, d=.4, right="", photo=None):
    """A document. Words in [brackets] are the answers that go into the template."""
    k = [0]

    def put(m):
        k[0] += 1
        return at(d + k[0] * .3, m[1], "iv-fill", "mark")
    body = "".join(f"<p>{re.sub(r'\[(.+?)\]', put, x)}</p>" for x in lines)
    s = at(d + k[0] * .3 + .5, f'<small>Signature</small><b>{sign[0]}</b><span>{IC["check"]}{sign[1]}</span>', "iv-sign") if sign else ""
    return win(logo, crumb, f'<div class="iv-paper">{shot(photo) if photo else ""}<h4>{re.sub(r"\[(.+?)\]", put, title)}</h4>{body}{s}</div>', right=right)


def files(logo, crumb, folders, inside=None, d=.4, right=""):
    """Folders in a drive; the first is new. inside: (name, note, picture or "") for the files in it."""
    f = "".join((at(d, f'{IC["folder"]}{two(a, b)}{tag("New")}', "iv-fold is-new") if n == 0 else f'<div class="iv-fold">{IC["folder"]}{two(a, b)}</div>') for n, (a, b) in enumerate(folders))
    t = ""
    if inside:
        t = '<div class="iv-files">' + "".join(at(d + .5 + n * .25, (shot(p) if p else f'<i>{IC["file"]}</i>') + two(a, b), "iv-file") for n, (a, b, p) in enumerate(inside)) + "</div>"
    return win(logo, crumb, t if folders == () else f + t, right=right)


def area(points, d=.5, labels=(), marks=()):
    """A line that draws itself. points 0 to 100; labels go under it."""
    n = len(points) - 1
    xy = [(i * 400 / n, 118 - p * 1.05) for i, p in enumerate(points)]
    path = "M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in xy)
    dots = "".join(f'<path class="pt" d="M{xy[i][0]:.0f} {xy[i][1]:.0f}h.01"/>' for i in marks)
    lab = "".join(f"<small>{x}</small>" for x in labels)
    return (f'<div class="iv-area" style="--d:{d}"><svg viewBox="-6 0 412 126" preserveAspectRatio="none" aria-hidden="true"><path class="gr" d="M0 40H400M0 80H400M0 119H400"/>'
            f'<path class="ar" d="{path} L400 120 L0 120Z"/><path class="ln" d="{path}"/>{dots}</svg><p>{lab}</p></div>')


def big(d, label, n, more=""):
    return at(d, f"<small>{label}</small><p><b>{n}</b>{f'<em>{more}</em>' if more else ''}</p>", "iv-big")


def rank(items, d=.4, unit=""):
    """Bars, longest first. items: (picture, name, number shown, width in percent)."""
    return '<div class="iv-rank">' + "".join(at(d + n * .18, f'{p}<b>{a}</b><span class="iv-m"><i style="--w:{w}%;--d:{d + n * .18 + .2:.2f}"></i></span><b class="iv-num">{v}</b>', "iv-rk") for n, (p, a, v, w) in enumerate(items)) + "</div>"


def funnel(steps, d=.4):
    """Tall bars that get shorter: (name, number, percent)."""
    return '<div class="iv-fun">' + "".join(f'<div>{at(d + n * .35, f"<b>{v}</b>", "", "p")}<span><i style="--h:{h}%;--d:{d + n * .35:.2f}"></i></span><small>{a}</small></div>' for n, (a, v, h) in enumerate(steps)) + "</div>"


def stream(events, d=.3):
    """Events as they come in: (name, who, note)."""
    return '<div class="iv-stream">' + "".join(at(d + n * .4, f'<i></i>{two(a, b)}<small>{c}</small>', "iv-se") for n, (a, b, c) in enumerate(events)) + "</div>"


def rows(items, d=.3, gap=.22):
    """Plain rows: (picture, bold, small, what goes on the right)."""
    return '<div class="iv-rows">' + "".join(at(d + n * gap, f'{p}{two(a, b)}<span class="iv-r">{r}</span>', "iv-row") for n, (p, a, b, r) in enumerate(items)) + "</div>"


def stats(items, d=.3):
    return '<div class="iv-stats">' + "".join(at(d + n * .15, f"<small>{a}</small><b>{b}</b>", "") for n, (a, b) in enumerate(items)) + "</div>"


def pay(d, logo, title, lines, total, btn, note=""):
    li = "".join(f"<p><span>{a}</span><b>{b}</b></p>" for a, b in lines)
    return at(d, f'<b class="iv-form__h">{title}</b><div class="iv-sum">{li}<p class="t"><span>{total[0]}</span><b>{total[1]}</b></p></div><span class="iv-btn">{lg(logo, 18) if logo else ""}{btn}</span>' + (f"<small>{note}</small>" if note else ""), "rw-c iv-form")


def mail(d, frm, subject, head, text, btn, photo=None):
    return at(d, f'<p class="iv-mail__s">{CL}{two(frm, subject)}</p>{shot(photo) if photo else ""}<div class="iv-mail__b"><h4>{head}</h4><p>{text}</p><span class="iv-btn">{btn}</span></div>', "rw-c iv-mail")


def site(url, brand, photo, head, text, box, d=.3):
    """The person's own website, with the form on it."""
    return (f'<div class="rw-c iv-site"><p class="iv-url"><i></i><i></i><i></i><span>{url}</span></p><div class="iv-site__n"><b>{brand}</b><span></span><span></span><span></span></div>'
            f'<div class="iv-site__h">{shot(photo)}<div><h4>{head}</h4><p>{text}</p></div></div>{at(d + .6, box, "iv-site__f")}</div>')


def mini(fields, btn):
    return "".join(f"<p><small>{a}</small><span>{b}</span></p>" for a, b in fields) + f'<span class="iv-btn">{btn}</span>'


def code(title, text, d=.2, ok=""):
    """Code. **bold** words are colored."""
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", text)
    return at(d, f'<p><i></i><i></i><i></i><span>{title}</span></p><pre>{t}</pre>' + (at(d + .9, IC["check"] + ok, "iv-code__ok", "span") if ok else ""), "rw-c iv-code")


def flow(*nodes, d=.2):
    """A workflow, top to bottom: (picture, bold, small)."""
    n = [at(d + k * .4, f'<i>{p}</i>{two(a, b)}', "rw-c iv-node") for k, (p, a, b) in enumerate(nodes)]
    return '<div class="iv-flow">' + "".join(x + (wire(d + k * .4 + .2) if k < len(n) - 1 else "") for k, x in enumerate(n)) + "</div>"


def hub(top, outs, d=.3):
    """One source, and everything it reaches."""
    o = "".join(at(d + .7 + n * .15, f"{p}{two(a, b)}", "rw-c iv-out") for n, (p, a, b) in enumerate(outs))
    return f'{at(d, f"<i>{top[0]}</i>{two(top[1], top[2])}", "rw-c iv-node")}{wire(d + .3)}<div class="iv-outs">{o}</div>'
