---
name: blazium-games-crash-reporting
description: Send crash reports, standard launch events, and custom events from a game to Blazium Games. Configures the Blazium Engine crash reporter or a custom HTTP reporter with X-App-Id and X-Build-Id, adds the session_start, boot_ok, first_input, session_end, and quit events that rate launch health, uploads Breakpad symbols with chauffeur, and verifies reports arrive. Use when the user wants crash reporting, crash dumps, symbols, launch health, error telemetry, or gameplay events for a Blazium Games project.
license: MIT
---

# Blazium Games: Crash Reporting

Wire a game to `POST https://api.blazium.online/api/v1/public/crashes` so crashes show up in `list_game_crashes`.

## Invoke This Skill When

- "Add crash reporting", "send crash dumps to Blazium Games", "why aren't my crashes showing up?"
- The user wants custom gameplay or telemetry events
- A build was just deployed and needs its `build_id` wired in

## Prerequisites

- The `blazium-games` MCP server is connected
- At least one registered build (see `blazium-games-deploy`)

## 1. Resolve identity

1. Call `get_deploy_info` with the game `uid`. Read `auth.crash_headers`:
   - `X-App-Id`: the game uid
   - `X-Build-Id`: the latest build's `build_id`
2. If the user ships several platforms or channels, call `list_game_builds` and pick the `build_id` matching the exact version, OS, arch, and channel. Every combination is its own build.

`X-Build-Id` is the build UID, or the `external_id` registered for that build. With an `external_id`, send the build's `os`, `arch` and `channel` too. Neither value is a secret, so both are safe to ship inside the game. Players do not sign in or enter a code.

A dedicated server uses a server key instead. See section 2c.

## 2a. Blazium Engine games

Set these in Project Settings under `application/crash_reporter/`:

| Setting | Value |
|---------|-------|
| `enabled` | `true` |
| `upload_mode` | `InEngine`, `Sidecar`, or `Both` |
| `endpoint` | `https://api.blazium.online/api/v1/public/crashes` |
| `app_id` | the game uid (`X-App-Id`) |
| `build_id` | the build UID (`X-Build-Id`) |
| `app_version` | the build version |
| `build_channel` | `stable`, `beta`, etc. |
| `require_user_consent` | `true` (recommended) |
| `privacy_policy_url` | `https://blazium.games/privacy-policy` or your own |

For the sidecar UI, place the [crash_reporter](https://github.com/blazium-games/blazium_crash_reporter) binary next to the game executable. Never put secrets in Project Settings.

In CI, write `build_id` into the project before exporting, so each exported binary reports against its own build.

### Stock Godot

Use the native extension [blazium-games/games_godot](https://github.com/blazium-games/games_godot) with Godot 4.1 to 4.8 on Windows, Linux, macOS and Android, and with Godot 4.2 to 4.8 on iOS. Do not write a custom reporter there. Unpack it into the project, set `blazium/game/game_uid`, upload a build so the game has a build ID, and save the player's answer with `BlaziumCrash.set_consent()`. With the addon, use the addon's `set_consent()` instead. Test it in an exported game with `BlaziumCrash.induce_crash()` and a second start. The steps are in https://docs.blazium.games/docs/crash-reporting#stock-godot.

## 2b. Custom reporter

1. Create the report:

   ```http
   POST https://api.blazium.online/api/v1/public/crashes
   X-App-Id: <game uid>
   X-Build-Id: <build_id>
   Content-Type: application/json

   { "id": "<random id for this crash>", "has_dump": true, "has_log": true,
     "reads_upload_refusals": true, "app_name": "My Game", "app_version": "1.0.0",
     "engine_version": "4.8", "os": "windows", "arch": "x86_64",
     "user_message": "It froze on level 3", "anonymous": true, "metadata": {} }
   ```

   The response is `201` with `id` and an `uploads` object containing `dump` and/or `log` entries: `url`, `method` (`PUT`), `expires_at` (24 hours), `max_bytes` (64 MB), and `filename` (`dump.dmp` or `log.txt`).

2. Upload each file to its `url` with `PUT`, sending the raw bytes (or a multipart `file` part). Each URL works once. Keep each file until its upload finishes. To retry, send the same `id`: the answer is the first report, with an address for each file that has not arrived.

| Error code | Meaning |
|------------|---------|
| `4001` | Invalid JSON body |
| `4000` | Missing or oversized `X-App-Id` or `X-Build-Id` |
| `4010` | The server key or ingest secret is not valid |
| `4033` | Crash reporting is off for this project, or the server key may not send reports |
| `4030` | Unknown app id, or a `build_id` that doesn't belong to that app. Use the `build_id` from `list_game_builds`, or a version registered as that build's `external_id` |
| `4150` | The form carries a file. Send JSON, then upload each file |
| `4130` | `metadata` has more than 64 keys (`413`) |
| `4290` | A limit was reached (`429`). Keep the report and retry later |

Past the daily file limit, a sender that sets `reads_upload_refusals` gets `uploads_refused: "daily_file_limit"` with the report stored. Keep the files and send the same `id` the next day.

## 2c. A dedicated server

1. Call `request_server_key` with `role` `game_server` and `scopes: ["reports"]`. The secret is returned once. Store it in the server's environment, never in a build that players download.
2. Send the same crash body to `https://api.blazium.online/api/v1/server/crashes` with `X-Server-Key` and `X-Build-Id`. `/api/v1/server/events` and `/api/v1/server/bugs` work the same way.
3. These reports have `origin` `server`. Filter with `list_game_crashes` and `origin`.

Do not send `boot_ok` or `crash` launch events from a server. They describe a player's install. Register funnels for the server's own steps.

## 3. Standard events (always add these)

Every game should send the six standard events so the developer gets a launch health band for each build. Add them without being asked whenever you wire crash reporting, and tell the user you did.

| Event | When | Fields |
|-------|------|--------|
| `session_start` | Process started | |
| `boot_ok` | First frame of the main menu or first scene | `install_id` (required), `ms` since start (optional, 0 to 600000) |
| `first_input` | First key, click, touch or gamepad button | `ms` (optional, 0 to 600000) |
| `session_end` | Normal close | `seconds` (required, whole number 0 to 86400) |
| `quit` | The player chose Quit | |
| `crash` | Next launch after a confirmed native crash, with consent | `install_id` (required) |

Send them to the events endpoint below with `"anonymous": true` and the same random `install_id` on every event: 16 random bytes as 32 lowercase hexadecimal characters, made after the player agrees and stored in `user://`. Clamp `ms` and `seconds` to their ranges: one invalid standard event refuses the whole request with `4158`.

For Blazium and Godot, add an autoload (for example `res://autoload/blazium_events.gd`, registered in Project Settings > Autoload) that sends `session_start` in `_ready`, `boot_ok` after the first processed frame, `first_input` from `_input` once, and `session_end` on `NOTIFICATION_WM_CLOSE_REQUEST`, and exposes a `quit_game()` that sends `quit` and `session_end` before quitting. A complete script is in https://docs.blazium.games/docs/crash-reporting#standard-events. Use the same `app_id` and `build_id` as the crash reporter. For other engines, send the same events at the same moments.

The store page, search and shelves count only launches of signed-in players who hold the game. If the game signs players in, also ask for a scoped token with the `events` audience, send it as `Authorization: Bearer`, and set `"anonymous": false` for players who agreed to that. See https://docs.blazium.games/docs/crash-reporting#launches-that-count-for-the-store.

Ask before adding them if the game has no privacy policy or the user needs player consent for telemetry.

## 4. Custom events (optional)

Register the name first with `set_funnels`. Then record it from the signed-in client, a game server key, or a scripted lobby. Unknown names are refused. See https://docs.blazium.games/docs/progress. The six standard events stay on the public route above.

## 5. Symbols

Stacks from minidumps only show addresses until Breakpad symbols are uploaded for that build. Symbols can only be uploaded with the chauffeur CLI and the game's deploy key:

1. Export with debug symbols (the `.pdb` on Windows, an unstripped binary or `.debug` file on Linux, the `.dSYM` on macOS).
2. Make `.sym` files: `cargo install dump_syms`, then `dump_syms <pdb|binary|dSYM> > symbols/<name>.sym`.
3. Upload: `chauffeur symbols --build-id <build_id> symbols/`, or `--symbols symbols/` on `chauffeur addfiles`. `upload_symbols_info` returns the exact command.

Check with `list_build_symbols`. To get a build's symbols back (for a local `minidump_stackwalk`), run `chauffeur builds symbols pull <build_id> --dir symbols`. Details: https://docs.blazium.games/docs/cli/symbols

## 6. Verify

1. Trigger a test crash or send the JSON above with `curl` and `"editor_test": true`, `"has_dump": false`, `"has_log": false`, which marks it as a setup test and notifies no one.
2. Call `list_game_crashes` and confirm the new report and its `build_id`.
3. Run an exported release build once and check that the events request is accepted. After about an hour, call `get_build_health`: the build's `devices` and `boot_ok` go up. Runs from the editor or a debug build are not counted, and neither is an event without `install_id`. A build gets a rating once 20 devices have launched it in 30 days. Launch events never appear in `get_game_analytics`, which lists only the custom events from step 4.
4. Hand off to `blazium-games-debug-crash` to read the crash.

To hear about new crashes and bug reports without polling the lists, subscribe to `crash.created` (optionally for one `build_id`) and `bug.created` for the game with `events/poll`, `events/stream`, a webhook (`events/subscribe`), or the `watch_game_events` prompt. Crashes need `mcp:crash.read` and bug tickets `mcp:bugs.read`. Events carry ids only; read each with `get_crash` or `get_bug_ticket`. A terminal or CI job with the deploy key can run `chauffeur events tail --event crash.created` (or `bug.created`), then `chauffeur crashes pull <crash_id> --dir crashes` to save the dump, log and stack trace. `chauffeur crashes pull --since 24h --dir crashes` fetches the last day and keeps files it already has, so it suits a scheduled job. Dumps can hold player memory: keep them private.

If nothing arrives, read the answer's error code, check that `X-Build-Id` belongs to this game (`get_game_build`) and that the endpoint is the `crash_ingest` URL from `get_deploy_info`.

## Docs

https://docs.blazium.games/docs/crash-reporting
