#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse — entry program (Python 3.13).

Writes one short, original excuse for being late to work to
/output/entry.txt. Deterministic: same bytes on every run, no network,
no randomness, no environment input beyond the output path override.
"""

import os

EXCUSE = (
    "Sorry I'm late — a goose stole my shoe, and I lost twenty minutes "
    "negotiating with it in a language neither of us speaks. The goose won."
)


def main() -> None:
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
