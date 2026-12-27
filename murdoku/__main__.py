"""Writes out/murdoku.html, refusing if the clues of a case do not give exactly one solution."""

import sys
from pathlib import Path

from murdoku.cases import CASES
from murdoku.render import document
from murdoku.solver import solutions

OUTPUT = Path("out/murdoku.html")


def solve(case):
    found = solutions(case.puzzle, limit=2)
    if len(found) != 1:
        sys.exit(f"{case.subtitle}: the clues allow {'no' if not found else 'more than one'} solution.")
    return case, found[0]


def main():
    page = document([solve(case) for case in CASES])
    OUTPUT.parent.mkdir(exist_ok=True)
    OUTPUT.write_text(page, encoding="utf-8")
    print(f"Wrote {OUTPUT}")


if __name__ == "__main__":
    main()
