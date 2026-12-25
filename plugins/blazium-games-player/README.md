# Blazium Games Player

Skills for people who find and buy games on [Blazium Games](https://blazium.games). They teach an agent how to search the catalog, explain its recommendations, check your library and balance, post reviews and bug reports in your words, join an alpha or beta, and buy a game inside the spending limit you set.

## Use it

Ask for the result you want, for example "find a short puzzle game for two people", "what do I own?" or "buy this game". The `blazium-games-get-started` skill connects the account, and `blazium-games-launcher` helps you get the desktop app.

This pack contains instructions only. It does not add an MCP server. Connect the [player server](https://docs.blazium.games/docs/mcp/player) yourself, or install the full `blazium-games` plugin, which includes it.

## Data and access

The pack runs no code when it is installed and stores nothing. When you follow a skill, requests go to your Blazium Games account through the player server. Sign in with OAuth in the browser. Buying needs a permission that you grant at sign-in, and any purchase beyond your spending limit waits for your approval.

## Install and support

In Claude Code, run `/plugin install blazium-games-player --marketplace blazium-games/games_skill`. For other clients, install this pack from the [games_skill](https://github.com/blazium-games/games_skill) marketplace. Get help from [Blazium Games support](https://github.com/blazium-games/support/issues).
