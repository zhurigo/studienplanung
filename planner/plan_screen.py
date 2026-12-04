"""
The degree plan screen: the plan, the progress and the plan check in one place

Owner: whole team

User stories brought together here:
  US1. See all modules per semester                (Step 4)
  US2. Filter modules by group                     (Step 5)
  US4. Choose a specialisation                     (Step 6)
  US5. Add an elective                             (Step 7)
  US6. Remove, move or swap an elective            (Step 7)
  US7. Check the plan: what is still missing       (Step 4)
  US9. Progress towards 180 ECTS                   (Step 4)

What goes here:
  - Show the degree plan with the chosen specialisation and electives
  - Show the progress line and the plan check warnings under it
  - Menu: 1. Filter, 2. Specialisation, 3. Electives, 0. Back

The screen only calls functions from display.py, rules.py, choices.py and
plan_service.py, it doesn't print the plan or check it itself. It is a separate
file because choices.py already imports display.py, so display.py can't import
choices.py back (circular import)
"""

from planner.choices import choose_specialisation, plan_electives
from planner.display import filter_by_group, show_degree_plan
from planner.plan_service import electives_by_category
from planner.prompts import ask_menu
from planner.rules import progress_line, show_plan_problems


def show_plan_screen(plan, modules, groups, specialisations, electives):
    """The plan, the progress and what's still missing, then the menu
    Comes back after every action, until 0 goes back to the main menu"""
    while True:
        # 1. The degree plan with the chosen specialisation and electives (US1)
        show_degree_plan(modules, groups, plan, specialisations)

        # 2. The progress line towards 180 ECTS (US9)
        print()
        print(progress_line(plan, modules, specialisations))

        # 3. The plan check: every problem, or a success message (US7)
        show_plan_problems(plan, specialisations, electives)

        # 4. The menu: 1. Filter, 2. Specialisation, 3. Electives, 0. Back
        # Only 0. Back here: one level in, Back already is the main menu
        print()
        number = ask_menu(["Filter", "Specialisation", "Electives"],
                          main_menu=False)
        if number == 0:
            return
        elif number == 1:
            filter_by_group(modules, groups, plan, specialisations)
        elif number == 2:
            choose_specialisation(plan, specialisations)
        elif number == 3:
            plan_electives(plan, electives_by_category(electives))
