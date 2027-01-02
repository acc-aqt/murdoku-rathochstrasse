"""Conditions a clue can be made of.

A cell condition judges the cell of the clue's character. A positions condition judges that
character against the others it names, so the solver knows when it can run.
"""

from murdoku.solver import EVERYBODY, CellCondition, PositionsCondition


def in_room_with(plan, name):
    rooms = plan.rooms_with(name)
    return CellCondition(lambda cell: plan.room_at(cell) in rooms)


def on(plan, name):
    return CellCondition(lambda cell: plan.furniture_name(cell) == name)


def beside(plan, name):
    """On a cell sharing an edge with the furniture, inside the same room."""
    return CellCondition(lambda cell: any(plan.furniture_name(other) == name for other in plan.neighbours(cell)))


def in_room(plan, room):
    return CellCondition(lambda cell: plan.room_at(cell) == room)


def outside_room(plan, room):
    return CellCondition(lambda cell: plan.room_at(cell) != room)


def on_any(plan, names):
    return CellCondition(lambda cell: plan.furniture_name(cell) in names)


def westernmost():
    """Further west than everybody else: with one character in every column, that is column 1."""
    return CellCondition(lambda cell: cell[1] == 1)


def easternmost(plan):
    """Further east than everybody else: with one character in every column, that is the last column."""
    return CellCondition(lambda cell: cell[1] == plan.size)


def _compares(other, holds):
    """holds(own, theirs) judges the cell of the clue's character against the other's."""
    return PositionsCondition((other,), lambda who, positions: holds(positions[who], positions[other]))


def north_of(other):
    return _compares(other, lambda own, theirs: own[0] < theirs[0])


def south_of(other):
    return _compares(other, lambda own, theirs: own[0] > theirs[0])


def east_of(other):
    return _compares(other, lambda own, theirs: own[1] > theirs[1])


def rows_north_of(other, count):
    return _compares(other, lambda own, theirs: theirs[0] - own[0] == count)


def rows_south_of(other, count):
    return _compares(other, lambda own, theirs: own[0] - theirs[0] == count)


def columns_east_of(other, count):
    return _compares(other, lambda own, theirs: own[1] - theirs[1] == count)


def columns_west_of(other, count):
    return _compares(other, lambda own, theirs: theirs[1] - own[1] == count)


def diagonal_to(other):
    """On a cell touching the other's cell at a corner, whatever walls lie between."""
    return _compares(other, lambda own, theirs: abs(own[0] - theirs[0]) == 1 and abs(own[1] - theirs[1]) == 1)


def shares_room_with_any(plan, others):
    def holds(who, positions):
        room = plan.room_at(positions[who])
        return any(plan.room_at(positions[other]) == room for other in others)

    return PositionsCondition(tuple(others), holds)


def not_in_room_with(plan, other):
    return _compares(other, lambda own, theirs: plan.room_at(own) != plan.room_at(theirs))


def alone_in_room(plan):
    def holds(who, positions):
        room = plan.room_at(positions[who])
        return all(plan.room_at(cell) != room for name, cell in positions.items() if name != who)

    return PositionsCondition(EVERYBODY, holds)


def people_in_room(plan, room, count, people):
    """Exactly count of the people are in the room. The caller leaves the cats out of people."""

    def holds(who, positions):
        return sum(plan.room_at(positions[name]) == room for name in people) == count

    return PositionsCondition(tuple(people), holds)
