#!/usr/bin/env python3
"""Entry for the Last Cookie Excuse (one line, <=120 chars).

Not theft — an evacuation, with the stomach as the only safe zone.
"""
import os

ENTRY = "I didn't eat the last cookie. I evacuated it during a crumb emergency, and my stomach was the only safe zone nearby."
LIMIT = 120  # gate: 1..120 characters


def main():
    assert 1 <= len(ENTRY) <= LIMIT
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
