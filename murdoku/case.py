"""A case: a puzzle together with the texts that tell its story."""

from dataclasses import dataclass

from murdoku.solver import Puzzle

TITLE = "Murdoku at Rathochstraße"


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
