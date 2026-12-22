"""Prepare the native Marketplace bundle with its required logo. No upload."""
import json
import shutil
from pathlib import Path

from sync_packs import ROOT, write_json


def stage(dest: Path):
    source = ROOT / "plugins" / "blazium-games"
    plugin = json.loads((source / "plugin.json").read_text(encoding="utf-8"))
    metadata = {key: plugin[key] for key in ("name", "displayName", "version", "description", "author")}
    dest.mkdir(parents=True, exist_ok=False)
    for item in ("assets", "skills"):
        shutil.copytree(source / item, dest / item)
    for item in ("mcp_config.json", "README.md", "LICENSE", "SECURITY.md"):
        shutil.copyfile(source / item, dest / item)
    write_json(dest / "plugin.json", {
        "$schema": "https://antigravity.google/schemas/v1/plugin.json",
        **metadata,
        "logo": plugin["extensions"]["games.blazium"]["logo"],
        "suggestedPrompts": plugin["extensions"]["com.openai"]["interface"]["defaultPrompt"],
    })


if __name__ == "__main__":
    stage(ROOT / "dist" / "antigravity")
