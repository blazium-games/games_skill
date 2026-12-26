---
name: blazium-games-deploy
description: Ship game builds to Blazium Games from CI or the command line. Issues rotated deploy keys, registers a build and uploads its zipped files and Breakpad symbols with the chauffeur CLI (or the upload API), and wires the build_id into crash reporting. A web or phaser pack may name https and wss on blazium.games or blazium.online, that game's verified and grandfathered connect hosts, the staff services it turned on, and the fixed http://www.w3.org namespace strings. chauffeur refuses any other URL, or a page that reads the play session, before upload. A URL that exists only inside a JavaScript, CSS, or HTML comment is not that refusal. A scanned text file may be up to 4 MiB. The play session stays in the HttpOnly cookie. Use when the user wants to deploy, upload, publish a build, upload symbols or store images, or set up GitHub Actions or GitLab CI for Blazium Games.
license: MIT
---

# Blazium Games: Deploy Builds

Register a build, upload its files, and keep the returned `build_id` for crash reporting. Builds and symbols only upload through the chauffeur CLI or the upload API with the game's deploy key. Store images upload through chauffeur or the game's edit page on the website. MCP can list and delete them but never uploads. The same deploy key also downloads crashes, symbols, build files and store images (`chauffeur crashes pull`, `builds symbols pull`, `builds files pull`, `media pull`).

## Invoke This Skill When

- "Deploy my game to Blazium Games", "upload a build", "set up CI for Blazium Games"
- "Upload my debug symbols", "upload my screenshots"
- The user has a built game folder and a Blazium Games store page
- A CI job needs `BLAZIUM_ACCESS_TOKEN` / `BLAZIUM_SECRET_KEY`

## Prerequisites

- The `blazium-games` MCP server is connected with write access (see `blazium-games-get-started`)
- A store page exists. If not, run `blazium-games-store-page` first
- The game owner's email is verified. Uploads for an unverified owner fail with code `4096`. Check with `get_account` (`email_verified`); if needed, call `request_email_code`, ask the human for the code, and call `verify_email`. A game admin cannot verify for the owner
- Run `game_setup_walkthrough` before you build or upload. It lists the failing listing checks (cover, thumbnail, at least four screenshots, a 50-character tagline and description, taxonomy), the image limits, and `developer_ready`. Fix those first, because a page only goes public after `validate_listing` has no errors, and an upload does not fix a listing
- chauffeur: `npm install -g @blazium-games/cli` (Node.js 18 or newer). The command is `chauffeur`. It is not BlaziumLauncher. npm checks the package's integrity hash. Pin an exact version in CI. On a machine without Node.js, download the zip for that version by hand from the [install page](https://docs.blazium.games/docs/cli#install), and compare its SHA-256 with the `archive` value for the platform in the `checksums.json` file of the same `@blazium-games/cli` version before you unpack it. Do not run a download that does not match

A browser pack is `os=web` and `arch=wasm32` with `web_engine`, `web_version`, and `web_variant`. A plain page is `web`, `"1"`, and `custom`. Phaser is `phaser`, the version you ship, and `browser`. Quote `web_version`. The play origin injects `blazium-sdk.js`. Leave that file out of the zip. A `web` or `phaser` pack may name `https` and `wss` on `blazium.games` or `blazium.online`, that game's verified and grandfathered connect hosts, the staff services it turned on, and the fixed `http://www.w3.org` namespace strings. `chauffeur addfiles` refuses any other URL, and a page that reads the play session, before it zips the files or registers the build. A URL that exists only inside a JavaScript, CSS, or HTML comment is not that refusal. A scanned text file may be up to 4 MiB. The play session stays in the `HttpOnly` cookie. The page cannot read it, and the document does not contain it. Free is 1 host, Grow is 5, and Scale is 10. A staff service does not use a slot. The page may call `/blazium/token` for a lobby or Scripted API token. That token is not the play session. A Phaser pack is play-only: visitors and the launcher do not download it. See `blazium-games-web-sdk`.

## 1. Read deploy info

Call `get_deploy_info` with the game's `uid` or vanity name. get_deploy_info lists the short code only. It does not include the access token or the secret. It returns:

| Field | Use |
|-------|-----|
| `endpoints.upload_build` | `https://api.blazium.online/api/v1/tool/upload/build` |
| `endpoints.crash_ingest` | Crash reporter endpoint |
| `endpoints.events_ingest` | Events endpoint |
| `builds[]`, `latest_build_id` | Existing builds and their `build_id` |
| `keys[]` | Short code only. It is the start of the access token and is not enough to upload |
| `env` | Env var names to set in CI (`BLAZIUM_ACCESS_TOKEN`, `BLAZIUM_SECRET_KEY`, `BLAZIUM_API_URL`, `BLAZIUM_UPLOAD_URL`) plus `BLAZIUM_GAMES_APP_ID` and the latest `BLAZIUM_GAMES_BUILD_ID` for crash reporting |

## 2. Get deploy credentials

If the user already has an access token and secret stored in CI, skip this step.

Issuing a key needs developer mode on the account. `get_account` shows `developer`. If it is false and the person delegated their account, call `accept_agreement` with slug `developer-terms` (from `list_agreements`), then `enable_developer_mode`. Otherwise `4105` means the human turns it on at https://blazium.games/settings.

Otherwise **warn first**: Creating a new deploy key replaces the previous one. Uploads that used the old key stop working. After the user confirms, call `request_deploy_key` with the `uid`, right before the upload rather than early in the session. It returns both values once, after the project owner approves.

The request waits for approval. The owner has 6 hours to decide, and you then have 6 hours to retry the call. When you act for the person (`on_behalf_of_user` and `agent_assumes_responsibility`, both true), approve it in band: call `approve_request` with the `approval_id` from the response's `approval_uid` (the response's `next_step` has the exact call), then retry `request_deploy_key` with the same `idempotency_key`. `expires_in_seconds` says how long is left to approve, and `retry_within_seconds` how long you have after that. Approve only what the person asked for. The access token is `BLAZIUM_ACCESS_TOKEN`, sent as `X-Access-Token`. It can be copied later from the Deploy keys tab. The secret is `BLAZIUM_SECRET_KEY`, sent as `X-Secret-Key`. It cannot be shown again. A deploy key has no expiry date. It works until it is replaced or deleted, or the admin who created it leaves the project.

Tell the user to store the access token and the secret in a CI secret store (for example GitHub Actions secrets named `BLAZIUM_ACCESS_TOKEN` and `BLAZIUM_SECRET_KEY`) or a password manager. Never write them to a temp file, a log, or a committed file. Do not repeat them after they are stored, and don't pass the secret with `--secret` (other processes can see it). Do not list or print environment variables, or search the machine for keys. If chauffeur says a value is missing, ask the user to set it.

## 3a. Upload with chauffeur (recommended)

chauffeur signs in with the game's deploy key and sends it only to the Blazium Games API and upload service over HTTPS. On a workstation, pass the access token with `--access` and pipe the secret from a password manager to `--secret-stdin`. In CI, give the two secrets to the chauffeur steps only, as in the workflow below. `chauffeur info` confirms which game the key belongs to. See https://docs.blazium.games/docs/cli/authentication

`chauffeur addfiles` is the one upload step. It creates the build record when none exists, so `chauffeur build` is only needed first when you want the build's changelog or video. If you run it first, give `addfiles` the same `version`, `os`, `arch`, and `channel`. Otherwise the upload creates a second build and the first one stays empty. `chauffeur build` prints that reminder. A build on the `stable` channel stays private until `promote_build` (or the website) points the stable channel at it, so an upload alone does not make it live.

1. Generate `build.yml` once: `chauffeur genbuild --version 1.0.0`
2. Optionally add changelog entries: `chauffeur addchangelog --title "..." --description "..."`. A new or changed changelog on a stable build emails the owner and accepted admins. The store page shows it, and a game pulls it from `GET /api/v1/games/{game_uid}/patch/notices` until the player acknowledges it.
3. Register the build: `chauffeur build --asset build.yml --os windows --arch x86_64`. It prints `BLAZIUM_GAMES_APP_ID` and `BLAZIUM_GAMES_BUILD_ID`
4. Generate `addfiles.yml`: `chauffeur setfiles --version 1.0.0 --os windows --arch x86_64 --files ./export/windows`
5. Upload the files, and symbols if the user has them: `chauffeur addfiles --asset addfiles.yml --symbols ./symbols`

`addfiles` reuses the build with the same version, type, OS, arch, and channel (keeping its notes), zips the files, checksums them, and uploads them, in 16 MB chunks that resume after a dropped connection when over 64 MB. Keep `version` the same in both YAML files. Add `--demo` to an `os=web` upload (or `demo: true` in `addfiles.yml`) to publish it as the browser demo; `--for-sale`/`--price-cents`, `--designations` and `--embed-supported` set the other web-player choices, and leaving them all out keeps what the website or `set_web_player` chose.

Example `build.yml`:

```yaml
version: v1
spec: build
asset:
  title: "1.0.0"
  type: "game"
  description: "First release"
  version: 1.0.0
  engine_version: "4.3"
  platforms:
    - os: windows
      arch: x86_64
      channel: stable
  changelog:
    - title: "Launch"
      description: "First public build"
```

Set `engine_version` so mods can show whether they work with the build.

### Several apps (dedicated server, editor, launcher)

A project can ship more than one app, each with its own builds and channels. Add an `app` block to both YAML files, or pass `--app server --app-name "Dedicated Server"` to `build`, `addfiles`, `genbuild`, and `setfiles`:

```yaml
asset:
  app:
    id: server
    name: Dedicated Server
```

`id` is 1-32 lowercase letters, digits, or dashes; leave the block out for the main app. The store page groups downloads by app, and clean files of a non-main app are stored as `<game>-<app>-<channel>-<os>-<arch>.zip`. A build is only reused within its own app.

Other chauffeur commands:

| Task | Command |
|------|---------|
| Symbols for an existing build | `chauffeur symbols --build-id <build_id> ./symbols` (`upload_symbols_info` returns it) |
| Store images | `chauffeur media cover art/cover.png`, `chauffeur media thumbnail art/thumb.png`, `chauffeur media add shots/*.png`, `chauffeur media list`, `chauffeur media delete <uid>`, `chauffeur media move <uid> --to N`, `chauffeur media order <uid>...` |
| List builds, files, and symbol counts | `chauffeur builds list` |
| Download a build's symbols or files (sha256 checked, resumable, `--max-size` caps one file) | `chauffeur builds symbols <build_id>` and `pull`, `chauffeur builds files <build_id>` and `pull [--file <uid>]`. Web builds and files still being scanned are not served |
| Crash reports, dumps, logs, stack traces | `chauffeur crashes [--since 24h --build-id <id> --group <id>]`, `crashes groups`, `crashes get <id>`, `crashes stack <id>`, `crashes dump <id> --out f`, `crashes log <id> --out f`, `crashes pull [id] --dir crashes` |
| Download the store images | `chauffeur media pull --dir art` |
| Which game the key belongs to | `chauffeur info` |
| Player bug reports | `chauffeur bugs`, `chauffeur bugs screenshot <uid>`, `chauffeur bugs log <uid>`, `chauffeur bugs pull <uid> [--with-crash]` |
| Wait for a build's virus scan or new bug reports | `chauffeur events tail --event build.scanned`, `--event bug.created` or `--event crash.created` (prints each event as it arrives; `--json` for one JSON line each), `chauffeur events list --since 2h` |
| Achievements, stats, funnels, presence writers | `chauffeur progress show`, `chauffeur progress apply --game <uid> --file progress.yml` (`apply` needs `BLAZIUM_BEARER_TOKEN` with `mcp:catalog.write`, not the deploy key) |
| Item definitions and mint keys | `chauffeur items list\|create\|edit\|icon\|schema\|give\|set`, `chauffeur mint-key list\|create\|rename\|revoke` (the mint secret prints once) |
| Scripted API and lobby packs | `chauffeur sapi init\|feature add\|logic add\|logics\|validate\|test\|dev\|publish\|pull\|call\|features\|feature`, `chauffeur lobby publish\|set\|data` (see `blazium-games-sapi` and `blazium-games-lobby-pack`) |
| Patron tiers and posts (account token, not the deploy key) | `chauffeur patron status\|list\|tiers\|tier\|posts\|post` |
| Published blog posts (no key) | `chauffeur blog`, `chauffeur blog show <slug>` |
| Machine-readable output | Add `--json`; exit codes are 0 ok, 1 usage, 2 API error, 3 network |

Store images have a size limit: 2048x1152 at most for the cover and screenshots, and 1920x1080 for the thumbnail. An image over the limit is rejected, and the error says to add `--fit`. `--fit` scales it down and keeps its aspect ratio, for example `chauffeur media cover art/cover-4k.png --fit`. It works on `chauffeur media cover`, `chauffeur media thumbnail` and `chauffeur media add`. Animated GIFs cannot be scaled, so export one frame as PNG.

Errors print the API code with a hint. See https://docs.blazium.games/docs/cli/troubleshooting

## 3b. Upload API directly

Use this only when chauffeur can't run.

1. `POST https://api.blazium.online/api/v1/tool/upload/build` with headers `X-Access-Token` and `X-Secret-Key` and JSON:

   ```json
   { "version": "1.0.0", "build_type": "game", "os": "windows", "arch": "x86_64",
     "channel": "stable", "title": "1.0.0", "description": "First release",
     "changelog_items": [{ "title": "Launch", "description": "First public build" }] }
   ```

   The same version, type, OS, arch, and channel update one build instead of creating another, replacing its title, description, and changelog. The response includes `build_id`.

2. `POST https://uploader.blazium.online/api/v1/tool/upload/files` (multipart, same headers) with fields `build_id`, `os`, `arch`, `channel`, `checksum` (SHA-256 hex of the zip), and `file` (a `.zip`, max 5 GB). Folders inside the zip are kept.

   - `os`: `windows`, `macos`, `linux`, `android`, `ios`, or `web`
   - `arch`: `x86_64`, `x86`, `arm64`, `arm32`, `arm`, `universal`, `wasm32`, or `wasm`
   - `channel`: lowercase letters, digits, `-`, `_`; starts with a letter or digit; up to 32 characters
   - `app` (optional, on both calls): the app id for a second app such as a dedicated server, with `app_name` for its display name

3. For large files, open a session first: `POST https://uploader.blazium.online/api/v1/tool/upload/sessions` (same headers, form fields `filename`, `total_size`, `checksum`, `os`, `arch`, `channel`, and `build_id`). The `201` response has `session_id`, `expected_size`, `current_size`, and `expires_at` (6 hours). Send the chunks in order to `/tool/upload/files` as multipart `file` parts with `X-Upload-Session-ID` and `Content-Range: bytes <start>-<end>/<total>`. Each returns `202` until the last one finishes the upload. On an error, resume from its `current_size`.

| Error code | Meaning |
|------------|---------|
| `4020`-`4023` | Missing, unknown, or revoked deploy key headers |
| `4026` | Missing or too-long field on build registration |
| `4037` | Missing `file`, or a form that could not be read |
| `4038` | Missing build identification on file upload |
| `4039` | Build not found (register it first) |
| `4041` | Invalid `checksum`, `os`, `arch`, or `channel`, the file is not a `.zip`, the web engine is not published, the pack names a host that is not allowed, or a page reads the play session |
| `4043` | Over 5 GB, or larger than the chunk's `Content-Range` (`413`) |
| `4044` | Missing or invalid session headers, or a chunk that doesn't continue the session (resume from `current_size`) |
| `4045` | Upload session not found or expired; open a new one |
| `4046` | Checksum mismatch; recompute the SHA-256 of the zip |
| `4047` | Another chunk for this session is still uploading; wait and retry |
| `4096` | The project owner must verify their email before uploading |
| `4290` / `4291` | Too many uploads or open sessions for this game; wait and retry |

Uploaded build files are private. Players download them through short-lived links after verifying their email, and paid games also need a license.

A build is offered to players only after its virus scan passes. Wait for it instead of polling `scan_status`: an agent with an MCP key subscribes to `build.scanned` for the game (`events/poll`, `events/stream`, or the `watch_game_events` prompt), and a terminal or CI job runs `chauffeur events tail --event build.scanned`. Each event names the `build_id`, `file_uid` and `verdict` (`clean`, `infected` or `error`); then check `scan_status` for that file. While MCP events are off, both answer that events are not turned on yet; fall back to `scan_status`.

## 4. GitHub Actions

```yaml
name: Deploy to Blazium Games
on:
  push:
    tags: ["v*"]
permissions:
  contents: read
jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version: 24
      - name: Install chauffeur
        run: npm install -g @blazium-games/cli@0.1.64
      - name: Register build
        env:
          BLAZIUM_ACCESS_TOKEN: ${{ secrets.BLAZIUM_ACCESS_TOKEN }}
          BLAZIUM_SECRET_KEY: ${{ secrets.BLAZIUM_SECRET_KEY }}
        run: chauffeur build --asset build.yml --os linux --arch x86_64 --json > build.json
      # Export your game into ./export/linux here, with the build_id from build.json
      # (jq -r '.builds[0].build_id' build.json) in the crash reporter settings.
      - name: List the files to upload
        run: chauffeur setfiles --version "${GITHUB_REF_NAME#v}" --os linux --arch x86_64 --files ./export/linux
      - name: Upload files and symbols
        env:
          BLAZIUM_ACCESS_TOKEN: ${{ secrets.BLAZIUM_ACCESS_TOKEN }}
          BLAZIUM_SECRET_KEY: ${{ secrets.BLAZIUM_SECRET_KEY }}
        run: chauffeur addfiles --asset addfiles.yml --symbols ./symbols
```

The deploy key reaches only the two steps that call the API. `0.1.64` is an example pin; check the current release with `npm view @blazium-games/cli version` and update it on purpose. `build.yml` must use the tag's version without the `v`. For several platforms use a matrix, and for GitLab CI see https://docs.blazium.games/docs/cli/ci

## 5. Hand off to crash reporting

Give the new `build_id` to the crash reporter as `X-Build-Id`: in Blazium Engine, write it into the export's `application/crash_reporter/build_id` project setting. `chauffeur build` prints it as `BLAZIUM_GAMES_BUILD_ID` so CI can pass it to the export step; `list_game_builds` and `get_deploy_info` return it too. Continue with `blazium-games-crash-reporting`, which also adds the standard launch events.

## Docs

- https://docs.blazium.games/docs/deploy
- https://docs.blazium.games/docs/cli
- https://docs.blazium.games/docs/cli/reference
