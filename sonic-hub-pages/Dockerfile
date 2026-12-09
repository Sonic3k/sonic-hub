# This folder is the site as it stands, with no build: Caddy serves it (see Caddyfile) in place of `serve .`.
FROM caddy:2-alpine
COPY . /srv
RUN mv /srv/Caddyfile /etc/caddy/Caddyfile
