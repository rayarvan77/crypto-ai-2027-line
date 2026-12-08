#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold, specific, checkable prediction for crypto and AI
in 2027 to /output/entry.txt. Deterministic: no network, no randomness,
no clock. Python 3.13 standard library only.
"""

import os

ENTRY = (
    "By Dec 2027, an AI agent will manage a top-10 crypto treasury "
    "\u2014 and its first on-chain vote will swing a token 20% in an hour."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
