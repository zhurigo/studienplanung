"""
Tests for the program entry point.

When input ends early (Ctrl-C / Ctrl-D), the app ends with
the goodbye message and exit code 0, without a traceback.

Run with:  python -m unittest discover tests
"""

import io
import subprocess
import sys
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

import main
from planner.errors import DataError


class EntryPointTests(unittest.TestCase):
    """The process exits cleanly when stdin ends early."""

    def test_empty_stdin_exits_cleanly(self):
        root = Path(__file__).resolve().parent.parent

        result = subprocess.run(
            [sys.executable, "main.py"],
            input="",
            capture_output=True,
            text=True,
            cwd=root,
        )

        self.assertEqual(result.returncode, 0)
        self.assertIn("Thanks for using the BIT Study Planner", result.stdout)
        self.assertNotIn("Traceback", result.stderr)

    def test_data_error_exits_with_code_1(self):
        error = DataError(
            "Could not read data/electives.json — stopping"
        )

        with patch("main.load_catalogue", side_effect=error):
            with redirect_stdout(io.StringIO()) as output:
                with self.assertRaises(SystemExit) as caught:
                    main.main()

        self.assertEqual(caught.exception.code, 1)
        self.assertIn(
            "Could not read data/electives.json — stopping",
            output.getvalue(),
        )


class MainMenuJumpTests(unittest.TestCase):
    """00 in a deeper menu goes straight back to the main menu."""

    def run_main(self, answers):
        """Run the whole app with the given answers, without a saved plan.

        Returns the printed output and every question input() was asked.
        """
        with patch("main.load_saved_plan", return_value=None):
            with patch("builtins.input", side_effect=answers) as mocked:
                with redirect_stdout(io.StringIO()) as output:
                    main.main()
        questions = []
        for call in mocked.call_args_list:
            questions.append(call.args[0])
        return output.getvalue(), questions

    def test_double_zero_from_electives_returns_to_main_menu(self):
        # 1. View degree plan, 3. Electives, 00 back to the main menu, 0. Exit
        output, questions = self.run_main(["1", "3", "00", "0"])

        # The main menu was shown twice: at the start and after 00
        self.assertEqual(output.count("0. Exit"), 2)
        self.assertIn("Thanks for using the BIT Study Planner", output)

    def test_change_before_double_zero_is_still_unsaved(self):
        # Choose the first specialisation (y), then Electives, 00, 0. Exit,
        # and n to the save question
        with patch("main.save_current_plan") as saved:
            output, questions = self.run_main(
                ["1", "2", "1", "y", "3", "00", "0", "n"]
            )

        # The prompt goes to input(), not print(), so check the questions
        self.assertIn("You have unsaved changes", questions[-1])
        saved.assert_not_called()


if __name__ == "__main__":
    unittest.main()
