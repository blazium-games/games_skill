---
name: blazium-games-phaser
description: Publish a Phaser 3 or 4 game to the Blazium web player. It plays in the browser and is not downloaded.
license: MIT
---

# Blazium Games Phaser

Phaser is an official web player engine. Use engine `phaser`, the Phaser version you ship, and variant `browser`. The older `web` / `1` / `phaser` triple still uploads.

- The zip has exactly one `index.html` at the root.
- Players and the launcher do not download a Phaser build. The owner can download their own zip.
- Discord and Telegram play it in the browser. A host that takes a zip (CrazyGames, Poki, Newgrounds, and the rest) is refused.
- A Windows, Linux, or macOS build on the same game is still a normal download.
- The plugin is https://github.com/blazium-games/games_phaser. The example is https://github.com/blazium-games/demo_game_phaser_example.
- `declare_engine_compat` uses the slug `phaser`.

It wraps `window.Blazium` and does not use the launcher.

See https://docs.blazium.games/docs/phaser and https://docs.blazium.games/docs/web-player.
