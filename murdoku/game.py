"""What the page needs to be playable: the board data and the scripts."""

import base64
import hashlib
import json
from pathlib import Path

from murdoku.case import TITLE
from murdoku.grid import BLOCKED, CAT_SPOT, SEAT
from murdoku.slovenian import SLOVENIAN
from murdoku.solver import culprit

SCRIPTS = ("game_logic.js", "game_ui.js")
KINDS = {SEAT: "seat", CAT_SPOT: "cat", BLOCKED: "blocked"}


def cell_key(cell):
    return f"{cell[0]}-{cell[1]}"


def cell_kind(plan, cell):
    piece = plan.furniture.get(cell)
    return KINDS[piece.kind] if piece else "floor"


def game_data(case, positions):
    """The cast in the open, and the solution encoded so it cannot be read at a glance.

    puzzleId changes with the solution, so a saved game never outlives its puzzle.
    """
    puzzle = case.puzzle
    secret = {
        "solution": {name: cell_key(cell) for name, cell in positions.items()},
        "culprit": culprit(puzzle, positions),
    }
    encoded = json.dumps(secret).encode()
    return {
        "puzzleId": hashlib.sha256(encoded).hexdigest()[:12],
        "title": {"en": TITLE, "sl": SLOVENIAN[TITLE]},
        "cast": [{"name": c.name, "isCat": c.is_cat} for c in puzzle.cast],
        "victim": puzzle.victim,
        "secret": base64.b64encode(encoded).decode(),
    }


def game_script():
    folder = Path(__file__).parent
    return "\n".join((folder / name).read_text(encoding="utf-8") for name in SCRIPTS)
