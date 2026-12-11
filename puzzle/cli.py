"""Command-line interface for Puzzle."""

import argparse
import random
from collections.abc import Sequence
from importlib.resources import files
from pathlib import Path

from puzzle.solver import find_words, generate_grid, read_dictionary


def _positive_size(value: str) -> int:
    try:
        size = int(value)
    except ValueError:
        raise argparse.ArgumentTypeError("size must be a positive integer") from None
    if size < 1:
        raise argparse.ArgumentTypeError("size must be a positive integer")
    return size


def main(argv: Sequence[str] | None = None) -> int:
    """Parse arguments, generate a puzzle and print its solution."""
    parser = argparse.ArgumentParser(description="Generate and solve a word-search grid.")
    parser.add_argument(
        "-n", "--size", type=_positive_size, default=8, help="grid side length (default: 8)"
    )
    parser.add_argument(
        "-d", "--dictionary", type=Path, help="UTF-8 dictionary file (default: bundled dict.txt)"
    )
    parser.add_argument("--seed", type=int, help="use a seed to reproduce a grid")
    args = parser.parse_args(argv)

    dictionary = (
        args.dictionary if args.dictionary is not None else files("puzzle").joinpath("dict.txt")
    )
    try:
        with dictionary.open(encoding="utf-8-sig") as source:
            grid = generate_grid(args.size, rng=random.Random(args.seed))
            matches = find_words(grid, read_dictionary(source))
    except (OSError, UnicodeError) as error:
        parser.error(f"cannot read dictionary {dictionary}: {error}")

    for row in grid:
        print(" ".join(row))
    print(f"\nWords found: {len(matches)}")
    for word in matches:
        print(word)
    return 0
