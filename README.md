# studienplanung — BIT Study Planner

An interactive command-line tool that helps FHNW Business Information Technology (BIT) students choose a specialisation and 12 ECTS of electives, then generates a personal 180-ECTS study roadmap.

## The problem

In the BIT programme you pick one of three specialisations and 12 ECTS of electives (each elective is worth 2, 3, 5 or 6 ECTS, so the number you pick varies), but the information needed to decide is spread across the FHNW programme page and many individual module descriptions. It is also hard to see how a single swap changes the whole 180-ECTS plan. This tool brings the choices into one place and keeps the plan consistent as you change it.

## What it does

- **Shows the degree plan**: all modules per semester, filterable by group (e.g. Information Technology).
- **Lets you explore** the three specialisations (Business Analytics and Data Science, Digital Business Management, Digital Trust) and the elective categories.
- **Builds your plan**: one specialisation (36 ECTS — 30 core modules plus 6 flexible) plus 12 ECTS of electives (any mix of 2, 3, 5 or 6 ECTS), with an ECTS counter that stops at 12.
- **Lets you swap**: remove an elective and add another in its place (swap = remove, then add); the roadmap changes with it.
- **Shows your roadmap**: your personal 180-ECTS plan per semester, with your specialisation and electives in place, the remaining elective ECTS flagged as still to fill, and a progress bar toward 180.
- **Checks and saves**: warns about problems in the plan and saves it to `my_plan.json`.

## Scope (MVP)

| In                                                                | Out                                                               |
| ----------------------------------------------------------------- | ----------------------------------------------------------------- |
| Console application (interactive, with input validation)          | Graphical or web interface                                        |
| Browsing the degree plan, filtered by group                       | Questionnaire-based specialisation suggestion (planned after MVP) |
| Choosing one specialisation and 12 ECTS of electives              | Languages of instruction other than English                       |
| Full 180-ECTS roadmap per semester that updates with every change | Official specialisation modules (names are placeholders)          |
| Plan check and personal roadmap                                   | Multiple users or accounts                                        |
| Save / load of a single plan (`my_plan.json`)                     |                                                                   |

## How to run

Requires Python 3.12 or newer.

```bash
# 1. Create the virtual environment (first time only)
python3.12 -m venv .venv

# 2. Activate it
source .venv/bin/activate        # macOS / Linux
.venv\Scripts\activate           # Windows

# 3. Start the planner
python main.py

# Run the tests
python -m unittest discover tests
```

The app reads its curriculum data from the `data/` folder on start-up. If a file is missing or broken it prints an error and stops.

```
studienplanung/
├── main.py          # entry point and main menu
├── planner/         # planning logic
├── data/            # modules, specialisations and electives
├── docs/            # user stories with acceptance criteria
├── tests/
└── my_plan.json     # your saved plan (created on first save)
```

### Libraries used

The app uses only the Python standard library.

- the app: json, pathlib, sys
- the tests: unittest (incl. unittest.mock), tempfile, io, contextlib, subprocess, types
- no requirements.txt, no pip install

## Team

| Member            | GitHub           | Area           | User stories |
| ----------------- | ---------------- | -------------- | ------------ |
| Angelica Bertalli | `angio-eng`      | Browse         | 1, 2, 3      |
| Thalita dos Reis  | `ThalitadosReis` | Plan           | 4, 5, 6      |
| Hugo Antero       | `zhurigo`        | Check and save | 7, 8, 9      |

## User roles

| Role    | Description           |
| ------- | --------------------- |
| Student | Part-time BIT student |

## User stories

Each team member implements three user stories. The last column shows which course requirement the story demonstrates. The acceptance criteria for every story are in [docs/user_stories.md](docs/user_stories.md).

| Owner                 | #   | User story                                                                                                                                                                           | Course requirement shown      |
| --------------------- | --- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ----------------------------- |
| Angelica (Browse)     | 1   | As a student, I want to see all modules per semester so that I know what's coming.                                                                                                   | Interactive, file reading     |
| Angelica (Browse)     | 2   | As a student, I want to filter modules by group (e.g. Information Technology) so that I see where my ECTS come from.                                                                 | Interactive, input validation |
| Angelica (Browse)     | 3   | As a student, I want to explore the three specialisations so that I can compare them.                                                                                                | Interactive, file reading     |
| Thalita (Plan)        | 4   | As a student, I want to choose one specialisation and have it stored in my plan, so that I can plan my electives around it.                                                          | Input validation              |
| Thalita (Plan)        | 5   | As a student, I want to pick electives with an ECTS counter so that I don't go over 12.                                                                                              | Input validation              |
| Thalita (Plan)        | 6   | As a student, I want to remove or swap an elective so that I can change my plan.                                                                                                     | Input validation              |
| Hugo (Check and save) | 7   | As a student, I want the app to check my current plan (built in the app or loaded from `my_plan.json`) and warn me about problems, so that I can fix them before I finalise my plan. | Data validation               |
| Hugo (Check and save) | 8   | As a student, I want to save and load my plan so that it is there next time.                                                                                                         | File writing and reading      |
| Hugo (Check and save) | 9   | As a student, I want to see my personal 180-ECTS roadmap per semester, with my specialisation and electives in place, so that I can see how my choices fit into my studies.          | Interactive                   |

## Project requirements

| Criterion            | Where                                            | Description                                                |
| -------------------- | ------------------------------------------------ | ---------------------------------------------------------- |
| Interactive console  | main.py, planner/prompts.py                      | Menu loop until 0; ask_number(), ask_yes_no(), show_menu() |
| Data validation      | prompts.py, rules.py, storage.py, data_loader.py | Input, loaded file, data files                             |
| File reading/writing | data_loader.py, storage.py                       | Reads, saves and loads json files                          |

## How it works

A step-by-step walkthrough of a typical session.

### Step 1: Start and welcome

The app loads the data files from the `data/` folder and shows how much it found. If a file is missing or broken, it prints an error and stops.

```
╔════════════════════════════════════════════════════════════════════╗
║                                                                    ║
║                                                                    ║
║                  Welcome to the BIT Study Planner                  ║
║                                                                    ║
║         FHNW School of Business · Academic year 2026/2027          ║
║                                                                    ║
║                                                                    ║
╚════════════════════════════════════════════════════════════════════╝

Loaded 28 modules, 3 specialisations and 50 electives
```

### Step 2: Load a saved plan

If a saved plan (`my_plan.json`) exists, the app asks whether to load it. Answer `y` or `n`.

```
❯❯ A saved plan was found. Load it? (y/n): yes
❗️ Please enter y or n

❯❯ A saved plan was found. Load it? (y/n): y
✅ Plan loaded

     Specialisation: Business Analytics and Data Science
     Electives (12/12 ECTS):
       • Italian A1 (3 ECTS)
       • Italian A2 (3 ECTS)
       • Web 3.0: Gaming, Community & Cryptoassets (3 ECTS)
       • Japanese Basic A1.1 (3 ECTS)
```

### Step 3: Main menu

The main menu appears after every action. Enter the number of the option you want.

```
----------------------------------------------------------------------
                              Main menu
----------------------------------------------------------------------

1. View degree plan
2. Explore specialisations
3. Choose specialisation
4. Plan electives
5. Check my plan
6. Roadmap
7. Save plan
0. Exit

❯❯ Choose an option (0-7): abc
❗️ Please enter a number from 0 to 7

❯❯ Choose an option (0-7): 1
```

### Step 4: View degree plan

Shows all modules per semester with their group and ECTS, including your electives and specialisation. You can then filter by group.

```
----------------------------------------------------------------------
                             Degree plan
----------------------------------------------------------------------

Semester 1  HS 2026 · 24 ECTS

  Applied Mathematics 1                       Foundation       3 ECTS
  Statistics 1                                Foundation       3 ECTS
  Principles of Management                    Business Admin.  6 ECTS
  Digital Business                            BIT              6 ECTS
  Programming Foundations                     IT               6 ECTS
...

Total: 174/180 ECTS

Filter by group:
1. Foundation
2. Business Admin.
3. BIT
4. IT
5. Student Work
6. Specialisation
7. Electives
0. Back

❯❯ Choose an option (0-7): 4

Information Technology (27 ECTS)
  S1  Programming Foundations                                   6 ECTS
  S2  Advanced Programming                                      6 ECTS
  S3  Database Technology                                       6 ECTS
  S4  Web-based Applications                                    6 ECTS
  S5  IT Security                                               3 ECTS

❯❯ Press Enter to return
```

### Step 5: Explore specialisations

Lists the three specialisations. Pick one to see its focus, its modules per semester and career paths.

```
----------------------------------------------------------------------
                       Explore specialisations
----------------------------------------------------------------------

1. Business Analytics and Data Science
2. Digital Business Management
3. Digital Trust
0. Back

❯❯ Choose an option (0-3): 3

----------------------------------------------------------------------
                            Digital Trust
----------------------------------------------------------------------

Cybersecurity, data protection, IS audit and compliance

Semester 6

  IS Auditing and Compliance                                    6 ECTS
  DT Module 4                                                   6 ECTS

Semester 7

  Cybersecurity Management                                      6 ECTS
  Data Protection and Privacy                                   6 ECTS
  DT Module 5                                                   3 ECTS

Semester 8

  DT Module 6                                                   3 ECTS

Total: 30 ECTS

Possible careers:
  • Cybersecurity Consultant
  • IS and IT Consultant
  • Compliance Officer
  • IS and IT Auditor

❯❯ Press Enter to return
```

### Step 6: Choose specialisation

Your plan can hold one specialisation. If you already chose one, the app asks before replacing it.

```
----------------------------------------------------------------------
                        Choose specialisation
              Your specialisation fills semesters 6 to 8
----------------------------------------------------------------------

   ╭──────────────────────────────────────────────────────────────╮
   │                           Selected                           │
   │                                                              │
   │                        Digital Trust                         │
   ╰──────────────────────────────────────────────────────────────╯

1. Business Analytics and Data Science
2. Digital Business Management
3. Digital Trust
0. Back

❯❯ Choose an option (0-3): 5
❗️ Please enter a number from 0 to 3

❯❯ Choose an option (0-3): 1

❯❯ Replace it with Business Analytics and Data Science? (y/n): n
🔒 Kept Digital Trust
```

### Step 7: Plan electives

Add or remove electives. First pick a category, then a module; each elective shows its ECTS, term (HS = autumn, FS = spring) and campus. Electives are worth 2, 3, 5 or 6 ECTS each, so the number you pick varies — the total must reach exactly 12 ECTS. The counter never goes above 12 ECTS, and you can't pick the same elective twice. If an elective doesn't fit, the app offers to swap it straight away for one you already have.

```
----------------------------------------------------------------------
                            Plan electives
          Must add up to 12 ECTS. Swap one if it doesn't fit
----------------------------------------------------------------------

   ╭──────────────────────────────────────────────────────────────╮
   │                     Selected: 6/12 ECTS                      │
   │                                                              │
   │ • German Basic A1                                S3   3 ECTS │
   │ • Italian A1                                     S5   3 ECTS │
   ╰──────────────────────────────────────────────────────────────╯

1. Add an elective
2. Remove an elective
0. Back

❯❯ Choose an option (0-2): 1

----------------------------------------------------------------------
                              Categories
                 Pick a category to see its electives
----------------------------------------------------------------------

1. Languages (13)
2. Technology (17)
3. Business and Management (7)
4. Job Reflection (2)
5. Society and Culture (11)
0. Back

❯❯ Choose an option (0-5): 1

----------------------------------------------------------------------
                              Languages
                       HS = autumn, FS = spring
            BS Basel · OL Olten · WI Windisch · ON Online
----------------------------------------------------------------------

                                                 ECTS  Term   Campus
 1. Chinese Basic Communication A1               3     HS/FS  OL WI
 2. Chinese Basic Communication A2               3     HS     OL
 3. French B1-B2                                 3     HS     OL
 4. French B2-C1                                 3     FS     OL
 5. German Basic A1                              3     HS/FS  OL
 6. Italian A1                                   3     HS/FS  BS WI
 7. Italian A2                                   3     FS     WI
 8. Japanese Basic A1.1                          3     HS/FS  BS
 9. Russian Basic A1.1                           3     FS     WI
10. Spanish A1                                   3     HS/FS  BS OL WI
11. Spanish A2                                   3     HS/FS  OL WI
12. Spanish B1                                   3     HS/FS  OL
13. Spanish intensive course A1/A2               6     FS     OL WI
 0. Back

❯❯ Choose an option (0-13): 14
❗️ Please enter a number from 0 to 13

❯❯ Choose an option (0-13): 10

In which semester would you like to take Spanish A1 (HS/FS)?

1. Semester 4                                         FS 2028   year 2
2. Semester 6                                         FS 2029   year 3
0. Back

❯❯ Choose an option (0-2): 1
✅ Added Spanish A1 to semester 4
   ▰▰▰▰▰▰▰▰▰▱▱▱  9/12 ECTS
```

Only the free semesters of the elective's season are offered: HS = autumn (3, 5), FS = spring (4, 6), and each semester holds one elective.
The degree plan then shows the elective in that semester.

When an elective doesn't fit, you can swap it for one you already have (`n` keeps your plan as it is):

```
❯❯ Choose an option (0-13): 13
❗️ Only 3 ECTS left, that would make 15/12 ECTS

❯❯ Swap it for one of your electives? (y/n): y

Which elective would you like to swap for Spanish intensive course
A1/A2?

1. German Basic A1                                         S3   3 ECTS
2. Spanish A1                                              S4   3 ECTS
3. Italian A1                                              S5   3 ECTS
0. Back

❯❯ Choose an option (0-3): 2

In which semester would you like to take Spanish intensive course
A1/A2 (FS)?

1. Semester 4                                         FS 2028   year 2
2. Semester 6                                         FS 2029   year 3
0. Back

❯❯ Choose an option (0-2): 1
✅ Swapped electives
   - Spanish A1                       S4
   + Spanish intensive course A1/A2   S4
   ▰▰▰▰▰▰▰▰▰▰▰▰  12/12 ECTS
```

### Step 8: Check my plan

Checks your current plan and prints one line per problem, or confirms that the plan is complete.

```
----------------------------------------------------------------------
                              Plan check
----------------------------------------------------------------------

❗️ Electives: 9/12 ECTS — 3 ECTS missing

❯❯ 1 warning. Press Enter to return
```

When nothing is wrong:

```
----------------------------------------------------------------------
                              Plan check
----------------------------------------------------------------------

✅ Your plan is complete (180/180 ECTS)

❯❯ Press Enter to return
```

### Step 9: Personal roadmap

Shows your personal 180-ECTS roadmap per semester, with your specialisation and electives in place, plus a total progress bar toward 180 ECTS. The percentage and the bar length are rounded down (177/180 shows as 98%, and a 20-character bar holds 19 `#`).

```
----------------------------------------------------------------------
                               Roadmap
----------------------------------------------------------------------

Semester 1
  Applied Mathematics 1                       Foundation       3 ECTS
  Statistics 1                                Foundation       3 ECTS
  Principles of Management                    Business Admin.  6 ECTS
  Digital Business                            BIT              6 ECTS
  Programming Foundations                     IT               6 ECTS
...

Semesters 6-8 (specialisation)
  Digital Trust modules                                       36 ECTS

Electives
  French B2-C1                                Elective         3 ECTS
  German Basic A1                             Elective         3 ECTS
  Spanish A2                                  Elective         3 ECTS
  Electives: 9/12 ECTS — 3 ECTS missing

Total  [###################-]  177/180 ECTS (98%)

❯❯ Press Enter to return
```

### Step 10: Save plan

Saves your plan to `my_plan.json` so it's there next time you start the app.

```
✅ Plan saved to my_plan.json
```

### Step 11: Exit

If you changed something since the last save, the app offers to save first.

```
❯❯ Choose an option (0-7): 0

❯❯ You have unsaved changes. Save now? (y/n): y
✅ Plan saved to my_plan.json

                Thanks for using the BIT Study Planner
                Good luck with your studies at FHNW 🍀
```

> **Note:** Electives come from the FHNW module descriptions (HS26 and FS27), limited to regular BIT and language courses. The official rule allows 2, 3, 5 or 6 ECTS; the values here are still rounded to 3/6 pending the source data. Specialisation modules are placeholders following the programme's recommended structure (30 core + 6 flexible, per the BIT administration); the official lists are expected early 2027.

## Sources

- FHNW module descriptions: https://modulbeschreibungen.webapps.fhnw.ch/
- FHNW Bachelor in Business Information Technology: https://www.fhnw.ch/en/business/degree-programmes/offerings/programmes/bachelor-in-business-information-technology

## Use of AI

studienplanung is not AI generated and every member can explain their own code. In the context of the project, AI was used mainly as a coding companion tool for brainstorming on ideas, debugging, linting and code reviewing.

## License

License

© 2026 Angelica Bertalli, Thalita dos Reis, Hugo Antero. All rights reserved.
The source is public for assessment in the FHNW Programming Foundations module. No permission is granted to use, copy, modify or distribute it.
