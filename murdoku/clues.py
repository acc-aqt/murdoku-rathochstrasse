"""Conditions a clue can be made of.

Cell conditions judge one cell. Position conditions judge a dict of name -> cell.
"""

from murdoku.grid import furniture_name, neighbours, room_at, rooms_with


def in_room_with(name):
    rooms = rooms_with(name)
    return lambda cell: room_at(cell) in rooms


def on(name):
    return lambda cell: furniture_name(cell) == name


def beside(name):
    """On a cell sharing an edge with the furniture, inside the same room."""
    return lambda cell: any(furniture_name(other) == name for other in neighbours(cell))


def north_of(who, other):
    return lambda positions: positions[who][0] < positions[other][0]


def south_of(who, other):
    return lambda positions: positions[who][0] > positions[other][0]


def shares_room_with_any(who, others):
    def check(positions):
        room = room_at(positions[who])
        return any(room_at(positions[other]) == room for other in others)

    return check
