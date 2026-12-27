"""Checks the Solutions pages' own words (tools/solution_uses/): every page has an entry, no heading, sentence or sample
line is on two pages, and nothing says something Claritia doesn't do. Run: python3 tools/solutions-check.py"""
import collections
import html
import re
import sys

import solution_art
import solutions_plus as plus
from solution_uses import USES

NEVER = re.compile(r"tiktok|youtube|pinterest|\bon threads|hipaa|lead scor|round robin|route[sd]? (?:the |each |every )?lead|google analytics|\bvisitors?\b(?! come)|free plan|\bbook(?:s|ed)? (?:a |the )?(?:call|meeting|demo)|calendly|guarantee", re.I)
OK_TWICE = {"Yes", "No", "If/else branch", "Approve the rest", "Ask for a change", "To approve", "Approved", "Right away", "Live on your site", "Brought from ChatGPT"}
bad, seen = [], collections.defaultdict(set)
if set(USES) != set(plus.PAGES):
    bad.append(f"pages without an entry, or the other way round: {set(USES) ^ set(plus.PAGES)}")


def lines(x):
    if isinstance(x, str):
        for t in re.split(r"<[^>]+>", x):
            if t.strip():
                yield html.unescape(t).strip()
    elif isinstance(x, (list, tuple)):
        for y in x:
            yield from lines(y)


for slug, x in USES.items():
    solution_art.cards(x)
    if sorted(x["order"]) != sorted("CESFR") or len({f for *_, f in x["week"][2]}) != 3 or len(x["uses"]) != 3:
        bad.append(f"{slug}: five cards, three uses and three different drawings in the week")
    words = [t for k in ("h", "lead", "C", "E", "S", "F", "R", "uses", "week", "mcp") for t in lines(x[k])] + list(plus.PAGES[slug][1:])
    for t in words:
        if NEVER.search(t):
            bad.append(f"{slug}: {t!r}")
        if len(t.split()) >= 4 and t not in OK_TWICE and not t.startswith("Claritia is "):  # what the AI chat shows while it works
            seen[t].add(slug)
bad += [f"on {', '.join(sorted(p))}: {t!r}" for t, p in seen.items() if len(p) > 1]
print("\n".join(bad) or f"{len(USES)} pages, all different")
sys.exit(bool(bad))
