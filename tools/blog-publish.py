"""Publishes the blog articles that are due, from the list the owner approved (tools/blog-schedule.txt).

  python3 tools/blog-publish.py          shows what's due today and what's holding anything back. Changes nothing.
  python3 tools/blog-publish.py --go     moves the ready ones from blog/drafts/ to blog/posts/ and builds the blog
  --today 2027-01-04                     pretends it's another day, for a try-out in a copy of the site

An article waits when its prices were read more than 30 days ago (read them again, fix the article and its "read on" date,
then change the last date on its line in tools/blog-schedule.txt), or when it links to an article that isn't live yet. An article that goes
out late gets the day it really went out. Days are UTC. Commit and push afterwards: nothing is live before that.
"""
import datetime, pathlib, re, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DRAFTS, POSTS = ROOT / "blog" / "drafts", ROOT / "blog" / "posts"
MAX_AGE = 30
day = datetime.date.fromisoformat
today = day(sys.argv[sys.argv.index("--today") + 1]) if "--today" in sys.argv else datetime.datetime.now(datetime.timezone.utc).date()

rows = [line.split() for line in (ROOT / "tools" / "blog-schedule.txt").read_text().splitlines() if line.strip() and not line.startswith("#")]
waiting = [(day(d), slug, day(seen)) for d, slug, seen in rows if not (POSTS / f"{slug}.md").exists()]
due = {slug: seen for d, slug, seen in waiting if d <= today}
live = {p.stem for p in POSTS.glob("*.md")}

held = {}
for slug, seen in due.items():
    if not (DRAFTS / f"{slug}.md").exists():
        held[slug] = "its draft is missing"
    elif (today - seen).days > MAX_AGE:
        held[slug] = f"its prices were read {(today - seen).days} days ago, on {seen}, so they need reading again"
# An article can link to one that goes out the same day, so keep looking until nothing changes.
while True:
    going = live | (set(due) - set(held))
    more = {}
    for slug in set(due) - set(held):
        gone = sorted(set(re.findall(r"\]\((?:https://[^/)]*claritia[^/)]*)?/blog/([a-z0-9-]+)", (DRAFTS / f"{slug}.md").read_text())) - going)
        if gone:
            more[slug] = "it links to " + ", ".join(gone) + ", not live yet"
    if not more:
        break
    held.update(more)

ready = [slug for slug in due if slug not in held]
print(f"{today}: {len(due)} due, {len(waiting)} of {len(rows)} still to publish")
for slug in ready:
    print(f"  ready  {slug}")
for slug, why in held.items():
    print(f"  waits  {slug}: {why}")
if not waiting:
    print("  everything on the list is live")
elif not due:
    print(f"  next: {min(waiting)[0]}")

if "--go" in sys.argv and ready:
    for slug in ready:
        text = (DRAFTS / f"{slug}.md").read_text()
        planned = day(re.search(r"^date: (\S+)", text, re.M).group(1))
        if planned != today:
            text = re.sub(r"^date: \S+", f"date: {today}", text, count=1, flags=re.M)
        (POSTS / f"{slug}.md").write_text(text)
        (DRAFTS / f"{slug}.md").unlink()
    subprocess.run([sys.executable, str(ROOT / "tools" / "blog.py")], check=True)
    subprocess.run([sys.executable, str(ROOT / "tools" / "blog-check.py"), *ready], check=True)
    print("published in this copy: " + ", ".join(ready) + ". Commit and push to put them live.")
