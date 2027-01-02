"""The flat as a square plan of rooms, furniture, doors and windows."""

from dataclasses import dataclass, replace
from functools import cached_property

SIDES = {"N": (-1, 0), "S": (1, 0), "W": (0, -1), "E": (0, 1)}

SEAT = "seat"
CAT_SPOT = "cat spot"
BLOCKED = "blocked"


@dataclass(frozen=True)
class Furniture:
    name: str
    kind: str


@dataclass(frozen=True)
class Plan:
    """A board of rooms. Cells are (row, column), both counted from 1, row 1 in the north.

    It is square unless it has more rows than columns: those rows are the ones left empty.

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
        """How many columns the board has, and so how many characters it takes."""
        return len(self.room_rows[0])

    @property
    def rows(self):
        return len(self.room_rows)

    def room_at(self, cell):
        row, col = cell
        if not (1 <= row <= self.rows and 1 <= col <= self.size):
            return None
        letter = self.room_rows[row - 1][col - 1]
        return None if letter == "." else letter

    @cached_property
    def cells(self):
        return tuple(
            (row, col)
            for row in range(1, self.rows + 1)
            for col in range(1, self.size + 1)
            if self.room_at((row, col))
        )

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

# The flat drawn small for the warm-up case: four rooms, and no piece that only a cat can be on.
LITTLE_FLAT = Plan(
    room_rows=(
        "TTTKKK",
        "TTTKKK",
        "HHHKKK",
        "HHLLLL",
        "LLLLLL",
        "LLLLLL",
    ),
    room_names={room: FLAT_ROOM_NAMES[room] for room in "TKHL"},
    furniture={
        (1, 1): Furniture("Bath", SEAT),
        (1, 3): Furniture("Toilet", SEAT),
        (1, 4): Furniture("Kitchen counter", BLOCKED),
        (1, 5): Furniture("Kitchen counter", BLOCKED),
        (1, 6): Furniture("Kitchen counter", BLOCKED),
        (3, 1): Furniture("Wardrobe", BLOCKED),
        (3, 4): Furniture("Dining chair", SEAT),
        (3, 5): Furniture("Dining table", BLOCKED),
        (3, 6): Furniture("Dining chair", SEAT),
        (5, 1): Furniture("Bookshelf", BLOCKED),
        (6, 3): Furniture("Sofa", SEAT),
        (6, 4): Furniture("Sofa", SEAT),
        (6, 6): Furniture("TV", BLOCKED),
    },
    doors=(
        ((2, 2), (3, 2)),
        ((3, 3), (3, 4)),
        ((4, 2), (4, 3)),
        ((3, 4), (4, 4)),
    ),
    windows=(
        ((1, 1), "N"), ((1, 5), "N"),
        ((2, 6), "E"), ((5, 6), "E"),
        ((6, 2), "S"), ((6, 3), "S"), ((6, 4), "S"),
    ),
    room_labels={"T": (2, 1), "K": (2, 4), "H": (3, 2), "L": (4, 3)},
    compass=(5.5, 4.5),
)

TERRACE = "X"

# Cells of the flat's own square that lie outside its walls and are paved: the corner
# north-east of the bedroom, the strip east of the living room and the office balcony.
PAVED_GAPS = ((1, 8), (1, 9), (2, 8), (2, 9), (3, 9), (8, 9), (9, 9), (9, 1), (9, 2), (9, 3))

# In the cells of the flat, before it is moved one row south and one column east.
TERRACE_DOORS = (
    ((1, 5), (0, 5)),
    ((5, 9), (5, 10)),
    ((6, 9), (6, 10)),
    ((9, 5), (10, 5)),
    ((8, 2), (9, 2)),
)

TERRACE_FURNITURE = {
    (0, 3): Furniture("Plant", BLOCKED),
    (0, 8): Furniture("Plant", BLOCKED),
    (4, 10): Furniture("Plant", BLOCKED),
    (8, 10): Furniture("Plant", BLOCKED),
    (10, 6): Furniture("Garden chair", SEAT),
    (10, 7): Furniture("Garden table", CAT_SPOT),
    (10, 8): Furniture("Garden chair", SEAT),
}


# What the barbecue adds to the terrace, in the cells of the flat like the furniture above.
BARBECUE_FURNITURE = {
    (1, 8): Furniture("Sun lounger", SEAT),
    (1, 9): Furniture("Parasol", BLOCKED),
    (1, 10): Furniture("Sun lounger", SEAT),
    (9, 2): Furniture("Drinks cooler", CAT_SPOT),
    (10, 3): Furniture("Grill", BLOCKED),
}


def _moved(cell):
    return cell[0] + 1, cell[1] + 1


def _with_terrace(flat, terrace_furniture):
    """The flat with a terrace along its north, east and south side, as one room.

    The board grows by a row in the north and south and a column in the east and west.
    Nothing is in the west but the two ends of the north and south strips.
    """
    width = flat.size + 2
    rows = [list(TERRACE * width)]
    rows += [list("." + row + TERRACE) for row in flat.room_rows]
    rows += [list(TERRACE * width)]
    for row, col in map(_moved, PAVED_GAPS):
        rows[row - 1][col - 1] = TERRACE
    doors = tuple((_moved(cell), _moved(other)) for cell, other in flat.doors + TERRACE_DOORS)
    opened = {(_moved(cell), _moved(other)) for cell, other in TERRACE_DOORS}
    windows = tuple(
        (cell, side)
        for cell, side in ((_moved(cell), side) for cell, side in flat.windows)
        if (cell, (cell[0] + SIDES[side][0], cell[1] + SIDES[side][1])) not in opened
    )
    furniture = {**flat.furniture, **terrace_furniture}
    return Plan(
        room_rows=tuple("".join(row) for row in rows),
        room_names={**flat.room_names, TERRACE: "Terrace"},
        furniture={_moved(cell): piece for cell, piece in furniture.items()},
        doors=doors,
        windows=windows,
        room_labels={**{room: _moved(cell) for room, cell in flat.room_labels.items()}, TERRACE: (1, 1)},
        compass=(2.5, 5.0),
    )


FLAT_WITH_TERRACE = _with_terrace(FLAT, TERRACE_FURNITURE)
SUMMER_TERRACE = _with_terrace(FLAT, {**TERRACE_FURNITURE, **BARBECUE_FURNITURE})


def _pieces(kind, name, *cells):
    return {cell: Furniture(name, kind) for cell in cells}


# What stands indoors in the flat as it is built, whatever the terrace is laid out for.
TRUE_FLAT_INDOORS = {
    **_pieces(CAT_SPOT, "Desk", (2, 1)),
    **_pieces(BLOCKED, "Wardrobe", (3, 3), (4, 3), (9, 1)),
    **_pieces(CAT_SPOT, "Chest of drawers", (3, 4)),
    **_pieces(SEAT, "Bed", (3, 7), (3, 8)),
    **_pieces(SEAT, "Toilet", (5, 7), (8, 1)),
    **_pieces(SEAT, "Shower", (5, 10)),
    **_pieces(BLOCKED, "Kitchen counter", (6, 8), (6, 9), (6, 10), (6, 11), (6, 12), (7, 11), (7, 12)),
    **_pieces(CAT_SPOT, "Coat rack", (8, 3)),
    **_pieces(CAT_SPOT, "Sideboard", (8, 6), (9, 11)),
    **_pieces(SEAT, "Dining chair", (8, 9), (8, 12), (9, 10)),
    **_pieces(CAT_SPOT, "Dining table", (8, 10), (8, 11)),
    **_pieces(BLOCKED, "Fireplace", (9, 4), (9, 5)),
    **_pieces(BLOCKED, "Glass cabinet", (10, 4)),
    **_pieces(BLOCKED, "TV", (11, 4)),
    **_pieces(CAT_SPOT, "Cat tree", (12, 4)),
    **_pieces(CAT_SPOT, "Coffee table", (11, 7)),
    **_pieces(SEAT, "Sofa", (11, 8), (12, 8), (12, 7)),
    **_pieces(CAT_SPOT, "Bookshelf", (10, 10), (11, 10)),
    **_pieces(CAT_SPOT, "Standing desk", (11, 1)),
}

# The flat as it is built and furnished: twelve columns of flat with the terrace strip east of them,
# and eleven rows of flat between one row of terrace in the north and three in the south. That makes
# fifteen rows for thirteen columns, so two rows stay empty. In the north-east the terrace is a
# path one cell wide that follows the walls; in the south-east it fills the whole corner.
TRUE_FLAT = Plan(
    room_rows=(
        "XXXXXXXXX....",
        "NNNBBBBBX....",
        "NNNBBBBBX....",
        "NNNBBBBBXXX..",
        "NNNCCTTTTTXXX",
        "...CCRRKKKKKX",
        "...HHHHKKKKKX",
        "WWHHHHHLLLLLX",
        "SSSLLLLLLLLXX",
        "SSSLLLLLLLXXX",
        "SSSLLLLLLLXXX",
        "XXXLLLLLLLXXX",
        "XXXXXXXXXXXXX",
        "XXXXXXXXXXXXX",
        "XXXXXXXXXXXXX",
    ),
    room_names={
        **{room: FLAT_ROOM_NAMES[room] for room in "NBCTKHSL"},
        "R": "Storage room",
        "W": "Guest WC",
        TERRACE: "Terrace",
    },
    furniture={
        **TRUE_FLAT_INDOORS,
        **_pieces(SEAT, "Garden chair", (1, 6), (1, 8), (13, 8), (14, 7), (14, 9), (15, 8)),
        **_pieces(CAT_SPOT, "Garden table", (1, 7), (14, 8)),
        **_pieces(SEAT, "Sun lounger", (14, 12), (15, 11)),
        **_pieces(BLOCKED, "Parasol", (14, 10)),
        **_pieces(CAT_SPOT, "Drinks cooler", (13, 5)),
        **_pieces(BLOCKED, "Plant", (7, 13), (12, 1), (15, 1), (15, 13)),
    },
    doors=(
        ((2, 3), (1, 3)),
        ((2, 5), (1, 5)),
        ((5, 3), (5, 4)),
        ((4, 5), (5, 5)),
        ((5, 5), (5, 6)),
        ((6, 5), (7, 5)),
        ((6, 6), (7, 6)),
        ((7, 4), (7, 3)),
        ((7, 7), (7, 8)),
        ((8, 7), (8, 8)),
        ((8, 2), (8, 3)),
        ((8, 3), (9, 3)),
        ((11, 2), (12, 2)),
        ((12, 6), (13, 6)),
    ),
    windows=(
        ((2, 1), "N"), ((2, 2), "N"), ((2, 6), "N"), ((2, 7), "N"),
        ((5, 10), "E"), ((6, 12), "E"), ((7, 12), "E"), ((8, 12), "E"),
        ((11, 1), "S"), ((11, 3), "S"),
        ((12, 5), "S"), ((12, 7), "S"), ((12, 8), "S"), ((12, 9), "S"), ((12, 10), "S"),
    ),
    room_labels={
        "N": (5, 1),
        "B": (2, 4),
        "C": (6, 4),
        "T": (5, 8),
        "R": (6, 6),
        "K": (7, 9),
        "H": (7, 5),
        "W": (8, 2),
        "S": (10, 2),
        "L": (9, 6),
        TERRACE: (1, 1),
    },
    compass=(1.5, 6.0),
)

# The same flat on a coffee afternoon: indoors nothing has moved, and the terrace has the same
# pieces in other places.
TRUE_FLAT_FOR_COFFEE = replace(
    TRUE_FLAT,
    furniture={
        **TRUE_FLAT_INDOORS,
        **_pieces(SEAT, "Garden chair", (1, 2), (1, 4), (13, 5), (14, 4), (14, 6), (15, 5)),
        **_pieces(CAT_SPOT, "Garden table", (1, 3), (14, 5)),
        **_pieces(SEAT, "Sun lounger", (13, 11), (13, 13)),
        **_pieces(BLOCKED, "Parasol", (13, 12)),
        **_pieces(CAT_SPOT, "Drinks cooler", (15, 9)),
        **_pieces(BLOCKED, "Plant", (1, 9), (5, 13), (12, 3), (15, 1)),
    },
)
