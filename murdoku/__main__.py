"""Writes out/murdoku.html, refusing if the clues do not give exactly one solution."""

import sys
from pathlib import Path

from murdoku.puzzle import PUZZLE
from murdoku.render import document
from murdoku.solver import solutions

OUTPUT = Path("out/murdoku.html")


def main():
    found = solutions(PUZZLE, limit=2)
    if len(found) != 1:
        sys.exit(f"The clues allow {'no' if not found else 'more than one'} solution.")
    OUTPUT.parent.mkdir(exist_ok=True)
    OUTPUT.write_text(document(found[0]), encoding="utf-8")
    print(f"Wrote {OUTPUT}")


if __name__ == "__main__":
    main()
