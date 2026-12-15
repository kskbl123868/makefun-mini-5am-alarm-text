#!/usr/bin/env python3
"""Write the one-line 5 A.M. alarm-clock text for the make.fun bounty."""

import os
from pathlib import Path

# Tightened after a read-aloud pass: the kettle betrayal is the joke,
# so it arrives sooner and the punch lands on "two appliances".
ENTRY = (
    "5 A.M.! I told the kettle you're up, so staying in bed "
    "makes you a liar to two appliances."
)


def main() -> None:
    output = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
