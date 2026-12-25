import unittest

from murdoku.grid import CELLS, FURNITURE, SIZE, can_stand, room_at
from murdoku.puzzle import CAST, CLUES, HOSTS, PUZZLE, VICTIM
from murdoku.solver import culprit, occupants, solutions


class GridTest(unittest.TestCase):
    def test_furniture_stands_inside_the_flat(self):
        for cell in FURNITURE:
            self.assertIsNotNone(room_at(cell), cell)

    def test_every_row_and_column_has_room_for_a_person(self):
        free = [cell for cell in CELLS if can_stand(cell, is_cat=False)]
        self.assertEqual({row for row, _ in free}, set(range(1, SIZE + 1)))
        self.assertEqual({col for _, col in free}, set(range(1, SIZE + 1)))


class PuzzleTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.found = solutions(PUZZLE, limit=2)

    def test_has_exactly_one_solution(self):
        self.assertEqual(len(self.found), 1)

    def test_solution_follows_the_placement_rules(self):
        positions = self.found[0]
        self.assertEqual(len({row for row, _ in positions.values()}), SIZE)
        self.assertEqual(len({col for _, col in positions.values()}), SIZE)
        for character in CAST:
            self.assertTrue(can_stand(positions[character.name], character.is_cat))

    def test_one_character_was_alone_with_the_victim(self):
        positions = self.found[0]
        self.assertIsNotNone(culprit(PUZZLE, positions))
        self.assertNotIn(culprit(PUZZLE, positions), HOSTS)

    def test_the_hosts_share_a_room(self):
        positions = self.found[0]
        rooms = {room_at(positions[host]) for host in HOSTS}
        self.assertEqual(len(rooms), 1)
        self.assertEqual(sorted(occupants(positions, rooms.pop())), sorted(HOSTS))

    def test_every_character_but_the_victim_has_one_clue(self):
        clued = sorted(clue.who for clue in CLUES)
        expected = sorted(c.name for c in CAST if c.name != VICTIM)
        self.assertEqual(clued, expected)

    def test_the_two_given_clues_are_word_for_word(self):
        texts = {clue.text for clue in CLUES}
        self.assertIn("Matthias was in the room with the Lego.", texts)
        self.assertIn("Mina was in a room with a cat.", texts)

    def test_every_clue_is_needed(self):
        for clue in CLUES:
            rest = tuple(other for other in CLUES if other is not clue)
            looser = solutions(type(PUZZLE)(CAST, VICTIM, rest), limit=2)
            self.assertEqual(len(looser), 2, clue.text)


if __name__ == "__main__":
    unittest.main()
