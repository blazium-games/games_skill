# Blazium Games skill tree

Blazium Games is a game publishing platform, with an infrastructure focus. A token belongs to one server: `blazium-games` (developer, `https://mcp.blazium.games/developer`, `/mcp` still reaches it, keys `bgames_mcp_`) publishes pages, builds, crashes, analytics, and keys. `blazium-games-player` (player, `https://mcp.blazium.games/player`, keys `bgames_play_`) finds, reviews, installs, and buys.

The guide is [docs.blazium.games](https://docs.blazium.games). This file is the skill index. The docs site remains the source for how the platform works.

## Read this first

- Docs map: https://docs.blazium.games/llms.txt
- Platform map: https://blazium.games/llms.txt
- Which files exist, and which do not: https://docs.blazium.games/docs/discovery
- Introduction: https://docs.blazium.games/docs/intro
- Developer server card: https://mcp.blazium.games/developer/server-card
- Player server card: https://mcp.blazium.games/player/server-card
- AI Catalog: https://mcp.blazium.games/.well-known/ai-catalog.json

## Start here

New to Blazium Games? Start with [blazium-games-get-started](skills/blazium-games-get-started/SKILL.md). It connects the right server, verifies the account, and routes to the skill that matches the goal. The plugin guide is [Cursor plugin](https://docs.blazium.games/docs/cursor-plugin).

## Skills

| Skill | Use it to | Docs |
|-------|-----------|------|
| [blazium-games-get-started](skills/blazium-games-get-started/SKILL.md) | Connect, verify, and pick a workflow | [MCP](https://docs.blazium.games/docs/mcp), [OAuth](https://docs.blazium.games/docs/mcp/oauth), [Cursor plugin](https://docs.blazium.games/docs/cursor-plugin) |
| [blazium-games-store-page](skills/blazium-games-store-page/SKILL.md) | Create or edit a store page, set a price or donations, fill the press kit, and run an alpha or beta | [Listings](https://docs.blazium.games/docs/listings), [Alpha and beta](https://docs.blazium.games/docs/storefront/alpha-beta), [Content rules](https://docs.blazium.games/docs/content-rules), [Press kit](https://docs.blazium.games/docs/press-kit), [Images](https://docs.blazium.games/docs/graphical_assets_guidelines), [Media CLI](https://docs.blazium.games/docs/cli/media), [Selling](https://docs.blazium.games/docs/payments/selling) |
| [blazium-games-deploy](skills/blazium-games-deploy/SKILL.md) | Ship builds from CI or `npm install -g @blazium-games/cli`. A web or phaser pack may name verified connect hosts and turned-on staff services, and the play session stays in the HttpOnly cookie | [Deploy builds](https://docs.blazium.games/docs/deploy), [CLI](https://docs.blazium.games/docs/cli), [CI](https://docs.blazium.games/docs/cli/ci) |
| [blazium-games-crash-reporting](skills/blazium-games-crash-reporting/SKILL.md) | Send crashes and events from a game | [Crash reporting](https://docs.blazium.games/docs/crash-reporting), [Symbols](https://docs.blazium.games/docs/cli/symbols) |
| [blazium-games-debug-crash](skills/blazium-games-debug-crash/SKILL.md) | Triage crashes and map them to code | [Reading crashes](https://docs.blazium.games/docs/crash-reporting#reading-crashes) |
| [blazium-games-analytics](skills/blazium-games-analytics/SKILL.md) | Summarize page traffic and downloads | [Download analytics](https://docs.blazium.games/docs/download-analytics), [MCP reference](https://docs.blazium.games/docs/mcp/reference) |
| [blazium-games-performance](skills/blazium-games-performance/SKILL.md) | Compare two builds, and find slow scenes and hardware | [Performance metrics](https://docs.blazium.games/docs/metrics), [MCP reference](https://docs.blazium.games/docs/mcp/reference#performance) |
| [blazium-games-keys](skills/blazium-games-keys/SKILL.md) | Inspect and rotate MCP and deploy keys | [Access and keys](https://docs.blazium.games/docs/mcp/access-and-keys), [Permissions](https://docs.blazium.games/docs/legal/permissions) |
| [blazium-games-module](skills/blazium-games-module/SKILL.md) | Private launcher host. Public engine games use `BlaziumGames` | Engine module `games_module` |
| [blazium-games-plugin](skills/blazium-games-plugin/SKILL.md) | Godot addon for other engines | Public `games_plugin` |
| [blazium-games-unity](skills/blazium-games-unity/SKILL.md) | Unity package `com.blazium.games` | Public `games_unity` |
| [blazium-games-unreal](skills/blazium-games-unreal/SKILL.md) | Unreal plugin `BlaziumGames` | Public `games_unreal` |
| [blazium-games-phaser](skills/blazium-games-phaser/SKILL.md) | Phaser 3 and 4 web player plugin. Verified connect hosts and turned-on staff services are allowed too. The play session stays in the HttpOnly cookie | Public `games_phaser` |
| [blazium-games-launcher](skills/blazium-games-launcher/SKILL.md) | Download BlaziumLauncher for Windows and Linux | [Desktop app](https://docs.blazium.games/docs/storefront/desktop-app) |
| [blazium-games-sdk](skills/blazium-games-sdk/SKILL.md) | Native library. Blazium Engine loads it through `BlaziumGames` | [Native SDK](https://docs.blazium.games/docs/sdk) |
| [blazium-games-web-sdk](skills/blazium-games-web-sdk/SKILL.md) | Browser bridge `window.Blazium`. A plain page is `web` / `"1"` / `custom`. Verified connect hosts and turned-on staff services are allowed too. The play session stays in the HttpOnly cookie | [Web SDK](https://docs.blazium.games/docs/web-sdk) |
| [blazium-games-lobby-pack](skills/blazium-games-lobby-pack/SKILL.md) | Publish a Luau lobby pack (`.lua` and `.luau`): callbacks, `blazium.json`, `system.http_request`, plan limits | `chauffeur lobby publish`, [Scripted lobby scripting](https://docs.blazium.games/docs/scriptable/scripted-lobby-scripting), [scripted_lobby_examples](https://github.com/blazium-games/scripted_lobby_examples) |
| [blazium-games-sapi](skills/blazium-games-sapi/SKILL.md) | Write, test, and publish Scripted API logic, starting from the base scripts, with limits by plan | `chauffeur sapi publish`, `get_sapi`, [Scripted API](https://docs.blazium.games/docs/scripted-api), [Base scripts](https://docs.blazium.games/docs/scriptable/base-scripts), [scripted_api_examples](https://github.com/blazium-games/scripted_api_examples) |
| [blazium-games-player](skills/blazium-games-player/SKILL.md) | Recommendations, catalog search, reviews, bug reports, friends, alpha or beta seats, launcher links, game chat, and chat tokens for IRC clients | [Player MCP](https://docs.blazium.games/docs/mcp/player), [Alpha and beta](https://docs.blazium.games/docs/storefront/alpha-beta), [Game chat](https://docs.blazium.games/docs/storefront/chat), [Chat Rules](https://blazium.games/chat-rules) |
| [blazium-games-purchases](skills/blazium-games-purchases/SKILL.md) | Buy, donate, and top up within a spending limit | [Agent purchases](https://docs.blazium.games/docs/payments/agent-purchases), [Top up](https://docs.blazium.games/docs/payments/top-up), [Buying](https://docs.blazium.games/docs/payments/buying) |
| [blazium-games-payments-402](skills/blazium-games-payments-402/SKILL.md) | Pay over HTTP 402 (MPP/x402 V2), manage Solana Payment Channels, configure crypto payout rails (45 business days), and meter SAPI | [HTTP 402](https://docs.blazium.games/docs/payments/mpp-and-x402), [Wallet & cash-out](https://docs.blazium.games/docs/payments/wallet-and-cash-out), [CLI payments](https://docs.blazium.games/docs/cli/payments) |

## Typical paths

- **New game:** get-started, store-page, deploy, crash-reporting
- **Sell a game:** store-page, deploy. Selling rules: https://docs.blazium.games/docs/payments/selling
- **Buy a game:** player, purchases
- **Existing game, new build:** deploy, crash-reporting
- **Players report crashes:** debug-crash
- **Find something to play:** player
- **Leaked key:** keys
- **Use chat in an IRC client, or a chat token leaked:** player
- **Moderate a game's chat:** get-started (chat tools)

## More of the guide

- [Developer mode](https://docs.blazium.games/docs/developer-mode)
- [Public API](https://docs.blazium.games/docs/api-reference)
- [Payments](https://docs.blazium.games/docs/payments)
- [Account security](https://docs.blazium.games/docs/account-security)
- [Linked accounts](https://docs.blazium.games/docs/linked-accounts)
- [DMCA](https://docs.blazium.games/docs/storefront/dmca)
- [Report a page](https://docs.blazium.games/docs/storefront/report)

## References in this repo

- [Tools](skills/blazium-games-get-started/references/tools.md)
- [Resources](skills/blazium-games-get-started/references/resources.md)
- [Prompts](skills/blazium-games-get-started/references/prompts.md)
- [Authentication](skills/blazium-games-get-started/references/auth.md)
- Player tools: [tools.md](skills/blazium-games-player/references/tools.md)
