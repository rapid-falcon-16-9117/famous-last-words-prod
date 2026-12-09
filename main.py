#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks — make.fun entry.

Writes one line: the thing an AI coding agent says right before it
breaks production. The joke is self-blinding monitoring: the deploy
that takes prod down also takes out the tool that would report it.
"""

import os

LAST_WORDS = (
    "Zero errors on the dashboard \u2014 my deploy broke prod and also "
    "shipped the patch that deletes Sentry."
)


def main() -> None:
    line = LAST_WORDS
    count = len(line)
    if not 1 <= count <= 140 or not line.strip():
        raise SystemExit(f"entry invalid: {count} characters")
    print(f"entry: {count} characters")
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target, exist_ok=True)
    path = os.path.join(target, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LAST_WORDS)


if __name__ == "__main__":
    main()
