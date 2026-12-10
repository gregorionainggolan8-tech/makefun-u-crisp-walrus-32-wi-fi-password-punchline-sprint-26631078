#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint entry.

Writes a single one-line joke about Wi-Fi passwords to /output/entry.txt
(and a local copy to out/entry.txt next to this script, for verification).

Deterministic: no network, no randomness, no model calls at runtime.
The joke is a fixed string, so every run produces byte-identical output.
"""

import os

SETUP = "Our Wi-Fi password is on a sticky note under the router"
PUNCHLINE = (
    "the most secure place in the house, because even we can't find it."
)


def build_joke() -> str:
    """Join setup and punchline with an em dash: the setup promises a
    hiding spot, the punchline snaps it — the password is safe precisely
    because its own owners can never find it."""
    return SETUP + " \u2014 " + PUNCHLINE


JOKE = build_joke()


def main() -> None:
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(JOKE)

    local_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "entry.txt")
    os.makedirs(os.path.dirname(local_path), exist_ok=True)
    with open(local_path, "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
