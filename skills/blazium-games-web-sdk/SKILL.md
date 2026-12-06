---
name: blazium-games-web-sdk
description: window.Blazium on the Blazium play origin. A browser game does not use the launcher or ship blazium-sdk.js.
license: MIT
---

# Web SDK

`window.Blazium` is the browser bridge. The play origin `https://GAME_UID.play.blazium.online` injects `/blazium-sdk.js` (version `1.0.0`). A browser game does not use BlaziumLauncher and does not ship `blazium-sdk.js` in the zip.

Call `godotCall` and `godotOnEvent`. `ads`, `commerce`, and `ugc` return `NOT_SUPPORTED`. Host calls return `NO_HOST` outside the frame, so a local preview keeps running.

Upload the pack with chauffeur as `os=web` plus `web_engine`, `web_version`, and `web_variant`. Promote it to stable, turn the web player on, and open the play origin. A deploy-key upload does not create the stable pointer by itself.

Phaser wraps `window.Blazium` and is play-only. See `blazium-games-phaser` and https://github.com/blazium-games/games_phaser.

Guide: https://docs.blazium.games/docs/web-sdk
