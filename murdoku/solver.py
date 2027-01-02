"""Finds every placement of the cast that satisfies the rules and the clues."""

from dataclasses import dataclass
from functools import partial

from murdoku.grid import Plan


@dataclass(frozen=True)
class Character:
    name: str
    initials: str
    is_cat: bool = False


@dataclass(frozen=True)
class CellCondition:
    """Judges the cell of the clue's character alone: holds(cell)."""

    holds: object


EVERYBODY = object()


@dataclass(frozen=True)
class PositionsCondition:
    """Judges where characters are: holds(who, positions), with who the clue's character.

    reads names the other characters it looks up in positions, or is EVERYBODY.
    The solver calls holds once who and all of them are placed.
    """

    reads: tuple
    holds: object


class Clue:
    """A statement about one character, true when all its conditions hold."""

    def __init__(self, who, text, *conditions):
        for condition in conditions:
            if not isinstance(condition, (CellCondition, PositionsCondition)):
                raise TypeError(f"{who}'s clue got {condition!r}, which is not a condition")
        self.who = who
        self.text = text
        self.conditions = conditions


@dataclass(frozen=True)
class Puzzle:
    plan: Plan
    cast: tuple
    victim: str
    clues: tuple


def occupants(plan, positions, room):
    return [name for name, cell in positions.items() if plan.room_at(cell) == room]


def culprit(puzzle, positions):
    """The one character alone in a room with the victim, or None."""
    room = puzzle.plan.room_at(positions[puzzle.victim])
    others = [name for name in occupants(puzzle.plan, positions, room) if name != puzzle.victim]
    return others[0] if len(others) == 1 else None


def _conditions(puzzle, kind):
    """Every condition of that kind, as pairs of the clue's character and the condition."""
    return [
        (clue.who, condition)
        for clue in puzzle.clues
        for condition in clue.conditions
        if isinstance(condition, kind)
    ]


def _domain(puzzle, character):
    cell_tests = [
        condition.holds for who, condition in _conditions(puzzle, CellCondition) if who == character.name
    ]
    return [
        cell
        for cell in puzzle.plan.cells
        if puzzle.plan.can_stand(cell, character.is_cat) and all(test(cell) for test in cell_tests)
    ]


def _checks_after(puzzle, order):
    """For each character in order, the checks that can run once that character is placed."""
    checks = [[] for _ in order]
    for who, condition in _conditions(puzzle, PositionsCondition):
        needed = order if condition.reads is EVERYBODY else (who, *condition.reads)
        last = max(order.index(name) for name in needed)
        checks[last].append(partial(condition.holds, who))
    return checks


def solutions(puzzle, limit=2):
    """Up to limit placements, each a dict of name -> cell."""
    domains = {character.name: _domain(puzzle, character) for character in puzzle.cast}
    order = sorted(domains, key=lambda name: len(domains[name]))
    checks_after = _checks_after(puzzle, order)

    found = []
    positions = {}
    used_rows = set()
    used_cols = set()

    def place(index):
        if len(found) >= limit:
            return
        if index == len(order):
            if culprit(puzzle, positions):
                found.append(dict(positions))
            return
        name = order[index]
        for cell in domains[name]:
            row, col = cell
            if row in used_rows or col in used_cols:
                continue
            positions[name] = cell
            used_rows.add(row)
            used_cols.add(col)
            if all(check(positions) for check in checks_after[index]):
                place(index + 1)
            del positions[name]
            used_rows.discard(row)
            used_cols.discard(col)

    place(0)
    return found


def _place_the_certain(candidates, placed):
    """Puts every character with one cell left on it and clears its row and column for the rest."""
    progress = False
    for name, cells in candidates.items():
        if name in placed or len(cells) != 1:
            continue
        (row, col) = placed[name] = next(iter(cells))
        for other in candidates:
            if other != name:
                candidates[other] = {cell for cell in candidates[other] if cell[0] != row and cell[1] != col}
        progress = True
    return progress


def _keep_to_own_lines(candidates, plan):
    """Keeps a character inside a row or column that nobody else can still be in.

    Rows only count on a square board: where there are more rows than characters, a row may stay empty.
    """
    progress = False
    for row_or_col in (0, 1) if plan.rows == plan.size else (1,):
        for line in range(1, plan.size + 1):
            able = [name for name, cells in candidates.items() if any(cell[row_or_col] == line for cell in cells)]
            if len(able) != 1:
                continue
            inside = {cell for cell in candidates[able[0]] if cell[row_or_col] == line}
            if inside != candidates[able[0]]:
                candidates[able[0]] = inside
                progress = True
    return progress


def placements_without_guessing(puzzle):
    """Who can be placed, and where, by two steps alone, repeated for as long as they give something.

    A character with one cell left goes there, which clears that row and column for the rest.
    A row or column that only one character can still be in keeps that character inside it.
    Only the clues about a character's own cell count; a clue that compares two characters is not used.
    """
    candidates = {character.name: set(_domain(puzzle, character)) for character in puzzle.cast}
    placed = {}
    while _place_the_certain(candidates, placed) or _keep_to_own_lines(candidates, puzzle.plan):
        pass
    return placed
