import random
import subprocess
import sys
from pathlib import Path
from string import ascii_uppercase

import pytest

from puzzle import find_words, generate_grid, read_dictionary

ROOT = Path(__file__).resolve().parents[1]


def test_generate_grid():
    grid = generate_grid(4, rng=random.Random(42))
    assert len(grid) == 4
    assert all(len(row) == 4 and set(row) <= set(ascii_uppercase) for row in grid)
    assert grid == generate_grid(4, rng=random.Random(42))


@pytest.mark.parametrize("size", [0, -1, 2.5, True])
def test_invalid_size(size):
    with pytest.raises(ValueError, match="positive integer"):
        generate_grid(size)


def test_read_dictionary():
    entries = [" cat  a feline\n", "DOG\n", "go\tto move\n", "\n", "can't\n", "café\n"]
    assert list(read_dictionary(entries)) == ["CAT", "DOG", "GO"]


@pytest.mark.parametrize(
    "word",
    ["EFG", "GFE", "BFJ", "JFB", "AFK", "KFA", "DGJ", "JGD", "FK", "KF", "GJ", "JG"],
)
def test_find_words_in_all_directions(word):
    grid = ("ABCD", "EFGH", "IJKL", "MNOP")
    assert find_words(grid, [word]) == [word]


def test_find_words_legacy_grid_and_dictionary():
    grid = ("CATX", "XCAR", "CARP", "XGOD")
    with (ROOT / "tests" / "dict1.txt").open(encoding="utf-8") as source:
        assert find_words(grid, read_dictionary(source)) == [
            "GO",
            "CAR",
            "CAT",
            "DOG",
            "GOD",
            "RAT",
            "TAR",
            "CARP",
        ]


def test_find_words_deduplicates_and_rejects_non_straight_paths():
    grid = ("ABCD", "EFGH", "IJKL", "ABCD")
    words = ["a", "abc", "AB", "AB", "JK", "ABF", "AC", "ABCDX", "N/A"]
    assert find_words(grid, words) == ["AB", "JK", "ABC"]


def test_single_cell_has_no_matches():
    assert find_words(("A",), ["A", "AA"]) == []


@pytest.mark.parametrize("grid", [(), ("AB",), ("AB", "aC"), ("AB", "A*"), "AB"])
def test_invalid_grid(grid):
    with pytest.raises(ValueError, match="nonempty and square"):
        find_words(grid, ["AB"])


def run_cli(cwd, *args):
    return subprocess.run(
        [sys.executable, str(ROOT / "puzzle_solver.py"), *args],
        cwd=cwd,
        capture_output=True,
        text=True,
        check=False,
    )


def test_cli_bundled_dictionary_from_another_directory(tmp_path):
    result = run_cli(tmp_path, "--size", "2", "--seed", "42")
    assert result.returncode == 0, result.stderr
    assert result.stdout.splitlines()[:2] == ["Q A", "H F"]
    assert "AH" in result.stdout.splitlines()[4:]


@pytest.mark.parametrize("encoding", ["utf-8", "utf-8-sig"])
def test_cli_custom_dictionary(tmp_path, encoding):
    dictionary = tmp_path / "words.txt"
    dictionary.write_text("ha\nqa a definition\n", encoding=encoding)
    result = run_cli(tmp_path, "--size", "2", "--seed", "42", "--dictionary", str(dictionary))
    assert result.returncode == 0, result.stderr
    assert result.stdout.splitlines() == ["Q A", "H F", "", "Words found: 2", "HA", "QA"]


@pytest.mark.parametrize("size", ["0", "-1", "abc"])
def test_cli_invalid_size(tmp_path, size):
    result = run_cli(tmp_path, "--size", size)
    assert result.returncode == 2
    assert "size must be a positive integer" in result.stderr


@pytest.mark.parametrize("malformed", [False, True])
def test_cli_unreadable_dictionary(tmp_path, malformed):
    dictionary = tmp_path / "words.txt"
    if malformed:
        dictionary.write_bytes(b"\xff")
    result = run_cli(tmp_path, "--dictionary", str(dictionary))
    assert result.returncode == 2
    assert "cannot read dictionary" in result.stderr
    assert "Traceback" not in result.stderr
