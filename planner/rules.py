"""
Checking the plan and showing the progress towards 180 ECTS.

Owner: Hugo (Check and save)
User stories:
  7. Check my plan and list every problem            (Step 8)
  9. Progress towards 180 ECTS                       (Step 9)

US7 checks — return warning texts; an empty list means the plan is OK:
  - a specialisation is chosen
  - electives reach 12 ECTS
  - no unknown specialisation or elective ids (my_plan.json can be hand-edited)
  - no duplicate electives
  - no more than 12 elective ECTS

US9 builds the progress line on the degree plan screen:
the ECTS so far out of 180, as a bar and a percentage (rounded down).

Both US7 and US9 live in this file.
"""

from planner.styling import show_success, show_warning

# A complete plan needs exactly this many elective ECTS
# (data/electives.json: info.elective_ects_required)
REQUIRED_ELECTIVE_ECTS = 12

# At most this many elective ECTS in one semester
MAX_ELECTIVE_ECTS_PER_SEMESTER = 6

# The total counts a chosen specialisation as one 36-ECTS block
# (data/specialisations.json: ects)
SPECIALISATION_ECTS = 36
TOTAL_ECTS = 180
BAR_WIDTH = 20


# --- Wording shared by US7 and US9 ---

def elective_line(total):
    """Return the line about missing or extra elective ECTS, or None."""
    if total < REQUIRED_ELECTIVE_ECTS:
        missing = REQUIRED_ELECTIVE_ECTS - total
        return (
            f"Electives: {total}/{REQUIRED_ELECTIVE_ECTS} ECTS"
            f" — {missing} ECTS missing"
        )
    if total > REQUIRED_ELECTIVE_ECTS:
        extra = total - REQUIRED_ELECTIVE_ECTS
        return (
            f"Electives: {total}/{REQUIRED_ELECTIVE_ECTS} ECTS"
            f" — {extra} ECTS over the limit"
        )
    return None


# --- US7: check the plan ---

def check_plan(plan, specialisations, electives):
    """Return every problem with the plan. An empty list means it is OK."""
    problems = []

    # Sets of the ids that actually exist, so each lookup is one line
    known_specialisations = set()
    for specialisation in specialisations:
        known_specialisations.add(specialisation.id)

    known_electives = set()
    for elective in electives:
        known_electives.add(elective.id)

    # 1. A specialisation is chosen, and it exists
    if plan.specialisation_id is None:
        problems.append("No specialisation chosen")
    elif plan.specialisation_id not in known_specialisations:
        problems.append(
            f"Unknown specialisation id: {plan.specialisation_id}"
        )

    # 2. The electives add up to exactly 12 ECTS
    total = plan.total_elective_ects()
    line = elective_line(total)
    if line is not None:
        problems.append(line)

    # 3. Every elective id exists in the catalogue
    for elective in plan.electives:
        if elective.id not in known_electives:
            problems.append(f"Unknown elective id: {elective.id}")

    # 4. No elective is chosen twice
    counts = {}
    names = {}
    for elective in plan.electives:
        counts[elective.id] = counts.get(elective.id, 0) + 1
        names[elective.id] = elective.name
    for elective_id, count in counts.items():
        if count > 1:
            problems.append(
                f"Elective listed twice: {names[elective_id]}"
            )

    return problems


def show_plan_problems(plan, specialisations, electives):
    """US7: print every problem with the plan, or a success message."""
    problems = check_plan(plan, specialisations, electives)
    if not problems:
        show_success("Your plan is complete (180/180 ECTS)")
    else:
        for problem in problems:
            show_warning(problem)


# --- US9: progress towards 180 ECTS ---

def find_specialisation(plan, specialisations):
    """Return the chosen specialisation, or None."""
    for specialisation in specialisations:
        if specialisation.id == plan.specialisation_id:
            return specialisation
    return None


def plan_total(plan, modules, specialisations):
    """Return the ECTS the plan reaches so far, out of 180."""
    total = 0
    for module in modules:
        total = total + module.ects

    # An unknown or missing specialisation counts as not chosen yet
    specialisation = find_specialisation(plan, specialisations)
    if specialisation is not None:
        total = total + SPECIALISATION_ECTS

    total = total + plan.total_elective_ects()
    return total


def progress_bar(total, maximum=TOTAL_ECTS, width=BAR_WIDTH):
    """Return a bar like [###---], rounded down and at most width long.
    Also used for the electives counter (maximum and width 12)."""
    filled = total * width // maximum
    # A hand-edited my_plan.json can go above 180 ECTS
    if filled > width:
        filled = width
    empty = width - filled
    return "[" + "#" * filled + "-" * empty + "]"


def progress_line(plan, modules, specialisations):
    """Return the progress line towards 180 ECTS."""
    total = plan_total(plan, modules, specialisations)
    percent = total * 100 // TOTAL_ECTS
    return (f"Total {progress_bar(total)} {total}/{TOTAL_ECTS} ECTS "
            f"({percent}%)")
