"""Build installable marketplace directories and versioned release archives."""

import json
import os
import re
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from packs import PACKS  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
# A release build passes its exact npm version in VER.
VERSION = os.environ.get("VER", json.loads((ROOT / "package.json").read_text(encoding="utf-8"))["version"])
if not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", VERSION):
    raise ValueError("Invalid plugin release version")
# Copilot accepts only the 1.0.0 schemas, which allow no other top-level field, displayName included.
SCHEMA = "https://agent-plugins.org/schemas/1.0.0/"
SERVERS = {
    "blazium-games": {"type": "http", "url": "https://mcp.blazium.games/developer"},
    "blazium-games-player": {"type": "http", "url": "https://mcp.blazium.games/player"},
}
PORTABLE_MCP = {
    "$schema": SCHEMA + "mcp.schema.json",
    # Antigravity prefixes tool names with both identifiers. Keep the portable names short.
    "mcpServers": {name: {"type": "streamable-http", "url": server["url"]}
                   for name, server in zip(("dev", "play"), SERVERS.values(), strict=True)},
}
# The native config is the fallback while the portable reader is disabled in Antigravity.
AGY_MCP = {"mcpServers": {key: {"serverUrl": value["url"]}
                          for key, value in PORTABLE_MCP["mcpServers"].items()}}
HOMEPAGE = "https://docs.blazium.games"
REPOSITORY = "https://github.com/blazium-games/games_skill"
CODEXIGNORE = """.env
.env.*
*.local
__pycache__/
"""


def copy_tree(dest: Path, src: Path) -> None:
    if dest.exists() or dest.is_symlink():
        if dest.is_dir() and not dest.is_symlink():
            shutil.rmtree(dest)
        else:
            dest.unlink()
    if src.is_dir():
        shutil.copytree(src, dest, symlinks=False)
    else:
        shutil.copy2(src, dest)


def write_json(path: Path, data: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8", newline="\n")


def write_pack_surface(plugin: Path, name: str, pack: dict) -> None:
    desc = pack["description"]
    interface = {
        "displayName": pack["display"],
        "shortDescription": desc,
        "longDescription": desc,
        "developerName": "Blazium Games",
        "category": "Developer Tools",
        "capabilities": ["Read", "Write"],
        "websiteURL": HOMEPAGE,
        "defaultPrompt": [
            "Use Blazium Games skills for the store at blazium.games.",
            desc,
        ],
    }
    manifest = {
        "name": name,
        "version": VERSION,
        "description": desc,
        "author": {"name": "Blazium Games"},
        "homepage": HOMEPAGE,
        "repository": REPOSITORY,
        "license": "MIT",
        "keywords": ["blazium", "blazium-games", "skills"],
    }
    portable = {
        "$schema": SCHEMA + "plugin.schema.json",
        **manifest,
        "extensions": {
            "com.openai": {"interface": interface},
            "games.blazium": {"logo": "assets/logo.png"},
        },
    }
    write_json(plugin / "plugin.json", portable)
    (plugin / "assets").mkdir(exist_ok=True)
    # Agent Plugins clients look for icon.png. The manifest schema has no field for it.
    for image in ("logo.png", "icon.png"):
        shutil.copyfile(ROOT / "assets/logo.png", plugin / "assets" / image)
    cursor = {**manifest, "displayName": pack["display"], "skills": "./skills/"}
    claude = {
        **manifest,
        "displayName": pack["display"],
        "author": {"name": "Blazium Games", "url": "https://blazium.games"},
        "icon": "./.claude-plugin/icon.png",
        "documentationUrl": HOMEPAGE,
        "supportUrl": "https://github.com/blazium-games/support/issues",
        "privacyPolicyUrl": "https://blazium.games/privacy-policy",
        "termsOfServiceUrl": "https://blazium.games/terms-of-service",
    }
    codex = {**manifest, "interface": interface, "skills": "./skills/"}
    if pack["mcp"]:
        # The portable MCP schema uses streamable-http. These hosts read type: http.
        write_json(plugin / "mcp.json", PORTABLE_MCP)
        write_json(plugin / "mcp-client.json", {"mcpServers": SERVERS})
        cursor["mcpServers"] = codex["mcpServers"] = "./mcp-client.json"
        write_json(plugin / "mcp_config.json", AGY_MCP)
        claude["mcpServers"] = SERVERS
    if name == "blazium-games":
        write_json(ROOT / "plugin.json", portable)
        shutil.copyfile(ROOT / "assets/logo.png", ROOT / "assets/icon.png")
        write_json(ROOT / "mcp.json", PORTABLE_MCP)
        write_json(ROOT / "mcp_config.json", AGY_MCP)
    write_json(plugin / ".claude-plugin" / "plugin.json", claude)
    shutil.copyfile(ROOT / "assets/logo.png", plugin / ".claude-plugin/icon.png")
    write_json(plugin / ".cursor-plugin" / "plugin.json", cursor)
    write_json(plugin / ".codex-plugin" / "plugin.json", codex)
    (plugin / "README.md").write_text(
        f"# {pack['display']}\n\n{pack['readme']}\n"
        "## Install and support\n\n"
        f"In Claude Code, run `/plugin install {name} --marketplace blazium-games/games_skill`. "
        f"For other clients, install this pack from the [games_skill]({REPOSITORY}) marketplace. "
        "Get help from [Blazium Games support](https://github.com/blazium-games/support/issues).\n",
        encoding="utf-8", newline="\n",
    )
    shutil.copyfile(ROOT / "SECURITY.md", plugin / "SECURITY.md")
    shutil.copyfile(ROOT / "LICENSE", plugin / "LICENSE")
    (plugin / ".codexignore").write_text(CODEXIGNORE, encoding="utf-8", newline="\n")


def main() -> int:
    claude = {
        "name": "blazium-games-skills",
        "owner": {"name": "Blazium Games"},
        "metadata": {"description": "Skills for publishing and playing on Blazium Games."},
        "plugins": [],
    }
    for name, pack in PACKS.items():
        entry = {
            "name": name, "source": "./", "version": VERSION,
            "description": pack["description"], "strict": False,
            "skills": ["./skills/" + skill for skill in pack["skills"]],
        }
        if pack["mcp"]:
            entry["mcpServers"] = SERVERS
        claude["plugins"].append(entry)
        plugin = ROOT / "plugins" / name
        write_pack_surface(plugin, name, pack)
        skills_dir = plugin / "skills"
        if skills_dir.exists() and not skills_dir.is_symlink():
            shutil.rmtree(skills_dir)
        skills_dir.mkdir(parents=True, exist_ok=True)
        for skill in pack["skills"]:
            src = ROOT / "skills" / skill
            if not (src / "SKILL.md").is_file():
                print(f"missing {src / 'SKILL.md'}", file=sys.stderr)
                return 1
            copy_tree(skills_dir / skill, src)
    write_json(ROOT / ".claude-plugin" / "marketplace.json", claude)
    print(f"copied {len(PACKS)} packs")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except OSError as exc:
        print(exc, file=sys.stderr)
        raise SystemExit(1)
