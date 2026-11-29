"""
The classes that hold the data.

Owner: whole team for the basic classes (CW 42), then
       Thalita adds the StudentPlan methods for stories 4, 5 and 6.

Classes:
  Module          name, semester, group, ects, project_based
  Specialisation  id, name, focus, modules, builds_on, careers
  Elective        id, name, category, ects, semester, campus
  StudentPlan     specialisation_id (one or none), electives (list),
                  elective_semesters (semester picked per elective)

StudentPlan methods:
  - choosing / replacing the specialisation         (story 4, Thalita)
  - adding an elective, max 12 ECTS, no doubles      (story 5, Thalita)
  - max 6 ECTS of electives per semester, 2 to 8     (story 5, Thalita)
  - moving or removing an elective                   (story 6, Thalita)
  - total elective ECTS                              (used by stories 7 and 9)

Useful: classes, or @dataclass from the dataclasses module
"""

# --- Data from the files ---

class Module:
    """One module of the degree plan (from data/modules.json)."""

    def __init__(self, name, semester, group, ects, project_based):
        self.name = name
        self.semester = semester
        self.group = group
        self.ects = ects
        self.project_based = project_based
        
class Specialisation:
    """One of the three specialisations (from data/specialisations.json)."""

    def __init__(self, id, name, focus, modules, builds_on, careers):
        self.id = id
        self.name = name
        self.focus = focus
        self.modules = modules
        self.builds_on = builds_on
        self.careers = careers


class Elective:
    """One elective module (from data/electives.json)."""

    def __init__(self, id, name, category, ects, semester, campus):
        self.id = id
        self.name = name
        self.category = category
        self.ects = ects
        self.semester = semester
        self.campus = campus


# --- The student's choices ---

# 12 ECTS of electives in total, max 6 per semester
MAX_ELECTIVE_ECTS = 12
MAX_ELECTIVE_ECTS_PER_SEMESTER = 6

# any semester except the first, if the term (HS/FS) fits
ELECTIVE_SEMESTERS = list(range(2, 9))


def fits_term(elective, semester):
    """True if the elective is taught in the semester's term.
    Odd semesters are autumn (HS), even ones spring (FS), HS/FS fits both."""
    if elective.semester == "HS/FS":
        return True
    if semester % 2 == 1:
        return elective.semester == "HS"
    return elective.semester == "FS"


class StudentPlan:
    """The student's plan: one specialisation (or none) and a list of electives."""

    def __init__(self):
        # a new plan starts empty
        self.specialisation_id = None
        self.electives = []
        # elective id -> semester the student picked
        self.elective_semesters = {}

    # --- US4 (Thalita) ---

    def choose_specialisation(self, specialisation_id):
        """Save the chosen specialisation, replacing any earlier one."""
        self.specialisation_id = specialisation_id

    # --- US5 (Thalita) ---

    def total_elective_ects(self):
        """Add up the ECTS of all chosen electives."""
        total = 0
        for elective in self.electives:
            total = total + elective.ects
        return total

    def ects_left(self):
        """How many elective ECTS can still be added before reaching 12."""
        return MAX_ELECTIVE_ECTS - self.total_elective_ects()

    def has_elective(self, elective_id):
        """True if the elective is already in the plan."""
        for elective in self.electives:
            if elective.id == elective_id:
                return True
        return False

    def add_elective(self, elective, semester=None):
        """Add the elective if it's new and still fits in 12 ECTS. Returns True if added.
        With a semester, it also has to fit the term and the 6 ECTS limit."""
        if self.has_elective(elective.id):
            return False
        if elective.ects > self.ects_left():
            return False
        if semester is not None:
            if not fits_term(elective, semester) or not self.fits_semester(elective, semester):
                return False
        self.electives.append(elective)
        if semester is not None:
            self.elective_semesters[elective.id] = semester
        return True

    def semester_of(self, elective_id):
        """The semester picked for the elective, or None if none was picked."""
        if elective_id in self.elective_semesters:
            return self.elective_semesters[elective_id]
        return None

    def semester_elective_ects(self, semester, without=None):
        """Elective ECTS in this semester, not counting the one swapped out."""
        total = 0
        for elective in self.electives:
            if elective is not without and self.semester_of(elective.id) == semester:
                total = total + elective.ects
        return total

    def fits_semester(self, elective, semester, without=None):
        """True if the elective still fits in the semester's ECTS limit."""
        return self.semester_elective_ects(semester, without) + elective.ects <= MAX_ELECTIVE_ECTS_PER_SEMESTER

    def fill_missing_semesters(self):
        """Give electives without a semester (old saved plans) the first one with room.
        HS = odd semesters, FS = even ones, HS/FS = any. If none has room, the first one of its term."""
        for elective in self.electives:
            if elective.id not in self.elective_semesters:
                # the semesters 2 to 8 in its term
                options = []
                for semester in ELECTIVE_SEMESTERS:
                    if fits_term(elective, semester):
                        options.append(semester)
                # the first one with room (max 6 ECTS)
                chosen = options[0]
                for semester in options:
                    if self.fits_semester(elective, semester):
                        chosen = semester
                        break
                self.elective_semesters[elective.id] = chosen

    # --- US6 (Thalita) ---

    def move_elective(self, elective_id, semester):
        """Put an elective that is already in the plan in another semester.
        Returns True if moved, False if the term or the 6 ECTS limit doesn't allow it."""
        for elective in self.electives:
            if elective.id == elective_id:
                # it leaves its old semester, so it doesn't count there
                if not fits_term(elective, semester) or not self.fits_semester(elective, semester, elective):
                    return False
                self.elective_semesters[elective_id] = semester
                return True
        return False

    def remove_elective(self, elective_id):
        """Remove the elective with this id from the plan."""
        for elective in self.electives:
            if elective.id == elective_id:
                self.electives.remove(elective)
                # Forget its semester too
                if elective_id in self.elective_semesters:
                    del self.elective_semesters[elective_id]
                return
