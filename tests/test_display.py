"""
Tests for the group filter on the degree plan screen.

US2 (Angelica, display.py), tests by Hugo
Run with:  python -m unittest discover tests
"""

import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

from planner.data_loader import load_all
from planner.display import filter_by_group
from planner.models import StudentPlan
from planner.prompts import MainMenu


class FilterByGroupTests(unittest.TestCase):
    """US2: pick a group and see only its modules, or the plan's choices."""

    @classmethod
    def setUpClass(cls):
        # The real data files, so the group numbers match the app
        cls.groups, cls.modules, cls.specialisations, cls.electives = (
            load_all()
        )
        cls.by_id = {}
        for elective in cls.electives:
            cls.by_id[elective.id] = elective

    def number_of(self, group_name):
        """The menu number of a group: its place in the list, from 1."""
        number = 0
        for group in self.groups:
            number = number + 1
            if group["name"] == group_name:
                return str(number)
        self.fail(f"No group called {group_name}")

    def run_filter(self, answers, plan=None):
        """Run the filter with the given answers and return what it printed."""
        with patch("builtins.input", side_effect=answers) as mocked:
            with redirect_stdout(io.StringIO()) as output:
                filter_by_group(self.modules, self.groups, plan,
                                self.specialisations)
        return output.getvalue(), mocked.call_count

    def test_zero_goes_back_without_a_list(self):
        output, inputs = self.run_filter(["0"])

        # Only the menu question was asked, no "Press Enter" afterwards
        self.assertEqual(inputs, 1)
        self.assertNotIn("Programming Foundations", output)

    def test_double_zero_goes_to_the_main_menu(self):
        # The filter is 2 levels deep, so 00 is offered and jumps out
        with self.assertRaises(MainMenu):
            self.run_filter(["00"])

    def test_group_shows_only_its_modules(self):
        output, inputs = self.run_filter(
            [self.number_of("Information Technology"), ""]
        )

        self.assertIn("Programming Foundations", output)
        self.assertNotIn("Enterprise Systems", output)
        # The menu question, then "Press Enter to return"
        self.assertEqual(inputs, 2)

    def test_electives_with_an_empty_plan(self):
        output, inputs = self.run_filter(
            [self.number_of("Electives"), ""], StudentPlan()
        )

        self.assertIn("No electives have been selected yet", output)

    def test_electives_show_the_chosen_ones(self):
        plan = StudentPlan()
        plan.add_elective(self.by_id["LANG-ZH-A1"], 2)

        output, inputs = self.run_filter(
            [self.number_of("Electives"), ""], plan
        )

        self.assertIn("S2", output)
        self.assertIn("Chinese Basic Communication A1", output)

    def test_specialisation_not_chosen_yet(self):
        output, inputs = self.run_filter(
            [self.number_of("Specialisation"), ""], StudentPlan()
        )

        self.assertIn("No specialisation has been selected yet", output)
        self.assertNotIn("No electives", output)

    def test_specialisation_shows_the_chosen_one(self):
        plan = StudentPlan()
        plan.choose_specialisation("DT")

        output, inputs = self.run_filter(
            [self.number_of("Specialisation"), ""], plan
        )

        self.assertIn("Digital Trust", output)


if __name__ == "__main__":
    unittest.main()
