"""Finds every placement of the cast that satisfies the rules and the clues."""

from dataclasses import dataclass

from murdoku.grid import Plan


@dataclass(frozen=True)
class Character:
    name: str
    initials: str
    is_cat: bool = False


@dataclass(frozen=True)
class Clue:
    """A statement about one character.

    cell_ok judges that character's cell alone. check judges the positions of
    the characters in needs, or of everybody when needs is None.
    """

    who: str
    text: str
    cell_ok: object = None
    check: object = None
    needs: tuple = None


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


def _domain(puzzle, character):
    cell_tests = [
        clue.cell_ok
        for clue in puzzle.clues
        if clue.who == character.name and clue.cell_ok
    ]
    return [
        cell
        for cell in puzzle.plan.cells
        if puzzle.plan.can_stand(cell, character.is_cat) and all(test(cell) for test in cell_tests)
    ]


def solutions(puzzle, limit=2):
    """Up to limit placements, each a dict of name -> cell."""
    domains = {character.name: _domain(puzzle, character) for character in puzzle.cast}
    order = sorted(domains, key=lambda name: len(domains[name]))
    everybody = set(order)

    checks_after = [[] for _ in order]
    for clue in puzzle.clues:
        if clue.check is None:
            continue
        needed = everybody if clue.needs is None else set(clue.needs) | {clue.who}
        last = max(order.index(name) for name in needed)
        checks_after[last].append(clue.check)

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
