---
name: blazium-games-phaser
description: Publish a Phaser 3 or 4 game to the Blazium web player. It plays in the browser and is not downloaded. The pack may name https and wss on blazium.games or blazium.online, that game's verified and grandfathered connect hosts, the staff services it turned on, and the fixed http://www.w3.org namespace strings. The play session stays in the HttpOnly cookie and the page cannot read it.
license: MIT
---

# Blazium Games Phaser

Phaser is an official web player engine. Use engine `phaser`, the Phaser version you ship, and variant `browser`, with `os: web` and `arch: wasm32`. Quote `web_version`. The older `web` / `"1"` / `phaser` triple still uploads. A plain page that is not Phaser is `web` / `"1"` / `custom`.

A `web` or `phaser` pack may name `https` and `wss` on `blazium.games` or `blazium.online`, that game's verified and grandfathered connect hosts, the staff services it turned on, and the fixed `http://www.w3.org` namespace strings. `chauffeur addfiles` refuses any other URL, and a page that reads the play session, before it zips the files or registers the build. A URL that exists only inside a JavaScript, CSS, or HTML comment is not that refusal. A scanned text file may be up to 4 MiB. The play session stays in the `HttpOnly` cookie. The page cannot read it, and the document does not contain it. Free is 1 host, Grow is 5, and Scale is 10. A staff service does not use a slot. The page may call `/blazium/token` for a lobby or Scripted API token. That token is not the play session.

- The zip has exactly one `index.html` at the root.
- Players and the launcher do not download a Phaser build. The owner can download their own zip.
- Discord and Telegram play it in the browser. A host that takes a zip (CrazyGames, Poki, Newgrounds, and the rest) is refused.
- A Windows, Linux, or macOS build on the same game is still a normal download.
- The plugin is https://github.com/blazium-games/games_phaser. The example is https://github.com/blazium-games/demo_game_phaser_example.
- `declare_engine_compat` uses the slug `phaser`.

It wraps `window.Blazium` and does not use the launcher.

See https://docs.blazium.games/docs/phaser and https://docs.blazium.games/docs/web-player.
