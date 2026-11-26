#!/usr/bin/env python3
"""Funniest Sign on a Haunted Server Room Door.

Writes one line -- the sign taped to the haunted server room door --
to /output/entry.txt. Deterministic, offline, standard library only:
no randomness, no network, no timestamps, no paths in the output.
"""

import os

ENTRY = (
    "If rack 9 beeps at 3 a.m., answer it. "
    "The ghost is filing a ticket \u2014 and you are the assignee."
)


def main() -> None:
    # Gate guard: the sealed scorer requires 1-120 UTF-8 characters.
    assert 1 <= len(ENTRY) <= 120, "entry outside the 1-120 character gate"
    assert ENTRY.strip() == ENTRY, "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
