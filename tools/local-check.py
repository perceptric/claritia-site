"""Finds local-business examples in articles, which the blog doesn't use (tools/listicle-guide.md, "Examples"): python3 tools/local-check.py <slug …>
Prints each line with such a word, to read and judge: some are fine (a real feature, a link, an article about that business). Never fails."""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
WORDS = (r"caf[ée]s?|coffee|roaster\w*|baker(?:y|ies|s)|bread|cakes?|bookshops?|bookstores?|bookseller\w*|florists?|flowers?|restaurants?|menus?|salons?|barber\w*|gyms?|yoga|pilates|studios?|dentists?|dental|plumb\w+|roof\w+|"
         r"electricians?|landscap\w+|garden\w*|nurser(?:y|ies)|museums?|theat(?:er|re)s?|cinemas?|brewer\w+|winer\w+|vineyards?|farm\w*|bees?|beekeep\w*|honey|pottery|ceramics?|candles?|soaps?|bikes?|bicycles?|sail\w*|boats?|schools?|"
         r"camps?|campers|climb\w+|weddings?|photograph(?:er|ers|y)|clinics?|vets?|veterinar\w+|kennels?|dogs?|cats?|cider|teas?|hotels?|guesthouse|saunas?|aquariums?|ice cream|choirs?|dance|driving|catering|caterers?|kitchens?|repairs?|"
         r"shops?|shopkeepers?|market stall|swim\w*|tennis|football|kids|parents|couples?|guests?|patients?|pets?|tickets?|plants?|toys?|quilts?|knitting|yarn|tailor|laundry|cleaning compan\w+|movers?|zoo|librar(?:y|ies)|club|festival|church\w*")
for slug in sys.argv[1:]:
    path = next(p for d in ("posts", "drafts") if (p := ROOT / "blog" / d / f"{slug}.md").exists())
    hits = [(n, re.findall(rf"\b(?:{WORDS})\b", re.sub(r"\]\([^)]*\)|/assets/\S+", "]", l), re.I), l) for n, l in enumerate(path.read_text().splitlines(), 1)]
    hits = [h for h in hits if h[1]]
    print(f"{slug}: {len(hits)} lines")
    for n, w, l in hits: print(f"   {n} [{', '.join(sorted({x.lower() for x in w}))}] {l[:150]}")
