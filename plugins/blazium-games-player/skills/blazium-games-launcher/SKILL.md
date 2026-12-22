---
name: blazium-games-launcher
description: Download BlaziumLauncher for Windows and Linux, and hand over blazium:// links. This is the player app, not chauffeur and not BlaziumHub.
license: MIT
---

# BlaziumLauncher

The download is https://blazium.games/app. The version, platforms, filenames, sizes, and checksums come from https://cdn.blazium.online/launcher/launcher.json. Today that is Windows x86_64 (`BlaziumLauncher-Setup-<version>.exe`) and Linux x86_64 (`blazium-games_<version>_amd64.deb`). macOS is not supported. There is no arm64 launcher package. The Linux package is a `.deb` only.

This is not BlaziumHub. `blazium://install`, `blazium://game`, `blazium://buy`, and chat links open this program. No account is required to download. Sign in inside the app. The website Library lists owned games. The app installs and launches them. An installed app updates itself from the catalog.

Windows: run the signed setup. Linux: `sudo apt install ./blazium-games_<version>_amd64.deb`.

Hand over the page or a `blazium://` link. Do not fetch the installer unless the person asks. chauffeur (`npm install -g @blazium-games/cli`) is the upload tool, not this app.

Guide: https://docs.blazium.games/docs/storefront/desktop-app
