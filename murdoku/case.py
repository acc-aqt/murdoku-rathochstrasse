"""A case: a puzzle together with the texts that tell its story."""

from dataclasses import dataclass

from murdoku.solver import Puzzle

TITLE = "Murdoku at Rathochstraße"

CATS_RULE = "Cats can be wherever people can, and also on a cat spot (paw mark)."
BLOCKED_RULE = "Nobody can be on a blocked piece (red no-entry mark)."
ELEVEN_RULE = "Place all eleven characters on the plan: exactly one in every row and one in every column."
TERRACE_RULE = "The terrace is one single room, all the way around the flat."
BESIDE_RULE = "\"Beside\" means on a cell sharing an edge with it, in the same room. North is up."


@dataclass(frozen=True)
class Case:
    """reveal may name {where} the victim lay, the {culprit}, the {hosts} and their {hosts_room}.

    verdict is what the solution page shouts, and tag a word beside the case where cases are chosen.
    """

    key: str
    puzzle: Puzzle
    subtitle: str
    intro: str
    rules: tuple
    hosts: tuple
    reveal: str
    verdict: str = "NOT A\nMURDER!"
    tag: str = None
