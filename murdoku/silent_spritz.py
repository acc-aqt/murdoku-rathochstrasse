"""The case of the silent spritz: Franzi and Steffi visit, on the flat as it is really laid out."""

from murdoku.case import BESIDE_RULE, BLOCKED_RULE, CATS_RULE, TERRACE_RULE, Case
from murdoku.clues import (
    alone_in_room,
    beside,
    columns_east_of,
    columns_west_of,
    east_of,
    easternmost,
    in_room,
    in_room_with,
    north_of,
    on,
    on_any,
    people_in_room,
    rows_north_of,
    rows_south_of,
)
from murdoku.grid import TERRACE, TRUE_FLAT
from murdoku.lifeless_cat import HOSTS
from murdoku.petrified_tomcat import CAST as ELEVEN
from murdoku.solver import Character, Clue, Puzzle

PLAN = TRUE_FLAT

SUBTITLE = "The Case of the Silent Spritz"

INTRO = (
    "Franzi and Steffi are visiting, and the first round of Aperol spritz is already on the table. "
    "Then somebody notices that Urška has not said a word for a suspiciously long time: "
    "she is lying motionless. Nobody admits to anything. "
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
    "The culprit is the one character who was alone in a room with Urška.",
)

CAST = ELEVEN + (Character("Franzi", "Fr"), Character("Steffi", "St"))

VICTIM = "Urška"
PEOPLE = tuple(character.name for character in CAST if not character.is_cat)

CLUES = (
    Clue(
        "Alex",
        "Alex was beside the drinks cooler, exactly one column west of Urška.",
        beside(PLAN, "Drinks cooler"),
        columns_west_of("Urška", 1),
    ),
    Clue(
        "Berlioz",
        "Berlioz was on the coat rack or on a sideboard.",
        on_any(PLAN, ("Coat rack", "Sideboard")),
    ),
    Clue(
        "Manouche",
        "Manouche was on the desk or on the standing desk.",
        on_any(PLAN, ("Desk", "Standing desk")),
    ),
    Clue("Mathias", "Mathias was in the kitchen.", in_room_with(PLAN, "Kitchen counter")),
    Clue(
        "Sarah",
        "Sarah was in the bathroom, further east than Mathias.",
        in_room_with(PLAN, "Shower"),
        east_of("Mathias"),
    ),
    Clue(
        "Žana",
        "Žana was in a room with a wardrobe, exactly two rows south of Berlioz.",
        in_room_with(PLAN, "Wardrobe"),
        rows_south_of("Berlioz", 2),
    ),
    Clue(
        "Brin",
        "Brin was alone in his room, with not even a cat, exactly one column east of Ole.",
        alone_in_room(PLAN),
        columns_east_of("Ole", 1),
    ),
    Clue(
        "Ole",
        "Ole was out on the terrace, in the row directly north of Manouche.",
        in_room(PLAN, TERRACE),
        rows_north_of("Manouche", 1),
    ),
    Clue(
        "Mina",
        "Mina was one of exactly five people out on the terrace, further north than Sarah.",
        in_room(PLAN, TERRACE),
        people_in_room(PLAN, TERRACE, 5, PEOPLE),
        north_of("Sarah"),
    ),
    Clue(
        "Simon",
        "Simon was further east than everybody else, and further north than Mathias.",
        easternmost(PLAN),
        north_of("Mathias"),
    ),
    Clue("Franzi", "Franzi was lying on a sun lounger.", on(PLAN, "Sun lounger")),
    Clue(
        "Steffi",
        "Steffi was exactly three rows north and two columns east of Urška.",
        rows_north_of("Urška", 3),
        columns_east_of("Urška", 2),
    ),
)

REVEAL = (
    "Urška was {where}, and the only other one in the room was {culprit}. "
    "But nobody harmed her. The two had made a bet: whoever speaks first mixes the next round of spritz. "
    "Urška lay down, shut her eyes and did not move a muscle, so as not to laugh. "
    "{culprit} cracked first, burst out laughing, and went off to mix the next round. "
    "Alex noticed nothing. He was out at the drinks cooler, looking for the ice."
)

PUZZLE = Puzzle(plan=PLAN, cast=CAST, victim=VICTIM, clues=CLUES)

CASE = Case(
    key="silent-spritz",
    puzzle=PUZZLE,
    subtitle=SUBTITLE,
    intro=INTRO,
    rules=RULES,
    hosts=HOSTS,
    reveal=REVEAL,
)
