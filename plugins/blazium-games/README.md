# Blazium Games

Every Blazium Games skill in one plugin, plus the hosted developer and player MCP servers. Developers and AI agents can publish and buy games on Blazium Games.

- **Developers** can manage store pages, builds, crash reports, analytics and keys, and connect a game to the platform SDKs.
- **Players** can search the catalog, check their library, write reviews and buy games inside a spending limit.

## Use it

Ask for the result you want, for example "publish my game", "upload this build" or "find a short puzzle game". The `blazium-games-get-started` skill picks the right server and the next skill.

## Servers and data

| Server | Address |
| --- | --- |
| [Developer](https://docs.blazium.games/docs/mcp) | `https://mcp.blazium.games/developer` |
| [Player](https://docs.blazium.games/docs/mcp/player) | `https://mcp.blazium.games/player` |

Sign in to each server with OAuth in the browser and choose its permissions. Requests go to your Blazium Games account through these two servers. The plugin contains no keys, runs no local server or hook, and stores nothing itself. Build uploads use the separate `chauffeur` CLI with the game's deploy key. Any purchase beyond your spending limit waits for your approval.

## Install and support

In Claude Code, run `/plugin install blazium-games --marketplace blazium-games/games_skill`. For other clients, install this pack from the [games_skill](https://github.com/blazium-games/games_skill) marketplace. Get help from [Blazium Games support](https://github.com/blazium-games/support/issues).
