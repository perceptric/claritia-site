# tryclaritia.com on the OVH server: the repo's files served by Caddy with the rules in Caddyfile, behind Traefik (which handles
# HTTPS). Built and published by .github/workflows/build-images.yml on every push to main.
FROM public.ecr.aws/docker/library/caddy:2.10-alpine
COPY Caddyfile /etc/caddy/Caddyfile
COPY . /srv
EXPOSE 8080
# The commit this image is built from, at tryclaritia.com/version.json, so a deploy can check it went live.
ARG GIT_COMMIT=""
RUN printf '{"commit":"%s"}\n' "$GIT_COMMIT" > /srv/version.json
