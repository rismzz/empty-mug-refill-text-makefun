#!/usr/bin/env python3
"""Empty Mug, 3 PM: The Refill Text — writes one witty refill text."""

import os

TEXT = (
    "3:00 PM. I've been empty since the 10:15 standup. "
    "I'm not a paperweight, I'm a mug with abandonment issues and cold dregs. "
    "Refill me before I text the kettle."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
