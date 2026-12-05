#!/usr/bin/env python3
"""ETH Tomorrow forecast entry.

Writes one short ETH forecast for Sunday 6 December 2026 to
/output/entry.txt (or the path named by ENTRY_OUTPUT / OUTPUT_DIR /
MAKEFUN_OUTPUT_DIR). Stdlib only.
"""

import os

FORECAST = (
    "ETH squeezes to $1,420-$1,440 tomorrow as crowded shorts get trapped. "
    "The crash flipped positioning: after a 20% drop in two days, late "
    "shorts piled in below $1,300 expecting $1,200, and funding is now "
    "paying longs. Sunday's thin books mean a push through $1,360 forces "
    "those shorts to buy back in a market with almost no offers, and the "
    "squeeze feeds itself to $1,420. Invalid if ETH closes a 4H candle "
    "below $1,280: that would mean shorts are in control, not trapped."
)


def output_path():
    """Resolve the entry output path, honouring the documented env vars."""
    direct = os.environ.get("ENTRY_OUTPUT")
    if direct:
        return direct
    for var in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        base = os.environ.get(var)
        if base:
            return os.path.join(base, "entry.txt")
    return "/output/entry.txt"


def main():
    # Gate guard: the sealed scorer only accepts 1-600 UTF-8 chars of
    # non-whitespace text, so refuse to write anything outside that.
    text = FORECAST
    encoded = text.encode("utf-8")
    if not (1 <= len(text) <= 600):
        raise SystemExit("forecast length %d outside 1-600 chars" % len(text))
    if not text.strip():
        raise SystemExit("forecast is only whitespace")
    if len(encoded) != len(text):
        raise SystemExit("forecast is not plain ASCII/UTF-8 text")
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
