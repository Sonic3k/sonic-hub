# Builds the web with Node 18 (what Nixpacks used), then serves dist/ with Caddy (see Caddyfile) in place of
# `npx serve -s dist`: a few MB of memory in place of ~110 MB of Node.
FROM node:18-slim AS build
WORKDIR /app
COPY package.json package-lock.json ./
RUN npm ci --no-audit --no-fund
COPY . .
# The addresses the web calls are baked into the bundle at build time; Railway hands the service's variables in.
ARG VITE_API_URL
ARG VITE_FOOTBALL_URL
ARG VITE_MYSTIC_URL
ARG VITE_PALACE_URL
ARG VITE_WORLD_URL
RUN test -n "$VITE_API_URL" || (echo "VITE_API_URL is not set: the web would call http://localhost:8080" >&2; exit 1)
RUN npm run build

FROM caddy:2-alpine
COPY Caddyfile /etc/caddy/Caddyfile
COPY --from=build /app/dist /srv
