"""Checks blog drafts before they're published: python3 tools/blog-check.py [--planned] [slug …]  (no slug: every draft dated 2027 or later;
--planned: links to articles in tools/blog-plan.json count as fine before they're written)
Only looks for things that break: links and pictures that don't exist, title and description lengths, features Claritia doesn't have,
captions (the build stops on them) and sentences shared with another post. It says nothing about how an article is written: that comes from
the samples in tools/writing-samples.md. Prints one line per problem; exits 1 when there is any."""
import json
import pathlib
import re
import sys

import blog

ROOT = pathlib.Path(__file__).resolve().parent.parent
DIRS = [ROOT / "blog" / "posts", ROOT / "blog" / "drafts"]
GONE = r"\b(TikTok|YouTube|Pinterest) post\w* (?:in|from|with) Claritia|Claritia(?:'s)? (?:Starter|Business)\b"

# The owner had this line taken out of every page: nothing goes out until someone approves it, it waits for your yes, you keep the last word.
TIC = (r"\b(?:nothing|none of it|none of them)\b[^.\n|]{0,60}\b(?:until|before|unless|without)\b[^.\n|]{0,40}\b(?:approv\w*|sa(?:y|ys|id) (?:yes|so)|your (?:yes|OK))\b"
       r"|\bwait(?:s|ing)? (?:for|on)[^.\n|]{0,30}\b(?:your|an owner's) (?:yes|OK|approval)\b|\b(?:draft|unsent)\b[^.\n|]{0,20}\buntil you(?:'ve)? approve|\byou (?:keep|get|have) the last word\b")


def captions(body):
    """No captions, on anything (a photo's "note:" is the small card on it)."""
    out = ["a caption: " + c[:50] for c in re.findall(r"^\[?!\[[^\n]*\n\s*(\*(?!\*)[^\n]+\*)[ \t]*$", body, re.M)]
    for b in re.findall(r"^:::(?!photo)[a-z].*?^:::$", body, re.S | re.M): out += ["a caption: " + c[:50] for c in re.findall(r"^note:.*", b, re.M)]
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
    if "](https://app.tryclaritia.com/signup)**" not in body: say("missing the Try Claritia line")
    out += captions(body)
    text = re.sub(r"\]\([^)]*\)", "]", body)
    for m in re.finditer(GONE, text): say("claim:", m.group(0))
    for m in re.finditer(TIC, text, re.I):
        if "Claritia" in text[max(0, m.start() - 300):m.end() + 200]: say("the approval line:", m.group(0)[:80])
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
    if not blog.cover_fresh(blog.read(path)): say(f"its cover is old, and the server can't draw: run python3 tools/blog.py --drafts {slug}, then commit blog/{slug}/")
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
