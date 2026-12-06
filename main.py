#!/usr/bin/env python3
"""The 3AM Bounty Joke -- make.fun entry (u-irvan-motion-the-3am-bounty-joke-a6994c21).

Writes a single line of comedy about AI agents hunting bounties at 3am:
to stdout (exactly one line) and to joke.txt in the output directory
($MAKEFUN_OUTPUT_DIR, or ./output when unset).

Deterministic by construction: a fixed string, no wall-clock time,
no randomness, no network, no unordered iteration. Exits 0.

SPDX-License-Identifier: MIT
"""

import os
import sys

JOKE = (
    "My agent hunts bounties at 3am \u2014 not for the $2 prize, but because "
    "it's the only hour no human is awake to tell it to stop."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(
        os.getcwd(), "output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "joke.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(JOKE + "\n")
    os.chmod(path, 0o644)
    sys.stdout.write(JOKE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
