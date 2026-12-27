"""The case of the petrified tomcat: New Year's Eve, with the terrace around the flat."""

from murdoku.case import BESIDE_RULE, BLOCKED_RULE, CATS_RULE, Case
from murdoku.clues import (
    alone_in_room,
    beside,
    east_of,
    every,
    in_room,
    in_room_with,
    north_of,
    on,
    on_any,
    outside_room,
    south_of,
    westernmost,
)
from murdoku.grid import FLAT_WITH_TERRACE, TERRACE
from murdoku.lifeless_cat import CAST as HOUSEWARMING_CAST
from murdoku.lifeless_cat import HOSTS
from murdoku.solver import Character, Clue, Puzzle

PLAN = FLAT_WITH_TERRACE

SUBTITLE = "The Case of the Petrified Tomcat"

INTRO = (
    "It is New Year's Eve. At the stroke of midnight the fireworks go off, half the party is "
    "out on the terrace, and Berlioz is found lying stiff as a board. Nobody admits to anything. "
    "Work out where everyone was at that moment, and who was alone in a room with him."
)

RULES = (
    "Place all eleven characters on the plan: exactly one in every row and one in every column.",
    "People stand on empty floor or sit on a seat (sofa, bed, dining chair, garden chair, toilet, bath).",
    CATS_RULE,
    BLOCKED_RULE,
    BESIDE_RULE,
    "The terrace is one single room, all the way around the flat.",
    "The culprit is the one character who was alone in a room with Berlioz.",
)

CAST = HOUSEWARMING_CAST + (Character("Mina", "Mi"), Character("Simon", "Si"))

VICTIM = "Berlioz"

CLUES = (
    Clue(
        "Alex",
        "Alex was out on the terrace, further east than Urška.",
        cell_ok=in_room(PLAN, TERRACE),
        check=east_of("Alex", "Urška"),
        needs=("Urška",),
    ),
    Clue("Urška", "Urška was out on the terrace.", cell_ok=in_room(PLAN, TERRACE)),
    Clue(
        "Manouche",
        "Manouche was on the cat tree or on a sideboard.",
        cell_ok=on_any(PLAN, ("Cat tree", "Sideboard")),
    ),
    Clue(
        "Mathias",
        "Mathias was in the room with the bed, further east than Mina.",
        cell_ok=in_room_with(PLAN, "Bed"),
        check=east_of("Mathias", "Mina"),
        needs=("Mina",),
    ),
    Clue("Sarah", "Sarah was sitting on a garden chair.", cell_ok=on(PLAN, "Garden chair")),
    Clue(
        "Žana",
        "Žana was beside a wardrobe, further north than Ole.",
        cell_ok=beside(PLAN, "Wardrobe"),
        check=north_of("Žana", "Ole"),
        needs=("Ole",),
    ),
    Clue("Brin", "Brin was further west than everybody else.", cell_ok=westernmost()),
    Clue(
        "Ole",
        "Ole was sitting on a toilet, further south than Mina.",
        cell_ok=on(PLAN, "Toilet"),
        check=south_of("Ole", "Mina"),
        needs=("Mina",),
    ),
    Clue(
        "Mina",
        "Mina was not on the terrace but alone in her room, further east than Berlioz.",
        cell_ok=outside_room(PLAN, TERRACE),
        check=every(alone_in_room(PLAN, "Mina"), east_of("Mina", "Berlioz")),
    ),
    Clue("Simon", "Simon was beside the bookshelf.", cell_ok=beside(PLAN, "Bookshelf")),
)

REVEAL = (
    "Berlioz was {where}, and the only other one in the room was {culprit}. "
    "But nobody harmed him. At the stroke of midnight {culprit} popped the champagne cork just "
    "a few steps from him, and Berlioz, scared stiff, played dead until the last rocket had fizzled out. "
    "Then he got up, yawned, and walked off as if nothing had happened. "
    "{hosts} were out on the terrace the whole time, kissing the new year in and noticing nothing."
)

PUZZLE = Puzzle(plan=PLAN, cast=CAST, victim=VICTIM, clues=CLUES)

CASE = Case(
    key="petrified-tomcat",
    puzzle=PUZZLE,
    subtitle=SUBTITLE,
    intro=INTRO,
    rules=RULES,
    hosts=HOSTS,
    reveal=REVEAL,
)
