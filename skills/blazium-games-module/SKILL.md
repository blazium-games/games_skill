---
name: blazium-games-module
description: Blazium engine games call the games module for login, scripted lobbies, and ICE.
license: MIT
---

# Blazium Games module

This skill is the private launcher host, class `Blazium`. A public Blazium Engine game uses the `BlaziumGames` singleton instead, and it loads the SDK library. The Godot addon node is a third object and does not load that library.

Blazium games that ship inside the launcher call the private host. Official DLL auth stays in the launcher pipe. The other auth is the private login websocket at `wss://login.blazium.online/api/v1/connect` (`getid`, `getlogin`, JWT, then the socket closes). Lobby create and join, and ICE fetch, run only after that token exists.

Inside a Discord activity, the module sends API, login, and lobby traffic through `{applicationId}.discordsays.com`. Unity and Unreal do not.

## Scoped tokens

`Blazium.request_token(audience, game_uid = "")` returns a short-lived token for one game and one audience: `"sapi"` (Scripted API) or `"lobby"` (lobby routes). Send it as `Authorization: Bearer <token>`. The login JWT never leaves the host.

- Success: `ok = true`, `token`, `audience`, `game_uid`, `expires_at`, `expires_in`. The token is a secret; do not log it.
- Failure: `ok = false`, `error`, and `code`: `bad_audience`, `game_mismatch`, `not_logged_on`, `not_owned`, `forbidden`, `unknown_game`, `feature_off`, `rate_limited`, `tokens_unavailable`, `no_service`, or `refused`.
- An SDK connection is bound to one game. An empty `game_uid` means that game, and any other game fails with `game_mismatch`.
- Native Unity and Unreal builds reach the same call through the SDK (`RequestToken`, wire message 33). It needs an engine build that includes games_module #67; an older host answers `host_too_old`.

See https://docs.blazium.games/docs/engines#scoped-tokens-from-the-engine-host.

The native library's default host is BlaziumLauncher.
