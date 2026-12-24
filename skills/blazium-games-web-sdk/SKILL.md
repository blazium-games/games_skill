---
name: blazium-games-web-sdk
description: window.Blazium on the Blazium play origin. A browser game does not use the launcher or ship blazium-sdk.js. A web or phaser pack may name https and wss on blazium.games or blazium.online, that game's verified and grandfathered connect hosts, the staff services it turned on, and the fixed http://www.w3.org namespace strings. The play session stays in the HttpOnly cookie and the page cannot read it.
license: MIT
---

# Web SDK

`window.Blazium` is the browser bridge. The play origin `https://GAME_UID.play.blazium.online` injects `/blazium-sdk.js` (version `1.0.0`). A browser game does not use BlaziumLauncher and does not ship `blazium-sdk.js` in the zip.

Call `godotCall` and `godotOnEvent`. `ads`, `commerce`, and `ugc` return `NOT_SUPPORTED`. Host calls return `NO_HOST` outside the frame, so a local preview keeps running.

Upload the pack with chauffeur as `os=web` plus `web_engine`, `web_version`, and `web_variant`. A plain page is `web_engine: web`, `web_version: "1"`, `web_variant: custom`, `os: web`, and `arch: wasm32`. three.js is `three`. PixiJS is `pixi`. Promote it to stable, turn the web player on, and open the play origin. A deploy-key upload does not create the stable pointer by itself.

Leave `blazium-sdk.js` out of the zip. A `web` or `phaser` pack may name `https` and `wss` on `blazium.games` or `blazium.online`, that game's verified and grandfathered connect hosts, the staff services it turned on, and the fixed `http://www.w3.org` namespace strings. `chauffeur addfiles` refuses any other URL, and a page that reads the play session, before it zips the files or registers the build. A URL that exists only inside a JavaScript, CSS, or HTML comment is not that refusal. A scanned text file may be up to 4 MiB. The play session stays in the `HttpOnly` cookie. The page cannot read it, and the document does not contain it. Free is 1 host, Grow is 5, and Scale is 10. A staff service does not use a slot. The page may call `/blazium/token` for a lobby or Scripted API token, and the same-origin player routes for bugs, patch notices, ownership, progress, item transfer, chat, and logout. Those routes use the play cookie. That token is not the play session. Mini-game and pixel packs have no host. `ads`, `commerce`, and `ugc` stay `NOT_SUPPORTED`. A missing native library starts the connect sign-in instead of failing closed.

Phaser wraps `window.Blazium` and is play-only. See `blazium-games-phaser` and https://github.com/blazium-games/games_phaser.

Guide: https://docs.blazium.games/docs/web-sdk
