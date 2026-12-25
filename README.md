# Blazium Games skills

Agent skills for [Blazium Games](https://blazium.games), a game publishing platform, with an infrastructure focus, operated by Divine Games, Inc. They are not the engine skills at [`@blazium-engine/skills`](https://www.npmjs.com/package/@blazium-engine/skills), and they do not install Hub or the engine.

## Install

Choose the full **Blazium Games** plugin for 20 skills and both hosted MCP servers. The developer and player packs provide only the skills for those roles. Follow the browser sign-in for the server you want to use. Keep keys out of plugin files.

For Claude Code, run these commands in a terminal.

```sh
claude plugin marketplace add blazium-games/games_skill
claude plugin install blazium-games@blazium-games-skills
```

Antigravity can install the portable plugin from a local checkout with `agy plugin install ./plugins/blazium-games`. The versioned release also contains an Agent Plugins archive. See the [connection guide](https://docs.blazium.games/docs/mcp) for account access, approvals and OAuth.

The portable archive uses Agent Plugins 1.0.0, the version GitHub Copilot accepts. Its short server names are `dev` and `play`. A native Antigravity fallback exposes the same two servers on clients where the portable reader is disabled. The archive includes the square platform icon in `assets/logo.png`. Antigravity 1.6.2 displays a generic icon for the portable manifest. To stage a native package with a visible logo, run `python scripts/stage_antigravity.py` in a fresh checkout. This creates `dist/antigravity/` without uploading it.

The npm package contains the skill files.

```bash
npm install @blazium-games/skills
```

Cursor: add `blazium-games/games_skill` from **Cursor Settings > Plugins**, then enable **Blazium Games**.

## Client connections

<!-- generated from games_docs/connectors.json -->
[Blazium Games connectors](https://docs.blazium.games/docs/connectors) use separate developer and player endpoints. Select the permissions you need when signing in. Keep keys out of configuration files.

| Hosted MCP | Client setup |
| --- | --- |
| OAuth documented | [Claude Code](https://docs.blazium.games/docs/connectors#claude), [Claude, Desktop and Cowork](https://docs.blazium.games/docs/connectors#claude-app), [ChatGPT](https://docs.blazium.games/docs/connectors#chatgpt), [Codex CLI](https://docs.blazium.games/docs/connectors#codex), [Cursor](https://docs.blazium.games/docs/connectors#cursor), [VS Code with Copilot](https://docs.blazium.games/docs/connectors#vscode), [GitHub Copilot CLI](https://docs.blazium.games/docs/connectors#copilot), [Grok Build](https://docs.blazium.games/docs/connectors#grok), [Grok chat](https://docs.blazium.games/docs/connectors#grok-chat), [Antigravity](https://docs.blazium.games/docs/connectors#antigravity), [OpenCode V2](https://docs.blazium.games/docs/connectors#opencode), [OpenCode V1](https://docs.blazium.games/docs/connectors#opencode-v1), [Devin Desktop and CLI](https://docs.blazium.games/docs/connectors#devin), [Goose](https://docs.blazium.games/docs/connectors#goose), [Cline CLI](https://docs.blazium.games/docs/connectors#cline), [Kiro](https://docs.blazium.games/docs/connectors#kiro), [Hermes Agent](https://docs.blazium.games/docs/connectors#hermes), [Gemini CLI](https://docs.blazium.games/docs/connectors#gemini), [Zed](https://docs.blazium.games/docs/connectors#zed), [Amp](https://docs.blazium.games/docs/connectors#amp) |
| Check version or workspace | [Devin Cloud](https://docs.blazium.games/docs/connectors#devin-cloud), [OpenClaw](https://docs.blazium.games/docs/connectors#openclaw), [Roo Code](https://docs.blazium.games/docs/connectors#roo) |
| Key only | [Copilot cloud agent and code review](https://docs.blazium.games/docs/connectors#copilot-cloud) |
| Unverified | [Muse](https://docs.blazium.games/docs/connectors#muse) |
| No native MCP | [Aider](https://docs.blazium.games/docs/connectors#aider) |

To inspect a scene in a local project, use the [editor connector](https://blazium.app/connectors).
<!-- end generated connectors -->

## Platform

- Docs: [docs.blazium.games](https://docs.blazium.games) and the map [llms.txt](https://docs.blazium.games/llms.txt)
- Skills: `npm install @blazium-games/skills`, or Cursor Settings > Plugins > `blazium-games/games_skill`. Index: [SKILL_TREE.md](https://github.com/blazium-games/games_skill/blob/master/SKILL_TREE.md)
- MCP: [developer server](https://docs.blazium.games/docs/mcp) at `https://mcp.blazium.games/developer` (`/mcp` still reaches it), and [player server](https://docs.blazium.games/docs/mcp/player) at `https://mcp.blazium.games/player`
- CLI: `npm install -g @blazium-games/cli` (`chauffeur`), guide at [docs.blazium.games/docs/cli](https://docs.blazium.games/docs/cli)
- Launcher: download BlaziumLauncher for Windows and Linux at [blazium.games/app](https://blazium.games/app). The page shows the version from the launcher catalog. Guide: [desktop app](https://docs.blazium.games/docs/storefront/desktop-app)
- Support: [blazium-games/support](https://github.com/blazium-games/support/issues). Status: [status.blazium.games](https://status.blazium.games)

## Rebuild the plugins

Skill text is written in [games_docs](https://github.com/blazium-games/games_docs). Change it there, run `python scripts/sync_docs_skills.py <games_docs>` here, and put that games_docs commit in `docs-ref`. CI compares the two. Packs are in `scripts/packs.py`. After either change, run `python scripts/sync_packs.py` and `python scripts/validate_packs.py`. Commit the generated directories so a GitHub install has the same files as the release. Release archives use the resolved npm version. For a client check, run `python scripts/check_clients.py` with Claude Code and Antigravity installed. This uses disposable profiles and does not request account access.

## This repo

This package is the versioned release. The guide and the in-repo plugin source stay in [games_docs](https://github.com/blazium-games/games_docs). The skill index, with links into the guide, is [SKILL_TREE.md](SKILL_TREE.md). The catalog is [https://cdn.blazium.app/games-skills/skills.json](https://cdn.blazium.app/games-skills/skills.json).

A game on Blazium Games does not have to be made with the Blazium engine. The upload command is `chauffeur` from [`@blazium-games/cli`](https://www.npmjs.com/package/@blazium-games/cli).

| Skill | Guide |
|-------|--------|
| `blazium-games-get-started` | [MCP](https://docs.blazium.games/docs/mcp), [OAuth](https://docs.blazium.games/docs/mcp/oauth), [Cursor plugin](https://docs.blazium.games/docs/cursor-plugin) |
| `blazium-games-store-page` | [Listings](https://docs.blazium.games/docs/listings), [Alpha and beta](https://docs.blazium.games/docs/storefront/alpha-beta), [Content rules](https://docs.blazium.games/docs/content-rules), [Press kit](https://docs.blazium.games/docs/press-kit), [Images](https://docs.blazium.games/docs/graphical_assets_guidelines), [Selling](https://docs.blazium.games/docs/payments/selling) |
| `blazium-games-deploy` | [Deploy builds](https://docs.blazium.games/docs/deploy), [chauffeur CLI](https://docs.blazium.games/docs/cli) |
| `blazium-games-crash-reporting` | [Crash reporting](https://docs.blazium.games/docs/crash-reporting) |
| `blazium-games-debug-crash` | [Reading crashes](https://docs.blazium.games/docs/crash-reporting#reading-crashes) |
| `blazium-games-analytics` | [Download analytics](https://docs.blazium.games/docs/download-analytics) |
| `blazium-games-performance` | [Performance metrics](https://docs.blazium.games/docs/metrics) |
| `blazium-games-keys` | [Access and keys](https://docs.blazium.games/docs/mcp/access-and-keys) |
| `blazium-games-module` | Blazium engine module login, lobby, and ICE |
| `blazium-games-plugin` | Godot addon `games_plugin` |
| `blazium-games-unity` | Unity package `games_unity` |
| `blazium-games-unreal` | Unreal plugin `games_unreal` |
| `blazium-games-phaser` | Phaser game that plays in the web player |
| `blazium-games-launcher` | Download BlaziumLauncher from [blazium.games/app](https://blazium.games/app) |
| `blazium-games-sdk` | [Native SDK](https://docs.blazium.games/docs/sdk) |
| `blazium-games-web-sdk` | [Web SDK](https://docs.blazium.games/docs/web-sdk) |
| `blazium-games-lobby-pack` | `chauffeur lobby publish`, [Scripted lobby scripting](https://docs.blazium.games/docs/scriptable/scripted-lobby-scripting), [examples](https://github.com/blazium-games/scripted_lobby_examples) |
| `blazium-games-sapi` | `chauffeur sapi publish`, `get_sapi`, [Base scripts](https://docs.blazium.games/docs/scriptable/base-scripts), [examples](https://github.com/blazium-games/scripted_api_examples) |
| `blazium-games-player` | [Player MCP](https://docs.blazium.games/docs/mcp/player), [Alpha and beta](https://docs.blazium.games/docs/storefront/alpha-beta) |
| `blazium-games-purchases` | [Agent purchases](https://docs.blazium.games/docs/payments/agent-purchases) |
| `blazium-games-payments-402` | [HTTP 402 (MPP & x402)](https://docs.blazium.games/docs/payments/mpp-and-x402), [CLI payments](https://docs.blazium.games/docs/cli/payments) |

| Plugin | What it covers |
|--------|----------------|
| `blazium-games-developer` | Get started, store page, deploy, crash reporting, debug crash, analytics, keys |
| `blazium-games-player` | Get started, player, purchases |
| `blazium-games` | Every skill, plus `mcp.json` |

`mcp.json` points at `https://mcp.blazium.games/developer` and `https://mcp.blazium.games/player`. `https://mcp.blazium.games/mcp` still reaches the developer server. A token belongs to one server.

The same skills are also served over MCP, so an agent connected to a server can read them without installing this repository: `skills/list` and `skills/get` (the Skills extension), and `skill://` resources for each file, with digests that match `/.well-known/agent-skills/index.json` on blazium.games. The player server serves get-started, the launcher, player and purchases; the developer server serves get-started and every other skill. See [Skills over MCP](https://docs.blazium.games/docs/mcp/skills). The servers are listed in the [AI Catalog](https://blazium.games/.well-known/ai-catalog.json) and described by their server cards at `https://mcp.blazium.games/developer/server-card` and `https://mcp.blazium.games/player/server-card`.

- Claude Code reads `.claude-plugin/marketplace.json`. The Claude plugin directory reads `.claude-plugin/plugin.json` in each folder under `plugins/`.
- GitHub Copilot reads `plugin.json` and `mcp.json` in each folder under `plugins/`.
- Cursor reads `.cursor-plugin/marketplace.json`.
- Codex reads `.agents/plugins/marketplace.json`.
- Grok reads the Claude marketplace and `./.grok/skills/`. See [GROK.md](GROK.md).

Platform bugs go to [blazium-games/support](https://github.com/blazium-games/support/issues), not this repository's issue tracker.

## License

Licensed under the MIT License — see [LICENSE](LICENSE).
