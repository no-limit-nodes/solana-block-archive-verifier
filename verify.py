"""Check a flat, extracted block archive against a trusted manifest."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import sys


def verify(directory, manifest):
    files = manifest["files"]
    if not isinstance(files, list) or not files:
        raise ValueError("expected a nonempty files array")
    slots = set()
    failures = []
    for entry in files:
        name = entry["name"]
        match = re.fullmatch(r"block_(0|[1-9][0-9]*)\.json", name)
        if not match or int(match[1]) in slots:
            raise ValueError(f"invalid or duplicate block filename: {name!r}")
        slots.add(int(match[1]))
        expected = entry["sha256"]
        if not re.fullmatch(r"[0-9a-fA-F]{64}", expected):
            raise ValueError(f"invalid SHA-256 for {name}")
        path = directory / name
        if path.is_symlink() or not path.is_file():
            failures.append(f"missing or unsupported file: {name}")
            continue
        digest = hashlib.sha256()
        with path.open("rb") as stream:
            for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                digest.update(chunk)
        if digest.hexdigest() != expected.lower():
            failures.append(f"checksum mismatch: {name}")
    print(f"Manifest: {len(slots)} blocks, slots {min(slots)}–{max(slots)}")
    for message in failures:
        print(message, file=sys.stderr)
    return int(bool(failures))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    args = parser.parse_args()
    try:
        manifest = json.loads((args.directory / "manifest.json").read_text())
        sys.exit(verify(args.directory, manifest))
    except (OSError, ValueError, TypeError, KeyError) as error:
        sys.exit(f"Cannot verify archive: {error}")
