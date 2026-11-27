"""
BIT Study Planner - start of the program.

Run with:  python main.py

Owner: whole team

What goes here:
  - Show the welcome message                          (Step 1)
  - Load the data files through planner/plan_service   (Step 1)
  - Ask whether to load a saved plan                  (Step 2)
  - Main menu loop: show options 0-2, read the choice,
    call the matching function, repeat until 0        (Step 3)
  - On exit: offer to save unsaved changes            (Step 4)

Keep this file short. The menu only calls functions from the planner package.
"""

import sys

from planner.choices import electives_by_semester
from planner.display import semester_label
from planner.plan_screen import show_plan_screen
from planner.prompts import ask_number, ask_yes_no, show_menu
from planner.styling import APP_WIDTH, BOLD, DIM, LABEL_WIDTH, RESET, ects, fit, show_error, show_header, show_success

from planner.models import StudentPlan
from planner.plan_service import load_catalogue, load_saved_plan, save_current_plan

from planner.data_loader import DataError
from planner.storage import StorageError


# --- Helpers ---

def plan_summary(plan, specialisations):
    """The loaded plan under the success message (US8 AC2): the specialisation,
    then the electives with their ECTS, in a label column like the degree plan."""
    name = f"{DIM}none yet{RESET}"
    for specialisation in specialisations:
        if specialisation.id == plan.specialisation_id:
            name = specialisation.name

    total_ects = 0
    for elective in plan.electives:
        total_ects = total_ects + elective.ects

    indent = "   "
    
    summary = "Plan loaded\n"
    summary = summary + f"\n{indent}{DIM}{'Specialisation:':<{LABEL_WIDTH}}{RESET}{name}"
    if plan.electives == []:
        summary = summary + f"\n{indent}{DIM}{'Electives:':<{LABEL_WIDTH}}{RESET}{DIM}none yet{RESET}"
    else:
        summary = summary + f"\n{indent}{DIM}{'Electives:':<{LABEL_WIDTH}}{RESET}{total_ects}/12 ECTS\n"

        width = APP_WIDTH - len(indent) - 2
        for elective in electives_by_semester(plan):
            semester = plan.semester_of(elective.id)
            term = f"S{semester} · {semester_label(semester)}"
            summary = summary + f"\n{indent}  {fit(elective.name, f'{term:<{LABEL_WIDTH}}{ects(elective.ects)}', width)}"
    return summary


def show_goodbye():
    print()
    print(f"{BOLD}{'Thanks for using the BIT Study Planner':^{APP_WIDTH}}{RESET}")
    print(f"{DIM}{'Good luck with your studies at FHNW 🍀':^{APP_WIDTH}}{RESET}")
    print()


# --- Main menu ---

def show_main_menu():
    """Print the main menu, with 0. Exit at the bottom"""
    show_header("Main menu")
    options = [
        "View degree plan",
        "Save plan",
    ]
    return show_menu(options, "Exit")


# --- Program ---

def main():
    width = APP_WIDTH - 2

    print("╔" + "═" * width + "╗")
    print("║" + " " * width + "║")
    print("║" + " " * width + "║")
    print(f"║{'Welcome to the BIT Study Planner':^{width}}║")
    print("║" + " " * width + "║")
    print(f"║{'FHNW School of Business · Academic year 2026/2027':^{width}}║")
    print("║" + " " * width + "║")
    print("║" + " " * width + "║")
    print("╚" + "═" * width + "╝")

    # Step 1: load the data files (stops with an error if one is missing or broken)
    try:
        groups, modules, specialisations, electives = load_catalogue()
    except DataError as error:
        show_error(error)
        sys.exit(1)
    print()
    print(f"Loaded {len(modules)} modules, {len(specialisations)} specialisations and {len(electives)} electives")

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
        highest = show_main_menu()
        choice = ask_number(f"Choose an option (0-{highest}): ", 0, highest)
        if choice == 0:
            if unsaved and ask_yes_no(
                    "You have unsaved changes. Save now?"):
                try:
                    save_current_plan(plan)
                except StorageError as error:
                    show_error(error)
                else:
                    show_success("Plan saved to my_plan.json")
            break

        # Open the option chosen
        if choice == 1:
            specialisation_before = plan.specialisation_id
            electives_before = plan.electives.copy()

            show_plan_screen(plan, modules, groups, specialisations, electives)

            if plan.specialisation_id != specialisation_before:
                unsaved = True
            if plan.electives != electives_before:
                unsaved = True
        elif choice == 2:
            try:
                save_current_plan(plan)
            except StorageError as error:
                show_error(error)
            else:
                show_success("Plan saved to my_plan.json")
                unsaved = False
    show_goodbye()

if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print()
        show_goodbye()
        sys.exit(0)