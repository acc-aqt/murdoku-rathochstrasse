"""A case: a puzzle together with the texts that tell its story."""

from dataclasses import dataclass

from murdoku.solver import Puzzle

TITLE = "Murdoku at Rathochstraße"

CATS_RULE = "Cats can be wherever people can, and also on a cat spot (paw mark)."
BLOCKED_RULE = "Nobody can be on a blocked piece (red no-entry mark)."
BESIDE_RULE = "\"Beside\" means on a cell sharing an edge with it, in the same room. North is up."


@dataclass(frozen=True)
class Case:
    """reveal may name {where} the victim lay, the {culprit}, the {hosts} and their {hosts_room}."""

    key: str
    puzzle: Puzzle
    subtitle: str
    intro: str
    rules: tuple
    hosts: tuple
    reveal: str
