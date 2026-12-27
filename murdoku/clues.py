"""Conditions a clue can be made of.

Cell conditions judge one cell of a plan. Position conditions judge a dict of name -> cell.
"""


def in_room_with(plan, name):
    rooms = plan.rooms_with(name)
    return lambda cell: plan.room_at(cell) in rooms


def on(plan, name):
    return lambda cell: plan.furniture_name(cell) == name


def beside(plan, name):
    """On a cell sharing an edge with the furniture, inside the same room."""
    return lambda cell: any(plan.furniture_name(other) == name for other in plan.neighbours(cell))


def north_of(who, other):
    return lambda positions: positions[who][0] < positions[other][0]


def south_of(who, other):
    return lambda positions: positions[who][0] > positions[other][0]


def shares_room_with_any(plan, who, others):
    def check(positions):
        room = plan.room_at(positions[who])
        return any(plan.room_at(positions[other]) == room for other in others)

    return check
