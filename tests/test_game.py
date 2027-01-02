import base64
import json
import re
import unittest

from murdoku.cases import CASES
from murdoku.game import cell_key, cell_kind, game_data, game_script, page_data
from murdoku import german, slovenian
from murdoku.german import GERMAN
from murdoku.languages import LANGUAGE_NAMES, MESSAGES, reveal_in_every_language
from murdoku.render import document
from murdoku.slovenian import SLOVENIAN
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
        page = document([(CASE, self.positions)])
        self.assertIn('id="game-data"', page)
        self.assertIn(game_script(), page)
        self.assertEqual(page.count('class="cell"'), len(PLAN.cells))

    def test_the_document_says_everything_in_every_language(self):
        page = document([(CASE, self.positions)])
        for language, texts in (("de", GERMAN), ("sl", SLOVENIAN)):
            self.assertEqual(page.count(' lang="en"'), page.count(f' lang="{language}"') + 1, language)
            self.assertIn(texts[CASE.subtitle], page)
            self.assertIn(f'data-language="{language}"', page)

    def test_german_and_slovenian_translate_the_same_texts(self):
        self.assertEqual(set(GERMAN), set(SLOVENIAN))

    def test_every_language_can_say_where_anyone_is(self):
        rooms, cat_places = set(), set()
        for case in CASES:
            plan = case.puzzle.plan
            rooms |= set(plan.room_names.values())
            cat_places |= {
                piece.name for cell, piece in plan.furniture.items() if plan.can_stand(cell, is_cat=True)
            }
        for phrases in (german, slovenian):
            self.assertEqual(set(phrases.IN_ROOM), rooms, phrases.__name__)
            self.assertEqual(set(phrases.ON_FURNITURE), cat_places, phrases.__name__)

    def test_the_reveal_says_in_every_language_where_the_victim_lay(self):
        told = reveal_in_every_language(
            CASES[1].reveal, "Sofa", "Living room", "Mathias", ("Alex", "Urška"), "Kitchen"
        )
        self.assertEqual(list(told), list(LANGUAGE_NAMES))
        self.assertIn("Manouche was on the sofa in the Living room, and the only other one in the room was Mathias.", told["en"])
        self.assertIn("Alex and Urška were in the kitchen the whole time.", told["en"])
        self.assertIn("Alex und Urška waren die ganze Zeit in der Küche.", told["de"])
        self.assertIn("Manouche leži na kavču v dnevni sobi, z njo v sobi pa je samo Mathias.", told["sl"])
        self.assertIn("Alex in Urška sta ves čas v kuhinji.", told["sl"])

    def test_the_reveal_says_in_every_language_when_the_victim_lay_on_the_floor(self):
        told = reveal_in_every_language(CASES[1].reveal, None, "Study", "Mathias", ("Alex", "Urška"), "Kitchen")
        self.assertIn("Manouche was on the floor of the Study, ", told["en"])
        self.assertIn(" auf dem Boden im Arbeitszimmer, ", told["de"])
        self.assertIn("Manouche leži na tleh v kabinetu, ", told["sl"])

class EveryCaseOnOnePageTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.solved = [(case, solutions(case.puzzle, limit=2)[0]) for case in CASES]
        cls.page = document(cls.solved)
        parts = re.split(r'<div class="case[a-z ]*" (?=data-case)', cls.page)[1:]
        cls.parts = dict(zip((case.key for case in CASES), parts))

    def test_every_case_has_its_own_board_tray_and_solution(self):
        for case in CASES:
            part = self.parts[case.key]
            self.assertIn(f'data-case="{case.key}"', part.split(">")[0])
            self.assertEqual(part.count('class="cell"'), len(case.puzzle.plan.cells), case.key)
            self.assertEqual(part.count('class="pick"'), len(case.puzzle.cast), case.key)
            self.assertEqual(part.count('class="page solution"'), 1, case.key)

    def test_only_the_first_case_shows_until_another_is_chosen(self):
        shown = re.findall(r'<div class="case[a-z ]*?( active)?" data-case="([^"]+)"', self.page)
        self.assertEqual(shown, [(" active", CASES[0].key)] + [("", case.key) for case in CASES[1:]])

    def test_every_case_offers_a_switch_to_every_case(self):
        for case in CASES:
            picks = re.findall(r'class="action case-pick" data-case="([^"]+)"', self.parts[case.key])
            self.assertEqual(picks, [other.key for other in CASES], case.key)
        self.assertIn("Case 2", self.page)
        self.assertIn("Fall 2", self.page)
        self.assertIn("Primer 2", self.page)

    def test_only_the_warm_up_is_tagged_in_the_switcher(self):
        for case in CASES:
            self.assertEqual(self.parts[case.key].count('class="tag"'), 1, case.key)
        self.assertEqual(self.page.count("Warm-up"), len(CASES))
        self.assertEqual(self.page.count("Zum Aufwärmen"), len(CASES))
        self.assertEqual(self.page.count("Ogrevanje"), len(CASES))

    def test_the_legend_explains_cat_spots_only_where_the_plan_has_them(self):
        for case in CASES:
            has_cat_spots = 'data-kind="cat"' in self.parts[case.key]
            self.assertEqual("Cat spot: cats only" in self.parts[case.key], has_cat_spots, case.key)
        self.assertNotIn('data-kind="cat"', self.parts[CASES[0].key])

    def test_the_warm_up_closes_on_a_theft_that_was_none(self):
        self.assertIn("NOT A<br>THEFT!", self.parts[CASES[0].key])
        self.assertIn("KEIN<br>KLAU!", self.parts[CASES[0].key])
        self.assertNotIn("MURDER", self.parts[CASES[0].key])
        for case in CASES[1:]:
            self.assertIn("NOT A<br>MURDER!", self.parts[case.key], case.key)

    def test_nothing_one_case_names_is_named_again_by_another(self):
        ids = [set(re.findall(r' id="([^"]+)"', self.parts[case.key].split("<script")[0])) for case in CASES]
        self.assertTrue(all(ids))
        self.assertEqual(set.intersection(*ids), set())

    def test_the_page_says_everything_in_every_language(self):
        for language in ("de", "sl"):
            self.assertEqual(self.page.count(' lang="en"'), self.page.count(f' lang="{language}"') + 1, language)

    def test_the_reveal_says_in_german_where_the_sausage_thief_slept(self):
        self.assertIn("Berlioz lag auf dem Sofa im Wohnzimmer, und außer ihm war nur", self.page)

    def test_the_scripts_get_every_case_and_one_title(self):
        data = page_data(self.solved)
        self.assertEqual([case["key"] for case in data["cases"]], [case.key for case in CASES])
        self.assertEqual(len({case["puzzleId"] for case in data["cases"]}), len(CASES))
        self.assertEqual(set(data["title"]), {"en", "de", "sl"})

    def test_the_scripts_get_every_message_in_every_language(self):
        messages = page_data(self.solved)["messages"]
        self.assertEqual(list(messages), list(LANGUAGE_NAMES))
        self.assertEqual(messages["en"], MESSAGES)
        for language, texts in messages.items():
            self.assertEqual(set(texts), set(MESSAGES), language)
        self.assertEqual(messages["de"]["blocked"], "Dort kann niemand sein.")
        self.assertEqual(messages["sl"]["placedCount"], "Postavljenih: {count} od {total}.")

    def test_the_script_keeps_no_messages_of_its_own(self):
        self.assertNotIn("Nobody can be there.", game_script())


if __name__ == "__main__":
    unittest.main()
