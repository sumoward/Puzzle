"""Generate letter grids and search their rows, columns and diagonals."""

import random
import re
from collections.abc import Iterable, Iterator, Sequence
from dataclasses import dataclass, field
from string import ascii_uppercase

_DIRECTIONS = (
    (0, 1),
    (0, -1),
    (1, 0),
    (-1, 0),
    (1, 1),
    (1, -1),
    (-1, 1),
    (-1, -1),
)


@dataclass
class _Trie:
    children: dict[str, "_Trie"] = field(default_factory=dict)
    word: str | None = None

    def add(self, word: str) -> None:
        node = self
        for letter in word:
            if letter not in node.children:
                node.children[letter] = _Trie()
            node = node.children[letter]
        node.word = word


def generate_grid(size: int, *, rng: random.Random | None = None) -> tuple[str, ...]:
    """Return `size` rows of `size` random ASCII uppercase letters."""
    if isinstance(size, bool) or not isinstance(size, int) or size < 1:
        raise ValueError("grid size must be a positive integer")
    if rng is None:
        rng = random.Random()
    return tuple("".join(rng.choices(ascii_uppercase, k=size)) for _ in range(size))


def read_dictionary(lines: Iterable[str]) -> Iterator[str]:
    """Yield uppercase headwords from plain words or dictionary entries."""
    for line in lines:
        fields = line.split(maxsplit=1)
        if fields and re.fullmatch(r"[A-Za-z]+", fields[0]):
            yield fields[0].upper()


def find_words(grid: Sequence[str], words: Iterable[str]) -> list[str]:
    """Return distinct matches of length two or more, ordered by length then word."""
    size = len(grid)
    if (
        isinstance(grid, str)
        or not size
        or any(len(row) != size or not re.fullmatch(r"[A-Z]+", row) for row in grid)
    ):
        raise ValueError("grid must be nonempty and square, using only A-Z letters")

    root = _Trie()
    for word in words:
        if 2 <= len(word) <= size and re.fullmatch(r"[A-Za-z]+", word):
            root.add(word.upper())

    matches = set()
    for row in range(size):
        for col in range(size):
            if grid[row][col] not in root.children:
                continue
            for delta_row, delta_col in _DIRECTIONS:
                r, c = row, col
                node = root
                while 0 <= r < size and 0 <= c < size:
                    child = node.children.get(grid[r][c])
                    if child is None:
                        break
                    node = child
                    if node.word is not None:
                        matches.add(node.word)
                    r += delta_row
                    c += delta_col
    return sorted(matches, key=lambda word: (len(word), word))
