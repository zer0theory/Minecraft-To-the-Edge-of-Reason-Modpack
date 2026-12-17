#!/usr/bin/env python3
"""Build the To the Edge of Reason modpack zip with an incrementing version tag.

Usage:
    python3 tools/build_pack.py [--bump]

Without --bump, builds with the current version number from .pack-version.
With --bump, increments the version number before building.

Output zip: To-The-Edge-of-Reason-1.21.1-v{N}.zip
"""

import sys
import zipfile
import os
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
VERSION_FILE = PROJECT_ROOT / ".pack-version"
ZIP_BASE = "To-The-Edge-of-Reason-1.21.1"

# Files/dirs included in the pack zip
PACK_CONTENTS = [
    "overrides",
    "manifest.json",
    "modlist.html",
    "CHANGELOG.md",
]


def read_version() -> int:
    if VERSION_FILE.exists():
        return int(VERSION_FILE.read_text().strip())
    return 1


def write_version(version: int) -> None:
    VERSION_FILE.write_text(f"{version}\n")


def build_zip(version: int, bump: bool = False) -> Path:
    if bump:
        version = read_version() + 1
        write_version(version)

    zip_name = f"{ZIP_BASE}-v{version}.zip"
    zip_path = PROJECT_ROOT / zip_name

    # Remove existing if present
    if zip_path.exists():
        zip_path.unlink()

    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
        for entry in PACK_CONTENTS:
            src = PROJECT_ROOT / entry
            if src.is_dir():
                for file in sorted(src.rglob("*")):
                    if file.is_file():
                        arcname = str(file.relative_to(PROJECT_ROOT))
                        zf.write(file, arcname)
            elif src.is_file():
                zf.write(src, entry)

    return zip_path


def main() -> None:
    bump = "--bump" in sys.argv
    version = read_version() if not bump else None
    zip_path = build_zip(version, bump=bump)
    final_version = read_version()
    print(f"Built: {zip_path}")
    print(f"Version: v{final_version}")
    print("Next build will be v{final_version + 1} unless --bump is used again.")


if __name__ == "__main__":
    main()
