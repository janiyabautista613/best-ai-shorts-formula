#!/usr/bin/env python3
"""Best AI Shorts Formula entry.

Writes the formula text to entry.txt. Stdlib only; no network, no files
outside the output directory. The text is exactly 278 characters, inside
the 1-280 gate.
"""

import os

ENTRY = (
    "HOOK 0-2s: 6am alarm 'I slept, my wallet didn't.' Loop: did it win? "
    "CAPTIONS: word-by-word 90px bold, yellow verbs low. "
    "BEATS 3-10s 02:00/03:30/05:00; 11-20s fail=rehook; "
    "21-30s balance, 'tomorrow red day?' "
    "TOOLS: Runway/ElevenLabs/CapCut, 1080x1920. "
    "NEXT: same alarm, new night"
)


def main() -> None:
    # Self-check against the sealed gate: 1-280 UTF-8 chars, not blank.
    text = ENTRY.strip()
    if not (1 <= len(text) <= 280):
        raise SystemExit(f"entry is {len(text)} chars, outside the 1-280 gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
