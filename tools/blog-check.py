"""Checks blog drafts before they're published: python3 tools/blog-check.py [--planned] [slug …]  (no slug: every draft dated 2027 or later;
--planned: links to articles in tools/blog-plan.json count as fine before they're written)
Links and pictures exist, lengths fit, the words in blog/BRIEF.md's "avoid" list are absent, headings are plain (its
"Headings" part), the text talks to the reader without too many orders (its "Voice" part), there are enough visuals of different kinds (its "Visuals" part), and no sentence is shared with another post. Prints one line per problem; exits 1 when there is any."""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DIRS = [ROOT / "blog" / "posts", ROOT / "blog" / "drafts"]
AVOID = r"\b(delve|unlock\w*|leverag\w+|seamless\w*|robust|game.?changer|supercharg\w+|quietly|simply|obviously|elevate|streamline\w*|cutting.edge|furthermore|moreover|in today's|revolutioni\w+|effortless\w*|utilize\w*|empower\w*|landscape|let's dive|great question|hope this helps|at the end of the day)\b"
GONE = r"\b(TikTok|YouTube|Pinterest) post\w* (?:in|from|with) Claritia|Claritia(?:'s)? (?:free plan|Starter|Business)\b"


# Headings are plain labels, with a question only where a reader would ask one ("What is lead capture?").
ASK = r"(What|What's|Why|How|Which|When|Where|Who|Is|Are|Do|Does|Did|Can|Could|Should|Will|Would|Has|Have)\b"
PUNCHY = r"\b(why|how|what|where) people (look for|search|ask)|\bsearchers\b|\bhow we (chose|picked|tested)\b|side by side|at a glance|[—!“”]"
ALWAYS_LABELS = r"What are (the )?(\d+ )?(best|common|types|hidden|pros|examples|limits)\b"


def bad_headings(body):
    """What's wrong with an article's headings, one line for each."""
    out, seen, asked, faq = [], set(), 0, False
    for level, h in re.findall(r"^(#{2,4})\s+(.*?)\s*$", re.sub(r"```.*?```|^:::.*?^:::$", "", body, flags=re.S | re.M), re.M):
        if level == "##": faq = h.startswith("FAQs about ")
        if h.endswith("?"):
            if not re.match(ASK, h): out.append(f"not a plain question: {h}")
            if not faq:
                asked += 1
                if re.match(ALWAYS_LABELS, h): out.append(f"make this a label, not a question: {h}")
        elif h.endswith((".", ":")) or len(h.split()) > 14: out.append(f"not a short, plain label: {h}")
        if re.search(PUNCHY, h, re.I): out.append(f"punchy heading: {h}")
        if level == "##" and h.lower() in seen: out.append(f"heading used twice: {h}")
        if level == "##": seen.add(h.lower())
    if asked > 5: out.append(f"{asked} question headings before the FAQs: keep the few a reader would ask, and make the rest labels")
    return out


# The voice: about five "you"s in 100 words, and few sentences that open with an order (blog/BRIEF.md, "Voice").
ORDER = r"(?:(?:then|so|and|but|instead|first|next|always|never|please|just)\s+)?(?:don't|add|aim|ask|avoid|begin|build|buy|call|change|check|choose|click|close|collect|compare|connect|consider|copy|count|create|cut|decide|delete|describe|download|draft|drop|edit|explain|export|fill|find|fix|follow|get|give|go|group|import|include|invite|keep|leave|let|limit|link|list|look|make|mark|measure|mention|move|name|note|offer|open|pay|pick|plan|post|prepare|print|pull|put|read|record|remember|remove|repeat|replace|reply|reread|review|run|save|say|schedule|search|see|select|send|set|share|show|skip|sort|split|start|stay|stick|stop|store|swap|switch|tag|take|talk|tell|test|think|track|treat|trim|try|turn|update|upload|use|wait|watch|write)\b(?!-)(?!\s+(?:is|are|was|were|can|will)\b)"
CAN = r"(?:\bto|\bcan|could|might|may|will|'ll|you|helps?|lets?|let's)\W*:\W*$"


def voice(body):
    """Too many orders, or too few "you"s, one line for each."""
    body = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", re.sub(r":::.*?\n:::", "", body, flags=re.S))
    said, orders, run, longest, words, lead, first = 0, 0, 0, 0, [], "", ""
    for line in re.sub(r"\]\([^)]*\)", "]", body).split("\n"):
        if not line.strip() or re.match(r"\s*(#|\||>|\d+\. |\*[^*])", line): continue
        words += re.findall(r"[\w']+", line)
        bullet = line.lstrip().startswith("- ")
        if not bullet: lead = line
        text = re.sub(r"^\s*- |[*\[\]\"]", "", re.sub(r"^(\s*- )?\*\*(?:Pro tip|[^*]{2,70}?)[.:]\*\*\s*(?=\S)", "", line.replace("***", "**")))
        for s in re.split(r"(?<=[.?:])\s+", text):
            if len(s.split()) < 3: continue
            said += 1
            if re.match(ORDER, s, re.I) and not (bullet and re.search(CAN, lead)):
                orders, run = orders + 1, run + 1
                if run > longest: longest, first = run, s[:60]
            else: run = 0
    you = 100 * sum(bool(re.match(r"you(r|rs|rself|'\w+)?$", w, re.I)) for w in words) / max(len(words), 1)
    out = []
    if orders > said / 12: out.append(f"too many orders: {orders} of {said} sentences open with one (keep it near 1 in 15)")
    if longest > 2: out.append(f"{longest} orders in a row, up to: {first}")
    if you < 4: out.append(f'talk to the reader more: {you:.1f} "you"s in 100 words (aim for 5)')
    return out


WORDS = {"answer", "note", "copy", "checklist"}  # boxes made of words: they break up a page, but they aren't pictures
KINDS = {"figure", "window", "photo", "steps", "compare", "stats", "form", "email", "post", "week", "chat", "score", "banner", "chart", "board", "workflow"}


def visuals(body):
    """Too few pictures, too much of one kind, or a long stretch without any (blog/BRIEF.md, "Visuals")."""
    out, kinds, used, count, gap, longest, where, head, faq = [], set(), {}, 0, 0, 0, "", "", False
    words = len(re.sub(r":::.*?\n:::", "", body, flags=re.S).split())
    before = ""
    body = re.sub(r"^:::(?:answer|note|copy|checklist)\b.*?^:::$", lambda m: re.sub(r"\n\s*\n", "\n", m.group(0)), body, flags=re.S | re.M)
    for block in re.split(r"\n\s*\n(?![^:]*\n:::(?:\n|$))", body):
        first = block.strip().split("\n")[0]
        m = re.match(r":::([a-z]+)\s*(\S*)", first)
        kind = m.group(1) if m else "picture" if re.match(r"\[?!\[", first) else "banner" if re.match(r"> \*\*\[[^\]]+\]\(https://app\.", first) else ""
        if first.startswith("## "): head, faq = first[3:], first.startswith("## FAQs about ")
        if kind:
            if before and not {before, kind} & WORDS and not (before == kind == "picture"): out.append(f"two visuals back to back, at: {first[:50]}")
            gap = 0
            if kind not in WORDS: count += 1
            kinds.add(kind)
            if m and kind in ("figure", "window", "photo"): used[f"{kind} {m.group(2)}"] = used.get(f"{kind} {m.group(2)}", 0) + 1
        elif first.lstrip().startswith("|"): gap = 0
        elif not faq:
            gap += len(block.split())
            if gap > longest: longest, where = gap, head
        before = kind
    if count < 3: out.append(f"too few visuals: {count} (aim for three or more that teach something)")
    if longest > 600: out.append(f"{longest} words in a row without a visual, in: {where}")
    out += [f"used twice: {k}" for k, n in used.items() if n > 1]
    if sum(k.startswith("window") for k in used) > 3: out.append("more than three app windows")
    # No captions, on anything (a photo's "note:" is the small card on it).
    for cap in re.findall(r"^\[?!\[[^\n]*\n\s*(\*(?!\*)[^\n]+\*)[ \t]*$", body, re.M): out.append("a caption: " + cap[:50])
    for b in re.findall(r"^:::(?!photo)[a-z].*?^:::$", body, re.S | re.M):
        for cap in re.findall(r"^note:.*", b, re.M): out.append("a caption: " + cap[:50])
    return out


def tools_named(body):
    """Every tool review opens by saying what the tool is: "[Tidio](…) is a customer service platform…"."""
    out = []
    for name, first in re.findall(r"^#{2,3} \d+\. ([^\n]+)\n\s*([^\n]+)", body, re.M):
        word = re.escape(name.split()[0])
        if re.search(rf"\[{word}[^\]]*\]\((?:https?:|/\))", first) and not re.match(rf"\[{word}[^\]]*\]\([^)]+\) is (?:a|an|the|our|[A-Z]\w+'s)\b", first):
            out.append(f"say what {name} is first: {first[:60]}")
    return out


def meta_of(path):
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", path.read_text(), re.S)
    return dict((k.strip(), v.strip()) for k, v in (l.split(":", 1) for l in m.group(1).splitlines() if ":" in l)), m.group(2)


ALL = {p.stem: (p, *meta_of(p)) for d in DIRS for p in d.glob("*.md")}
LIVE = {p.stem for p in DIRS[0].glob("*.md")}
# Articles in the plan that aren't written yet: another article may link to one when its date is earlier.
PLAN = json.loads((ROOT / "tools" / "blog-plan.json").read_text()) if (ROOT / "tools" / "blog-plan.json").exists() else {}
PLANNED = "--planned" in sys.argv
sentences = lambda body: {re.sub(r"\W+", " ", s).strip().lower() for s in re.split(r"(?<=[.?!:])\s+", re.sub(r"\]\([^)]*\)|[*`#>|]", " ", re.sub(r":::chart.*?:::", " ", body, flags=re.S))) if len(s.split()) >= 9}


def check(slug):
    path, meta, body = ALL[slug]
    out, day = [], meta.get("date", "")
    say = lambda *a: out.append(" ".join(map(str, a)))
    if not 30 <= len(meta.get("title", "")) <= 72: say("title is", len(meta.get("title", "")), "characters")
    if not 115 <= len(meta.get("description", "")) <= 162: say("description is", len(meta.get("description", "")), "characters")
    for need in ("## FAQs about ", "](https://app.tryclaritia.com/signup)**"):
        if need not in body: say("missing", need)
    if not re.search(r"^(## Key takeaways|:::answer|### Quick match)", body, re.M): say("missing a short answer: :::answer in a guide, or a Quick match table in a list")
    out += bad_headings(body) + visuals(body) + tools_named(body)
    text = re.sub(r"\]\([^)]*\)", "]", body)
    for m in re.finditer(AVOID, text, re.I): say("avoid:", m.group(0), "·", text[max(0, m.start() - 30):m.end() + 20].replace("\n", " "))
    for m in re.finditer(GONE, text): say("claim:", m.group(0))
    for m in re.finditer(r"[^.\n|]{0,40}(?:, not (?!all|every|only|sure|including|counting|just)\w+|\bnot [^.,\n]{2,50}, but\b|isn't [^.,\n]{2,40}, it's|\bnot just\b)[^.\n|]{0,30}", text): say("contrast:", m.group(0).strip())
    if "—" in text or " – " in text: say("a dash:", len(re.findall("—| – ", text)))
    if "!" in re.sub(r"!\[", "", text): say("an exclamation mark")
    for para in re.split(r"\n\s*\n", re.sub(r":::.*?\n:::", "", text, flags=re.S)):
        if not para.lstrip().startswith(("|", "-", "#", "1.", ">", "!", "[!")) and len(para.split()) > 70: say("long paragraph:", len(para.split()), "words ·", para[:50])
    for alt, src in re.findall(r"!\[([^\]]*)\]\(([^)]+)\)", body):
        if not (ROOT / src.lstrip("/")).exists(): say("no picture at", src)
        if len(alt) < 12: say("short alt text for", src)
    for href in re.findall(r"(?<!!)\]\((/[^)\s]*)\)", body):
        at = href.split("#")[0].split("?")[0].rstrip("/")
        if at.startswith("/assets/"): continue
        if at.startswith("/blog/") and at[6:] not in LIVE:
            if at[6:] not in ALL and not (PLANNED and at[6:] in PLAN): say("no such post:", href)
            elif at[6:] not in ALL: day < PLAN[at[6:]] and say("links to a later post:", href, PLAN[at[6:]])
            elif ALL[at[6:]][1].get("date", "") > day: say("links to a later post:", href, ALL[at[6:]][1]["date"])
        elif at and not (ROOT / at.lstrip("/") / "index.html").exists(): say("no such page:", href)
    if meta.get("kind") in ("price", "versus", "switch") and not meta.get("logos"): say("this cover needs logos:")
    for l in filter(None, (x.strip() for x in meta.get("logos", "").split(","))):
        if not l.startswith("letter:") and not (ROOT / l.lstrip("/")).exists(): say("no logo at", l)
    mine = sentences(body)
    for other, (_, _, b2) in ALL.items():
        if other == slug: continue
        both = mine & sentences(b2)
        if both: say("shares", len(both), "sentences with", other, "·", sorted(both, key=len)[-1][:90])
    return out, len(re.sub(r":::.*?\n:::", "", text, flags=re.S).split())


if __name__ == "__main__":
    slugs = [a for a in sys.argv[1:] if a[0] != "-"] or sorted(s for s, (p, m, _) in ALL.items() if p.parent == DIRS[1] and m.get("date", "") >= "2027")
    bad = 0
    for s in slugs:
        problems, words = check(s)
        bad += len(problems)
        print(f"{'✗' if problems else '✓'} {s} ({words} words)")
        for p in problems: print("   ", p)
        for p in voice(ALL[s][2]): print("    (only a note)", p)
    sys.exit(1 if bad else 0)
