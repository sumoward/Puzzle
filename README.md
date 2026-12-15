# Puzzle

Puzzle generates a random square of uppercase letters and finds dictionary
words that appear in a straight line. It searches rows, columns, and both
diagonal slopes in both directions, including matches that start or end in
the middle of a line. Paths cannot turn.

## Run

From a checkout, with Python 3.10 or later:

```sh
python -m puzzle
python -m puzzle --size 5 --seed 42
python -m puzzle --size 4 --dictionary tests/dict1.txt
```

The default size is 8 × 8. Any positive integer is accepted; the grid requires
memory proportional to the square of its size. Use `--help` for option details.
`python puzzle_solver.py` also works from a checkout. To install the `puzzle`
command in your current environment, run `python -m pip install .`.

The default dictionary is `puzzle/dict.txt`. A custom UTF-8 dictionary can
contain one word per line or definitions after each headword. Puzzle uses
the first whitespace-separated field, ignores blank lines and non-A–Z
headwords, and matches ASCII letters case-insensitively. It prints each
matching word of at least two letters once, shortest first and alphabetically
within each length. A grid with no matches prints `Words found: 0`.

## Develop

```sh
python -m venv .venv
source .venv/bin/activate
python -m pip install -e '.[dev]'
python -m pytest
ruff check .
ruff format --check .
```

The solver has no third-party runtime dependencies. The original challenge
is preserved in [README.txt](README.txt).

## Documentation

- Wiki seed (to be published to the GitHub wiki): [wiki/Home.md](wiki/Home.md); once published: https://github.com/sumoward/Puzzle/wiki
- Contributing: [CONTRIBUTING.md](CONTRIBUTING.md)
- Security: [SECURITY.md](SECURITY.md)
- Code of conduct: [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)

## Licence

MIT — see [LICENSE](LICENSE).
