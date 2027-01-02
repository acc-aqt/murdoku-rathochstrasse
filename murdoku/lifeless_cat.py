"""The case of the lifeless cat: cast, clues and the texts on the page."""

from murdoku.case import BESIDE_RULE, BLOCKED_RULE, CATS_RULE, Case
from murdoku.clues import beside, in_room_with, north_of, on, shares_room_with_any, south_of
from murdoku.grid import FLAT
from murdoku.solver import Character, Clue, Puzzle

SUBTITLE = "The Case of the Lifeless Cat"

INTRO = (
    "The housewarming is in full swing when a scream cuts through the music: "
    "Manouche is lying motionless, and nobody admits to anything. "
    "Work out where everyone was at that moment, and who was alone in a room with her."
)

RULES = (
    "Place all nine characters on the plan: exactly one in every row and one in every column.",
    "People stand on empty floor or sit on a seat (sofa, bed, dining chair, toilet, bath).",
    CATS_RULE,
    BLOCKED_RULE,
    BESIDE_RULE,
    "The culprit is the one character who was alone in a room with Manouche.",
)

CAST = (
    Character("Alex", "Al"),
    Character("Urška", "Ur"),
    Character("Berlioz", "Be", is_cat=True),
    Character("Manouche", "Mn", is_cat=True),
    Character("Mathias", "Mt"),
    Character("Sarah", "Sa"),
    Character("Žana", "Ža"),
    Character("Brin", "Br"),
    Character("Ole", "Ol"),
)

VICTIM = "Manouche"
HOSTS = ("Alex", "Urška")
CATS = tuple(character.name for character in CAST if character.is_cat)

CLUES = (
    Clue(
        "Alex",
        "Alex was in a room with a sideboard, further north than Urška.",
        in_room_with(FLAT, "Sideboard"),
        north_of("Urška"),
    ),
    Clue(
        "Urška",
        "Urška was in a room with a sideboard.",
        in_room_with(FLAT, "Sideboard"),
    ),
    Clue(
        "Berlioz",
        "Berlioz was beside the bookshelf, further south than Brin.",
        beside(FLAT, "Bookshelf"),
        south_of("Brin"),
    ),
    Clue(
        "Mathias",
        "Mathias was in the room with the Lego.",
        in_room_with(FLAT, "Lego"),
    ),
    Clue("Sarah", "Sarah was sitting on a dining chair.", on(FLAT, "Dining chair")),
    Clue("Žana", "Žana was beside a wardrobe.", beside(FLAT, "Wardrobe")),
    Clue(
        "Brin",
        "Brin was in a room with a cat.",
        shares_room_with_any(FLAT, CATS),
    ),
    Clue("Ole", "Ole was sitting on a toilet.", on(FLAT, "Toilet")),
)

REVEAL = (
    "Manouche was {where}, and the only other one in the room was {culprit}. "
    "But nobody was murdered. {culprit} had been slipping her smoked salmon, slice after "
    "slice, to keep her paws off the Lego, until the entire plate was gone. "
    "Manouche is not dead. She is in a food coma, and an hour later she woke up and asked for more. "
    "{hosts} were in the {hosts_room} the whole time. Giggling around, noticing nothing."
)

PUZZLE = Puzzle(plan=FLAT, cast=CAST, victim=VICTIM, clues=CLUES)

CASE = Case(
    key="lifeless-cat",
    puzzle=PUZZLE,
    subtitle=SUBTITLE,
    intro=INTRO,
    rules=RULES,
    hosts=HOSTS,
    reveal=REVEAL,
)
