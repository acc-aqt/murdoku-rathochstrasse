import base64
import json
import unittest

from murdoku.cases import CASES
from murdoku.game import cell_key, cell_kind, game_data, game_script
from murdoku.render import document
from murdoku.slovenian import IN_ROOM, ON_FURNITURE
from murdoku.solver import culprit, solutions

CASE = CASES[0]
PUZZLE = CASE.puzzle
PLAN = PUZZLE.plan


class GameDataTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.positions = solutions(PUZZLE, limit=2)[0]
        cls.data = game_data(CASE, cls.positions)

    def test_cell_kinds_agree_with_the_placement_rules(self):
        for case in CASES:
            plan = case.puzzle.plan
            for cell in plan.cells:
                kind = cell_kind(plan, cell)
                self.assertEqual(kind not in ("blocked", "cat"), plan.can_stand(cell, is_cat=False), cell)
                self.assertEqual(kind != "blocked", plan.can_stand(cell, is_cat=True), cell)

    def test_lists_the_cast_with_who_is_a_cat(self):
        self.assertEqual(
            self.data["cast"],
            [{"name": c.name, "isCat": c.is_cat} for c in PUZZLE.cast],
        )
        self.assertEqual(self.data["victim"], PUZZLE.victim)

    def test_the_secret_decodes_to_the_solution_and_the_culprit(self):
        secret = json.loads(base64.b64decode(self.data["secret"]))
        expected = {name: cell_key(cell) for name, cell in self.positions.items()}
        self.assertEqual(secret["solution"], expected)
        self.assertEqual(secret["culprit"], culprit(PUZZLE, self.positions))

    def test_the_solution_is_not_readable_in_the_game_data(self):
        text = json.dumps(self.data)
        self.assertNotIn(cell_key(self.positions[PUZZLE.victim]), text)
        self.assertNotIn("culprit", text)

    def test_a_different_solution_gets_a_different_puzzle_id(self):
        moved = dict(self.positions)
        first, second = list(moved)[:2]
        moved[first], moved[second] = moved[second], moved[first]
        self.assertNotEqual(game_data(CASE, moved)["puzzleId"], self.data["puzzleId"])

    def test_the_document_carries_the_game(self):
        page = document(CASE, self.positions)
        self.assertIn('id="game-data"', page)
        self.assertIn(game_script(), page)
        self.assertEqual(page.count('class="cell"'), len(PLAN.cells))

    def test_the_document_says_everything_in_both_languages(self):
        page = document(CASE, self.positions)
        self.assertEqual(page.count(' lang="en"'), page.count(' lang="sl"') + 1)
        self.assertIn("Primer negibne mačke", page)
        self.assertIn('data-language="sl"', page)

    def test_every_case_can_be_drawn_in_both_languages(self):
        for case in CASES:
            positions = solutions(case.puzzle, limit=2)[0]
            page = document(case, positions)
            self.assertEqual(page.count('class="cell"'), len(case.puzzle.plan.cells), case.key)
            self.assertEqual(page.count(' lang="en"'), page.count(' lang="sl"') + 1, case.key)
            self.assertEqual(page.count('class="pick"'), len(case.puzzle.cast), case.key)

    def test_slovenian_can_say_where_anyone_is(self):
        rooms, cat_places = set(), set()
        for case in CASES:
            plan = case.puzzle.plan
            rooms |= set(plan.room_names.values())
            cat_places |= {
                piece.name for cell, piece in plan.furniture.items() if plan.can_stand(cell, is_cat=True)
            }
        self.assertEqual(set(IN_ROOM), rooms)
        self.assertEqual(set(ON_FURNITURE), cat_places)


if __name__ == "__main__":
    unittest.main()
