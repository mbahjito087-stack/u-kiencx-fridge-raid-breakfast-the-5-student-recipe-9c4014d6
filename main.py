#!/usr/bin/env python3
"""Fridge Raid Breakfast — the $5 student recipe.

The recipe: "Sunrise Dorm Scramble" — eggs whisked with Greek
yogurt and oats, wilted frozen spinach, all in one pan, piled on
toast. The program writes that single recipe line to
/output/entry.txt. The gate: the entry must be UTF-8 text of 1 to
1000 characters, not only white space, with no leading or trailing
whitespace, no consecutive double spaces, and no trailing newline,
so the file is byte for byte the recipe itself.
"""

import argparse
import os
import sys

LINE = (
    "Sunrise Dorm Scramble \u2014 2 eggs, 1/2 cup Greek yogurt, "
    "2 tbsp rolled oats, 1 slice bread, 1/2 cup frozen spinach, "
    "1 tbsp butter, salt and chilli flakes. 1) Melt the butter in "
    "one pan and wilt the spinach for 1 minute. 2) Whisk the eggs "
    "with the yogurt, oats, salt and chilli, pour in and stir "
    "gently for 2 minutes until just set and creamy. 3) Toast the "
    "bread, pile the scramble on top and finish with a pinch more "
    "chilli. Serves 1, about 38 g protein, 10 minutes, one pan, "
    "roughly $1.20."
)

DEFAULT_OUTPUT = "/output/entry.txt"

MIN_CHARS = 1
MAX_CHARS = 1000


def validate(text):
    """The gate only accepts 1-1000 characters of real text, one line.

    It also rejects leading or trailing whitespace and consecutive
    double spaces, so the entry is exactly one clean recipe line.
    A complete recipe must carry numbered steps and a protein figure.
    """
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            "line must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(text))
        )
    if not text.strip():
        raise ValueError("line must not be only white space")
    if text != text.strip():
        raise ValueError("line must not have leading or trailing whitespace")
    if "  " in text:
        raise ValueError("line must not contain consecutive double spaces")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line")
    for step in ("1)", "2)", "3)"):
        if step not in text:
            raise ValueError("recipe must carry numbered steps")
    if "protein" not in text:
        raise ValueError("recipe must carry a protein figure per serving")
    if not text.endswith("."):
        raise ValueError("recipe line must end with a full stop")
    if "Serves" not in text:
        raise ValueError("recipe must state how many it serves")
    text.encode("utf-8")


def write_entry(text, path):
    """Write the recipe byte for byte, no trailing newline added."""
    validate(text)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    # Read back and prove the file is byte for byte the recipe itself:
    # no trailing newline, no encoding surprise, deterministic every run.
    with open(path, "rb") as handle:
        written = handle.read()
    if written != text.encode("utf-8"):
        raise ValueError("entry file does not match the line byte for byte")


def main(argv):
    parser = argparse.ArgumentParser(
        description="Write the breakfast recipe to entry.txt."
    )
    parser.add_argument(
        "path",
        nargs="?",
        default=DEFAULT_OUTPUT,
        help="where to write the line (default: %(default)s)",
    )
    args = parser.parse_args(argv[1:])
    write_entry(LINE, args.path)
    sys.stdout.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
