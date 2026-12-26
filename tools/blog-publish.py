"""Publishes the blog articles that are due, from the list the owner approved (tools/blog-schedule.txt).

  python3 tools/blog-publish.py          shows what's due now and what's holding anything back. Changes nothing.
  python3 tools/blog-publish.py --go     moves the ready ones from blog/drafts/ to blog/posts/ and builds the blog
  --planned                              counts every article as out at its planned time, so the result is the same whenever it runs
  --today 2027-01-04T09:30               pretends it's another time, for a try-out in a copy of the site

An article waits when its prices were read more than 30 days ago (read them again, fix the article and its "read on" date,
then change the last date on its line in tools/blog-schedule.txt), or when it links to an article that isn't live yet. An article that goes
out late gets the day it really went out. Times are UTC (a day with no time means midnight). Commit and push
afterwards: nothing is live before that. On the server deploy/publish.sh does all of it by itself, every minute.
"""
import datetime, pathlib, re, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DRAFTS, POSTS = ROOT / "blog" / "drafts", ROOT / "blog" / "posts"
MAX_AGE = 30
day = datetime.date.fromisoformat
when = datetime.datetime.fromisoformat
now = when(sys.argv[sys.argv.index("--today") + 1]) if "--today" in sys.argv else datetime.datetime.now(datetime.timezone.utc).replace(tzinfo=None)
today = now.date()

rows = [line.split() for line in (ROOT / "tools" / "blog-schedule.txt").read_text().splitlines() if line.strip() and not line.startswith("#")]
waiting = [(when(d), slug, day(seen)) for d, slug, seen in rows if not (POSTS / f"{slug}.md").exists()]
due = {slug: seen for d, slug, seen in waiting if d <= now}
planned_on = {slug: d.date() if "--planned" in sys.argv else today for d, slug, seen in waiting}
live = {p.stem for p in POSTS.glob("*.md")}

held = {}
for slug, seen in due.items():
    if not (DRAFTS / f"{slug}.md").exists():
        held[slug] = "its draft is missing"
    elif (planned_on[slug] - seen).days > MAX_AGE:
        held[slug] = f"its prices were read {(planned_on[slug] - seen).days} days before, on {seen}, so they need reading again"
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
print(f"{now:%Y-%m-%d %H:%M} UTC: {len(due)} due, {len(waiting)} of {len(rows)} still to publish")
for slug in ready:
    print(f"  ready  {slug}")
for slug, why in held.items():
    print(f"  waits  {slug}: {why}")
if not waiting:
    print("  everything on the list is live")
elif not due:
    print(f"  next: {min(waiting)[0]:%Y-%m-%d %H:%M}")

if "--go" in sys.argv and ready:
    for slug in ready:
        text = (DRAFTS / f"{slug}.md").read_text()
        text = re.sub(r"^date: \S+", f"date: {planned_on[slug]}", text, count=1, flags=re.M)
        (POSTS / f"{slug}.md").write_text(text)
        (DRAFTS / f"{slug}.md").unlink()
    subprocess.run([sys.executable, str(ROOT / "tools" / "blog.py")], check=True)
    subprocess.run([sys.executable, str(ROOT / "tools" / "blog-check.py"), *ready], check=True)
    print("published in this copy: " + ", ".join(ready) + ". Commit and push to put them live.")
