"""The case of the false coffee: Caro visits for coffee, on the true flat with the terrace laid for it."""

from murdoku.case import BESIDE_RULE, BLOCKED_RULE, CATS_RULE, TERRACE_RULE, Case
from murdoku.clues import (
    alone_in_room,
    beside,
    columns_east_of,
    columns_west_of,
    not_in_room_with,
    on,
    on_any,
    rows_north_of,
    rows_south_of,
)
from murdoku.grid import TRUE_FLAT_FOR_COFFEE
from murdoku.lifeless_cat import HOSTS
from murdoku.silent_spritz import CAST as SPRITZ_CAST
from murdoku.solver import Character, Clue, Puzzle

PLAN = TRUE_FLAT_FOR_COFFEE

SUBTITLE = "The Case of the False Coffee"

INTRO = (
    "It is coffee and cake at Rathochstraße, and the espresso machine has been hissing all afternoon. "
    "Caro, who never says no to a coffee, has only just emptied her cup when she is found lying motionless. "
    "Nobody admits to anything. "
    "Work out where everyone was at that moment, and who was alone in a room with her."
)

RULES = (
    "Place all thirteen characters on the plan: exactly one in every column and at most one in every row. "
    "Two rows stay empty.",
    "People stand on empty floor or sit on a seat "
    "(sofa, bed, dining chair, garden chair, sun lounger, toilet, shower).",
    CATS_RULE,
    BLOCKED_RULE,
    BESIDE_RULE,
    "\"People\" never includes the cats.",
    TERRACE_RULE,
    "The culprit is the one character who was alone in a room with Caro.",
)

CAST = tuple(character for character in SPRITZ_CAST if character.name != "Simon") + (Character("Caro", "Ca"),)

VICTIM = "Caro"

CLUES = (
    Clue(
        "Alex",
        "Alex was beside the fireplace, exactly three rows north of Caro.",
        beside(PLAN, "Fireplace"),
        rows_north_of("Caro", 3),
    ),
    Clue("Urška", "Urška was in the row directly south of Steffi.", rows_south_of("Steffi", 1)),
    Clue("Berlioz", "Berlioz was on a garden table.", on(PLAN, "Garden table")),
    Clue(
        "Manouche",
        "Manouche was on the desk or on the standing desk.",
        on_any(PLAN, ("Desk", "Standing desk")),
    ),
    Clue(
        "Mathias",
        "Mathias was sitting on a toilet, exactly one column west of Caro.",
        on(PLAN, "Toilet"),
        columns_west_of("Caro", 1),
    ),
    Clue(
        "Sarah",
        "Sarah was in the row directly north of Mathias, exactly two columns west of him.",
        rows_north_of("Mathias", 1),
        columns_west_of("Mathias", 2),
    ),
    Clue("Žana", "Žana was not in a room with Ole.", not_in_room_with(PLAN, "Ole")),
    Clue(
        "Brin",
        "Brin was alone in his room, with not even a cat, in the row directly south of Alex.",
        alone_in_room(PLAN),
        rows_south_of("Alex", 1),
    ),
    Clue("Ole", "Ole was exactly two rows south of Franzi.", rows_south_of("Franzi", 2)),
    Clue("Mina", "Mina was in the row directly south of Franzi.", rows_south_of("Franzi", 1)),
    Clue("Franzi", "Franzi was beside the parasol.", beside(PLAN, "Parasol")),
    Clue("Steffi", "Steffi was exactly three columns east of Urška.", columns_east_of("Urška", 3)),
)

REVEAL = (
    "Caro was {where}, and the only other one in the room was {culprit}. "
    "But nobody harmed her. {culprit} had pulled her a double espresso at the portafilter machine "
    "and reached for the wrong tin: decaf. Caro, who runs on coffee, drank it, waited for a kick "
    "that never came, and dozed off in the middle of a sentence. "
    "An hour later she woke up and asked for a real one. "
    "Urška had seen the tin from the kitchen and, for once, said nothing."
)

PUZZLE = Puzzle(plan=PLAN, cast=CAST, victim=VICTIM, clues=CLUES)

CASE = Case(
    key="false-coffee",
    puzzle=PUZZLE,
    subtitle=SUBTITLE,
    intro=INTRO,
    rules=RULES,
    hosts=HOSTS,
    reveal=REVEAL,
)
