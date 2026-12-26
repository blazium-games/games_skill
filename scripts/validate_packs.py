"""Check skill front matter and that every marketplace path exists."""

import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from packs import PACKS  # noqa: E402
from sync_packs import AGY_MCP, PORTABLE_MCP, SCHEMA, SERVERS, VERSION  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
# Agent Plugins 1.0.0 rejects any other top-level field.
PORTABLE_FIELDS = {"$schema", "name", "version", "description", "author", "homepage", "repository", "license",
                   "keywords", "extensions"}
# The Claude directory blocks a README under 40 words, code blocks excluded.
README_MIN_WORDS = 60
# Skills are installed one by one, so a relative link that leaves the skill folder leads nowhere.
# GitHub Copilot's directory refuses packs with such links.
RELATIVE_LINK = re.compile(r"\]\((?![a-z][a-z0-9+.-]*:|[#/])([^)\s#]+)")


def outside_links(skill: Path) -> list[str]:
    found = []
    for path in sorted(skill.rglob("*.md")):
        for target in RELATIVE_LINK.findall(path.read_text(encoding="utf-8")):
            if not (path.parent / target).resolve().is_relative_to(skill.resolve()):
                found.append(f"{path.relative_to(skill.parent).as_posix()}: {target} leaves the skill folder")
    return found


def front_matter(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        raise ValueError(f"{path}: missing front matter")
    end = text.find("\n---\n", 4)
    if end < 0:
        raise ValueError(f"{path}: unclosed front matter")
    data = {}
    for line in text[4:end].splitlines():
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        data[key.strip()] = value.strip()
    return data


def validate_packages(errors):
    def load(path):
        if not path.is_file():
            errors.append(f"missing {path.relative_to(ROOT)}")
            return {}
        return json.loads(path.read_text(encoding="utf-8"))

    catalog = load(ROOT / ".claude-plugin/marketplace.json")
    claude = {entry["name"]: entry for entry in catalog.get("plugins", [])}
    for name, pack in PACKS.items():
        folder = ROOT / "plugins" / name
        manifest = load(folder / "plugin.json")
        if manifest.get("$schema") != SCHEMA + "plugin.schema.json":
            errors.append(f"{name}: wrong plugin schema")
        if extra := set(manifest) - PORTABLE_FIELDS:
            errors.append(f"{name}: fields not in the plugin schema: {', '.join(sorted(extra))}")
        if "com.openai" not in manifest.get("extensions", {}):
            errors.append(f"{name}: missing OpenAI metadata")
        for image in ("logo.png", "icon.png"):
            copy = folder / "assets" / image
            if not copy.is_file() or copy.read_bytes() != (ROOT / "assets/logo.png").read_bytes():
                errors.append(f"{name}: missing or stale {image}")
        icon = folder / ".claude-plugin/icon.png"
        if not icon.is_file() or icon.read_bytes() != (ROOT / "assets/logo.png").read_bytes():
            errors.append(f"{name}: missing or stale Claude icon")
        readme = folder / "README.md"
        prose = re.sub(r"```.*?```", "", readme.read_text(encoding="utf-8"), flags=re.S) if readme.is_file() else ""
        if len(prose.split()) < README_MIN_WORDS:
            errors.append(f"{name}: README.md has fewer than {README_MIN_WORDS} words")
        bundle = load(folder / ".claude-plugin/plugin.json")
        if bundle.get("name") != name:
            errors.append(f"{name}: Claude manifest has the wrong name")
        if bundle.get("mcpServers", {}) != (SERVERS if pack["mcp"] else {}):
            errors.append(f"{name}: Claude manifest MCP inventory differs")
        entry = claude.get(name, {})
        expected = ["./skills/" + skill for skill in pack["skills"]]
        if entry.get("skills") != expected:
            errors.append(f"{name}: Claude skill list differs from packs.py")
        if entry.get("mcpServers", {}) != (SERVERS if pack["mcp"] else {}):
            errors.append(f"{name}: Claude MCP inventory differs")
        cursor = load(folder / ".cursor-plugin/plugin.json")
        codex = load(folder / ".codex-plugin/plugin.json")
        for host, metadata in (("portable", manifest), ("Claude", entry), ("Claude bundle", bundle),
                               ("Cursor", cursor), ("Codex", codex)):
            if metadata.get("version") != VERSION:
                errors.append(f"{name}: {host} version differs from {VERSION}")
        actual = {path.parent.name for path in (folder / "skills").glob("*/SKILL.md")}
        if actual != set(pack["skills"]):
            errors.append(f"{name}: installed skills differ from packs.py")
        for skill in pack["skills"]:
            src = ROOT / "skills" / skill
            for item in src.rglob("*"):
                if item.is_file():
                    target = folder / "skills" / skill / item.relative_to(src)
                    if not target.is_file() or target.read_bytes() != item.read_bytes():
                        errors.append(f"{name}: stale copy of {item.relative_to(ROOT)}")
        if pack["mcp"]:
            if load(folder / "mcp.json") != PORTABLE_MCP or load(ROOT / "mcp.json") != PORTABLE_MCP:
                errors.append(f"{name}: portable MCP schema or inventory differs")
            if load(folder / "mcp_config.json") != AGY_MCP or load(ROOT / "mcp_config.json") != AGY_MCP:
                errors.append(f"{name}: native Antigravity fallback differs")
            if load(folder / "mcp-client.json") != {"mcpServers": SERVERS}:
                errors.append(f"{name}: wrong HTTP server list")
            if any(doc.get("mcpServers") != "./mcp-client.json" for doc in (cursor, codex)):
                errors.append(f"{name}: missing client MCP config path")
            if load(ROOT / "plugin.json") != manifest:
                errors.append(f"{name}: portable root manifest differs")
        elif any((folder / filename).exists() for filename in ("mcp.json", "mcp_config.json", "mcp-client.json")):
            errors.append(f"{name}: unexpected MCP config in a skills-only pack")


def main() -> int:
    errors = []
    validate_packages(errors)
    declared = set()
    for name, pack in PACKS.items():
        for skill in pack["skills"]:
            declared.add(skill)
            skill_md = ROOT / "skills" / skill / "SKILL.md"
            if not skill_md.is_file():
                errors.append(f"{name}: missing {skill_md.relative_to(ROOT)}")
                continue
            meta = front_matter(skill_md)
            if meta.get("name") != skill:
                errors.append(f"{skill}: name is {meta.get('name')!r}")
            errors.extend(line for line in outside_links(skill_md.parent) if line not in errors)
            if not meta.get("description"):
                errors.append(f"{skill}: missing description")
        plugin_json = ROOT / "plugins" / name / "plugin.json"
        if not plugin_json.is_file():
            errors.append(f"missing {plugin_json.relative_to(ROOT)}")
    on_disk = {p.name for p in (ROOT / "skills").iterdir() if p.is_dir()}
    extra = on_disk - declared
    if extra:
        errors.append("skills not in a pack: " + ", ".join(sorted(extra)))
    for manifest in (
        ROOT / ".claude-plugin" / "marketplace.json",
        ROOT / ".cursor-plugin" / "marketplace.json",
        ROOT / ".agents" / "plugins" / "marketplace.json",
    ):
        if not manifest.is_file():
            errors.append(f"missing {manifest.relative_to(ROOT)}")
            continue
        data = json.loads(manifest.read_text(encoding="utf-8"))
        names = {item.get("name") for item in data.get("plugins", [])}
        missing = set(PACKS) - names
        if missing:
            errors.append(f"{manifest.relative_to(ROOT)}: missing {', '.join(sorted(missing))}")
        for item in data.get("plugins", []):
            for skill_path in item.get("skills", []):
                skill_md = ROOT / skill_path / "SKILL.md"
                if not skill_md.is_file():
                    errors.append(f"{manifest.relative_to(ROOT)}: missing {skill_path}")
            source = item.get("source")
            if isinstance(source, str) and source not in ("./", ".") and source.startswith("./"):
                if not (ROOT / source).exists():
                    errors.append(f"{manifest.relative_to(ROOT)}: missing {source}")
            if isinstance(source, dict) and source.get("path", "").startswith("./"):
                if not (ROOT / source["path"]).exists():
                    errors.append(f"{manifest.relative_to(ROOT)}: missing {source['path']}")
    if not (ROOT / "mcp.json").is_file():
        errors.append("missing mcp.json")
    pkg = json.loads((ROOT / "package.json").read_text(encoding="utf-8"))
    if pkg.get("name") != "@blazium-games/skills":
        errors.append(f"package name is {pkg.get('name')!r}")
    for doc in ("README.md", "SKILL_TREE.md", "GROK.md"):
        text = (ROOT / doc).read_text(encoding="utf-8") if (ROOT / doc).is_file() else ""
        if "docs.blazium.games" not in text:
            errors.append(f"{doc}: missing docs.blazium.games")
        if doc == "SKILL_TREE.md":
            for skill in declared:
                if skill not in text:
                    errors.append(f"SKILL_TREE.md: missing {skill}")
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"ok {len(declared)} skills, {len(PACKS)} packs")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
