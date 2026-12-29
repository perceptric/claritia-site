"""Checks a rewritten "best tools" article against its last committed version: python3 tools/listicle-check.py [--base <commit>] <slug …>
Fails on a lost link or picture, changed front matter, lines that say who makes Claritia, claims of testing or independence, and leftover
labels from the old style. Lists dollar amounts found in neither the old article nor tools/blog-facts.md and tools/facts, to check by hand."""
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
OWN = (r"\b(our own (product|tool|platform|app|software|pricing|plans?)|(it's|is|are|which is|being) ours\b|we (also )?(make|made|built|build|run|own) (it|claritia|this)\b|our (product|tool|platform|app)\b|made by us|that's us\b|we're biased"
       r"|sister (tool|product|company)|arrowsterr|omniscient|from us\b|claritia, our|disclosure)")
FAKE = r"\b(we|i)('ve| have)? (personally )?(tested|tried|used)\b|our test(s|ing)\b|hands-on|\b(independent|unbiased|impartial)(ly)? (review|compar|guide|list|rank|look)|no stake|not affiliated"
STYLE = r'''\*\*For [A-Z][a-z]+:\*\*|\*\*(The|What the) [\w' -]+ pays?:\*\*|\bseamless|(?<!")\bgame-chang|\beffortless|\bdelve|\brobust\b'''
args = sys.argv[1:]
base = "HEAD"
if "--base" in args: i = args.index("--base"); base = args[i + 1]; del args[i:i + 2]
facts = "\n".join(p.read_text() for p in [ROOT / "tools/blog-facts.md", *(ROOT / "tools/facts").glob("*.md")])
nums = lambda s: {n.replace(",", "").rstrip(".") for n in re.findall(r"\d[\d,]*(?:\.\d+)?", s)}
bad = 0
for slug in args:
    path = next(p for d in ("posts", "drafts") if (p := ROOT / "blog" / d / f"{slug}.md").exists())
    old = subprocess.run(["git", "show", f"{base}:{path.relative_to(ROOT)}"], cwd=ROOT, capture_output=True, text=True).stdout
    new, out, ask = path.read_text(), [], []
    front = lambda s: [l for l in s.split("\n---\n", 1)[0].splitlines() if not l.startswith("updated:")]
    if front(old) != front(new): out.append("front matter changed")
    links = lambda s: set(re.findall(r"\]\(([^)\s]+)\)", s))
    for l in sorted(links(old) - links(new)):
        if not l.startswith("#"): out.append("lost: " + l)
    tools = lambda s: [re.sub(r"[\[\]]|\(.*?\)", "", t).strip() for t in re.findall(r"^#{2,3} \d+\. (.*)$", s, re.M)]
    # Older articles numbered their steps too, so only a tool that's gone, or a new order, counts.
    if [t for t in tools(old) if t in tools(new)] != tools(new): out.append(f"tools changed: {tools(old)} → {tools(new)}")
    for name, rule in (("who makes it", OWN), ("claim", FAKE), ("old style", STYLE)):
        for m in re.finditer(rule, new, re.I if name != "old style" else 0): out.append(f"{name}: …{new[max(0, m.start() - 40):m.end() + 30]!r}")
    if new.count("—") > old.count("—"): out.append("em dash")
    shine, better = len(re.findall(r"^\*\*Where .+ shines?:\*\*$", new, re.M)), len(re.findall(r"^\*\*What could be improved:\*\*$", new, re.M))
    if len(tools(new)) and not shine == better == len(tools(new)): out.append(f"{len(tools(new))} tools, {shine} “Where X shines:”, {better} “What could be improved:”")
    known = nums(old) | nums(facts)
    for m in re.finditer(r"\$\d[\d,]*(?:\.\d+)?", new):
        if not nums(m.group(0)) <= known: ask.append(new[max(0, m.start() - 50):m.end() + 25].replace("\n", " "))
    bad += len(out)
    print(f"{'✗' if out else '✓'} {slug}: {len(old.split())} → {len(new.split())} words, blocks {len(re.findall('^:::[a-z]', old, re.M))} → {len(re.findall('^:::[a-z]', new, re.M))}")
    for o in out: print("   ", o)
    for a in ask: print("    number to check:", a)
sys.exit(1 if bad else 0)
