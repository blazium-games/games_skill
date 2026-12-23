# Blazium Games skills in Grok

Choose the full platform pack for developer and player connections. The smaller role packs install skills only. This project covers the [Blazium Games platform](https://blazium.games). For editor automation, use [Blazium Engine skills](https://github.com/blazium-games/blazium-skills).

See [Grok setup](https://docs.blazium.games/docs/connectors#grok) for the two hosted endpoints and a read-only verification prompt. Grok Build uses TOML for local MCP configuration.

## Install

Grok can register a local checkout or GitHub repository. Start with the marketplace and list its packages.

```sh
grok plugin marketplace add blazium-games/games_skill
grok plugin marketplace list
```

To install the portable full pack directly, run this command from a checkout.

```sh
grok plugin install ./plugins/blazium-games
```

Review the plugin before enabling it. Follow the OAuth sign-in in Grok for the developer or player server. Read [account and permission setup](https://docs.blazium.games/docs/mcp) before granting access.

## Plugins

- `blazium-games-developer` — publishing
- `blazium-games-player` — playing and buying
- `blazium-games` — both, plus the developer and player MCP servers
