"""
The input helpers every menu uses. They keep asking until the answer is valid.

  ask_number   a whole number in a range
  ask_yes_no   y or n
  pause        wait for Enter, so a screen can be read
  show_menu    a numbered list with 0 (Back or Exit) at the bottom
  ask_menu     show_menu, then ask for a number

The error messages are only here, so every menu words them the same way.
"""

from planner.styling import APP_WIDTH, ARROW, ORANGE, RESET, fit, show_warning


# --- Basic questions ---

def ask_number(prompt, low, high):
    """Ask until the user types a whole number from low to high"""
    while True:
        print()
        answer = input(f"{ARROW}{prompt}{ORANGE}").strip()
        print(RESET, end="")
        # isdecimal(), not isdigit(): int() would crash on "²"
        if answer.isdecimal():
            number = int(answer)
            if number >= low and number <= high:
                return number
        if low == high:
            show_warning(f"Please enter {low}")
        else:
            show_warning(f"Please enter a number from {low} to {high}")


def ask_yes_no(prompt):
    """Ask until the user types y or n. Adds " (y/n): " to the question"""
    while True:
        print()
        answer = input(f"{ARROW}{prompt} (y/n): {ORANGE}").strip().lower()
        print(RESET, end="")
        if answer == "y":
            return True
        if answer == "n":
            return False
        show_warning("Please enter y or n")


def pause():
    """Wait for Enter so the screen can be read"""
    print()
    input(f"{ARROW}Press Enter to return{ORANGE}")
    print(RESET, end="")


# --- Menus ---

def show_menu(options, last_option):
    """Print options as 1, 2, 3 ... and 0 with last_option. Returns the highest number

    An option is a text, or a tuple that is fitted to the app's width:
      (left, right)          right text against the right edge
      (left, right, style)   the whole line in a style, e.g. DIM
    """
    # Numbers are right-aligned to the widest one, so " 9." and "10." line up
    digits = len(str(len(options)))
    # "10. " takes digits + 2 characters, the rest is for the option
    width = APP_WIDTH - digits - 2

    # 1, 2, 3 ... then 0 at the bottom
    number = 0
    for option in options:
        number = number + 1
        if isinstance(option, tuple):
            # A third item is the style of the whole line, e.g. DIM
            style = ""
            if len(option) > 2:
                style = option[2]
            print(f"{number:>{digits}}. {style}{fit(option[0], option[1], width)}{RESET}")
        else:
            print(f"{number:>{digits}}. {option}")

    print(f"{0:>{digits}}. {last_option}")
    return number


def ask_menu(options, note="", last_option="Back"):
    """Show the menu and return the number the user picks (0 = Back or Exit)"""
    highest = show_menu(options, last_option)
    if note != "":
        print(f"\n{note}")
    # Only option 0: there is no range to show
    if highest == 0:
        prompt = "Choose an option (0): "
    else:
        prompt = f"Choose an option (0-{highest}): "
    return ask_number(prompt, 0, highest)
