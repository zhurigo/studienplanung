"""
Tests for the shared input helpers.

Run with:  python -m unittest discover tests
"""

import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

from planner.prompts import (
    MainMenu, ask_menu, ask_number, ask_yes_no, pause
)


class PromptWordingTests(unittest.TestCase):
    """Each helper prints the right message and returns the answer."""

    def test_ask_number_rejects_text(self):
        with patch("builtins.input", side_effect=["abc", "3"]):
            with redirect_stdout(io.StringIO()) as output:
                answer = ask_number("Pick: ", 1, 3)

        self.assertEqual(answer, 3)
        self.assertIn("Please enter a number from 1 to 3",
                      output.getvalue())

    def test_ask_number_rejects_superscript_two(self):
        # "²" passes isdigit() but int("²") raises ValueError
        with patch("builtins.input", side_effect=["²", "2"]):
            with redirect_stdout(io.StringIO()) as output:
                answer = ask_number("Pick: ", 1, 3)

        self.assertEqual(answer, 2)
        self.assertIn("Please enter a number from 1 to 3",
                      output.getvalue())

    def test_ask_yes_no_rejects_other_words(self):
        with patch("builtins.input", side_effect=["yes", "n"]):
            with redirect_stdout(io.StringIO()) as output:
                answer = ask_yes_no("Continue?")

        self.assertFalse(answer)
        self.assertIn("Please enter y or n", output.getvalue())

    def test_pause_accepts_any_input_once(self):
        with patch("builtins.input", return_value="xyz") as mocked:
            with redirect_stdout(io.StringIO()):
                result = pause()

        self.assertIsNone(result)
        self.assertEqual(mocked.call_count, 1)
        self.assertIn("Press Enter to return", mocked.call_args.args[0])


class MainMenuOptionTests(unittest.TestCase):
    """0. Back goes one level up, 00. Main menu only in deeper menus."""

    def test_sub_menu_shows_double_zero(self):
        with patch("builtins.input", return_value="1"):
            with redirect_stdout(io.StringIO()) as output:
                answer = ask_menu(["Filter"])

        self.assertEqual(answer, 1)
        self.assertIn("0. Back", output.getvalue())
        self.assertIn("00. Main menu", output.getvalue())

    def test_double_zero_raises_main_menu(self):
        with patch("builtins.input", return_value="00"):
            with redirect_stdout(io.StringIO()):
                with self.assertRaises(MainMenu):
                    ask_menu(["Filter"])

    def test_zero_still_goes_back(self):
        with patch("builtins.input", return_value="0"):
            with redirect_stdout(io.StringIO()):
                answer = ask_menu(["Filter"])

        self.assertEqual(answer, 0)

    def test_without_main_menu_double_zero_is_rejected(self):
        # The main menu and the degree plan screen: 00 is not 0. Exit
        with patch("builtins.input", side_effect=["00", "1"]):
            with redirect_stdout(io.StringIO()) as output:
                answer = ask_menu(["View degree plan"], last_option="Exit",
                                  main_menu=False)

        self.assertEqual(answer, 1)
        self.assertNotIn("00. Main menu", output.getvalue())
        self.assertIn("Please enter a number from 0 to 1",
                      output.getvalue())

    def test_ask_number_alone_rejects_double_zero(self):
        # int("00") is 0, so without the check 00 would count as 0
        with patch("builtins.input", side_effect=["00", "0"]) as mocked:
            with redirect_stdout(io.StringIO()):
                answer = ask_number("Pick: ", 0, 3)

        self.assertEqual(answer, 0)
        self.assertEqual(mocked.call_count, 2)


if __name__ == "__main__":
    unittest.main()
