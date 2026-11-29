"""
The menus where the student makes choices.

Owner: Thalita (Plan)

User stories:
  3. See a specialisation's details before choosing it      (Step 5)
  4. Choose one specialisation, confirm before replacing    (Step 6)
  5. Add an elective: first pick a category, then a module  (Step 7)
  6. Remove, move or swap an elective                       (Step 7)

US3 and US4 share one view, so they sit together in one section: the list of
specialisations, then the details of the one picked (show_specialisation_details,
written by Angelica for US3), then the choice (US4).

Checks:
  - menu numbers in range, y/n only y or n      (prompts.py)
  - no duplicate electives, max 12 ECTS,
    max 6 ECTS per semester                     (StudentPlan in models.py)
  - the elective's term, HS or FS               (fits_term)

This file only asks the questions and shows the answers.
Colours and messages are in styling.py.
"""

from planner.display import place_specialisation, semester_label
from planner.models import ELECTIVE_SEMESTERS, MAX_ELECTIVE_ECTS, MAX_ELECTIVE_ECTS_PER_SEMESTER
from planner.prompts import ask_menu, ask_yes_no, pause
from planner.styling import BOLD, DIM, GROUP_COLOURS, COMPLETE_MARK, INCOMPLETE_MARK, NOTE_MARK, RESET, SUCCESS_MARK, blocks, ects, fit, wrap, show_bullet, show_header, show_kept, show_row, selected, show_semester, show_success, show_warning


# --- US3 + US4: specialisation ---

def show_specialisation_details(specialisation):
    """US3: the focus, the modules per semester and the careers of one specialisation."""
    show_header(specialisation.name, wrap(specialisation.focus))

    # 1. The modules, sorted into semesters 6 to 8 by place_specialisation (display.py)
    colour = GROUP_COLOURS["Specialisation"]
    placed = place_specialisation(specialisation)
    for semester in placed:
        semester_ects = 0
        for module in placed[semester]:
            semester_ects = semester_ects + module["ects"]
        show_semester(semester, f"{semester_label(semester)} · {semester_ects} ECTS")
        for module in placed[semester]:
            show_row(module["name"], "Specialisation", module["ects"], colour)
        print()

    # 2. The careers it leads to
    print(f"{BOLD}Possible careers:{RESET}\n")
    for career in specialisation.careers:
        show_bullet(career)


def choose_specialisation(plan, specialisations):
    """US3 + US4: list the specialisations, show the details of the one picked,
    and let the student choose it."""
    # 1. Find the name of the current choice (the plan only stores the id)
    current = None
    for specialisation in specialisations:
        if specialisation.id == plan.specialisation_id:
            current = specialisation.name

    # Stay in this menu until the student chooses one or picks 0
    while True:
        # 2. Show the current choice and the list, the current one marked as selected
        show_header("Specialisation", "Your specialisation fills semesters 6 to 8 with 30 ECTS.\nPick one to see its modules and careers, then choose it.")
        options = []
        for specialisation in specialisations:
            if specialisation.id == plan.specialisation_id:
                options.append(selected(specialisation.name))
            else:
                options.append(specialisation.name)

        # 3. Ask for a valid number, 0 goes back to the degree plan
        note = ""
        if current is None:
            note = f"{NOTE_MARK}No specialisation selected yet"
        number = ask_menu(options, note=note)
        if number == 0:
            return
        # lists start at 0, the menu at 1
        choice = specialisations[number - 1]

        # 4. Show its details (US3)
        show_specialisation_details(choice)
        print()

        # 5. Already the current one: nothing to choose
        if choice.id == plan.specialisation_id:
            print(f"{SUCCESS_MARK}This is your specialisation")
            pause()
            continue

        # 6. Choose it, or 0 goes back to the list
        if ask_menu(["Choose as specialisation"]) == 0:
            continue

        # 7. A different one is already chosen: confirm before replacing (US4 AC3)
        if current is not None:
            if not ask_yes_no(f"Replace {current} with {choice.name}?"):
                show_kept(f"Kept {current}")
                continue

        # 8. Save the choice in the plan
        plan.choose_specialisation(choice.id)
        show_success(f"Specialisation set to {BOLD}{choice.name}{RESET}")
        return


# --- US5 + US6: plan electives ---

# shown when no semester has room for an elective
SEMESTER_FULL = f"electives are limited to {MAX_ELECTIVE_ECTS_PER_SEMESTER} ECTS per semester"


def term(semester):
    """The semester with its term, e.g. 3 -> 'S3 · HS 2027'."""
    return f"S{semester} · {semester_label(semester)}"


def ects_note(plan, detail=""):
    """Bottom of the message: optional detail, then the electives bar (💯 at 12 ECTS, ⏳ before)."""
    used = plan.total_elective_ects()
    note = ""
    if detail != "":
        note = f"\n   {DIM}{detail}{RESET}"
    mark = INCOMPLETE_MARK
    if used >= MAX_ELECTIVE_ECTS:
        mark = COMPLETE_MARK
    return f"{note}\n\n{mark}Electives {blocks(used, MAX_ELECTIVE_ECTS)}  {used}/{MAX_ELECTIVE_ECTS} ECTS"


def selected_line(plan):
    """The counter text, e.g. 'Selected: 6/12 ECTS', for the plan electives and the remove screen."""
    return f"Selected: {plan.total_elective_ects()}/{MAX_ELECTIVE_ECTS} ECTS"


def where(plan, elective):
    """The semester picked for the elective, e.g. 'S3'."""
    return f"S{plan.semester_of(elective.id)}"


def electives_by_semester(plan):
    """The chosen electives sorted by semester (2 to 8)."""
    ordered = []
    for semester in ELECTIVE_SEMESTERS:
        for elective in plan.electives:
            if plan.semester_of(elective.id) == semester:
                ordered.append(elective)
    return ordered


def show_selected(plan):
    """The counter, then one line per elective: name, semester and ECTS."""
    print(f"{BOLD}{selected_line(plan)}{RESET}\n")
    colour = GROUP_COLOURS["Electives"]
    for elective in electives_by_semester(plan):
        semester = plan.semester_of(elective.id)
        show_row(elective.name, term(semester), elective.ects, colour)


def chosen_options(plan):
    """One line per elective in the plan: name, semester and ECTS."""
    options = []
    for elective in electives_by_semester(plan):
        options.append((elective.name, f"{where(plan, elective):<4}{ects(elective.ects)}"))
    return options


def ask_chosen_elective(plan):
    """Ask for one of the electives in the plan. Returns it, or None for back."""
    number = ask_menu(chosen_options(plan))
    if number == 0:
        return None
    # lists start at 0, the menu at 1
    return electives_by_semester(plan)[number - 1]


def plan_electives(plan, electives_by_category):
    """Stories 5 and 6: add, move or remove electives until the student picks 0."""
    while True:
        # 1. Show the counter
        show_header("Plan electives", f"{MAX_ELECTIVE_ECTS} ECTS in total, at most {MAX_ELECTIVE_ECTS_PER_SEMESTER} ECTS per semester.\n"
                    "Any semester from 2 to 8 in the elective's term (HS or FS).\n"
                    "Swap one if it doesn't fit.")
        note = ""
        if plan.electives == []:
            note = f"{NOTE_MARK}No electives selected yet"
        else:
            show_selected(plan)
            print()

        # 2. Move and Remove only show up when there are electives
        options = ["Add an elective"]
        if plan.electives != []:
            options.append("Move an elective")
            options.append("Remove an elective")
        number = ask_menu(options, note=note)

        # 3. Pick by text, so it works with or without Move and Remove
        if number == 0:
            return
        action = options[number - 1]
        if action == "Add an elective":
            add_elective(plan, electives_by_category)
        elif action == "Move an elective":
            move_elective(plan)
        elif action == "Remove an elective":
            remove_elective(plan)


# --- US5: add an elective ---

def add_elective(plan, electives_by_category):
    """Story 5: pick a category, then an elective to add to the plan."""
    # Stay here until the student picks 0 in the categories
    while True:
        # 1. Ask for a category, 0 goes back to Plan electives
        category = ask_category(plan, electives_by_category, "Categories", "Pick a category to see its electives")
        if category is None:
            return

        # Stay in this category until the student picks 0, so they can add more or try again
        while True:
            # 2. Ask for an elective, 0 goes back to the categories
            elective = ask_elective(plan, electives_by_category[category], category, "HS = autumn, FS = spring")
            if elective is None:
                break

            # 3. Add it, or say why it can't be added
            try_to_add(plan, elective)


# --- Picking from the electives catalogue ---

def ask_category(plan, electives_by_category, title, description):
    """Ask for a category, with how many electives it has. Returns its name, or None for back."""
    categories = []
    options = []
    for category in electives_by_category:
        count = 0
        for elective in electives_by_category[category]:
            count = count + 1
        categories.append(category)
        options.append(f"{category} ({count})")
    show_header(title, description)
    number = ask_menu(options)
    if number == 0:
        return None
    # lists start at 0, the menu at 1
    return categories[number - 1]


CAMPUS_CODES = {"Basel": "BS", "Olten": "OL", "Windisch": "WI", "Online": "ON"}
CAMPUS_LEGEND = "BS Basel · OL Olten · WI Windisch · ON Online"


def campus_codes(elective):
    """The campus as short codes, e.g. ['Olten', 'Windisch'] -> 'OL WI'."""
    codes = ""
    for place in elective.campus:
        if codes != "":
            codes = codes + " "
        codes = codes + CAMPUS_CODES.get(place, place)
    return codes


def ask_elective(plan, electives, title, description):
    """Ask for one of the electives, one line each: name, ECTS, HS/FS and campus.
    Electives already in the plan are dim with a ✓. Returns it, or None for back."""
    # 1. The campus column is as wide as the longest campus in this list
    campus_width = len("Campus")
    for elective in electives:
        campus_width = max(campus_width, len(campus_codes(elective)))

    # 2. One line per elective, the columns line up under the dim column names
    options = []
    for elective in electives:
        columns = f"{elective.ects:<4}  {elective.semester:<5}  {campus_codes(elective):<{campus_width}}"
        if plan.has_elective(elective.id):
            options.append(selected(elective.name, columns))
        else:
            options.append((elective.name, columns))
    show_header(title, description + "\n" + CAMPUS_LEGEND)
    columns = "ECTS  Term   " + "Campus".ljust(campus_width)
    print(f"{DIM}{fit('', columns)}{RESET}")
    number = ask_menu(options)
    if number == 0:
        return None
    return electives[number - 1]


def try_to_add(plan, elective):
    """Story 5: add the elective, or say why it can't be added."""
    # 1. Already in the plan: say so and add nothing
    if plan.has_elective(elective.id):
        show_warning(f"{elective.name} is already in your plan")
        return

    # 2. Too many ECTS: say how many are still free, then offer a swap
    if elective.ects > plan.ects_left():
        new_total = plan.total_elective_ects() + elective.ects
        if plan.ects_left() == 0:
            show_warning(f"You cannot add anything else, that would make {new_total}/{MAX_ELECTIVE_ECTS} ECTS")
        else:
            show_warning(f"Only {plan.ects_left()} ECTS left, that would make {new_total}/{MAX_ELECTIVE_ECTS} ECTS")
        offer_swap(plan, elective)
        return

    # 3. No semester in its term has room: add nothing
    semesters = free_semesters(plan, elective)
    if semesters == []:
        show_warning(f"No free semester for {elective.name}\n   {SEMESTER_FULL}")
        return

    # 4. Ask the semester, 0 adds nothing
    semester = ask_semester(elective, semesters)
    if semester == 0:
        show_kept(f"{elective.name} was not added")
        return

    # 5. Add it and show the new counter
    plan.add_elective(elective, semester)
    show_success(f"Added {BOLD}{elective.name}{RESET}{ects_note(plan, term(semester))}")


# --- US5: pick the semester of an elective ---

def fits_term(elective, semester):
    """True if the elective is taught in the semester's term.
    Odd semesters are autumn (HS), even ones spring (FS), HS/FS fits both."""
    if elective.semester == "HS/FS":
        return True
    if semester % 2 == 1:
        return elective.semester == "HS"
    return elective.semester == "FS"


def free_semesters(plan, elective, without=None):
    """Semesters in the elective's term that still have room (max 6 ECTS).
    The elective in without (swapped out or moved) doesn't count."""
    free = []
    for semester in ELECTIVE_SEMESTERS:
        if fits_term(elective, semester) and plan.fits_semester(elective, semester, without):
            free.append(semester)
    return free


def ask_semester(elective, semesters):
    """Ask in which of the semesters to take the elective. Returns 0 for back."""
    options = []
    for semester in semesters:
        # semester 2 is year 1, 3 and 4 are year 2, and so on
        year = (semester + 1) // 2
        options.append((f"Semester {semester}", f"{semester_label(semester)}   year {year}"))
    print()
    print(wrap(f"In which semester would you like to take {BOLD}{elective.name}{RESET} ({elective.semester})?"))
    print()
    number = ask_menu(options)
    if number == 0:
        return 0
    # lists start at 0, the menu at 1
    return semesters[number - 1]


# --- US6: remove, move or swap an elective ---

def remove_elective(plan):
    """Story 6: remove an elective from the plan."""
    # 1. Pick the elective, 0 goes back
    show_header("Remove an elective")
    print(f"{BOLD}{selected_line(plan)}{RESET}")
    print()
    elective = ask_chosen_elective(plan)
    if elective is None:
        return

    # 2. Remove it and show the new counter
    semester = plan.semester_of(elective.id)
    plan.remove_elective(elective.id)
    show_success(f"Removed {BOLD}{elective.name}{RESET}{ects_note(plan, term(semester))}")


def move_elective(plan):
    """Story 6: move an elective to another semester with room for it."""
    # 1. Pick the elective, 0 goes back
    show_header("Move an elective", "Pick an elective and a new semester for it")
    elective = ask_chosen_elective(plan)
    if elective is None:
        return
    current = plan.semester_of(elective.id)

    # 2. Other semesters with room for it (the elective itself doesn't count)
    semesters = []
    for semester in free_semesters(plan, elective, elective):
        if semester != current:
            semesters.append(semester)
    if semesters == []:
        show_warning(f"No other semester has room for {elective.name}\n   {SEMESTER_FULL}")
        return

    # 3. Ask the new semester, 0 keeps it where it is
    semester = ask_semester(elective, semesters)
    if semester == 0:
        show_kept(f"{elective.name} stays in {term(current)}")
        return

    # 4. Move it and show from where to where
    plan.move_elective(elective.id, semester)
    change = f"{term(current)} → {term(semester)}"
    show_success(f"Moved {BOLD}{elective.name}{RESET}{ects_note(plan, change)}")


def offer_swap(plan, elective):
    """Story 6: the new elective doesn't fit, so offer to swap it for one in the plan."""
    # 1. Ask first, n changes nothing
    if not ask_yes_no("Swap it for one of your electives?"):
        show_kept("No change was made to your electives")
        return

    # 2. Ask which elective to swap out
    not_added = f"{elective.name} was not added, kept your {len(plan.electives)} electives"
    print()
    print(wrap(f"Which elective would you like to swap for {BOLD}{elective.name}{RESET}?"))
    print()
    old = ask_chosen_elective(plan)
    if old is None:
        show_kept(not_added)
        return

    # 3. Still over 12 ECTS without the old one: change nothing
    new_total = plan.total_elective_ects() - old.ects + elective.ects
    if new_total > MAX_ELECTIVE_ECTS:
        show_warning(f"Swapping out {old.name}\n   would still make {new_total}/{MAX_ELECTIVE_ECTS} ECTS")
        return

    # 4. No semester has room for the new one: change nothing
    semesters = free_semesters(plan, elective, old)
    if semesters == []:
        show_warning(f"No free semester for {elective.name}\n   {SEMESTER_FULL}")
        return

    # 5. Ask the semester, 0 changes nothing
    semester = ask_semester(elective, semesters)
    if semester == 0:
        show_kept(not_added)
        return

    # 6. Swap them and show what went out and in
    old_term = term(plan.semester_of(old.id))
    # pad the names so the semesters line up
    width = max(len(old.name), len(elective.name))
    plan.remove_elective(old.id)
    plan.add_elective(elective, semester)
    out_line = f"\n   {DIM}- {old.name:<{width}}   {old_term}{RESET}"
    in_line = f"\n   + {elective.name:<{width}}   {term(semester)}"
    show_success(f"Swapped electives{out_line}{in_line}{ects_note(plan)}")
