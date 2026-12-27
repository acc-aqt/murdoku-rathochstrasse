"""The flat as a square plan of rooms, furniture, doors and windows."""

from dataclasses import dataclass
from functools import cached_property

SEAT = "seat"
CAT_SPOT = "cat spot"
BLOCKED = "blocked"


@dataclass(frozen=True)
class Furniture:
    name: str
    kind: str


@dataclass(frozen=True)
class Plan:
    """A square board of rooms. Cells are (row, column), both counted from 1, row 1 in the north.

    room_labels says in which cell each room's name is written, and compass where the
    north arrow sits, in cell widths from the top left corner. Both only matter to the drawing.
    """

    room_rows: tuple
    room_names: dict
    furniture: dict
    doors: tuple
    windows: tuple
    room_labels: dict
    compass: tuple

    @property
    def size(self):
        return len(self.room_rows)

    def room_at(self, cell):
        row, col = cell
        if not (1 <= row <= self.size and 1 <= col <= self.size):
            return None
        letter = self.room_rows[row - 1][col - 1]
        return None if letter == "." else letter

    @cached_property
    def cells(self):
        span = range(1, self.size + 1)
        return tuple((row, col) for row in span for col in span if self.room_at((row, col)))

    def furniture_name(self, cell):
        piece = self.furniture.get(cell)
        return piece.name if piece else None

    def can_stand(self, cell, is_cat):
        piece = self.furniture.get(cell)
        if piece is None or piece.kind == SEAT:
            return True
        return piece.kind == CAT_SPOT and is_cat

    def neighbours(self, cell):
        """Cells sharing an edge with this one inside the same room."""
        row, col = cell
        around = ((row - 1, col), (row + 1, col), (row, col - 1), (row, col + 1))
        return tuple(other for other in around if self.room_at(other) == self.room_at(cell))

    def rooms_with(self, name):
        return {self.room_at(cell) for cell, piece in self.furniture.items() if piece.name == name}


FLAT_ROOM_ROWS = (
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

FLAT_ROOM_NAMES = {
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

FLAT_FURNITURE = {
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
FLAT_DOORS = (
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
FLAT_WINDOWS = (
    ((1, 1), "N"), ((1, 2), "N"), ((1, 5), "N"), ((1, 6), "N"),
    ((3, 8), "E"), ((4, 9), "E"), ((5, 9), "E"), ((6, 9), "E"),
    ((8, 2), "S"), ((8, 3), "S"),
    ((9, 4), "S"), ((9, 5), "S"), ((9, 6), "S"), ((9, 7), "S"),
)

FLAT_ROOM_LABELS = {
    "N": (3, 1),
    "B": (1, 4),
    "C": (3, 4),
    "T": (3, 5),
    "K": (5, 6),
    "H": (5, 4),
    "W": (6, 2),
    "S": (7, 2),
    "L": (7, 5),
}

FLAT = Plan(
    room_rows=FLAT_ROOM_ROWS,
    room_names=FLAT_ROOM_NAMES,
    furniture=FLAT_FURNITURE,
    doors=FLAT_DOORS,
    windows=FLAT_WINDOWS,
    room_labels=FLAT_ROOM_LABELS,
    compass=(8.25, 0.85),
)
