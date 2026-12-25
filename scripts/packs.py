"""Plugin packs for the Blazium Games skills. Games platform only."""

PACKS = {
    "blazium-games-developer": {
        "display": "Blazium Games Developer",
        "description": "Publish on Blazium Games: store pages, alpha and beta seats, builds, crashes, analytics, and keys.",
        "readme": """\
Skills for developers who publish on [Blazium Games](https://blazium.games), a game publishing platform. They teach an agent how to set up a store page, run an alpha or beta, upload builds with the `chauffeur` CLI, report and debug crashes, read analytics, and rotate keys. There are also guides for the Unity, Unreal, Phaser, native and web SDKs, and for lobby and Scripted API packs.

## Use it

Ask for the result you want, for example "create a store page for my game", "set up CI uploads" or "why is this build crashing?". The `blazium-games-get-started` skill connects the account and picks the next skill.

This pack contains instructions only. It does not add an MCP server. Connect the [developer server](https://docs.blazium.games/docs/mcp) yourself, or install the full `blazium-games` plugin, which includes it.

## Data and access

The pack runs no code when it is installed and stores nothing. When you follow a skill, requests go to your Blazium Games account through the developer server or the `chauffeur` CLI. Sign in with OAuth in the browser. Uploads use the game's deploy key, which belongs in a CI secret store or a password manager, never in the project.
""",
        "skills": [
            "blazium-games-get-started",
            "blazium-games-store-page",
            "blazium-games-deploy",
            "blazium-games-crash-reporting",
            "blazium-games-debug-crash",
            "blazium-games-analytics",
            "blazium-games-performance",
            "blazium-games-keys",
            "blazium-games-module",
            "blazium-games-plugin",
            "blazium-games-unity",
            "blazium-games-unreal",
            "blazium-games-phaser",
            "blazium-games-sdk",
            "blazium-games-web-sdk",
            "blazium-games-lobby-pack",
            "blazium-games-sapi",
            "blazium-games-payments-402",
        ],
        "mcp": False,
    },
    "blazium-games-player": {
        "display": "Blazium Games Player",
        "description": "Play on Blazium Games: search, reviews, friends, alpha or beta seats, and purchases inside a spending limit.",
        "readme": """\
Skills for people who find and buy games on [Blazium Games](https://blazium.games). They teach an agent how to search the catalog, explain its recommendations, check your library and balance, post reviews and bug reports in your words, join an alpha or beta, and buy a game inside the spending limit you set.

## Use it

Ask for the result you want, for example "find a short puzzle game for two people", "what do I own?" or "buy this game". The `blazium-games-get-started` skill connects the account, and `blazium-games-launcher` helps you get the desktop app.

This pack contains instructions only. It does not add an MCP server. Connect the [player server](https://docs.blazium.games/docs/mcp/player) yourself, or install the full `blazium-games` plugin, which includes it.

## Data and access

The pack runs no code when it is installed and stores nothing. When you follow a skill, requests go to your Blazium Games account through the player server. Sign in with OAuth in the browser. Buying needs a permission that you grant at sign-in, and any purchase beyond your spending limit waits for your approval.
""",
        "skills": [
            "blazium-games-get-started",
            "blazium-games-launcher",
            "blazium-games-player",
            "blazium-games-purchases",
            "blazium-games-payments-402",
        ],
        "mcp": False,
    },
    "blazium-games": {
        "display": "Blazium Games",
        "description": "Blazium Games developer and player skills, plus the developer and player MCP servers.",
        "readme": """\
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
""",
        "skills": [
            "blazium-games-get-started",
            "blazium-games-store-page",
            "blazium-games-deploy",
            "blazium-games-crash-reporting",
            "blazium-games-debug-crash",
            "blazium-games-analytics",
            "blazium-games-performance",
            "blazium-games-keys",
            "blazium-games-module",
            "blazium-games-plugin",
            "blazium-games-unity",
            "blazium-games-unreal",
            "blazium-games-phaser",
            "blazium-games-sdk",
            "blazium-games-web-sdk",
            "blazium-games-launcher",
            "blazium-games-lobby-pack",
            "blazium-games-sapi",
            "blazium-games-player",
            "blazium-games-purchases",
            "blazium-games-payments-402",
        ],
        "mcp": True,
    },
}
