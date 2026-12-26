"""Checks blog drafts before they're published: python3 tools/blog-check.py [--planned] [slug …]  (no slug: every draft dated 2027 or later;
--planned: links to articles in tools/blog-plan.json count as fine before they're written)
Links and pictures exist, lengths fit, the words in blog/BRIEF.md's "avoid" list are absent, headings are plain questions and lists (its
"Headings" part), and no sentence is shared with another post. Prints one line per problem; exits 1 when there is any."""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DIRS = [ROOT / "blog" / "posts", ROOT / "blog" / "drafts"]
AVOID = r"\b(delve|unlock\w*|leverag\w+|seamless\w*|robust|game.?changer|supercharg\w+|quietly|simply|obviously|elevate|streamline\w*|cutting.edge|furthermore|moreover|in today's|revolutioni\w+|effortless\w*|utilize\w*|empower\w*|landscape|let's dive|great question|hope this helps|at the end of the day)\b"
GONE = r"\b(TikTok|YouTube|Pinterest) post\w* (?:in|from|with) Claritia|Claritia(?:'s)? (?:free plan|Starter|Business)\b"


# Main headings are questions about the keyword, or "How to …". Points under them are plain numbered lists.
ASK = r"(What|What's|Why|How|Which|When|Where|Who|Is|Are|Do|Does|Did|Can|Could|Should|Will|Would|Has|Have)\b"
PUNCHY = r"\b(why|how|what|where) people (look|search|ask)|\bsearchers\b|\bhow we (chose|picked|tested)\b|side by side|at a glance|[—!“”]"
LABELS = {"Key takeaways", "Key features", "Pros", "Cons", "Pricing"}


def bad_headings(body):
    """What's wrong with an article's headings, one line for each."""
    out, seen = [], set()
    for level, h in re.findall(r"^(#{2,4})\s+(.*?)\s*$", re.sub(r"```.*?```|^:::.*?^:::$", "", body, flags=re.S | re.M), re.M):
        words = len(h.split())
        listed = re.match(r"(\d+\. |Step \d+: )\S", h) and words <= 14
        named = re.search(r" plans?$| pros and cons$", h) and words <= 9
        point = len(level) > 2 and words <= 9 and not h.endswith((".", "?", ":"))
        asks = h.startswith("How to ") and not h.endswith("?") or re.match(ASK, h) and h.endswith("?") and not h.startswith("How to ")
        if not (h in LABELS or listed or named or point or asks or h.startswith("FAQs about ")): out.append(f"heading isn't a plain question or list item: {h}")
        elif re.search(PUNCHY, h, re.I): out.append(f"punchy heading: {h}")
        if asks and h.lower() in seen: out.append(f"heading used twice: {h}")
        seen.add(h.lower())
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
    for need in ("## Key takeaways", "## FAQs about ", "## How do you get started with Claritia?", "](https://app.tryclaritia.com/signup)**"):
        if need not in body: say("missing", need)
    out += bad_headings(body)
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
    sys.exit(1 if bad else 0)
