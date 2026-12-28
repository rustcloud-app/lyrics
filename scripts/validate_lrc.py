#!/usr/bin/env python3
"""Validate tracks/*.lrc files and optionally regenerate index.json."""

from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TRACKS_DIR = ROOT / "tracks"
INDEX_PATH = ROOT / "index.json"
NAME_RE = re.compile(r"^[1-9][0-9]*\.lrc$")
TS_RE = re.compile(r"\[(\d{2,3}):(\d{2})(?:\.(\d{1,3}))?\]")
META_RE = re.compile(r"^\[(ar|ti|al|by|offset|length|re|ve):.*\]$", re.IGNORECASE)


def validate_file(path: Path) -> tuple[bool, int, str]:
    if not NAME_RE.match(path.name):
        raise ValueError(f"{path.name}: filename must be a positive numeric SoundCloud track_id")
    raw = path.read_bytes()
    if not raw:
        raise ValueError(f"{path.name}: file is empty")
    try:
        text = raw.decode("utf-8-sig")
    except UnicodeDecodeError as exc:
        raise ValueError(f"{path.name}: invalid UTF-8 ({exc})") from exc

    non_empty = [ln.strip() for ln in text.splitlines() if ln.strip()]
    if not non_empty:
        raise ValueError(f"{path.name}: contains only whitespace")

    timed_lines = 0
    for idx, line in enumerate(non_empty, start=1):
        if META_RE.match(line):
            continue
        matches = list(TS_RE.finditer(line))
        if line.startswith("[") and not matches:
            raise ValueError(f"{path.name}:{idx}: malformed tag {line!r}")
        for m in matches:
            sec = int(m.group(2))
            if sec >= 60:
                raise ValueError(f"{path.name}:{idx}: seconds out of range ({sec})")
        if matches:
            timed_lines += 1

    synced = timed_lines > 0
    return synced, len(raw), hashlib.sha256(raw).hexdigest()[:16]


def main() -> int:
    write_index = "--write-index" in sys.argv
    if not TRACKS_DIR.is_dir():
        print("tracks/ directory is missing", file=sys.stderr)
        return 1

    files = sorted(
        p for p in TRACKS_DIR.iterdir() if p.is_file() and p.name != ".gitkeep"
    )
    entries = []
    errors = []
    for path in files:
        try:
            synced, size, sha = validate_file(path)
            entries.append(
                {
                    "track_id": int(path.stem),
                    "synced": synced,
                    "bytes": size,
                    "sha256_16": sha,
                }
            )
        except ValueError as exc:
            errors.append(str(exc))

    if errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 1

    entries.sort(key=lambda item: item["track_id"])
    if write_index:
        payload = {"version": 1, "count": len(entries), "tracks": entries}
        INDEX_PATH.write_text(
            json.dumps(payload, indent=2, ensure_ascii=False) + "\n",
            encoding="utf-8",
        )

    print(f"OK: {len(entries)} .lrc files validated")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
