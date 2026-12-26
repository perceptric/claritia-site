#!/bin/sh
# Keeps tryclaritia.com up to date from the OVH server itself. It runs in the `publisher` container (deploy/docker-compose.yml),
# once a minute: it gets the newest main, publishes the blog articles whose time has come (tools/blog-schedule.txt), checks them
# and copies the finished site to /srv, where Caddy serves it. If GitHub can't be reached, articles still go out on time from the
# copy it has. If a check fails, the site stays as it was, and `docker logs claritia-publisher` says why.
# The drafts stay in blog/drafts/ in the repo: what's live is main plus every article on the list whose time has passed.
set -eu
REPO=${REPO:-https://github.com/perceptric/claritia-site.git}
WORK=${WORK:-/work}
SITE=${SITE:-/srv}
export PYTHONDONTWRITEBYTECODE=1 GIT_TERMINAL_PROMPT=0
say() { echo "$(date -u '+%Y-%m-%d %H:%M:%S') $*"; }

cd "$WORK"
if [ ! -d repo/.git ]; then
  rm -rf repo.new
  git clone -q --depth 1 --branch main "$REPO" repo.new
  mv repo.new repo
fi
cd repo
timeout 300 git fetch -q --depth 1 origin main || say "GitHub didn't answer, so this uses the copy from before."
git reset -q --hard origin/main
git clean -qfdx
commit=$(git rev-parse HEAD)

# Nothing to do when neither main nor the list of due articles changed since the last time.
now="$commit $(python3 tools/blog-publish.py --planned | sed -n 's/^  ready  //p' | tr '\n' ' ')"
if [ "$now" = "$(cat "$WORK/live" 2>/dev/null || true)" ] && [ -f "$SITE/version.json" ]; then exit 0; fi

if ! python3 tools/blog-publish.py --planned --go > "$WORK/out" 2>&1; then
  tail -n 30 "$WORK/out"
  say "The blog didn't pass its checks, so the site stays as it was."
  exit 1
fi
printf '{"commit":"%s"}\n' "$commit" > version.json
# What's in .dockerignore stays out. Unchanged files are left alone, and the new pages arrive before old ones go.
rsync -rlc --delete-after --exclude-from=.dockerignore --exclude=.dockerignore ./ "$SITE/"
# Every picture the articles use has to have arrived (in Dec 2026 a leave-out rule was too wide and 149 screenshots went missing).
gone=$(grep -rhoE '"/assets/blog/[^" ?#]+' "$SITE/blog" --include=index.html | cut -c2- | sort -u | while read -r f; do [ -f "$SITE$f" ] || echo "$f"; done)
if [ -n "$gone" ]; then say "WARNING: live articles use pictures that aren't on the site:"; echo "$gone" | head -n 20; fi
printf '%s' "$now" > "$WORK/live"
say "Live: $now"
