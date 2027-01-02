"""What the page needs to be playable: the board data and the scripts."""

import base64
import hashlib
import json
from pathlib import Path

from murdoku.case import TITLE
from murdoku.grid import BLOCKED, CAT_SPOT, SEAT
from murdoku.languages import in_every_language, messages_in_every_language
from murdoku.solver import culprit

SCRIPTS = ("game_logic.js", "game_ui.js")
KINDS = {SEAT: "seat", CAT_SPOT: "cat", BLOCKED: "blocked"}


def cell_key(cell):
    return f"{cell[0]}-{cell[1]}"


def cell_kind(plan, cell):
    piece = plan.furniture.get(cell)
    return KINDS[piece.kind] if piece else "floor"


def game_data(case, positions):
    """One case's cast in the open, and its solution encoded so it cannot be read at a glance.

    puzzleId changes with the solution, so a saved game never outlives its puzzle.
    """
    puzzle = case.puzzle
    secret = {
        "solution": {name: cell_key(cell) for name, cell in positions.items()},
        "culprit": culprit(puzzle, positions),
    }
    encoded = json.dumps(secret).encode()
    return {
        "key": case.key,
        "puzzleId": hashlib.sha256(encoded).hexdigest()[:12],
        "cast": [{"name": c.name, "isCat": c.is_cat} for c in puzzle.cast],
        "victim": puzzle.victim,
        "secret": base64.b64encode(encoded).decode(),
    }


def page_data(solved):
    """Everything the scripts read: the title, the messages and, for each (case, positions), that case's game data."""
    return {
        "title": in_every_language(TITLE),
        "messages": messages_in_every_language(),
        "cases": [game_data(case, positions) for case, positions in solved],
    }


def game_script():
    folder = Path(__file__).parent
    return "\n".join((folder / name).read_text(encoding="utf-8") for name in SCRIPTS)
