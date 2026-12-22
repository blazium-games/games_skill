"""Install a local checkout with fresh client profiles. This never launches an agent or OAuth."""
import json
import os
from pathlib import Path
import subprocess
import tempfile

from packs import PACKS
from stage_antigravity import stage
from sync_packs import PORTABLE_MCP, ROOT, SERVERS

NAME = "blazium-games"
IDENTIFIER = NAME + "@blazium-games-skills"
SKILLS = set(PACKS[NAME]["skills"])


def check(home: Path):
    env = {key: os.environ[key] for key in ("PATH", "SystemRoot", "WINDIR", "ComSpec", "PATHEXT", "LANG", "TMP", "TEMP")
           if key in os.environ}
    env.update({
        "HOME": str(home), "USERPROFILE": str(home), "APPDATA": str(home / "roaming"),
        "LOCALAPPDATA": str(home / "local"), "XDG_CONFIG_HOME": str(home / ".config"),
        "CLAUDE_CONFIG_DIR": str(home / ".claude"), "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC": "1",
        "CI": "true",
    })

    def run(*cmd):
        return subprocess.run(cmd, cwd=home, env=env, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                              timeout=90, check=True, encoding="utf-8").stdout

    def inventory(client):
        return json.loads(run(client, "plugin", "list", "--json")) or []

    if any(not row.get("id", "").endswith("@builtin") for row in inventory("claude")) or inventory("agy"):
        raise RuntimeError("Expected isolated plugin profiles")
    run("claude", "plugin", "marketplace", "add", str(ROOT))
    run("claude", "plugin", "install", IDENTIFIER)
    claude = next(item for item in inventory("claude") if item["id"] == IDENTIFIER)
    installation = Path(claude["installPath"]).resolve()
    if not installation.is_relative_to(home) or claude.get("mcpServers") != SERVERS:
        raise RuntimeError("Claude installation path or MCP inventory differs")
    installed = {file.parent.name for file in (installation / "skills").glob("*/SKILL.md")}
    if installed != SKILLS:
        raise RuntimeError("Claude skills differ from packs.py")
    print(f"Claude Code: {len(installed)} skills, {len(SERVERS)} MCP servers")
    plugin = str(ROOT / "plugins" / NAME)
    run("agy", "plugin", "validate", "--strict", plugin)
    native = home / "antigravity"
    stage(native)
    run("agy", "plugin", "validate", "--strict", str(native))
    run("agy", "plugin", "install", plugin)
    agy = next(item for item in inventory("agy") if item["name"] == NAME)
    if not Path(agy["path"]).resolve().is_relative_to(home) or set(agy.get("skills", [])) != SKILLS:
        raise RuntimeError("Antigravity installation path or skills differ")
    if set(agy.get("mcpServers", [])) != set(PORTABLE_MCP["mcpServers"]):
        raise RuntimeError("Antigravity MCP inventory differs")
    print(f"Antigravity: {len(agy['skills'])} skills, {len(agy['mcpServers'])} MCP servers")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        check(Path(folder).resolve())
