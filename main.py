"""
BIT Study Planner - start of the program

Run with:  python main.py

Owner: whole team

What goes here:
  - Show the welcome message                          (Step 1)
  - Load the data files through planner/plan_service  (Step 1)
  - Ask whether to load a saved plan                  (Step 2)
  - Main menu loop: show options 0-2, read the choice,
    call the matching function, repeat until 0        (Step 3)
  - On exit: offer to save unsaved changes            (Step 9)

Keep this file short, the menu only calls functions from the planner package
"""

import sys

from planner.choices import electives_by_semester
from planner.display import semester_label
from planner.errors import DataError, StorageError
from planner.models import StudentPlan
from planner.plan_screen import show_plan_screen
from planner.plan_service import load_catalogue, load_saved_plan, save_current_plan
from planner.prompts import MainMenu, ask_menu, ask_yes_no
from planner.rules import REQUIRED_ELECTIVE_ECTS, TOTAL_ECTS, plan_total
from planner.styling import (
    APP_WIDTH, BOLD, DIM, LABEL_WIDTH, RESET,
    ects, fit, show_error, show_header, show_success,
)


# --- Screens ---

def show_welcome():
    """The welcome box at the start, as wide as the app"""
    width = APP_WIDTH - 2
    empty_line = "║" + " " * width + "║"

    print("╔" + "═" * width + "╗")
    print(empty_line)
    print(empty_line)
    print(f"║{'Welcome to the BIT Study Planner':^{width}}║")
    print(empty_line)
    print(f"║{'FHNW School of Business · Academic year 2026/2027':^{width}}║")
    print(empty_line)
    print(empty_line)
    print("╚" + "═" * width + "╝")


def plan_summary(plan, specialisations):
    """The loaded plan under the success message (US8 AC2): the specialisation,
    then the electives with their ECTS, in a label column like the degree plan"""
    none_yet = f"{DIM}none yet{RESET}"
    indent = "   "

    name = none_yet
    for specialisation in specialisations:
        if specialisation.id == plan.specialisation_id:
            name = specialisation.name

    total_ects = 0
    for elective in plan.electives:
        total_ects = total_ects + elective.ects

    summary = "Plan loaded\n"
    summary = summary + f"\n{indent}{DIM}{'Specialisation:':<{LABEL_WIDTH}}{RESET}{name}"
    if len(plan.electives) == 0:
        summary = summary + f"\n{indent}{DIM}{'Electives:':<{LABEL_WIDTH}}{RESET}{none_yet}"
    else:
        summary = (summary
                   + f"\n{indent}{DIM}{'Electives:':<{LABEL_WIDTH}}{RESET}"
                   + f"{total_ects}/{REQUIRED_ELECTIVE_ECTS} ECTS\n")

        width = APP_WIDTH - len(indent) - 2
        for elective in electives_by_semester(plan):
            semester = plan.semester_of(elective.id)
            term = f"S{semester} · {semester_label(semester)}"
            right = f"{term:<{LABEL_WIDTH}}{ects(elective.ects)}"
            summary = summary + f"\n{indent}  {fit(elective.name, right, width)}"
    return summary


def show_goodbye(plan=None, modules=None, specialisations=None):
    print()
    print("-" * APP_WIDTH)
    print()

    if plan is not None:
        # The specialisation's name (the plan only stores the id)
        name = "none yet"
        for specialisation in specialisations:
            if specialisation.id == plan.specialisation_id:
                name = specialisation.name

        rows = [
            ("Specialisation", name),
            ("Electives", f"{plan.total_elective_ects()}/{REQUIRED_ELECTIVE_ECTS} ECTS"),
            ("Degree", f"{plan_total(plan, modules, specialisations)}/{TOTAL_ECTS} ECTS"),
        ]
        # The rows stay one block with the labels lined up, the block itself is centred
        block_width = 0
        for label, value in rows:
            block_width = max(block_width, LABEL_WIDTH + len(value))
        indent = " " * ((APP_WIDTH - block_width) // 2)

        print(f"{BOLD}{'Your plan so far':^{APP_WIDTH}}{RESET}")
        print()
        for label, value in rows:
            print(f"{indent}{DIM}{label:<{LABEL_WIDTH}}{RESET}{value}")
        print()

    print(f"{BOLD}{'Thanks for using the BIT Study Planner':^{APP_WIDTH}}{RESET}")
    print(f"{'Good luck with your studies at FHNW 🍀':^{APP_WIDTH - 1}}")
    print()
    print("-" * APP_WIDTH)
    print()


# --- Main menu ---

def ask_main_menu():
    """Show the main menu, with 0. Exit at the bottom, and ask for an option"""
    show_header("Main menu")
    options = [
        "View degree plan",
        "Save plan",
    ]
    return ask_menu(options, last_option="Exit", main_menu=False)


# --- Program ---

def main():
    show_welcome()

    # Step 1: load the data files (stops with an error if one is missing or broken)
    try:
        groups, modules, specialisations, electives = load_catalogue()
    except DataError as error:
        show_error(error)
        sys.exit(1)
    print()
    print(f"Loaded {len(modules)} modules, "
          f"{len(specialisations)} specialisations and "
          f"{len(electives)} electives")

    # Step 2: offer to load a saved plan (US8)
    try:
        saved = load_saved_plan(electives)
    except StorageError as error:
        show_error(error)
        saved = None

    # One plan for the whole session, so choices are kept between menus
    plan = StudentPlan()
    unsaved = False
    if saved is not None:
        if ask_yes_no("A saved plan was found. Load it?"):
            plan = saved
            show_success(plan_summary(plan, specialisations))

    # Step 3: the menu comes back after every action, until the user picks 0
    while True:
        choice = ask_main_menu()

        # Exit: offer to save first if something changed (Step 9)
        if choice == 0:
            if unsaved and ask_yes_no("You have unsaved changes. Save now?"):
                try:
                    save_current_plan(plan)
                except StorageError as error:
                    show_error(error)
                else:
                    show_success("Plan saved to my_plan.json")
            break

        # View degree plan: remember the plan, so we see if anything changed
        if choice == 1:
            specialisation_before = plan.specialisation_id
            electives_before = plan.electives.copy()
            semesters_before = plan.elective_semesters.copy()

            # 00 in a sub-menu raises MainMenu: stop the screen, back to here
            try:
                show_plan_screen(plan, modules, groups, specialisations,
                                 electives)
            except MainMenu:
                pass

            if plan.specialisation_id != specialisation_before:
                unsaved = True
            if plan.electives != electives_before:
                unsaved = True
            # Moving an elective only changes its semester
            if plan.elective_semesters != semesters_before:
                unsaved = True

        # Save plan
        elif choice == 2:
            try:
                save_current_plan(plan)
            except StorageError as error:
                show_error(error)
            else:
                show_success("Plan saved to my_plan.json")
                unsaved = False

    show_goodbye(plan, modules, specialisations)


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print()
        show_goodbye()
        sys.exit(0)
