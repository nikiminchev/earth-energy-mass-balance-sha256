"""Strict SHA-256 manifest for the distributed research source tree."""
from pathlib import Path
import argparse
import hashlib
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = "SHA256SUMS"
IGNORED_DIRS = {".git", "__pycache__", ".venv"}
IGNORED_SUFFIXES = {".pyc", ".pyo"}


def files():
    for path in sorted(ROOT.rglob("*")):
        relative = path.relative_to(ROOT)
        if any(part in IGNORED_DIRS for part in relative.parts) or path.suffix in IGNORED_SUFFIXES:
            continue
        if path.is_symlink():
            raise ValueError(f"Unexpected symlink: {relative}")
        if path.is_file() and relative.as_posix() != MANIFEST:
            name = relative.as_posix()
            if "\n" in name or "\r" in name or "\\" in name:
                raise ValueError(f"Unsupported filename: {name!r}")
            yield name, path


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest() if hasattr(hashlib, "file_digest") else hashlib.sha256(stream.read()).hexdigest()


def manifest_text():
    return "".join(f"{digest(path)}  {name}\n" for name, path in files())


def verify():
    manifest = ROOT / MANIFEST
    if manifest.is_symlink() or not manifest.is_file():
        raise ValueError("Missing or unsafe manifest")
    raw = manifest.read_text(encoding="utf-8")
    entries = {}
    for line in raw.splitlines():
        match = re.fullmatch(r"([0-9a-f]{64})  (.+)", line)
        if not match:
            raise ValueError("Malformed manifest entry")
        h, name = match.groups()
        p = Path(name)
        if p.is_absolute() or ".." in p.parts or name == MANIFEST or p.as_posix() != name or name in entries:
            raise ValueError(f"Unsafe or duplicate path: {name}")
        entries[name] = h
    current = dict((name, digest(path)) for name, path in files())
    if entries != current:
        for name in sorted(set(entries) | set(current)):
            if entries.get(name) != current.get(name):
                print(f"FAIL: {name}", file=sys.stderr)
        return 1
    print(f"SHA-256 verified: {len(entries)} files")
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["write", "verify"])
    action = parser.parse_args().action
    if action == "write":
        manifest = ROOT / MANIFEST
        if manifest.is_symlink():
            raise ValueError("Unsafe manifest")
        manifest.write_text(manifest_text(), encoding="utf-8")
        print("Manifest regenerated for intentional reviewed edits.")
    else:
        sys.exit(verify())


if __name__ == "__main__":
    main()
