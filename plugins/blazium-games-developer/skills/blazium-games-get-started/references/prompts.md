# Blazium Games MCP prompts

| Prompt | Arguments | Purpose |
|--------|-----------|---------|
| `setup_account` | none | Create an account, confirm the email code, and save the first key. A later connection calls `elevate_session`. Do not set Authorization |
| `sign_in` | none | Sign in with a typed password. The connection is logged in only after sign-in succeeds |
| `draft_game_page` | `pitch` (required) | Draft a name, one-line tagline, and two-paragraph description from a short pitch |
| `improve_game_copy` | `description` (required) | Rewrite an existing store description while keeping the facts |
| `analytics_summary` | `uid` (required) | Summarize the last 30 days of views, visitors, downloads and purchases using `get_game_analytics` |
| `investigate_slow_build` | `uid`, `build_b` (required), optional `build_a` | Find out whether a build is slower or crashes more than another one, and where |
| `bootstrap_game` | `pitch`, `uid` (both optional) | Create or find a store page and read deploy info. `request_deploy_key` runs only when the human asked for a new key |
| `setup_oauth_app` | `uid` | Register one sign-in application. If the owner must approve, no secret was issued. The person opens `confirm_url`, then retry with the same `idempotency_key` |
| `review_oauth_apps` | `uid` | Report each sign-in application. Do not create, rotate, or delete on its own |
| `instrument_game` | `uid` (required), optional `engine` | Inspect the project, propose a privacy-safe event list, register schemas with dry runs, validate samples, add tracking code, and verify test events arrive |
| `watch_game_events` | `uid` (required), `events`, `delivery` (`poll`, `stream`, or `webhook`) | Choose events for a game and a delivery mode, then set it up with `events/poll`, `events/stream`, or `events/subscribe` |

## `bootstrap_game` steps

1. `get_setup`
2. `create_game` from the pitch with `draft` visibility if no matching game exists
3. `get_deploy_info`
4. `list_game_builds` for existing `build_id` values
5. Read the deploy key with `get_deploy_info`. Call `request_deploy_key` only when the human asked for a new key. Creating one replaces the previous key, and uploads that used the old key stop working. It returns both values once, after the project owner approves. The access token can be copied later from the Deploy keys tab. The secret cannot.
6. After `POST /api/v1/tool/upload/build`, store the returned `build_id` as `BLAZIUM_GAMES_BUILD_ID` and send it as `X-Build-Id` from crash reporters
7. Print env var names and URLs. Do not echo secrets after the user has stored them
