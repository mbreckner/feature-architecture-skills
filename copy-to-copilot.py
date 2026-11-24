#!/usr/bin/env python3
"""Copy this repository's skills and agents to a personal Copilot home."""

import argparse
import os
from pathlib import Path
import shutil


REPO = Path(__file__).resolve().parent


def check_destination(path):
    for candidate in (path, *path.parents):
        if candidate.is_symlink():
            raise ValueError(f"Refusing symlink destination: {candidate}")
        if candidate != path and candidate.exists() and not candidate.is_dir():
            raise ValueError(f"Destination parent is not a directory: {candidate}")
    if path.exists() and not path.is_file():
        raise ValueError(f"Destination is not a regular file: {path}")


def copy_to_copilot(destination, dry_run=False):
    destination = Path(os.path.abspath(Path(destination).expanduser()))
    if destination == REPO or REPO in destination.parents:
        raise ValueError("The Copilot destination must be outside this repository")

    files = []
    for skill in sorted((REPO / "skills").iterdir()):
        if skill.is_symlink():
            raise ValueError(f"Refusing symlink source: {skill}")
        if not skill.is_dir():
            continue
        if not (skill / "SKILL.md").is_file():
            raise ValueError(f"Skill directory is missing SKILL.md: {skill}")
        for source in sorted(skill.rglob("*")):
            if source.is_symlink():
                raise ValueError(f"Refusing symlink source: {source}")
            if "__pycache__" in source.parts or source.suffix in (".pyc", ".pyo"):
                continue
            if source.is_file():
                files.append((source, destination / source.relative_to(REPO)))
    files.extend(
        (source, destination / "agents" / source.name)
        for source in sorted((REPO / "agents").glob("*.md"))
    )
    pointer = destination / "skills" / "feature-architecture-workflow" / "workspace-root"
    for source, target in files:
        if source.is_symlink():
            raise ValueError(f"Refusing symlink source: {source}")
        check_destination(target)
    check_destination(pointer)

    print(f"{'Would copy' if dry_run else 'Copying'} {len(files)} files to {destination}")
    if dry_run:
        return
    for source, target in files:
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, target)
    pointer.write_text(f"{REPO}\n", encoding="utf-8")
    print("Copied skills and agents; feature-work remains in the repository.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "destination", nargs="?",
        default=os.environ.get("COPILOT_HOME") or str(Path.home() / ".copilot"),
    )
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    try:
        copy_to_copilot(args.destination, args.dry_run)
    except (OSError, ValueError) as error:
        parser.exit(1, f"ERROR: {error}\n")


if __name__ == "__main__":
    main()
