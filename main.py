#!/usr/bin/env python3
"""Name the Group Chat Between You and the Judge AI.

The name is the chat itself talking: the judge is typing,
so behave. One short line, funny on the first read, and
exactly the kind of name someone would actually set.
"""

import os

NAME = "The Judge Is Typing…"


def main() -> None:
    assert 1 <= len(NAME) <= 140, "entry must be 1-140 characters"
    assert NAME.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(NAME)


if __name__ == "__main__":
    main()
