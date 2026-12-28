"""The case of the vanished sausage: the warm-up, six characters on a small plan of the flat."""

from murdoku.case import BESIDE_RULE, BLOCKED_RULE, Case
from murdoku.clues import beside, in_room, on
from murdoku.grid import LITTLE_FLAT
from murdoku.lifeless_cat import HOSTS
from murdoku.solver import Character, Clue, Puzzle

PLAN = LITTLE_FLAT

SUBTITLE = "The Case of the Vanished Sausage"

INTRO = (
    "Berlioz was saving a sausage for after his nap. Now his bowl is empty, "
    "and Berlioz is still snoring. Nobody admits to anything. "
    "Work out where everyone was, and who was alone in a room with him."
)

RULES = (
    "Place all six characters on the plan: exactly one in every row and one in every column.",
    "Everyone stands on empty floor or sits on a seat (sofa, dining chair, toilet, bath).",
    BLOCKED_RULE,
    BESIDE_RULE,
    "The culprit is the one character who was alone in a room with Berlioz.",
)

CAST = (
    Character("Žana", "Ža"),
    Character("Brin", "Br"),
    Character("Berlioz", "Be", is_cat=True),
    Character("Manouche", "Mn", is_cat=True),
    Character("Alex", "Al"),
    Character("Urška", "Ur"),
)

VICTIM = "Berlioz"

CLUES = (
    Clue("Žana", "Žana was sitting on a dining chair.", cell_ok=on(PLAN, "Dining chair")),
    Clue("Brin", "Brin was beside the kitchen counter.", cell_ok=beside(PLAN, "Kitchen counter")),
    Clue("Berlioz", "Berlioz was napping on the sofa.", cell_ok=on(PLAN, "Sofa")),
    Clue("Manouche", "Manouche was beside the bookshelf.", cell_ok=beside(PLAN, "Bookshelf")),
    Clue("Alex", "Alex was sitting on the toilet.", cell_ok=on(PLAN, "Toilet")),
    Clue("Urška", "Urška was in the hallway.", cell_ok=in_room(PLAN, "H")),
)

REVEAL = (
    "Berlioz was {where}, and the only other one in the room was {culprit}. "
    "But {culprit} never touched the sausage. Berlioz ate it himself, just before his nap, "
    "and slept so well that he forgot all about it. When he woke up, he looked into the empty bowl "
    "and glared at everybody. Žana and Brin had it worked out long before the grown-ups."
)

PUZZLE = Puzzle(plan=PLAN, cast=CAST, victim=VICTIM, clues=CLUES)

CASE = Case(
    key="vanished-sausage",
    puzzle=PUZZLE,
    subtitle=SUBTITLE,
    intro=INTRO,
    rules=RULES,
    hosts=HOSTS,
    reveal=REVEAL,
    verdict="NOT A\nTHEFT!",
    tag="Warm-up",
)
