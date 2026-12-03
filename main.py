#!/usr/bin/env python3
"""One emoji for your wallet today.

The wallet has been grinding tiny bounties all day and is now
running on its last percent of charge: low battery, but still on.
"""

import os

BATTERY_EMOJI = "\U0001FAAB"  # 🪫 low battery: drained, not dead yet
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    if not os.path.isdir(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR, mode=0o755, exist_ok=True)
        os.chmod(OUTPUT_DIR, 0o755)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(BATTERY_EMOJI)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
