import unittest
from dataclasses import replace

from murdoku import (
    false_coffee,
    horizontal_host,
    lifeless_cat,
    petrified_tomcat,
    silent_spritz,
    vanished_sausage,
)
from murdoku.cases import CASES
from murdoku.grid import (
    CAT_SPOT,
    FLAT,
    FLAT_WITH_TERRACE,
    SUMMER_TERRACE,
    TERRACE,
    TRUE_FLAT,
    TRUE_FLAT_FOR_COFFEE,
    Plan,
)
from murdoku.clues import north_of, not_in_room_with
from murdoku.solver import (
    CellCondition,
    Character,
    Clue,
    PositionsCondition,
    Puzzle,
    culprit,
    occupants,
    placements_without_guessing,
    solutions,
)


HARD_CASES = tuple(case for case in CASES if case is not vanished_sausage.CASE)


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
            self.assertEqual({row for row, _ in free}, set(range(1, plan.rows + 1)), case.key)
            self.assertEqual({col for _, col in free}, set(range(1, plan.size + 1)), case.key)

    def test_the_board_has_a_column_and_at_least_a_row_for_each_character(self):
        for case in CASES:
            plan = case.puzzle.plan
            self.assertEqual(plan.size, len(case.puzzle.cast), case.key)
            self.assertGreaterEqual(plan.rows, plan.size, case.key)

    def test_only_the_cases_on_the_true_flat_have_rows_to_spare(self):
        spare = {case.key: case.puzzle.plan.rows - case.puzzle.plan.size for case in CASES}
        on_the_true_flat = {silent_spritz.CASE.key, false_coffee.CASE.key}
        self.assertEqual({key for key, rows in spare.items() if rows}, on_the_true_flat)
        self.assertEqual({spare[key] for key in on_the_true_flat}, {2})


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

    def test_one_guest_was_alone_with_the_victim_except_over_the_false_coffee(self):
        for case in CASES:
            guilty = culprit(case.puzzle, solved(case)[0])
            self.assertIsNotNone(guilty, case.key)
            if case is not false_coffee.CASE:
                self.assertNotIn(guilty, case.hosts, case.key)

    def test_every_character_but_the_victim_has_one_clue(self):
        for case in HARD_CASES:
            puzzle = case.puzzle
            clued = sorted(clue.who for clue in puzzle.clues)
            expected = sorted(c.name for c in puzzle.cast if c.name != puzzle.victim)
            self.assertEqual(clued, expected, case.key)

    def test_every_clue_is_needed(self):
        for case in HARD_CASES:
            puzzle = case.puzzle
            for clue in puzzle.clues:
                rest = tuple(other for other in puzzle.clues if other is not clue)
                looser = solutions(replace(puzzle, clues=rest), limit=2)
                self.assertEqual(len(looser), 2, clue.text)


class VanishedSausageTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.case = vanished_sausage.CASE
        cls.puzzle = cls.case.puzzle
        cls.positions = solved(cls.case)[0]

    def test_it_is_the_first_case_and_the_only_warm_up(self):
        self.assertIs(CASES[0], self.case)
        self.assertEqual([case.key for case in CASES if case.tag], [self.case.key])

    def test_six_play_on_a_six_by_six_plan(self):
        names = sorted(character.name for character in self.puzzle.cast)
        self.assertEqual(names, ["Alex", "Berlioz", "Brin", "Manouche", "Urška", "Žana"])
        self.assertEqual(self.puzzle.plan.size, 6)

    def test_everybody_has_one_clue_about_their_own_cell_and_nothing_else(self):
        self.assertEqual(
            sorted(clue.who for clue in self.puzzle.clues),
            sorted(character.name for character in self.puzzle.cast),
        )
        for clue in self.puzzle.clues:
            self.assertEqual([type(condition) for condition in clue.conditions], [CellCondition], clue.text)

    def test_it_is_solved_without_guessing(self):
        self.assertEqual(placements_without_guessing(self.puzzle), self.positions)

    def test_the_harder_cases_are_not_solved_without_guessing(self):
        for case in HARD_CASES:
            self.assertLess(len(placements_without_guessing(case.puzzle)), len(case.puzzle.cast), case.key)

    def test_the_plan_has_no_cat_spots(self):
        kinds = {piece.kind for piece in self.puzzle.plan.furniture.values()}
        self.assertNotIn(CAT_SPOT, kinds)

    def test_manouche_was_alone_with_berlioz_in_the_living_room(self):
        plan = self.puzzle.plan
        self.assertEqual(self.puzzle.victim, "Berlioz")
        self.assertEqual(culprit(self.puzzle, self.positions), "Manouche")
        self.assertEqual(plan.room_names[plan.room_at(self.positions["Berlioz"])], "Living room")

    def test_berlioz_naps_on_the_sofa_and_alex_sits_on_the_toilet(self):
        plan = self.puzzle.plan
        self.assertEqual(plan.furniture_name(self.positions["Berlioz"]), "Sofa")
        self.assertEqual(plan.furniture_name(self.positions["Alex"]), "Toilet")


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


class TerraceTest(unittest.TestCase):
    def test_the_terrace_runs_around_the_north_east_and_south_of_the_flat(self):
        self.assertEqual(
            FLAT_WITH_TERRACE.room_rows,
            (
                "XXXXXXXXXXX",
                ".NNNBBBBXXX",
                ".NNNBBBBXXX",
                ".NNNCTTTTXX",
                "....CHKKKKX",
                "....HHKKKKX",
                ".WWWHHLLLLX",
                ".SSSLLLLLLX",
                ".SSSLLLLLXX",
                ".XXXLLLLLXX",
                "XXXXXXXXXXX",
            ),
        )

    def test_the_terrace_is_one_connected_room(self):
        plan = FLAT_WITH_TERRACE
        terrace = {cell for cell in plan.cells if plan.room_at(cell) == TERRACE}
        reached, queue = set(), [(1, 1)]
        while queue:
            cell = queue.pop()
            if cell not in reached:
                reached.add(cell)
                queue.extend(plan.neighbours(cell))
        self.assertEqual(reached, terrace)

    def test_the_flat_inside_is_furnished_as_before(self):
        plan = FLAT_WITH_TERRACE
        for (row, col), piece in FLAT.furniture.items():
            self.assertEqual(plan.furniture[(row + 1, col + 1)], piece)
            self.assertEqual(plan.room_at((row + 1, col + 1)), FLAT.room_at((row, col)))

    def test_the_terrace_has_a_table_with_chairs_in_the_south_and_plants_north_and_east(self):
        plan = FLAT_WITH_TERRACE
        outside = {cell: piece.name for cell, piece in plan.furniture.items() if plan.room_at(cell) == TERRACE}
        self.assertEqual(
            outside,
            {
                (1, 4): "Plant",
                (1, 9): "Plant",
                (5, 11): "Plant",
                (9, 11): "Plant",
                (11, 7): "Garden chair",
                (11, 8): "Garden table",
                (11, 9): "Garden chair",
            },
        )


class SummerTerraceTest(unittest.TestCase):
    def test_only_the_terrace_furniture_differs_from_the_winter_plan(self):
        added = {
            cell: piece.name
            for cell, piece in SUMMER_TERRACE.furniture.items()
            if cell not in FLAT_WITH_TERRACE.furniture
        }
        self.assertEqual(
            added,
            {
                (2, 9): "Sun lounger",
                (2, 10): "Parasol",
                (2, 11): "Sun lounger",
                (10, 3): "Drinks cooler",
                (11, 4): "Grill",
            },
        )
        for cell, piece in FLAT_WITH_TERRACE.furniture.items():
            self.assertEqual(SUMMER_TERRACE.furniture[cell], piece)
        self.assertEqual(SUMMER_TERRACE.room_rows, FLAT_WITH_TERRACE.room_rows)

    def test_people_can_lie_on_a_lounger_and_only_cats_sit_on_the_cooler(self):
        self.assertTrue(SUMMER_TERRACE.can_stand((2, 9), is_cat=False))
        self.assertFalse(SUMMER_TERRACE.can_stand((10, 3), is_cat=False))
        self.assertTrue(SUMMER_TERRACE.can_stand((10, 3), is_cat=True))
        for cell in ((2, 10), (11, 4)):
            self.assertFalse(SUMMER_TERRACE.can_stand(cell, is_cat=True))


class PetrifiedTomcatTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.case = petrified_tomcat.CASE
        cls.plan = cls.case.puzzle.plan
        cls.positions = solved(cls.case)[0]

    def test_mina_and_simon_join_the_nine_from_the_first_case(self):
        names = [character.name for character in self.case.puzzle.cast]
        first = [character.name for character in lifeless_cat.CASE.puzzle.cast]
        self.assertEqual(names, first + ["Mina", "Simon"])

    def test_berlioz_is_the_victim_and_lies_indoors(self):
        self.assertEqual(self.case.puzzle.victim, "Berlioz")
        self.assertNotEqual(self.plan.room_at(self.positions["Berlioz"]), TERRACE)

    def test_the_hosts_are_both_out_on_the_terrace(self):
        for host in self.case.hosts:
            self.assertEqual(self.plan.room_at(self.positions[host]), TERRACE, host)

    def test_the_culprit_is_a_person(self):
        guilty = culprit(self.case.puzzle, self.positions)
        people = [character.name for character in self.case.puzzle.cast if not character.is_cat]
        self.assertIn(guilty, people)


class HorizontalHostTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.case = horizontal_host.CASE
        cls.plan = cls.case.puzzle.plan
        cls.positions = solved(cls.case)[0]

    def test_the_same_eleven_come_to_the_barbecue(self):
        self.assertEqual(self.case.puzzle.cast, petrified_tomcat.CASE.puzzle.cast)

    def test_alex_is_the_victim_and_lies_indoors(self):
        self.assertEqual(self.case.puzzle.victim, "Alex")
        self.assertNotEqual(self.plan.room_at(self.positions["Alex"]), TERRACE)

    def test_urska_is_in_the_kitchen_as_the_reveal_says(self):
        self.assertEqual(self.plan.room_names[self.plan.room_at(self.positions["Urška"])], "Kitchen")
        self.assertIn("from the kitchen", self.case.reveal)

    def test_three_people_are_out_on_the_terrace(self):
        outside = [name for name in horizontal_host.PEOPLE if self.plan.room_at(self.positions[name]) == TERRACE]
        self.assertEqual(len(outside), 3)

    def test_the_culprit_is_a_person(self):
        self.assertIn(culprit(self.case.puzzle, self.positions), horizontal_host.PEOPLE)


def hall(size):
    return Plan(
        room_rows=("A" * size,) * size,
        room_names={"A": "Hall"},
        furniture={},
        doors=(),
        windows=(),
        room_labels={},
        compass=(0, 0),
    )


def two_in_a_hall(*clues):
    cast = (Character("Ada", "A"), Character("Bo", "B"))
    return Puzzle(plan=hall(2), cast=cast, victim="Ada", clues=clues)


class ConditionsTest(unittest.TestCase):
    def test_a_cell_condition_narrows_where_its_character_can_be(self):
        self.assertEqual(len(solutions(two_in_a_hall())), 2)
        pinned = two_in_a_hall(Clue("Ada", "", CellCondition(lambda cell: cell == (1, 1))))
        self.assertEqual(solutions(pinned), [{"Ada": (1, 1), "Bo": (2, 2)}])

    def test_a_positions_condition_judges_its_character_against_those_it_reads(self):
        puzzle = two_in_a_hall(Clue("Ada", "", north_of("Bo")))
        self.assertEqual([found["Ada"][0] for found in solutions(puzzle)], [1, 1])

    def test_a_positions_condition_runs_whichever_of_its_characters_is_placed_first(self):
        first_row = CellCondition(lambda cell: cell[0] == 1)
        for placed_first in ("Ada", "Bo"):
            puzzle = two_in_a_hall(Clue("Ada", "", north_of("Bo")), Clue(placed_first, "", first_row))
            expected = 2 if placed_first == "Ada" else 0
            self.assertEqual(len(solutions(puzzle)), expected, placed_first)

    def test_a_positions_condition_only_sees_positions_once_all_it_reads_are_placed(self):
        seen = []

        def holds(who, positions):
            seen.append((who, set(positions)))
            return True

        cast = tuple(Character(name, name[0]) for name in ("Ada", "Bo", "Cy"))
        clues = (
            Clue("Cy", "", PositionsCondition(("Ada",), holds)),
            Clue("Bo", "", CellCondition(lambda cell: cell == (1, 1))),
        )
        solutions(Puzzle(plan=hall(3), cast=cast, victim="Ada", clues=clues))
        self.assertTrue(seen)
        for who, placed in seen:
            self.assertEqual(who, "Cy")
            self.assertLessEqual({"Ada", "Cy"}, placed)

    def test_a_clue_takes_nothing_but_conditions(self):
        with self.assertRaises(TypeError):
            Clue("Ada", "", lambda cell: True)


class RowsToSpareTest(unittest.TestCase):
    """A board with more rows than characters: a row nobody else can be in may simply stay empty."""

    def test_a_row_only_one_character_can_be_in_does_not_pin_that_character(self):
        plan = Plan(
            room_rows=("AA", "AA", "AA"),
            room_names={"A": "Hall"},
            furniture={},
            doors=(),
            windows=(),
            room_labels={},
            compass=(0, 0),
        )
        clues = (
            Clue("Ada", "", CellCondition(lambda cell: cell in ((1, 1), (2, 2)))),
            Clue("Bo", "", CellCondition(lambda cell: cell in ((2, 1), (2, 2)))),
        )
        puzzle = Puzzle(plan=plan, cast=(Character("Ada", "A"), Character("Bo", "B")), victim="Ada", clues=clues)
        self.assertEqual(placements_without_guessing(puzzle), {})


class SilentSpritzTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.case = silent_spritz.CASE
        cls.plan = cls.case.puzzle.plan
        cls.positions = solved(cls.case)[0]

    def test_it_plays_on_the_true_flat(self):
        self.assertIs(self.plan, TRUE_FLAT)
        self.assertEqual((self.plan.rows, self.plan.size), (15, 13))

    def test_franzi_and_steffi_join_the_eleven(self):
        names = [character.name for character in self.case.puzzle.cast]
        eleven = [character.name for character in petrified_tomcat.CASE.puzzle.cast]
        self.assertEqual(names, eleven + ["Franzi", "Steffi"])

    def test_two_rows_stay_empty(self):
        self.assertEqual(len({row for row, _ in self.positions.values()}), 13)
        self.assertIn("Two rows stay empty.", self.case.rules[0])

    def test_urska_is_the_victim_and_lies_on_the_sofa(self):
        self.assertEqual(self.case.puzzle.victim, "Urška")
        self.assertEqual(self.plan.furniture_name(self.positions["Urška"]), "Sofa")

    def test_one_of_the_two_new_guests_was_alone_with_her(self):
        self.assertIn(culprit(self.case.puzzle, self.positions), ("Franzi", "Steffi"))

    def test_five_people_are_out_on_the_terrace(self):
        outside = [name for name in silent_spritz.PEOPLE if self.plan.room_at(self.positions[name]) == TERRACE]
        self.assertEqual(len(outside), 5)

    def test_alex_is_at_the_drinks_cooler_as_the_reveal_says(self):
        beside = {self.plan.furniture_name(cell) for cell in self.plan.neighbours(self.positions["Alex"])}
        self.assertIn("Drinks cooler", beside)
        self.assertIn("drinks cooler", self.case.reveal)


def indoors(plan):
    return {cell: piece for cell, piece in plan.furniture.items() if plan.room_at(cell) != TERRACE}


def outdoors(plan):
    return {cell: piece for cell, piece in plan.furniture.items() if plan.room_at(cell) == TERRACE}


class FalseCoffeeTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.case = false_coffee.CASE
        cls.plan = cls.case.puzzle.plan
        cls.positions = solved(cls.case)[0]

    def test_it_is_the_last_case_and_plays_on_the_true_flat_laid_for_coffee(self):
        self.assertIs(CASES[-1], self.case)
        self.assertIs(self.plan, TRUE_FLAT_FOR_COFFEE)
        self.assertEqual(self.plan.room_rows, TRUE_FLAT.room_rows)

    def test_the_flat_is_furnished_indoors_as_for_the_silent_spritz(self):
        self.assertEqual(indoors(self.plan), indoors(TRUE_FLAT))

    def test_the_terrace_has_the_same_pieces_in_other_places(self):
        here, there = outdoors(self.plan), outdoors(TRUE_FLAT)
        self.assertEqual(sorted(piece.name for piece in here.values()), sorted(piece.name for piece in there.values()))
        self.assertNotEqual(here, there)

    def test_caro_comes_and_simon_stays_away(self):
        names = [character.name for character in self.case.puzzle.cast]
        self.assertEqual(
            names,
            ["Alex", "Urška", "Berlioz", "Manouche", "Mathias", "Sarah", "Žana", "Brin", "Ole", "Mina"]
            + ["Franzi", "Steffi", "Caro"],
        )

    def test_caro_is_the_victim_and_lies_on_the_sofa(self):
        self.assertEqual(self.case.puzzle.victim, "Caro")
        self.assertEqual(self.plan.furniture_name(self.positions["Caro"]), "Sofa")

    def test_alex_the_host_was_alone_with_her(self):
        self.assertEqual(culprit(self.case.puzzle, self.positions), "Alex")

    def test_urska_is_in_the_kitchen_as_the_reveal_says(self):
        self.assertEqual(self.plan.room_names[self.plan.room_at(self.positions["Urška"])], "Kitchen")
        self.assertIn("from the kitchen", self.case.reveal)

    def test_no_clue_alone_says_where_anybody_was(self):
        self.assertEqual(placements_without_guessing(self.case.puzzle), {})


class NotInRoomWithTest(unittest.TestCase):
    def test_it_holds_for_two_in_different_rooms_and_fails_for_two_in_the_same(self):
        plan = Plan(
            room_rows=("AB", "AB"),
            room_names={"A": "Hall", "B": "Den"},
            furniture={},
            doors=(),
            windows=(),
            room_labels={},
            compass=(0, 0),
        )
        apart = not_in_room_with(plan, "Bo")
        self.assertEqual(apart.reads, ("Bo",))
        self.assertTrue(apart.holds("Ada", {"Ada": (1, 1), "Bo": (2, 2)}))
        self.assertFalse(apart.holds("Ada", {"Ada": (1, 1), "Bo": (2, 1)}))


if __name__ == "__main__":
    unittest.main()
