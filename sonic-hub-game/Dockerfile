# Builds the shelf with Node 24 (what Railpack used), then serves dist/ with Caddy (see Caddyfile) in place of
# `npm start` (serve): a few MB of memory in place of ~90 MB of Node. The build brings in the kept games itself
# (scripts/fetch-kept.mjs), so it needs the network, as before.
FROM node:24-slim AS build
WORKDIR /app
COPY package.json package-lock.json ./
RUN npm ci --no-audit --no-fund
COPY . .
# The game API's address, baked into the bundle at build time (src falls back to the production address).
ARG VITE_GAME_API
RUN npm run build

FROM caddy:2-alpine
COPY Caddyfile /etc/caddy/Caddyfile
COPY --from=build /app/dist /srv
