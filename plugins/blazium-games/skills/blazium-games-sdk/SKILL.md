---
name: blazium-games-sdk
description: Native Blazium Games library for a Windows or Linux game. Default mode talks to BlaziumLauncher. Standalone mode has no launcher.
license: MIT
---

# Native SDK

The public library is https://github.com/blazium-games/games_sdk. A release has `games-sdk-windows.zip`, `games-sdk-linux.tar.gz`, `redistributable-win64.zip`, and `redistributable-linux64.zip`. Windows and Linux only. Headers are MIT. The binaries are under `SDK_AGREEMENT.txt`.

A Blazium Engine game loads this same library through the public `BlaziumGames` singleton. Launcher mode still talks to the launcher. The module is not a second host.

Default `mode` in `game.blaze` is `launcher`, so the game talks to BlaziumLauncher. Standalone mode is the path with no launcher. The library version is the current `sdk-*` release. Standalone calls need 2.2.0 or newer.

Init fails when the launcher is not running, nobody is signed in, or a free game has no license until it is installed from the launcher.

A browser game does not use this library. Use `blazium-games-web-sdk`.

Guide: https://docs.blazium.games/docs/sdk
