import unittest
from dataclasses import replace

from murdoku import lifeless_cat
from murdoku.cases import CASES
from murdoku.solver import culprit, occupants, solutions


def solved(case):
    return solutions(case.puzzle, limit=2)


class PlanTest(unittest.TestCase):
    def test_furniture_stands_inside_the_plan(self):
        for case in CASES:
            plan = case.puzzle.plan
            for cell in plan.furniture:
                self.assertIsNotNone(plan.room_at(cell), (case.key, cell))

    def test_every_row_and_column_has_room_for_a_person(self):
        for case in CASES:
            plan = case.puzzle.plan
            free = [cell for cell in plan.cells if plan.can_stand(cell, is_cat=False)]
            span = set(range(1, plan.size + 1))
            self.assertEqual({row for row, _ in free}, span, case.key)
            self.assertEqual({col for _, col in free}, span, case.key)

    def test_the_board_has_a_row_and_a_column_for_each_character(self):
        for case in CASES:
            self.assertEqual(case.puzzle.plan.size, len(case.puzzle.cast), case.key)


class EveryCaseTest(unittest.TestCase):
    def test_has_exactly_one_solution(self):
        for case in CASES:
            self.assertEqual(len(solved(case)), 1, case.key)

    def test_solution_follows_the_placement_rules(self):
        for case in CASES:
            plan = case.puzzle.plan
            positions = solved(case)[0]
            self.assertEqual(len({row for row, _ in positions.values()}), plan.size, case.key)
            self.assertEqual(len({col for _, col in positions.values()}), plan.size, case.key)
            for character in case.puzzle.cast:
                self.assertTrue(plan.can_stand(positions[character.name], character.is_cat))

    def test_one_guest_was_alone_with_the_victim(self):
        for case in CASES:
            guilty = culprit(case.puzzle, solved(case)[0])
            self.assertIsNotNone(guilty, case.key)
            self.assertNotIn(guilty, case.hosts, case.key)

    def test_every_character_but_the_victim_has_one_clue(self):
        for case in CASES:
            puzzle = case.puzzle
            clued = sorted(clue.who for clue in puzzle.clues)
            expected = sorted(c.name for c in puzzle.cast if c.name != puzzle.victim)
            self.assertEqual(clued, expected, case.key)

    def test_every_clue_is_needed(self):
        for case in CASES:
            puzzle = case.puzzle
            for clue in puzzle.clues:
                rest = tuple(other for other in puzzle.clues if other is not clue)
                looser = solutions(replace(puzzle, clues=rest), limit=2)
                self.assertEqual(len(looser), 2, clue.text)


class LifelessCatTest(unittest.TestCase):
    def test_the_hosts_have_a_room_to_themselves(self):
        case = lifeless_cat.CASE
        plan = case.puzzle.plan
        positions = solved(case)[0]
        rooms = {plan.room_at(positions[host]) for host in case.hosts}
        self.assertEqual(len(rooms), 1)
        self.assertEqual(sorted(occupants(plan, positions, rooms.pop())), sorted(case.hosts))

    def test_the_two_given_clues_are_word_for_word(self):
        texts = {clue.text for clue in lifeless_cat.CASE.puzzle.clues}
        self.assertIn("Mathias was in the room with the Lego.", texts)
        self.assertIn("Brin was in a room with a cat.", texts)


if __name__ == "__main__":
    unittest.main()
