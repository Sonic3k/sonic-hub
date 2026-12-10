# Sonic Hub

A personal monorepo: the memory vault and its portal, the admin, and the smaller sites the portal links to.
Each app is its own Railway service built from its folder; a merge to `main` deploys.

| Folder | What it is |
|--------|------------|
| `angels-islands-api/` | The backend (Spring Boot 3, Java 17, PostgreSQL): media and collections, people, memories, journal, money, music, games, the computer and phone of a moment (`/api/desk`, `/api/social`) |
| `angels-islands-admin/` | Admin for everything in `angels-islands-api` (React, Vite, TypeScript) |
| `sonic-hub-web/` | The portal (React, Vite, TypeScript), mobile-friendly: reading, albums, memories, and `/pc`, `/phone` — Facebook, Yahoo, SMS, Zalo… as they were |
| `sonic-hub-game/` | Game portal, shareable with friends |
| `sonic-hub-game-api/` | Players and saves for every game, whichever repository the game lives in |
| `sonic-hub-world/` | Nơi chốn — places of a life rebuilt in 3D |
| `sonic-hub-pages/` | Static demo pages and import scripts |

Rules for changing `angels-islands-api` and the apps that read it: see `CLAUDE.md`.

Media files live in Backblaze B2 behind Bunny CDN (`sonic-hub.b-cdn.net`). On the shared Postgres,
`angels-islands-api` uses the default database; `sonic-hub-game-api` creates its own.

Each service's build, start command and health check are set on the service itself in Railway, not in a file:
Railway no longer reads `railway.toml` (it ignores them from 2027-01-01). Each service deploys only when its own
folder changes (watch paths).

- `angels-islands-api`: built by Nixpacks, started with `java -jar target/angels-islands-api.jar`, health check
  `/actuator/health` (120 s); the JVM flags are in the service's variable `JAVA_TOOL_OPTIONS`.
- `sonic-hub-web`, `angels-islands-admin`, `sonic-hub-world`, `sonic-hub-game`, `sonic-hub-pages`: built from the
  folder's `Dockerfile` and served by Caddy (`Caddyfile`), health check `/`.

Uploads go straight to the bucket. Railway bills what the API sends out, and an upload used to come in and go
straight back out to B2. Now a client PUTs each file into the `sonic-hub` bucket under `incoming/` (URLs from
`POST /api/uploads/stage`) and sends the same request as before to the same endpoint, each file replaced by a field
`staged:<field>` = `{"key", "name", "type"}`. The API (package `upload`) fetches the file to disk and hands the
endpoint the same `MultipartFile` it always got, so names, types, metadata and time zones come out as before
(`StagedUploadParityTest`); the file is then copied inside B2 (media, posters, soundtracks, music, game files, raw
imports). The admin uses `src/api/stagedUpload.ts`; scripts use `tools/staged_upload.py` (`post_staged`, called
like `requests.post`). Each falls back to a normal upload if staging fails. The bucket's CORS (browser PUTs) and the
rule that clears `incoming/` after about two days are set by `tools/b2_direct_upload_setup.py`.

The first version of the hub — `sonic-hub-api` (tasks, todos, problems), `sonic-hub-admin`, `sonic-hub-companion`
and the Telegram `sonic-hub-connector` — was removed on 2026-11-26; it is in the git history before that date.
Ôn Bài (`sonic-hub-learn`: its quiz API, site and database) was removed on 2026-12-10, its learning part now being
in Hidden Palace; it too is in the git history. Its four design demos stay in `sonic-hub-pages` (`learn-*.html`).
