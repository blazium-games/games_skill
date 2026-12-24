"""Copy skills/ from a games_docs checkout, where the skill text is written.

    python scripts/sync_docs_skills.py <games_docs> [--check]

docs-ref pins the games_docs commit the copy came from. --check writes nothing, prints
each file that differs and exits 1. CI runs it against that commit.
"""

import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read_tree(base: Path) -> dict[str, bytes]:
    return {path.relative_to(base).as_posix(): path.read_bytes().replace(b"\r\n", b"\n")
            for path in sorted(base.rglob("*")) if path.is_file()}


def differences(source: Path, copy: Path) -> list[str]:
    want, have = read_tree(source), read_tree(copy)
    return [f"{'missing' if name not in have else 'stale' if name not in want else 'differs'}: skills/{name}"
            for name in sorted(want.keys() | have.keys()) if want.get(name) != have.get(name)]


def main(args: list[str]) -> int:
    check = "--check" in args
    paths = [arg for arg in args if arg != "--check"]
    if len(paths) != 1 or not list((Path(paths[0]) / "skills").glob("*/SKILL.md")):
        print(__doc__, file=sys.stderr)
        return 2
    source, copy = Path(paths[0]) / "skills", ROOT / "skills"
    if check:
        found = differences(source, copy)
        if found:
            print("\n".join(found), file=sys.stderr)
            print("Change skill text in games_docs, then run scripts/sync_docs_skills.py and scripts/sync_packs.py.", file=sys.stderr)
            return 1
        print("skills match games_docs")
        return 0
    files = read_tree(source)
    shutil.rmtree(copy, ignore_errors=True)
    for name, data in files.items():
        target = copy / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
    print(f"copied {len(files)} files")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
