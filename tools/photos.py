"""Builds sample/photos/index.html, a page for browsing every photo listed in docs/photos.json."""
import json
from html import escape as e

photos = json.load(open("docs/photos.json"))
GROUPS = [("people", "People"), ("work", "Work"), ("mail", "Mail"), ("shops", "Shops and food"), ("makers", "Makers"), ("events", "Events"), ("email", "From the email templates")]
name = lambda p: p["file"].split("/")[-1].rsplit(".", 1)[0]


def card(p):
    who = e(p["photographer"]) if p.get("photographer") else "Photographer not recorded"
    if p.get("page"):
        who = f'<a href="{e(p["page"])}" target="_blank" rel="noopener">{who}</a>'
    return (f'<figure data-g="{p["group"]}"><img src="{p["file"]}" alt="{e(p["alt"])}" width="{p["width"]}" height="{p["height"]}" loading="lazy">'
            f'<figcaption><b>{e(name(p))}</b><span>{who} · {e(p["source"])} · {e(p["license"])}</span></figcaption></figure>')


count = lambda g: sum(p["group"] == g for p in photos)
tabs = f'<button type="button" data-f="" aria-pressed="true">All <i>{len(photos)}</i></button>' + "".join(
    f'<button type="button" data-f="{g}" aria-pressed="false">{n} <i>{count(g)}</i></button>' for g, n in GROUPS)
cards = "".join(card(p) for g, _ in GROUPS for p in photos if p["group"] == g)

open("sample/photos/index.html", "w").write(f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>Photo Library | Claritia</title>
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&display=swap">
<style>
* {{ box-sizing: border-box }}
body {{ margin: 0; background: #fff; color: #0b0f0d; font: 15px/1.5 Inter, system-ui, sans-serif }}
header, main {{ max-width: 1400px; margin: 0 auto; padding: 0 24px }}
header {{ padding-top: 56px }}
h1 {{ margin: 0 0 8px; font-size: clamp(32px, 5vw, 52px); font-weight: 600; letter-spacing: -.035em; line-height: 1.08 }}
header p {{ margin: 0; max-width: 60ch; color: #55605a }}
nav {{ position: sticky; top: env(safe-area-inset-top, 0); z-index: 1; background: #fff; border-bottom: 1px solid #e6eae8 }}
nav div {{ display: flex; flex-wrap: wrap; gap: 8px; max-width: 1400px; margin: 24px auto 0; padding: 12px 24px }}
button {{ min-height: 40px; padding: 0 16px; border: 1px solid #dfe5e2; border-radius: 99px; background: #fff; color: inherit; font: inherit; font-weight: 500; cursor: pointer }}
button:hover {{ border-color: #0c8c5e }}
button[aria-pressed="true"] {{ background: #0a7a52; border-color: #0a7a52; color: #fff }}
button i {{ margin-left: 4px; font-style: normal; opacity: .75 }}
:focus-visible {{ outline: 2px solid #0c8c5e; outline-offset: 2px }}
main {{ columns: 4 260px; column-gap: 20px; padding-top: 24px; padding-bottom: 80px }}
figure {{ break-inside: avoid; margin: 0 0 24px }}
figure[hidden] {{ display: none }}
img {{ display: block; width: 100%; height: auto; border-radius: 12px; background: #eef2f0 }}
figcaption {{ padding-top: 8px; font-size: 13px }}
figcaption b {{ display: block; font-weight: 600; overflow-wrap: anywhere }}
figcaption span {{ color: #55605a }}
a {{ color: #0a7a52 }}
@media (max-width: 600px) {{ main {{ columns: 2; column-gap: 12px; padding-inline: 16px }} nav {{ position: static }} nav div {{ padding-inline: 16px }} header {{ padding: 32px 16px 0 }} }}
</style>
</head>
<body>
<header><h1>Photo library</h1><p>{len(photos)} photos ready for Claritia pages. Use the name under a photo to say which one you want. The green link opens its original page.</p></header>
<nav aria-label="Photo groups"><div>{tabs}</div></nav>
<main>{cards}</main>
<script>
document.querySelector("nav").addEventListener("click", function (ev) {{
  var b = ev.target.closest("button"); if (!b) return;
  document.querySelectorAll("nav button").forEach(function (x) {{ x.setAttribute("aria-pressed", x === b); }});
  document.querySelectorAll("figure").forEach(function (f) {{ f.hidden = !!b.dataset.f && f.dataset.g !== b.dataset.f; }});
}});
</script>
</body>
</html>
""")
print(len(photos), "photos")
