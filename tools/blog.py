"""Builds the blog: /blog and one page per post at /blog/<slug>, each with its cover drawn from tools/blog-cover.html.

A post is a Markdown file in blog/posts/<slug>.md that starts with a few lines between --- marks:

    ---
    title: How to route demo requests to the right rep
    seo_title: Route demo requests   # only when the title is over 49 characters and shortens badly by itself (seo_titles)
    description: One or two sentences for search results and link previews.
    category: Forms
    kind: form               # the cover's scene: form, meeting, workflow, integration, route, robin, logic,
                             # email, social, campaign, price, versus or switch
    date: 2026-11-06
    author: Vincent Nguyen
    logo: /assets/logos/hubspot.svg   # integration covers only
    name: HubSpot                     # integration covers only
    logos: /assets/logos/klaviyo.png, /assets/logos/mailchimp.svg   # versus, price and switch covers
    ---

Then the post in plain Markdown: ## headings, paragraphs, - and 1. lists, **bold**, *italic*, [links](...), `code`,
> quotes and ![pictures](...), and ":::name" blocks for charts and the pictures in tools/blog_visuals.py. Run: python3 tools/blog.py (it draws a cover only when the post's cover lines change)."""
import datetime, hashlib, html, json, pathlib, re, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import blog_visuals as vis  # noqa: E402
import kit  # noqa: E402
import sample  # noqa: E402
import shell  # noqa: E402
import products as px  # noqa: E402

esc, I, frame = px.esc, px.I, px.frame
SITE = shell.SITE
BLOG_V = 14
POSTS = ROOT / "blog" / "posts"


# Markdown, the small part posts use ------------------------------------------------------------------------------

def img_size(src: str) -> str:
    """ width="..." height="..." for an image in the site's folder, or nothing if it can't be read."""
    f = ROOT / src.lstrip("/")
    try:
        from PIL import Image
        with Image.open(f) as im:
            return f' width="{im.width}" height="{im.height}"'
    except Exception:
        return ""


def inline(t: str) -> str:
    t = html.escape(t, quote=False)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    # Images from the site's own folder get their real size, so the page doesn't shift while they load.
    t = re.sub(r"!\[([^\]]*)\]\((/assets/[^)\s]+)\)", lambda m: f'<img src="{m.group(2)}" alt="{m.group(1)}"{img_size(m.group(2))} loading="lazy">', t)
    t = re.sub(r"!\[([^\]]*)\]\(([^)\s]+)\)", r'<img src="\2" alt="\1" loading="lazy">', t)
    # Links to other sites open in a new tab (Claritia's own app and site stay in this one).
    t = re.sub(r"\[([^\]]+)\]\((https?://(?![^/)]*tryclaritia\.com)[^)\s]+)\)", r'<a href="\2" target="_blank" rel="noopener">\1</a>', t)
    t = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", r'<a href="\2">\1</a>', t)
    t = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<![*\w])\*([^*]+)\*(?!\*)", r"<em>\1</em>", t)
    return t


# A quote that is just "**[Try Claritia free](signup link)** to ..." becomes a banner people can click.
FORMS_SUB = "Forms and follow-up emails in one app. 14‑day free trial, no card needed."
WHOLE_SUB = "Email, social, forms and campaigns in one place. 14‑day free trial, no card needed."
CTA_RE = re.compile(r"^>\s*\*\*\[([^\]]+)\]\((https://app\.tryclaritia\.com/[^)\s]*)\)\*\*\s*(.*)$")


def cta_banner(block: list, sub: str = FORMS_SUB, n: int = 0, seed: int = 0):
    if len(block) != 1:
        return None
    m = CTA_RE.match(block[0].strip())
    if not m:
        return None
    label, href, rest = m.group(1), m.group(2), m.group(3).strip()
    for lead in ("to ", "and "):
        if rest.startswith(lead):
            rest = rest[len(lead):]; break
    else:
        rest = "Start free " + rest if rest else "Start free today."
    head = rest[:1].upper() + rest[1:]
    if not head.endswith((".", "!", "?")):
        head += "."
    return vis.auto_banner(n, seed, head, sub, label, href, inline, sub == FORMS_SUB)


# Charts --------------------------------------------------------------------------------------------------------

def chart(block: list) -> str:
    """Bars drawn in HTML, so the words stay readable on a phone. Lines: title, unit ($ goes before the number, anything
    else after it), note, series (names split by |, for two to four bars a row), pick (the row to show in green), then
    one "label: number" or "label: number | number" per row."""
    meta, rows = {}, []
    for line in block:
        key, _, val = line.partition(":") if not re.search(r":\s*-?[\d.,|\s]+$", line) else ("", "", "")
        if key.strip() in ("title", "unit", "note", "series", "pick"):
            meta[key.strip()] = val.strip(); continue
        label, _, nums = line.rpartition(":")
        rows.append((label.strip(), [float(n.replace(",", "")) if n.strip() else None for n in nums.split("|")]))
    names = [s.strip() for s in meta.get("series", "").split("|") if s.strip()]
    if not rows or not meta.get("title"):
        raise SystemExit(":::chart needs a title and rows")
    if names and any(len(v) != len(names) for _, v in rows):
        raise SystemExit(f":::chart {meta['title']}: every row needs {len(names)} numbers (leave a blank between | | when there is none)")
    # Green is Claritia's in every chart, so a reader never has to relearn the colors. The others go blue, orange, then purple.
    rest = iter(("s2", "s3", "s4"))
    if sum(not n.startswith("Claritia") for n in names) > 3:
        raise SystemExit(f":::chart {meta['title']}: Claritia and three others at most, because there are four bar colors")
    tones = ["s1" if n.startswith("Claritia") else next(rest) for n in names]
    top = max(n for _, v in rows for n in v if n is not None) or 1
    unit = meta.get("unit", "$")
    show = lambda n: (lambda s: f"{unit}{s}" if unit == "$" else f"{s}{unit}")(f"{n:,.0f}" if n == int(n) else f"{n:,.2f}")
    out = []
    for label, vals in rows:
        bars = ""
        for i, n in enumerate(vals):
            tone = tones[i] if names else ("s2" if not meta.get("pick") else "s1" if label == meta["pick"] else "s0")
            who = f'<span class="sr-only">{esc(names[i])}: </span>' if names else ""
            bars += (f'<span class="bl-bar bl-bar--{tone}"><i style="width:{max(n / top * 100, .6):.1f}%"></i><b>{who}{show(n)}</b></span>'
                     if n is not None else f'<span class="bl-bar bl-bar--none">{who}<b>No plan at this size</b></span>')
        out.append(f'<div class="bl-chart__row" role="listitem"><span class="bl-chart__l">{inline(label)}</span><span class="bl-chart__b">{bars}</span></div>')
    key = ('<div class="bl-chart__key">' + "".join(f'<span><i class="{tones[i]}"></i>{esc(n)}</span>' for i, n in enumerate(names)) + "</div>") if names else ""
    if meta.get("note"):
        raise SystemExit(f"charts have no captions, so put this in the title or the text: {meta['note'][:80]}")
    return f'<figure class="bl-chart"><p class="bl-chart__t">{inline(meta["title"])}</p>{key}<div role="list">{"".join(out)}</div></figure>'


# Boxes made of words: ":::answer" (the short answer), ":::note Title", ":::copy Title" (a message to copy) and ":::checklist Title".
BOXES = {"answer": "The short answer", "note": "Good to know", "copy": "Copy this", "checklist": "Checklist"}


def box(kind: str, title: str, block: list) -> str:
    head = f'<p class="bl-box__t">{inline(title or BOXES[kind])}</p>'
    if kind == "copy":
        words = "".join(f'<p>{"<br>".join(inline(l) for l in para.splitlines())}</p>' for para in re.split(r"\n{2,}", "\n".join(block).strip()))
        return (f'<div class="bl-box bl-box--copy"><div class="bl-box__h">{head}<button type="button" class="bl-copy" hidden>Copy</button></div>'
                f'<div class="bl-box__copy">{words}</div></div>')
    inner = md("\n".join(block))[0]
    return f'<div class="bl-box bl-box--{kind}">{head}{inner}</div>'


def md(text: str, sub: str = FORMS_SUB, seed: int = 0):
    """The post's HTML and its headings (for the contents list)."""
    out, heads, para, lst = [], [], [], None
    ids, ctas = {}, 0

    def flush():
        nonlocal para, lst
        if para:
            out.append(f"<p>{inline(' '.join(para))}</p>")
            para = []
        if lst:
            tag, items = lst
            # The list under "**Pros:**" or "**Where Buffer shines:**" gets ticks, and the one under "**Cons:**" or "**What could be improved:**" gets dashes.
            side = re.match(r"<p><strong>(?:(Pros|Where [^<]+ shines?)|Cons|What could be improved):</strong></p>$", out[-1]) if out else None
            out.append(f"<{tag}" + (f' class="bl-{"pros" if side.group(1) else "cons"}"' if side else "") + ">" + "".join(f"<li>{inline(i)}</li>" for i in items) + f"</{tag}>")
            lst = None

    lines = text.splitlines()
    k = 0
    while k < len(lines):
        line = lines[k].rstrip()
        k += 1
        if not line.strip():
            flush(); continue
        # A chart or a picture from tools/blog_visuals.py: ":::chart" or ":::figure plan", its lines, then ":::".
        m = re.match(r"^:::([a-z]+)\s*(.*)$", line)
        if m:
            flush(); block = []
            while k < len(lines) and lines[k].strip() != ":::":
                if lines[k].strip() or m.group(1) in BOXES:
                    block.append(lines[k].strip())
                k += 1
            k += 1
            kind = m.group(1)
            if kind in BOXES:
                out.append(box(kind, m.group(2).strip(), block)); continue
            if kind != "chart" and kind not in vis.BLOCKS:
                raise SystemExit(f":::{kind}: pick one of chart, {', '.join([*BOXES, *vis.BLOCKS])}")
            out.append(chart(block) if kind == "chart" else vis.BLOCKS[kind](m.group(2).strip(), block, inline))
            continue
        # A table: a | row, a |---| row, then more | rows.
        if line.lstrip().startswith("|") and k < len(lines) and re.match(r"^\s*\|?\s*:?-{2,}", lines[k]):
            flush()
            cells = lambda l: [c.strip() for c in l.strip().strip("|").split("|")]
            head = cells(line)
            k += 1
            body = []
            while k < len(lines) and lines[k].lstrip().startswith("|"):
                body.append(cells(lines[k])); k += 1
            out.append('<div class="bl-table"><table><thead><tr>' + "".join(f"<th>{inline(c)}</th>" for c in head) + "</tr></thead><tbody>"
                       + "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in body) + "</tbody></table></div>")
            continue
        m = re.match(r"^(#{2,4})\s+(.*)$", line)
        if m:
            flush()
            level, words = len(m.group(1)), m.group(2).strip()
            hid = re.sub(r"[^a-z0-9]+", "-", words.lower()).strip("-")
            ids[hid] = ids.get(hid, 0) + 1
            if ids[hid] > 1: hid += f"-{ids[hid]}"  # "Pros" comes up once for each tool
            if level == 2:
                heads.append((hid, words))
            out.append(f'<h{level} id="{hid}">{inline(words)}</h{level}>')
            continue
        m = re.match(r"^\s*(?:[-*]|(\d+)\.)\s+(.*)$", line)
        if m:
            if para:
                flush()
            tag = "ol" if m.group(1) else "ul"
            if not lst or lst[0] != tag:
                flush(); lst = (tag, [])
            lst[1].append(m.group(2)); continue
        if line.startswith(">"):
            # Lines in a row that start with > make one quote; a bare > line starts a new paragraph inside it.
            flush(); block = [line]
            while k < len(lines) and lines[k].startswith(">"):
                block.append(lines[k]); k += 1
            cta = cta_banner(block, sub, ctas, seed)
            if cta:
                ctas += 1
                out.append(cta); continue
            paras, cur = [], []
            for q in block:
                q = q[1:].strip()
                if q: cur.append(inline(q))
                elif cur: paras.append(cur); cur = []
            if cur: paras.append(cur)
            out.append("<blockquote>" + "".join(f"<p>{'<br>'.join(p)}</p>" for p in paras) + "</blockquote>"); continue
        if lst:
            flush()
        para.append(line.strip())
    flush()
    return "\n".join(out), heads


def read(path: pathlib.Path) -> dict:
    text = path.read_text()
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    if not m:
        raise SystemExit(f"{path.name}: start with --- lines (title, description, category, kind, date)")
    meta = {}
    for line in m.group(1).splitlines():
        if ":" in line and not line.strip().startswith("#"):
            k, v = line.split(":", 1)
            meta[k.strip()] = re.sub(r"\s+#.*$", "", v).strip().strip('"')
    for need in ("title", "description", "date"):
        if not meta.get(need):
            raise SystemExit(f"{path.name}: needs a {need}")
    body, heads = md(m.group(2), FORMS_SUB if meta.get("category", "Forms") in ("Forms", "Workflows", "Integrations") else WHOLE_SUB,
                     int(hashlib.sha1(path.stem.encode()).hexdigest()[:6], 16))
    words = len(re.sub(r"<[^>]+>", " ", body).split())
    return {**meta, "slug": path.stem, "body": body, "heads": heads, "minutes": max(1, round(words / 230)),
            "category": meta.get("category", "Guides"), "kind": meta.get("kind", "responses"),
            "day": datetime.date.fromisoformat(meta["date"]), "changed": datetime.date.fromisoformat(meta["updated"]) if meta.get("updated") else None}


# Covers ----------------------------------------------------------------------------------------------------------

def cover_lines(p: dict) -> tuple:
    """What the cover says, and a short key that changes when any of it does."""
    data = {k: p[k] for k in ("title", "category", "kind", "logo", "name", "logos") if p.get(k)}
    return data, hashlib.sha1((json.dumps(data, sort_keys=True) + (ROOT / "tools" / "blog-cover.html").read_text()).encode()).hexdigest()[:10]


def cover_fresh(p: dict) -> bool:
    """The server that publishes has no browser to draw with, so a cover has to be drawn and committed before it gets there."""
    stamp = ROOT / "blog" / p["slug"] / ".cover"
    return stamp.exists() and stamp.with_name("cover.png").exists() and stamp.read_text() == cover_lines(p)[1]


def cover(p: dict) -> str:
    """Draws the post's cover when its lines changed; answers its address."""
    data, key = cover_lines(p)
    folder = ROOT / "blog" / p["slug"]
    folder.mkdir(parents=True, exist_ok=True)
    png, stamp = folder / "cover.png", folder / ".cover"
    if not cover_fresh(p):
        subprocess.run(["node", str(ROOT / "tools" / "blog-cover.mjs"), json.dumps(data), str(png)], check=True)
        stamp.write_text(key)
    return f"/blog/{p['slug']}/cover.png?v={key}"


# Pages -----------------------------------------------------------------------------------------------------------

def page(path, title, desc, main, og_image=None, og_type="website", extra_ld=""):
    extra = f'<link rel="stylesheet" href="/assets/products.css?v={px.PX_V}">\n<link rel="stylesheet" href="/assets/blog.css?v={BLOG_V}">\n<script src="/assets/blog.js?v={BLOG_V}" defer></script>\n' + extra_ld
    if "rc-live" in main:  # the app windows' own styles
        extra = f'<link rel="stylesheet" href="/assets/recook/workspace.css?v={shell.RC_V}">\n' + extra
    return shell.head(title, desc, path, extra, og_image=og_image, og_type=og_type) + "\n" + shell.body((sample.ICONS if "#sp-" in main else "") + main)


def when(d: datetime.date) -> str:
    return f"{d.strftime('%B')} {d.day}, {d.year}"


def card(p: dict, big=False) -> str:
    return (f'<a class="bl-card{" bl-card--big" if big else ""}" href="/blog/{p["slug"]}">'
            f'<span class="bl-card__img"><img src="{p["cover"]}" alt="" width="1200" height="630" loading="lazy"></span>'
            f'<span class="bl-card__t"><span class="bl-meta"><b>{esc(p["category"])}</b>{esc(when(p["day"]))}</span>'
            f'<b class="bl-card__h">{esc(p["title"])}</b>' + (f'<span class="bl-card__d">{esc(p["description"])}</span>' if big else "") + "</span></a>")


def index(posts: list) -> str:
    head = kit.hero("Notes on forms,", "email and follow-up", "Guides on forms, email follow-up and campaigns, from the people who build Claritia.",
                    (("woman-scarf-phone", "clock", "8 min read", "Best with coffee"), ("two-men-cafe", "mail", "New guide", "Good reply rates, step by step")),
                    cta=f'<p class="sp-cta">{kit.own_ai(label=kit.USE_OWN)}</p>')
    if posts:
        cats = sorted({p["category"] for p in posts})
        chips = "".join(f'<button type="button" data-bl-cat="{esc(c)}">{esc(c)}</button>' for c in cats)
        grid = f"""    <div class="bl-list">
      {card(posts[0], big=True)}
      {'<div class="bl-chips" role="group" aria-label="Topics"><button type="button" data-bl-cat="" aria-pressed="true">All</button>' + chips + '</div>' if len(cats) > 1 else ''}
      <div class="bl-grid">{"".join(card(p) for p in posts[1:])}</div>
    </div>"""
    else:
        grid = f"""    <div class="bl-empty">
      <p>The first posts are on the way.</p>
      <div class="pd-ctas"><a class="btn btn--primary btn--lg" href="/templates">Browse form templates {I("arrow", "i s14 arr")}</a><a class="btn btn--ghost btn--lg" href="/integrations">See integrations</a></div>
    </div>"""
    script = """<script>(function(){var b=document.querySelectorAll('[data-bl-cat]');b.forEach(function(x){x.addEventListener('click',function(){var c=x.getAttribute('data-bl-cat');b.forEach(function(y){y.setAttribute('aria-pressed',y===x?'true':'false')});document.querySelectorAll('.bl-grid .bl-card').forEach(function(k){k.hidden=!!c&&k.querySelector('.bl-meta b').textContent!==c})})})})();</script>"""
    main = head + frame(grid) + kit.end("Enough reading?", "Go try it") + (script if posts else "")
    return page("/blog", "Blog on Forms, Email and Lead Follow-Up", "Notes on forms, booking and follow-up for small teams, from the people who build Claritia.", main)


def seo_titles(p: dict) -> list:
    """The page title's words, longest first (shell.page_title takes the first that fits): the seo_title line if the post
    has one, else the title, then without the year, then with less after the colon, then without who it's for."""
    if p.get("seo_title"):
        return [p["seo_title"]]
    t = p["title"]
    m = re.match(r"^(.*?)(?:(?::|(?<=\?)) (.*?))?( \(\d{4}\))?$", t)
    lead, rest, year = m.group(1), m.group(2) or "", m.group(3) or ""
    colon = " " if lead.endswith("?") else ": "
    out = [t, f"{lead}{colon}{rest}" if rest else lead]
    if rest.startswith("Features and "):  # "8 Best AI Form Builders in 2026: Features and Pricing"
        out.append(f"{lead}, Compared")
    else:
        bits = re.split(r", and |, | and ", rest) if rest else []
        for n in range(len(bits) - 1, 0, -1):
            some = ", ".join(bits[: n - 1]) + (" and " if n > 1 else "") + bits[n - 1]
            out += [f"{lead}{colon}{some}{year}", f"{lead}{colon}{some}"]
    out += [lead + year, lead]
    tail = r"(?:,| for| (?<=Alternatives )With) .*$" if lead[:1].isdigit() else r" (?:and|Without) .*$" if lead.startswith("How to ") else None
    if tail:
        short = re.sub(tail, "", lead)
        out += [short + year, short]
    return out


def fresh_shots(html: str) -> str:
    """New addresses for the pictures of tools and of the app. The tools' were missing for part of 26 Dec 2026, and
    browsers were told to remember that answer for a year. The app's were taken again on 28 Dec 2026. Raise the
    number after taking either again."""
    return re.sub(r'(/assets/blog/(?:tools/[\w-]+|ui/ui-[\w-]+)\.webp)(?=")', r"\1?v=4", html)


def post_page(p: dict, others: list) -> str:
    toc = "".join(f'<a href="#{h}">{esc(t)}</a>' for h, t in p["heads"])
    by = f'<span>{esc(p["author"])}</span>' if p.get("author") else ""
    related = "".join(card(o) for o in others[:3])
    main = frame(f"""    <article class="bl-post">
      <nav class="bl-crumb" aria-label="Breadcrumb"><a href="/blog">Blog</a>{I("chev-r")}<span>{esc(p["category"])}</span></nav>
      <h1>{esc(p["title"])}</h1>
      <p class="bl-lead">{esc(p["description"])}</p>
      <div class="bl-by">{by}<time datetime="{(p["changed"] or p["day"]).isoformat()}">{"Updated " if p["changed"] else ""}{esc(when(p["changed"] or p["day"]))}</time><span>{p["minutes"]} min read</span></div>
      <img class="bl-cover" src="{p["cover"]}" alt="" width="1200" height="630">
      <div class="bl-body-wrap">
        {f'<aside class="bl-toc" aria-label="On this page"><b>On this page</b><nav class="bl-toc__list">{toc}</nav></aside>' if len(p["heads"]) > 1 else ""}
        <div class="bl-body">{p["body"]}</div>
      </div>
    </article>""") + (frame(f"""    <section class="bl-more" aria-labelledby="more-h"><h2 id="more-h">More from the blog</h2><div class="bl-grid">{related}</div></section>""") if related else "") + px.cta()
    ld = {"@context": "https://schema.org", "@type": "BlogPosting", "headline": p["title"], "description": p["description"],
          "datePublished": p["day"].isoformat(), **({"dateModified": p["changed"].isoformat()} if p["changed"] else {}), "image": SITE + p["cover"].split("?")[0], "mainEntityOfPage": f"{SITE}/blog/{p['slug']}",
          "author": {"@type": "Person", "name": p.get("author", "Claritia")}, "publisher": {"@type": "Organization", "name": "Claritia", "logo": {"@type": "ImageObject", "url": f"{SITE}/assets/brand/claritia-app-icon.png"}}}
    lds = '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False).replace("</", "<\\/") + "</script>\n"
    return page(f"/blog/{p['slug']}", seo_titles(p), p["description"], main, og_image=SITE + p["cover"].split("?")[0], og_type="article", extra_ld=lds)


def sitemap(posts: list):
    sm = ROOT / "sitemap.xml"
    text = re.sub(r"\s*<!-- blog:start -->.*?<!-- blog:end -->", "", sm.read_text(), flags=re.S)
    today = datetime.date.today().isoformat()
    lines = "\n".join([f"  <url><loc>{SITE}/blog</loc><lastmod>{posts[0]['date'] if posts else today}</lastmod></url>"]
                      + [f"  <url><loc>{SITE}/blog/{p['slug']}</loc><lastmod>{p.get('updated') or p['date']}</lastmod></url>" for p in posts])
    i = text.rindex("</urlset>")
    sm.write_text(text[:i].rstrip() + f"\n  <!-- blog:start -->\n{lines}\n  <!-- blog:end -->\n" + text[i:])


def llms(posts: list):
    """The articles at the end of llms.txt, so one that publishes on its day is listed without running tools/llms.py."""
    f = ROOT / "llms.txt"
    head = f.read_text().split("\n## Articles\n")[0].rstrip()
    lines = [f"- [{p['title']}]({SITE}/blog/{p['slug']}): {p['description']}" for p in sorted(posts, key=lambda p: (p["title"].lower(), p["slug"]))]
    f.write_text(head + "\n\n## Articles\n\n" + "\n".join(lines) + "\n")


if __name__ == "__main__":
    POSTS.mkdir(parents=True, exist_ok=True)
    posts = sorted((read(f) for f in POSTS.glob("*.md")), key=lambda p: p["day"], reverse=True)
    if "--drafts" in sys.argv:
        # Preview drafts locally: blog/drafts/<slug>.md to blog/preview/<slug>/ (not published; preview/ is ignored).
        DRAFTS = ROOT / "blog" / "drafts"
        # Names after --drafts build only those: python3 tools/blog.py --drafts klaviyo-pricing resend-pricing
        only = [a for a in sys.argv[1:] if not a.startswith("-")]
        drafts = sorted((read(f) for f in DRAFTS.glob("*.md") if not only or f.stem in only), key=lambda p: p["day"], reverse=True)
        for p in drafts:
            p["cover"] = cover(p)
        for p in drafts:
            out = ROOT / "blog" / "preview" / p["slug"]
            out.mkdir(parents=True, exist_ok=True)
            (out / "index.html").write_text(fresh_shots(post_page(p, [o for o in drafts if o is not p])))
        (ROOT / "blog" / "preview" / "index.html").write_text(index(drafts))
        print(f"previewed {len(drafts)} drafts in blog/preview/")
        sys.exit(0)
    for p in posts:
        p["cover"] = cover(p)
    (ROOT / "blog" / "index.html").write_text(index(posts))
    for p in posts:
        (ROOT / "blog" / p["slug"] / "index.html").write_text(fresh_shots(post_page(p, [o for o in posts if o is not p])))
    sitemap(posts)
    llms(posts)
    print(f"wrote blog/ with {len(posts)} post{'s' if len(posts) != 1 else ''}")
