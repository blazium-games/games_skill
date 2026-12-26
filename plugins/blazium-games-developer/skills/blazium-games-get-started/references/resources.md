# Blazium Games MCP resources

JSON resources return JSON. `{uid}` accepts a game uid or vanity name. `ui://` resources return HTML for hosts that support MCP Apps.

## Resources

| URI | Name | Contents |
|-----|------|----------|
| `blazium-games://me` | `me` | Authenticated user (account tokens only) |
| `blazium-games://games` | `games` | Games list |
| `ui://blazium-games/account.html` | `account` | Account status, with links to finish sign-in on the website. MIME `text/html;profile=mcp-app` |
| `ui://blazium-games/approval.html` | `approval` | Approval status, confirm link, and the emailed code |
| `ui://blazium-games/dev-game.html` | `dev-game` | Store pages this account can edit |
| `ui://blazium-games/analytics.html` | `analytics` | Number tiles, daily line charts and tables for one game |
| `ui://blazium-games/sales.html` | `sales` | Sales, and a price form that saves when the human clicks |
| `ui://blazium-games/crashes.html` | `crashes` | Crash reports and a private download link |
| `ui://blazium-games/performance.html` | `performance` | Performance: two builds side by side, the worst scenes and moments, and one metric over time |
| `ui://blazium-games/bugs.html` | `bugs` | Bug tickets, status buttons, and the log |
| `ui://blazium-games/builds.html` | `builds` | Builds, virus scans, build health, and the browser player choice |
| `ui://blazium-games/reviews.html` | `reviews` | Player reviews and a public reply that saves when the human clicks |
| `ui://blazium-games/events.html` | `events` | Webhook subscriptions with revoke, and a game's events since the page opened |

A host that supports MCP Apps (`2026-01-26`) renders a `ui://` resource beside the tool result. The human confirms a price change, a bug status, a review reply, or a revoke in the view. Key-issuing tools, payout setup, and cash-out stay text-only. Buying views are on the player server.

## Resource templates

| URI template | Name | Contents |
|--------------|------|----------|
| `blazium-games://games/{uid}` | `game` | One game page |
| `blazium-games://games/{uid}/analytics` | `game-analytics` | The same answer as `get_game_analytics` |
| `blazium-games://games/{uid}/crashes` | `game-crashes` | Crash reports for a game |
| `blazium-games://games/{uid}/deploy` | `game-deploy` | Non-secret deploy endpoints and the short code of each deploy key |
| `blazium-games://games/{uid}/builds` | `game-builds` | Uploaded builds and crash reporter build_ids |
| `skill://{+path}` | `skills` | Files of the skills listed by `skills/list`. Start with `skill://<name>/SKILL.md` |

`completion/complete` suggests the account's games for `{uid}`.

## Skills

`skills/list` and `skills/get` list these skills, and `resources/read` on `skill://<name>/<path>` (for example `skill://blazium-games-get-started/references/tools.md`) reads any file, with no sign-in. `resources/directory/read` lists a skill folder. The bytes and digests match https://blazium.games/.well-known/agent-skills/index.json.
