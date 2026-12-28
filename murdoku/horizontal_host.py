"""The case of the horizontal host: a summer barbecue, with the terrace laid out for it."""

from murdoku.case import BESIDE_RULE, BLOCKED_RULE, CATS_RULE, ELEVEN_RULE, TERRACE_RULE, Case
from murdoku.clues import (
    alone_in_room,
    beside,
    columns_east_of,
    diagonal_to,
    every,
    in_room,
    in_room_with,
    north_of,
    on,
    people_in_room,
    rows_south_of,
)
from murdoku.grid import SUMMER_TERRACE, TERRACE
from murdoku.lifeless_cat import HOSTS
from murdoku.petrified_tomcat import CAST
from murdoku.solver import Clue, Puzzle

PLAN = SUMMER_TERRACE

SUBTITLE = "The Case of the Horizontal Host"

INTRO = (
    "It is the hottest Saturday of the summer and the barbecue is in full swing. "
    "The grill is smoking, the drinks are on ice, and Alex is found lying motionless. "
    "Nobody admits to anything. "
    "Work out where everyone was at that moment, and who was alone in a room with him."
)

RULES = (
    ELEVEN_RULE,
    "People stand on empty floor or sit on a seat "
    "(sofa, bed, dining chair, garden chair, sun lounger, toilet, bath).",
    CATS_RULE,
    BLOCKED_RULE,
    BESIDE_RULE,
    "\"Diagonally next to\" means on a cell touching it at a corner, even through a wall.",
    "\"People\" never includes the cats.",
    TERRACE_RULE,
    "The culprit is the one character who was alone in a room with Alex.",
)

VICTIM = "Alex"
PEOPLE = tuple(character.name for character in CAST if not character.is_cat)

CLUES = (
    Clue(
        "Urška",
        "Urška was in the kitchen, exactly three columns west of Sarah.",
        cell_ok=in_room_with(PLAN, "Kitchen counter"),
        check=columns_east_of("Sarah", "Urška", 3),
        needs=("Sarah",),
    ),
    Clue(
        "Berlioz",
        "Berlioz was out on the terrace, exactly two columns west of Mathias.",
        cell_ok=in_room(PLAN, TERRACE),
        check=columns_east_of("Mathias", "Berlioz", 2),
        needs=("Mathias",),
    ),
    Clue(
        "Manouche",
        "Manouche was diagonally next to Sarah.",
        check=diagonal_to("Manouche", "Sarah"),
        needs=("Sarah",),
    ),
    Clue("Mathias", "Mathias was beside the grill.", cell_ok=beside(PLAN, "Grill")),
    Clue("Sarah", "Sarah was lying on a sun lounger.", cell_ok=on(PLAN, "Sun lounger")),
    Clue(
        "Žana",
        "Žana was alone in her room, with not even a cat, in the row directly south of Urška.",
        check=every(alone_in_room(PLAN, "Žana"), rows_south_of("Žana", "Urška", 1)),
    ),
    Clue(
        "Brin",
        "Brin was one of exactly three people out on the terrace.",
        cell_ok=in_room(PLAN, TERRACE),
        check=people_in_room(PLAN, TERRACE, 3, PEOPLE),
    ),
    Clue(
        "Ole",
        "Ole was in a room with a wardrobe, further north than Mina.",
        cell_ok=in_room_with(PLAN, "Wardrobe"),
        check=north_of("Ole", "Mina"),
        needs=("Mina",),
    ),
    Clue(
        "Mina",
        "Mina was exactly two columns east of Ole.",
        check=columns_east_of("Mina", "Ole", 2),
        needs=("Ole",),
    ),
    Clue(
        "Simon",
        "Simon was exactly two columns east of Alex.",
        check=columns_east_of("Simon", "Alex", 2),
        needs=("Alex",),
    ),
)

REVEAL = (
    "Alex was {where}, and the only other one in the room was {culprit}. "
    "But nobody laid a finger on him. {culprit} had cornered him with the holiday photos, "
    "all four hundred of them, one by one, and somewhere around the third sunset Alex fell asleep "
    "mid-sentence in the afternoon heat. He woke up the moment the sausages were done. "
    "Urška saw it all from the kitchen and, for once, noticed everything. She let him sleep."
)

PUZZLE = Puzzle(plan=PLAN, cast=CAST, victim=VICTIM, clues=CLUES)

CASE = Case(
    key="horizontal-host",
    puzzle=PUZZLE,
    subtitle=SUBTITLE,
    intro=INTRO,
    rules=RULES,
    hosts=HOSTS,
    reveal=REVEAL,
)
