"""The Claritia app as the website draws it: the sidebar, the page panel, Tia and her chat. The home page demo
(tools/sample_scenes.py) and the tour's windows (win() in tools/sample.py) are made of these, so both look like the
product. Icons, colors, names and sizes come from the app repo: src/components/Icons.tsx, app/Sidebar.tsx, app/Tia.tsx,
app/AgentBar.tsx and the tokens in src/app/globals.css. When the app changes, change them here. Styles: assets/app-ui.css
(raise APP_V after a change)."""
import html

APP_V = 1
CSS = f'<link rel="stylesheet" href="/assets/app-ui.css?v={APP_V}">\n'

esc = lambda s: html.escape(s, quote=True)

# The app's own line icons, by the names used below
_PATHS = {
    "chat": '<path d="M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.6A8 8 0 1 1 21 12z"/>',
    "megaphone": '<path d="M3 10v4a1 1 0 0 0 1 1h3l6 4V5L7 9H4a1 1 0 0 0-1 1z"/><path d="M17 9a4 4 0 0 1 0 6M7 15l1.5 5h2.5l-1.2-4.2"/>',
    "form": '<rect x="4" y="3" width="16" height="18" rx="1"/><path d="M8 8h8M8 12h8M8 16h4"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="1"/><path d="M3 7l9 6 9-6"/>',
    "radar": '<path d="M19.07 4.93A10 10 0 1 0 22 12"/><path d="M16.24 7.76A6 6 0 1 0 18 12"/><circle cx="12" cy="12" r="2"/><path d="m13.4 10.6 6-6"/>',
    "message": '<path d="M4 5h16v11H9l-5 4z"/>',
    "book": '<path d="M12 7v14"/><path d="M3 18a1 1 0 0 1-1-1V4a1 1 0 0 1 1-1h5a4 4 0 0 1 4 4 4 4 0 0 1 4-4h5a1 1 0 0 1 1 1v13a1 1 0 0 1-1 1h-6a3 3 0 0 0-3 3 3 3 0 0 0-3-3z"/>',
    "users": '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87M16 3.13a4 4 0 0 1 0 7.75"/>',
    "grid": '<rect x="3" y="3" width="7" height="7"/><rect x="14" y="3" width="7" height="7"/><rect x="3" y="14" width="7" height="7"/><rect x="14" y="14" width="7" height="7"/>',
    "plug": '<path d="M9 3v5M15 3v5M6 8h12v3a6 6 0 0 1-12 0V8zM12 17v4"/>',
    "settings": '<path d="M20 7h-9M14 17H5"/><circle cx="17" cy="17" r="3"/><circle cx="7" cy="7" r="3"/>',
    "sidebar": '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M9 4v16"/>',
    "plus": '<path d="M12 5v14M5 12h14"/>',
    "down": '<path d="m6 9 6 6 6-6"/>',
    "right": '<path d="m9 18 6-6-6-6"/>',
    "left": '<path d="m15 18-6-6 6-6"/>',
    "x": '<path d="M18 6 6 18M6 6l12 12"/>',
    "check": '<path d="m5 12.5 4.5 4.5L19 7.5"/>',
    "checks": '<circle cx="12" cy="12" r="9"/><path d="m8.5 12 2.5 2.5 4.5-5"/>',
    "pencil": '<path d="M16.5 3.5l4 4L8 20H4v-4z"/><path d="M13.5 6.5l4 4"/>',
    "star": '<path d="M12 4l2.4 5 5.4.6-4 3.7 1.1 5.3L12 16l-4.9 2.6 1.1-5.3-4-3.7 5.4-.6z"/>',
    "dots": '<path d="M5 12h.01M12 12h.01M19 12h.01"/>',
    "target": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1"/>',
    "home": '<path d="M4 10.5 12 4l8 6.5"/><path d="M6 9v10h12V9"/><path d="M10 19v-5h4v5"/>',
    "layers": '<path d="m12 2 10 5-10 5L2 7l10-5Z"/><path d="m2 17 10 5 10-5M2 12l10 5 10-5"/>',
    "calendar": '<rect x="3.5" y="5" width="17" height="15.5" rx="3"/><path d="M3.5 10h17M8 3v4M16 3v4"/>',
    "columns": '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M12 4v16"/>',
    "lines": '<path d="M4 6h16M4 12h10M4 18h13"/>',
    "file": '<path d="M14 3H6v18h12V7l-4-4z"/><path d="M14 3v4h4M9 12h6M9 16h6"/>',
    "chart": '<path d="M4 20h16M7 16v-5M12 16V7M17 16v-8"/>',
    "history": '<path d="M3 12a9 9 0 1 0 3-6.7L3 8"/><path d="M3 3v5h5M12 7v5l3 2"/>',
    "clip": '<path d="m21.4 11.1-9.2 9.2a6 6 0 0 1-8.5-8.5l9.2-9.2a4 4 0 0 1 5.7 5.7l-9.2 9.2a2 2 0 0 1-2.8-2.8l8.5-8.5"/>',
    "mic": '<rect x="9" y="2" width="6" height="12" rx="3"/><path d="M5 10a7 7 0 0 0 14 0M12 17v5"/>',
    "up": '<path d="M12 19V5M6 11l6-6 6 6"/>',
    "box": '<path d="M21 8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16z"/><path d="M3.3 7 12 12l8.7-5M12 22V12"/>',
    "eye": '<path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
    "bolt": '<path d="M13 3 4 14h7l-1 7 9-11h-7z"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "branch": '<circle cx="6" cy="5" r="2"/><circle cx="6" cy="19" r="2"/><circle cx="18" cy="8" r="2"/><path d="M6 7v10M18 10c0 4-6 3-11.2 7.5"/>',
    "undo": '<path d="M9 14L4 9l5-5"/><path d="M4 9h10.5a5.5 5.5 0 0 1 0 11H11"/>',
    "redo": '<path d="M15 14l5-5-5-5"/><path d="M20 9H9.5a5.5 5.5 0 0 0 0 11H13"/>',
    "play": '<path d="M6 4l14 8-14 8z"/>',
    "globe": '<circle cx="12" cy="12" r="10"/><path d="M2 12h20M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"/>',
    "minus": '<path d="M5 12h14"/>',
    "flag": '<path d="M4 22V4M4 4h13l-2 4 2 4H4"/>',
}

# Tia's face at icon size: no cheeks and no spark, like the app draws her under 22px
_FACE = ('<path d="M34 28 H86 Q104 28 104 46 V82 Q104 100 86 100 H52 L36 114 L38 100 H34 Q16 100 16 82 V46 Q16 28 34 28 Z" fill="#0C8C5E"/>'
         '<ellipse cx="49" cy="62" rx="8.5" ry="9.5" fill="#fff"/><ellipse cx="71" cy="62" rx="8.5" ry="9.5" fill="#fff"/>'
         '<circle cx="49" cy="63" r="4.6" fill="#0B2A1E"/><circle cx="71" cy="63" r="4.6" fill="#0B2A1E"/>'
         '<path d="M54.5 74 Q60 79 65.5 74" fill="none" stroke="#0B2A1E" stroke-width="2.4" stroke-linecap="round"/>')

SYMBOLS = ('<svg width="0" height="0" style="position:absolute" aria-hidden="true">'
           + "".join(f'<symbol id="au-{n}" viewBox="0 0 24 24">{p}</symbol>' for n, p in _PATHS.items())
           + f'<symbol id="au-tia" viewBox="8 12 104 104">{_FACE}</symbol></svg>')


def ic(name: str, cls: str = "") -> str:
    return f'<svg class="au-i{" " + cls if cls else ""}" aria-hidden="true"><use href="#au-{name}"/></svg>'


def logo(name: str) -> str:
    return f'<img class="au-lg" src="/assets/logos/{name}.svg" alt="" width="16" height="16" loading="lazy">'


TIA_S = '<svg class="au-tias" aria-hidden="true"><use href="#au-tia"/></svg>'


def tia(size: int = 24, mood: str = "idle") -> str:
    """Tia as the app draws her (src/components/app/Tia.tsx). `happy` smiles wide when she lands, then settles;
    `thinking` looks up and bobs. assets/sample.js turns her eyes toward the pointer."""
    pupils = ('<g class="tia__p"><circle cx="49" cy="63" r="4.6" fill="#0B2A1E"/><circle cx="71" cy="63" r="4.6" fill="#0B2A1E"/>'
              '<circle cx="50.6" cy="61.2" r="1.6" fill="#fff"/><circle cx="72.6" cy="61.2" r="1.6" fill="#fff"/></g>')
    smile = '<path class="tia__m" d="M54.5 74 Q60 79 65.5 74" fill="none" stroke="#0B2A1E" stroke-width="2.4" stroke-linecap="round"/>'
    mouth = {"idle": smile,
             "happy": smile + '<path class="tia__w" d="M53 73 Q60 82 67 73 Z" fill="#0B2A1E" stroke="#0B2A1E" stroke-width="1.5" stroke-linejoin="round"/>',
             "thinking": '<ellipse cx="61" cy="76" rx="2.6" ry="2.2" fill="#0B2A1E"/>'}[mood]
    return (f'<svg class="tia-b tia-b--{mood}" viewBox="8 12 104 104" width="{size}" height="{size}" aria-hidden="true"><g class="tia__b">'
            '<path d="M34 28 H86 Q104 28 104 46 V82 Q104 100 86 100 H52 L36 114 L38 100 H34 Q16 100 16 82 V46 Q16 28 34 28 Z" fill="#0C8C5E"/>'
            '<path d="M26 46 L26 76" stroke="#fff" stroke-opacity=".25" stroke-width="5" stroke-linecap="round"/>'
            f'<g class="tia__e"><ellipse cx="49" cy="62" rx="8.5" ry="9.5" fill="#fff"/><ellipse cx="71" cy="62" rx="8.5" ry="9.5" fill="#fff"/>{pupils}</g>'
            '<ellipse cx="39.5" cy="75" rx="4.5" ry="2.6" fill="#FF8FA3" opacity=".6"/><ellipse cx="80.5" cy="75" rx="4.5" ry="2.6" fill="#FF8FA3" opacity=".6"/>'
            f'{mouth}</g><path class="tia__s" d="M98 14c1.3 4.8 2.6 6.1 7.4 7.4-4.8 1.3-6.1 2.6-7.4 7.4-1.3-4.8-2.6-6.1-7.4-7.4 4.8-1.3 6.1-2.6 7.4-7.4z" fill="#FFC53D"/></svg>')


# The sidebar's items in the app's order: key, name, icon, hue, whether it opens more pages
NAV = [("campaigns", "Campaigns", "megaphone", "pink", False), ("forms", "Forms", "form", "sage", False), ("emails", "Emails", "mail", "amber", True),
       ("identity", "Identity", "radar", "rose", False), ("social", "Social", "message", "sky", True), ("blog", "Blog", "book", "orange", False),
       ("audiences", "Audiences", "users", "teal", False), ("templates", "Templates", "grid", "cyan", False)]


def tile(icon: str, hue: str, cls: str = "") -> str:
    return f'<span class="au-tile au-tile--{hue}{" " + cls if cls else ""}">{ic(icon)}</span>'


def _item(on: str, key: str, name: str, icon: str, hue: str, more: bool = False) -> str:
    return f'<span class="au-nav{" is-on" if key == on else ""}">{tile(icon, hue)}<span>{name}</span>{ic("right", "au-nav__more") if more else ""}</span>'


def sidebar(on: str, me: str = "/assets/demo/men-32.jpg") -> str:
    """The app's sidebar with one item open. It folds to icons where there's less room, as it does in the app."""
    return (f'<div class="au-side" aria-hidden="true"><p class="au-brand"><svg class="au-mark"><use href="#mark"/></svg><b>Claritia</b>{ic("sidebar")}</p><p class="au-ws">Acme</p>'
            f'<span class="au-create">{ic("plus")}<span>Create</span>{ic("down")}</span>{_item(on, "chat", "Chats", "chat", "lilac")}'
            f'<p class="au-side__l">Marketing</p>{"".join(_item(on, *n) for n in NAV)}<span class="au-side__gap"></span>'
            f'{_item(on, "apps", "Apps", "plug", "gray")}{_item(on, "settings", "Settings", "settings", "gray")}'
            f'<span class="au-me"><img src="{me}" alt="" width="22" height="22" loading="lazy"><span>Alex Kim</span></span></div>')


def chip(name: str) -> str:
    """The page Tia is looking at (ready-made HTML), in her box."""
    return f'<span class="au-chip">{name}{ic("x")}</span>'


def composer(about: str = "", words: str = "", placeholder: str = "Type a message...") -> str:
    """Tia's box: what she's looking at, the words, then Attach, the model, the mic and Send."""
    return (f'<div class="au-in">{chip(about) if about else ""}<p class="au-in__line">{words}<span class="au-in__ph">{placeholder}</span></p>'
            f'<p class="au-in__bar">{ic("clip")}<span class="au-model">{logo("claude")}Claude{ic("down")}</span><span class="au-gap"></span>{ic("mic")}<span class="au-go">{ic("up")}</span></p></div>')


def made(verb: str, kind: str, name: str) -> str:
    """A link to something Tia made, under her reply."""
    return f'<p class="au-made">{verb}<span>{kind}: <b>{name}</b></span></p>'


def work(icon: str, hue: str, name: str, note: str) -> str:
    """The card for a form or an email Tia made."""
    return f'<p class="au-work">{tile(icon, hue)}<span><b>{name}</b><small>{note}</small></span>{ic("eye")}</p>'
