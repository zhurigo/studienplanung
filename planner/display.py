"""
Showing the degree plan and the specialisations.

Owner: Angelica (Browse)

User stories:
  1. See all modules per semester                       (Step 4)
  2. Filter modules by group                            (Step 5)
  3. See a specialisation's details                     (Step 6)

US1 (show_degree_plan) and US2 (filter_by_group) are here. US2 also lists the
student's chosen electives and specialisation modules under their groups.
US3 (show_specialisation_details) is in choices.py, next to choose_specialisation,
so both specialisation parts are in one place.

Added by Thalita (Plan), so the degree plan shows the student's choices:
  place_specialisation   the specialisation's modules in semesters 6 to 8  (US4)
  place_electives        each elective in the semester picked for it        (US5)
  semester_label         semester names like 'HS 2027'                      (US5)
"""

from planner.models import ELECTIVE_SEMESTERS
from planner.prompts import ask_menu, pause, show_menu
from planner.styling import (
    APP_WIDTH, ARROW, EMPTY, GROUP_COLOURS, LABEL_WIDTH, RESET,
    ects, fit, show_semester, show_header, show_warning,
)


# --- Specialisation modules in semesters 6 to 8 (Thalita, US4) ---

def place_specialisation(specialisation):
    """Sort the specialisation modules into semesters 6, 7 and 8.
    Autumn modules go in 7 (HS). Spring modules fill 6 (FS) up to 12 ECTS,
    the rest go in 8 (FS)."""
    placed = {6: [], 7: [], 8: []}
    semester_6_ects = 0
    for module in specialisation.modules:
        if module["semester"] == "autumn":
            placed[7].append(module)
        # Spring: semester 6 while it still fits, then semester 8
        elif semester_6_ects + module["ects"] <= 12:
            placed[6].append(module)
            semester_6_ects = semester_6_ects + module["ects"]
        else:
            placed[8].append(module)
    return placed


# --- Semester names (Thalita, US5) ---

def semester_label(semester):
    """The season and year of a semester, e.g. 3 -> 'HS 2027', 4 -> 'FS 2028'.
    Odd semesters are autumn (HS), even ones spring (FS). Part-time starts in autumn 2026."""
    year = 2026 + semester // 2
    if semester % 2 == 1:
        return f"HS {year}"
    return f"FS {year}"


# --- Chosen electives in semesters 2 to 8 (Thalita, US5) ---

def place_electives(plan):
    """Sort the chosen electives by semester. No plan: every semester is empty."""
    placed = {}
    for semester in ELECTIVE_SEMESTERS:
        placed[semester] = []
    if plan is None:
        return placed
    for elective in plan.electives:
        semester = plan.semester_of(elective.id)
        placed[semester].append(elective)
    return placed


# --- US1: the degree plan ---

def show_degree_plan(modules, groups, plan=None, specialisations=None):
    """US1: print every module, grouped by semester 1 to 8.

    If the plan has a specialisation, its modules are shown in semesters 6 to 8.
    """
    # The rows show the short group label ("BIT"), but the data stores the
    # long name ("Business Information Technology"), so build a lookup.
    shorts = {}
    for group in groups:
        shorts[group["name"]] = group["short"]

    # Place the chosen electives (Thalita, US5)
    electives_placed = place_electives(plan)

    # Find the chosen specialisation and place its modules
    placed = {6: [], 7: [], 8: []}
    chosen = False
    if plan is not None and specialisations is not None:
        for specialisation in specialisations:
            if specialisation.id == plan.specialisation_id:
                placed = place_specialisation(specialisation)
                chosen = True

    # The name column fills the rest of the row, so the table is as wide as the header
    width = APP_WIDTH - 2 - LABEL_WIDTH - len(ects(0))

    # ECTS per semester for the headings (Thalita, US5)
    semester_ects = {}
    for semester in range(1, 9):
        semester_ects[semester] = 0
    for module in modules:
        semester_ects[module.semester] = semester_ects[module.semester] + module.ects
    for semester in electives_placed:
        for elective in electives_placed[semester]:
            semester_ects[semester] = semester_ects[semester] + elective.ects
    for semester in placed:
        if chosen:
            for module in placed[semester]:
                semester_ects[semester] = semester_ects[semester] + module["ects"]
        else:
            semester_ects[semester] = semester_ects[semester] + 12

    show_header("Degree plan")
    for semester in range(1, 9):
        # Empty line between semesters, not right under the header
        if semester > 1:
            print()
        # The heading with the season and year, e.g. "Semester 3  HS 2027 · 30 ECTS"
        show_semester(semester, f"{semester_label(semester)} · {semester_ects[semester]} ECTS")
        for module in modules:
            if module.semester == semester:
                label = shorts.get(module.group, module.group)
                # Colour the group label in its group's colour
                colour = ""
                if module.group in GROUP_COLOURS:
                    colour = GROUP_COLOURS[module.group]
                print(f"  {module.name:<{width}}{colour}{label:<{LABEL_WIDTH}}{RESET}"
                      f"{ects(module.ects)}")

        # The chosen electives, the label in light purple (Thalita, US5)
        if semester in electives_placed:
            colour = GROUP_COLOURS["Electives"]
            for elective in electives_placed[semester]:
                print(f"  {elective.name:<{width}}{colour}{'Electives':<{LABEL_WIDTH}}{RESET}"
                      f"{ects(elective.ects)}")

        # The chosen specialisation's modules, the label in light blue
        if semester in placed:
            colour = GROUP_COLOURS["Specialisation"]
            if chosen:
                for module in placed[semester]:
                    print(f"  {module['name']:<{width}}"
                          f"{colour}{'Specialisation':<{LABEL_WIDTH}}{RESET}"
                          f"{ects(module['ects'])}")
            else:
                # Nothing chosen: one placeholder row for the 12 ECTS slot, dim italic
                print(f"  {EMPTY}{'(select a specialisation)':<{width}}{RESET}"
                      f"{colour}{'Specialisation':<{LABEL_WIDTH}}{RESET}"
                      f"{EMPTY}{ects(12)}{RESET}")


# --- US2: filter the modules by group ---

def filter_by_group(modules, groups, plan=None, specialisations=None):
    """US2: let the student pick a group and show only its modules.

    Each module shows its semester, name and ECTS, e.g. 'S3  Enterprise Systems  3 ECTS'.
    Electives and Specialisation show the student's own choices from the plan.
    0 goes back without showing anything. After the list, wait for Enter.
    """
    # 1. One option per group, with its total ECTS on the right
    options = []
    for group in groups:
        options.append((group["name"], f"{group['ects']} ECTS"))
    show_header("Filter", "Pick a group to see its modules")
    show_menu(options, "Back")
    print("00. Main menu")

    while True:
        print()
        answer = input(
            f"{ARROW}Choose an option (0-{len(options)}) or 00 for main menu: "
        ).strip()

        if answer == "00":
            return "main_menu"
        if answer == "0":
            return
        if answer.isdecimal() and 1 <= int(answer) <= len(options):
            number = int(answer)
            break

        show_warning(
            f"Please enter 0, 00, or a number from 1 to {len(options)}"
        )
    # 2. The modules of that group, in the order of the degree plan
    selected_group = groups[number - 1]
    if selected_group["name"] == "Electives":
        if plan is None or not plan.electives:
            show_header("Electives")
            print("No electives have been selected yet")
        else:
            show_header("Electives", f"{plan.total_elective_ects()} ECTS")
            for elective in plan.electives:
                semester = plan.semester_of(elective.id)
                semester_text = f"S{semester}  " if semester is not None else ""
                print("  " + fit(f"{semester_text}{elective.name}",  ects(elective.ects), APP_WIDTH - 2))
        pause()
        return
    if selected_group["name"] == "Specialisation":
        chosen_specialisation = None
        if plan is not None and specialisations is not None:
            for specialisation in specialisations:
                if specialisation.id == plan.specialisation_id:
                    chosen_specialisation = specialisation

        if chosen_specialisation is None:
            show_header("Specialisation")
            print("No specialisation has been selected yet")
        else:
            show_header(chosen_specialisation.name, f"{selected_group["ects"]} ECTS")
            for semester, modules_in_semester in place_specialisation(chosen_specialisation).items():
                for module in modules_in_semester:
                    print("  " + fit(f"S{semester}  {module['name']}", ects(module['ects']), APP_WIDTH - 2))
        pause()
        return
    show_header(selected_group["name"], f"{selected_group['ects']} ECTS")
    for module in modules:
        if module.group == selected_group["name"]:
            print("  " + fit(f"S{module.semester}  {module.name}",
                             ects(module.ects), APP_WIDTH - 2))
    pause()
