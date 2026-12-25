"""The flat as a 9x9 grid. Cells are (row, column), both counted from 1, row 1 in the north."""

from dataclasses import dataclass

SIZE = 9

ROOM_ROWS = (
    "NNNBBBB..",
    "NNNBBBB..",
    "NNNCTTTT.",
    "...CHKKKK",
    "...HHKKKK",
    "WWWHHLLLL",
    "SSSLLLLLL",
    "SSSLLLLL.",
    "...LLLLL.",
)

ROOM_NAMES = {
    "N": "Study",
    "B": "Bedroom",
    "C": "Corridor",
    "T": "Bathroom",
    "K": "Kitchen",
    "H": "Hallway",
    "W": "Guest WC & cloakroom",
    "S": "Office",
    "L": "Living room",
}

SEAT = "seat"
CAT_SPOT = "cat spot"
BLOCKED = "blocked"


@dataclass(frozen=True)
class Furniture:
    name: str
    kind: str


FURNITURE = {
    (1, 3): Furniture("Lego", BLOCKED),
    (2, 1): Furniture("Wardrobe", BLOCKED),
    (2, 3): Furniture("Desk", CAT_SPOT),
    (2, 4): Furniture("Chest of drawers", CAT_SPOT),
    (2, 6): Furniture("Bed", SEAT),
    (2, 7): Furniture("Bed", SEAT),
    (3, 6): Furniture("Toilet", SEAT),
    (3, 8): Furniture("Bath", SEAT),
    (4, 7): Furniture("Kitchen counter", BLOCKED),
    (4, 8): Furniture("Kitchen counter", BLOCKED),
    (4, 9): Furniture("Kitchen counter", BLOCKED),
    (6, 1): Furniture("Toilet", SEAT),
    (6, 5): Furniture("Sideboard", CAT_SPOT),
    (6, 7): Furniture("Dining chair", SEAT),
    (6, 8): Furniture("Dining table", CAT_SPOT),
    (6, 9): Furniture("Dining chair", SEAT),
    (7, 1): Furniture("Wardrobe", BLOCKED),
    (7, 4): Furniture("Fireplace", BLOCKED),
    (7, 9): Furniture("Sideboard", CAT_SPOT),
    (8, 1): Furniture("Standing desk", CAT_SPOT),
    (8, 4): Furniture("TV", BLOCKED),
    (8, 5): Furniture("Coffee table", CAT_SPOT),
    (8, 6): Furniture("Sofa", SEAT),
    (8, 8): Furniture("Bookshelf", CAT_SPOT),
    (9, 4): Furniture("Cat tree", CAT_SPOT),
    (9, 6): Furniture("Sofa", SEAT),
}

# Wall edges that are open: a door or passage between two cells, or the entrance.
DOORS = (
    ((3, 3), (3, 4)),
    ((2, 4), (3, 4)),
    ((3, 4), (3, 5)),
    ((4, 4), (5, 4)),
    ((5, 5), (5, 6)),
    ((6, 3), (6, 4)),
    ((6, 2), (7, 2)),
    ((6, 4), (7, 4)),
    ((6, 5), (7, 5)),
    ((5, 3), (5, 4)),
)

# Outer edges with a window, as (cell, side).
WINDOWS = (
    ((1, 1), "N"), ((1, 2), "N"), ((1, 5), "N"), ((1, 6), "N"),
    ((3, 8), "E"), ((4, 9), "E"), ((5, 9), "E"), ((6, 9), "E"),
    ((8, 2), "S"), ((8, 3), "S"),
    ((9, 4), "S"), ((9, 5), "S"), ((9, 6), "S"), ((9, 7), "S"),
)


def room_at(cell):
    row, col = cell
    if not (1 <= row <= SIZE and 1 <= col <= SIZE):
        return None
    letter = ROOM_ROWS[row - 1][col - 1]
    return None if letter == "." else letter


CELLS = tuple(
    (row, col)
    for row in range(1, SIZE + 1)
    for col in range(1, SIZE + 1)
    if room_at((row, col))
)


def furniture_name(cell):
    piece = FURNITURE.get(cell)
    return piece.name if piece else None


def can_stand(cell, is_cat):
    piece = FURNITURE.get(cell)
    if piece is None or piece.kind == SEAT:
        return True
    return piece.kind == CAT_SPOT and is_cat


def neighbours(cell):
    """Cells sharing an edge with this one inside the same room."""
    row, col = cell
    around = ((row - 1, col), (row + 1, col), (row, col - 1), (row, col + 1))
    return tuple(other for other in around if room_at(other) == room_at(cell))


def rooms_with(name):
    return {room_at(cell) for cell, piece in FURNITURE.items() if piece.name == name}
