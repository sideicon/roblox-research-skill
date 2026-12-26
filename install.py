#!/usr/bin/env python3
"""Install the included Roblox Research skill locally. No network or dependencies."""
import argparse
import os
from pathlib import Path
import shutil
import sys
from tempfile import TemporaryDirectory

NAME = "roblox-research"
SOURCE = Path(__file__).resolve().parent / "skills" / NAME
FILES = (
    "SKILL.md", "LICENSE", "NOTICE", "Start here.html", "agents/openai.yaml",
    *(f"assets/{s}.html" for s in ("CCU check", "First pick", "Fun check", "Why play")),
    *(f"references/{s}.md" for s in (
        "concepts", "economy", "evidence", "fun", "growth", "launch", "motivation",
        "play", "polish", "trends")),
    *(f"scripts/{s}.py" for s in (
        "board", "creator_feeds", "first_pick", "odds", "snapshot", "trend_board", "trends")),
)


def present(path):
    return path.exists() or path.is_symlink()


def destination(project):
    if project is not None:
        root = project.expanduser().resolve()
        if not root.is_dir():
            raise ValueError("Choose an existing project directory.")
        return root / ".agents" / "skills" / NAME

    home = Path.home()
    user = home / ".agents" / "skills" / NAME
    codex = Path(os.environ.get("CODEX_HOME") or home / ".codex").expanduser()
    existing = [path for path in (user, codex / "skills" / NAME) if present(path)]
    if len(existing) > 1 and existing[0].resolve() != existing[1].resolve():
        raise ValueError("Two personal copies exist. Keep one before updating.\n" +
                         "\n".join(map(str, existing)))
    return existing[0] if existing else user


def files(root):
    """Read only the files that belong to this release."""
    return {name: (root / name).read_bytes() for name in FILES}


def matches(target, expected):
    try:
        return files(target) == expected
    except (FileNotFoundError, NotADirectoryError):
        return False


def install(target, check=False, update=False):
    expected = files(SOURCE)
    if matches(target, expected):
        return "Already installed"
    if check:
        raise ValueError(f"Missing or different installation at {target}")
    old = present(target)
    if old:
        if not update:
            raise ValueError(f"Found an existing copy at {target}\n"
                             "Use --update to back it up and replace it.")
        if target.is_symlink() or target.resolve() != target.parent.resolve() / NAME:
            raise ValueError(f"Linked install. Update its source directly at {target.resolve()}")
        entry = target / "SKILL.md"
        if not entry.is_file() or f"name: {NAME}" not in entry.read_text(encoding="utf-8").splitlines():
            raise ValueError(f"Unrecognized folder, left untouched at {target}")

    target.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(prefix=".rr-stage-", dir=target.parent) as stage:
        pending = Path(stage) / NAME
        for name, content in expected.items():
            out = pending / name
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_bytes(content)
        if not matches(pending, expected):
            raise OSError("The staged copy failed verification.")
        if old:
            # Keep the whole previous folder, including local edits, outside skills/.
            from datetime import datetime
            stamp = datetime.now().strftime("%Y%m%d-%H%M%S-%f")
            backup = target.parent.parent / "skill-backups" / f"{NAME}-{stamp}"
            backup.parent.mkdir(exist_ok=True)
            target.rename(backup)
            print(f"Previous folder saved to {backup}")
        try:
            pending.rename(target)
        except OSError:
            if old and not present(target):
                backup.rename(target)
            raise
    return "Updated" if old else "Installed"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", metavar="DIR", type=Path,
                        help="Install for an existing project instead of your user account.")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="Compare files without writing anything.")
    mode.add_argument("--update", action="store_true", help="Back up and replace an existing copy.")
    args = parser.parse_args()
    try:
        target = destination(args.project)
        result = install(target, args.check, args.update)
    except (OSError, ValueError) as exc:
        parser.exit(1, f"{exc}\n")
    print(f"{result} at {target}")
    print("Try this in Codex: $roblox-research co-op fishing")


if __name__ == "__main__":
    main()
