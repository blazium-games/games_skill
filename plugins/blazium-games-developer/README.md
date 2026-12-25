# Blazium Games Developer

Skills for developers who publish on [Blazium Games](https://blazium.games), a game publishing platform. They teach an agent how to set up a store page, run an alpha or beta, upload builds with the `chauffeur` CLI, report and debug crashes, read analytics, and rotate keys. There are also guides for the Unity, Unreal, Phaser, native and web SDKs, and for lobby and Scripted API packs.

## Use it

Ask for the result you want, for example "create a store page for my game", "set up CI uploads" or "why is this build crashing?". The `blazium-games-get-started` skill connects the account and picks the next skill.

This pack contains instructions only. It does not add an MCP server. Connect the [developer server](https://docs.blazium.games/docs/mcp) yourself, or install the full `blazium-games` plugin, which includes it.

## Data and access

The pack runs no code when it is installed and stores nothing. When you follow a skill, requests go to your Blazium Games account through the developer server or the `chauffeur` CLI. Sign in with OAuth in the browser. Uploads use the game's deploy key, which belongs in a CI secret store or a password manager, never in the project.

## Install and support

In Claude Code, run `/plugin install blazium-games-developer --marketplace blazium-games/games_skill`. For other clients, install this pack from the [games_skill](https://github.com/blazium-games/games_skill) marketplace. Get help from [Blazium Games support](https://github.com/blazium-games/support/issues).
