---
name: blazium-games-launcher
description: Download BlaziumLauncher for Windows and Linux, and hand over blazium:// links. This is the player app, not chauffeur and not BlaziumHub.
license: MIT
---

# BlaziumLauncher

The download is https://blazium.games/app. The version, platforms, filenames, sizes, and checksums come from https://cdn.blazium.online/launcher/launcher.json. Today that is Windows x86_64 (`BlaziumLauncher-Setup-<version>.exe`) and Linux x86_64 (.deb) or Linux x86_64 (AppImage). There is no arm64 or macOS build.

This is not BlaziumHub. `blazium://install`, `blazium://game`, `blazium://buy`, and chat links open this program. No account is required to download. Sign in inside the app. The website Library lists owned games. The app installs and launches them. On Windows, an installed app updates itself from the catalog. For the Debian package, it tells you about a new version, and you download and install the new `.deb`.

On Windows, run the signed setup. For Linux x86_64 (.deb), run `sudo apt install ./blazium-games_<version>_amd64.deb`.

**Linux x86_64 (AppImage)**

For a portable copy, make the AppImage executable and run it. Download a new copy to update.

Use the version shown on the download page in place of VERSION. Compare the SHA-256 checksum before running the file. The detached signature has the same filename with `.asc` appended.

```sh
chmod +x BlaziumLauncher-VERSION-x86_64.AppImage
./BlaziumLauncher-VERSION-x86_64.AppImage
```

If FUSE is unavailable, run `./BlaziumLauncher-VERSION-x86_64.AppImage --appimage-extract-and-run`.

Hand over the page or a `blazium://` link. Do not fetch the installer unless the person asks. chauffeur (`npm install -g @blazium-games/cli`) is the upload tool, not this app.

Guide: https://docs.blazium.games/docs/storefront/desktop-app
