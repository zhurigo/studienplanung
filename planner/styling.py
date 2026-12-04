"""
The look of every screen: colours, widths, headers and messages
"""


# --- Colours ---

GREEN = "\033[32m"        # the ❯❯ arrow
ORANGE = "\033[38;5;215m"  # what the user types after a prompt
BOLD = "\033[1m"
ITALIC = "\033[3m"
DIM = "\033[2m"           # less important text, like the description under a header
RESET = "\033[0m"         # end every coloured or bold text with this
EMPTY = f"{DIM}{ITALIC}"  # a slot that is still to choose, e.g. "(select a specialisation)"

# Group colours in the degree plan
GROUP_COLOURS = {
    "Foundation": "\033[38;5;248m",                       # grey
    "Business Administration": "\033[38;5;68m",           # blue
    "Business Information Technology": "\033[38;5;228m",  # light yellow
    "Information Technology": "\033[38;5;210m",           # light red
    "Student Work": "\033[38;5;150m",                     # light green
    "Specialisation": "\033[38;5;117m",                   # light blue
    "Electives": "\033[38;5;147m",                        # light purple
}


# --- Widths ---

# Headers and lists all end at this edge
APP_WIDTH = 75

# Group label column in the degree plan, e.g. "Business Admin."
LABEL_WIDTH = 16


# --- Marks ---

# In front of every question
ARROW = f"{GREEN}❯❯{RESET} "

# In front of each message, printed by the show_ functions below
WARNING_MARK = "❗️ "
SUCCESS_MARK = "✅ "
KEPT_MARK = "🔒 "
ERROR_MARK = "❌ "
NOTE_MARK = "⚠️  "
COMPLETE_MARK = "💯 "
INCOMPLETE_MARK = "⏳ "


# --- Lines ---

def fit(left, right="", width=APP_WIDTH):
    """Left text, then right text against the right edge, e.g. fit("Italian A1", "3 ECTS")"""
    # Nothing on the right: no spaces to fill, so the line doesn't end in blanks
    if right == "":
        return left
    space = width - len(left) - len(right)
    # At least one space, so long text never touches the right side
    if space < 1:
        space = 1
    return left + " " * space + right


def visible(text):
    """The text without colour codes, to measure how wide it looks on screen"""
    for code in [GREEN, ORANGE, BOLD, ITALIC, DIM, RESET]:
        text = text.replace(code, "")
    return text


def wrap(text, width=APP_WIDTH):
    """Break the text between words, so no line is wider than width"""
    lines = []
    line = ""
    for word in text.split(" "):
        if line == "":
            line = word
        elif len(visible(line)) + 1 + len(visible(word)) <= width:
            line = line + " " + word
        else:
            lines.append(line)
            line = word
    lines.append(line)
    return "\n".join(lines)


def ects(value):
    """An ECTS value for a row, e.g. ' 3 ECTS', so 3 and 12 line up"""
    return f"{value:>2} ECTS"


def show_row(name, label, value, colour="", style=""):
    """Print a table row: name, group label and ECTS, as wide as the header"""
    # The name column fills what the label and the ECTS leave free
    width = APP_WIDTH - 2 - LABEL_WIDTH - len(ects(0))
    print(f"  {style}{name:<{width}}{RESET}"
          f"{colour}{label:<{LABEL_WIDTH}}{RESET}"
          f"{style}{ects(value)}{RESET}")


def show_bullet(left, right="", style=""):
    """Print an indented '• ' line as wide as the app. style colours the whole line"""
    # 2 spaces in front and 2 for "• ", so the right text still ends at the edge
    print(f"  {style}• {fit(left, right, APP_WIDTH - 4)}{RESET}")


def selected(name, right=""):
    """A dim menu option with a ✓, for something already in the plan"""
    return (name + " ✓", right, DIM)


# --- Headers ---

def show_header(title, description=""):
    """Start a new screen: the title between two lines, then an optional
    description, dim and italic. Use \\n for a second description line"""
    print()
    print("-" * APP_WIDTH)
    print(f"{title:^{APP_WIDTH}}")
    print("-" * APP_WIDTH)
    if description != "":
        for line in description.split("\n"):
            print(f"{EMPTY}{line:^{APP_WIDTH}}{RESET}")
    print()


def show_semester(semester, detail=""):
    """Bold 'Semester 3', with an optional dim detail after it, e.g. 'HS 2027 · 30 ECTS',
    then an empty line"""
    if detail == "":
        print(f"{BOLD}Semester {semester}{RESET}")
    else:
        print(f"{BOLD}Semester {semester}{RESET}  {DIM}{detail}{RESET}")
    print()


# --- Messages ---

def show_kept(message):
    """🔒 Nothing changed, e.g. 'Kept Digital Trust'"""
    print()
    print(f"{KEPT_MARK}{message}")


def show_success(message):
    """✅ Something was saved or changed"""
    print()
    print(f"{SUCCESS_MARK}{message}")


def show_warning(message):
    """❗️ The answer can't be used, e.g. 'Please enter a number from 0 to 4'"""
    print()
    # Long lines break at the app width, the next lines start under the text
    lines = []
    for line in str(message).split("\n"):
        lines.append(wrap(line.strip(), APP_WIDTH - 3))
    print(WARNING_MARK + "\n".join(lines).replace("\n", "\n   "))


def show_error(message):
    """❌ Something went wrong, e.g. a file that can't be read"""
    print()
    print(f"{ERROR_MARK}{message}")
