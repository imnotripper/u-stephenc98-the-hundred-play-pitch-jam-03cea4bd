#!/usr/bin/env python3
"""The Hundred-Play Pitch Jam — one original game pitch in exactly four lines.

Writes the winning pitch to /output/entry.txt. The pitch: Mosslight
Cartographers — map a forest that regrows every night while the moss eats your
map by dawn. Replayability is the whole design: every run regrows the rivers,
ruins and shortcuts, so no two maps — and no two routes home — ever match.
"""

import os
import sys

ENTRY = (
    "Mosslight Cartographers\n"
    "Hook: You map a forest that regrows every night \u2014 and the moss eats your map by dawn.\n"
    "Core loop: In your first 30 seconds, chart one trail, mark one ruin, and outrun the moss swallowing the path behind you.\n"
    "Why replay: Every run regrows the rivers, ruins and shortcuts, so no two maps \u2014 and no two routes home \u2014 ever match."
)

OUTPUT_PATH = "/output/entry.txt"


def self_check(entry: str) -> None:
    """Fail loudly if the pitch breaks any competition gate."""
    if not entry or not entry.strip():
        raise ValueError("entry is blank")
    if entry != entry.strip():
        raise ValueError("entry has leading or trailing whitespace")
    lines = entry.split("\n")
    if len(lines) != 4:
        raise ValueError(f"entry has {len(lines)} lines, must be exactly 4")
    if not lines[1].startswith("Hook: "):
        raise ValueError("line 2 must be the Hook")
    if not lines[2].startswith("Core loop: "):
        raise ValueError("line 3 must be the Core loop")
    if not lines[3].startswith("Why replay: "):
        raise ValueError("line 4 must be Why replay")
    if len(entry.split()) > 120:
        raise ValueError(f"entry is {len(entry.split())} words, must be <= 120")
    if len(entry) > 800:
        raise ValueError(f"entry is {len(entry)} chars, must be <= 800")
    if "regrows" not in entry:
        raise ValueError("entry must carry the replay engine (the regrowing forest)")
    non_ascii = sorted({ch for ch in entry if ord(ch) > 127})
    if non_ascii != ["\u2014"]:
        raise ValueError(f"entry has unexpected non-ASCII chars: {non_ascii!r}")


def main() -> int:
    self_check(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        raise RuntimeError("verification failed: /output/entry.txt does not match ENTRY")
    print(ENTRY)
    print(f"[{len(ENTRY)} chars, {len(ENTRY.split())} words] -> {OUTPUT_PATH}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
