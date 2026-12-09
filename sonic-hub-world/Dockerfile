# Builds the site with Node 24 (what Railpack used), then serves dist/ with Caddy (see Caddyfile) in place of
# `npm start` (serve): a few MB of memory in place of ~100 MB of Node.
FROM node:24-slim AS build
WORKDIR /app
COPY package.json package-lock.json ./
RUN npm ci --no-audit --no-fund
COPY . .
RUN npm run build

FROM caddy:2-alpine
COPY Caddyfile /etc/caddy/Caddyfile
COPY --from=build /app/dist /srv
