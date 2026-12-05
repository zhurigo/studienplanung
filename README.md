# studienplanung — BIT Study Planner

An interactive command-line tool that helps FHNW Business Information Technology (BIT) students choose a specialisation and 12 ECTS of electives, then shows the whole degree plan and the progress towards 180 ECTS.

## The problem

In the BIT programme you pick one of three specialisations and 12 ECTS of electives (each elective is worth 2, 3, 5 or 6 ECTS, so the number you pick varies), but the information needed to decide is spread across the FHNW programme page and many individual module descriptions. It is also hard to see how a single swap changes the whole 180-ECTS plan. This tool brings the choices into one place and keeps the plan consistent as you change it.

## What it does

- **Shows the degree plan**: all modules per semester with your specialisation and electives in place, filterable by group (e.g. Information Technology).
- **Lets you explore and choose** a specialisation in one view (Business Analytics and Data Science, Digital Business Management, Digital Trust): see its modules and careers, then choose it. Electives are browsed by category.
- **Builds your plan**: one specialisation (6 modules × 6 ECTS = 36 ECTS) plus 12 ECTS of electives (any mix of 2, 3, 5 or 6 ECTS, at most 6 per semester, from semester 2 on), with an ECTS counter that stops at 12.
- **Lets you change it**: swap an elective that doesn't fit for one you have, move one to another semester, or remove it; the plan changes with it.
- **Shows your progress**: a progress bar toward 180 ECTS under the degree plan, with what is still to fill.
- **Checks and saves**: warns about problems in the plan and saves it to `my_plan.json`.

## Scope (MVP)

| In                                                                | Out                                                               |
| ----------------------------------------------------------------- | ----------------------------------------------------------------- |
| Console application (interactive, with input validation)          | Graphical or web interface                                        |
| Browsing the degree plan, filtered by group                       | Questionnaire-based specialisation suggestion (planned after MVP) |
| Choosing one specialisation and 12 ECTS of electives              | Languages of instruction other than English                       |
| Degree plan per semester that updates with every change           | Official specialisation modules (names are placeholders)          |
| Plan check and progress towards 180 ECTS                          | Multiple users or accounts                                        |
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

## Project management

The team plans and tracks its work on a shared **Microsoft Loop task board**: one row per task, with the columns Task · Owner · Deadline · Progress. Every task, fix and discussion point goes on the board, and each member updates their own tasks. The board is the team's single to-do list.

Board: [studienplanung tasks (Microsoft Loop)](https://loop.cloud.microsoft/p/eyJ3Ijp7InUiOiJodHRwczovL2ZobnczNjUuc2hhcmVwb2ludC5jb20vP25hdj1jejBsTWtZbVpEMWlJVEJUYmpabGRUVTNPVEEyUTJrdExYQnVVRzF2V2tWNmIzbzFhUzFzYkVwUGRGOTRRV1V0WTA5M1NrcFZWMWRZVW5GcVowMVNTbGgyYVdGWFNUWXlNekFtWmowd01WbExRbGMyU0U5R1dGcE9WMGd6V1VJeVJrVXpXRFpWUWxaUVVVeFlXVGRKSm1NOUptWnNkV2xrUFRFJTNEIiwiciI6ZmFsc2V9LCJwIjp7InUiOiJodHRwczovL2ZobnczNjUuc2hhcmVwb2ludC5jb20vOmZsOi9yL2NvbnRlbnRzdG9yYWdlL0NTUF83YWZhMjlkMS03YmVlLTRlZjctODI4Yi1lZmE5OWNmOWE4NjQvRG9rdW1lbnRiaWJsaW90aGVrL0xvb3BBcHBEYXRhL1VudGl0bGVkLmxvb3A_ZD13ODY4ZmVhYWE5YzQ3NDVhYzkxZmI0ZDA4MWQxNzg2ZmEmY3NmPTEmd2ViPTEmbmF2PWN6MGxNa1pqYjI1MFpXNTBjM1J2Y21GblpTVXlSa05UVUY4M1lXWmhNamxrTVMwM1ltVmxMVFJsWmpjdE9ESTRZaTFsWm1FNU9XTm1PV0U0TmpRbVpEMWlJVEJUYmpabGRUVTNPVEEyUTJrdExYQnVVRzF2V2tWNmIzbzFhUzFzYkVwUGRGOTRRV1V0WTA5M1NrcFZWMWRZVW5GcVowMVNTbGgyYVdGWFNUWXlNekFtWmowd01WbExRbGMyU0U1TE5VdElXVTFTTkRSV1VrTmFSRFl5VGtKQlQxSlFRbGd5Sm1NOUpUSkdKbVpzZFdsa1BURW1ZVDFNYjI5d1FYQndKbkE5SlRRd1pteDFhV1I0SlRKR2JHOXZjQzF3WVdkbExXTnZiblJoYVc1bGNnJTNEJTNEIiwiciI6ZmFsc2V9LCJpIjp7ImkiOiI2MTUyNmI0OS0zZWE0LTRlZmYtYTVlYy02MTc2MWJmYTcwNTQifX0) (needs an FHNW Microsoft 365 login and an invitation to the board)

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
| Hugo (Check and save) | 9   | As a student, I want to see how far my plan is towards the 180 ECTS of the degree, so that I can see at a glance how much is still open.                                             | Interactive                   |

## Project requirements

| Criterion            | Where                                            | Description                                                |
| -------------------- | ------------------------------------------------ | ---------------------------------------------------------- |
| Interactive console  | main.py, planner/prompts.py                      | Menu loop until 0; ask_number(), ask_yes_no(), ask_menu()  |
| Data validation      | prompts.py, rules.py, storage.py, data_loader.py | Input, loaded file, data files                             |
| File reading/writing | data_loader.py, storage.py                       | Reads, saves and loads json files                          |

## How it works

A step-by-step walkthrough of a typical session. Every menu takes a number; anything else is asked again.

### Step 1: Start and welcome

The app loads the data files from the `data/` folder and shows how much it found. If a file is missing or broken, it prints an error and stops.

```
╔═════════════════════════════════════════════════════════════════════════╗
║                                                                         ║
║                                                                         ║
║                    Welcome to the BIT Study Planner                     ║
║                                                                         ║
║            FHNW School of Business · Academic year 2026/2027            ║
║                                                                         ║
║                                                                         ║
╚═════════════════════════════════════════════════════════════════════════╝

Loaded 28 modules, 3 specialisations and 52 electives
```

### Step 2: Load a saved plan

If a saved plan (`my_plan.json`) exists, the app asks whether to load it and shows what it holds.

```
❯❯ A saved plan was found. Load it? (y/n): y

✅ Plan loaded

   Specialisation: Business Analytics and Data Science
   Electives:      12/12 ECTS

     German Basic A1                                S3 · HS 2027     3 ECTS
     Spanish intensive course A1/A2                 S4 · FS 2028     6 ECTS
     Italian A1                                     S5 · HS 2028     3 ECTS
```

### Step 3: Main menu

The main menu comes back after every action. In every menu, `0` goes back one level (on the main menu it exits). Menus two or more levels deep also offer `00` to jump straight back to the main menu; changes that are not saved yet stay in the plan.

```
---------------------------------------------------------------------------
                                 Main menu
---------------------------------------------------------------------------

1. View degree plan
2. Save plan
0. Exit

❯❯ Choose an option (0-2): abc

❗️ Please enter a number from 0 to 2
```

### Step 4: View degree plan

Shows all eight semesters with their season, year and ECTS, including your specialisation and electives. Open slots are dim placeholders. Under the plan: the progress towards 180 ECTS and every problem the plan check finds, then the menu for the next three steps.

```
Semester 6  FS 2029 · 18 ECTS

  Topics in Business Information Technology         Student Work     6 ECTS
  Python / R                                        Specialisation   6 ECTS
  Web Analytics                                     Specialisation   6 ECTS

Semester 7  HS 2029 · 21 ECTS

  Practical Project                                 Student Work     9 ECTS
  AI / Machine Learning                             Specialisation   6 ECTS
  Big Data                                          Specialisation   6 ECTS

Semester 8  FS 2030 · 24 ECTS

  Bachelor Thesis                                   Student Work    12 ECTS
  BADS Module 5                                     Specialisation   6 ECTS
  BADS Module 6                                     Specialisation   6 ECTS

Total [##################--] 168/180 ECTS (93%)

❗️ Electives: 0/12 ECTS — 12 ECTS missing

1. Filter
2. Specialisation
3. Electives
0. Back
```

The progress bar and percentage are rounded down. With no specialisation or electives yet, the plan check lists those as missing too.

### Step 5: Filter by group

Shows only the modules of one group, with their semester.

```
---------------------------------------------------------------------------
                                  Filter
---------------------------------------------------------------------------
                      Pick a group to see its modules

 1. Foundation                                                       24 ECTS
 2. Business Administration                                          21 ECTS
 3. Business Information Technology                                  33 ECTS
 4. Information Technology                                           27 ECTS
 5. Student Work                                                     27 ECTS
 6. Specialisation                                                   36 ECTS
 7. Electives                                                        12 ECTS
 0. Back
00. Main menu

❯❯ Choose an option (0-7): 4

---------------------------------------------------------------------------
                          Information Technology
---------------------------------------------------------------------------
                                  27 ECTS

  S1  Programming Foundations                                        6 ECTS
  S2  Advanced Programming                                           6 ECTS
  S3  Database Technology                                            6 ECTS
  S4  Web-based Applications                                         6 ECTS
  S5  IT Security                                                    3 ECTS

❯❯ Press Enter to return
```

With no electives selected yet, the Electives filter says:
```

---------------------------------------------------------------------------
                                 Electives
---------------------------------------------------------------------------

No electives have been selected yet

❯❯ Press Enter to return
```

### Step 6: Specialisation (explore and choose)

Exploring and choosing a specialisation happen in one view. Lists the three specialisations. Pick one to see its focus, its modules in semesters 6 to 8 and possible careers, then answer `y` to choose it; the app goes back to the degree plan with the modules in place. A specialisation is 6 modules × 6 ECTS = 36 ECTS.

```
---------------------------------------------------------------------------
                              Specialisation
---------------------------------------------------------------------------
         Your specialisation fills semesters 6 to 8 with 36 ECTS.
         Pick one to see its modules and careers, then choose it.

 1. Business Analytics and Data Science
 2. Digital Business Management
 3. Digital Trust
 0. Back
00. Main menu

⚠️  No specialisation selected yet

❯❯ Choose an option (0-3): 3

---------------------------------------------------------------------------
                               Digital Trust
---------------------------------------------------------------------------
          Cybersecurity, data protection, IS audit and compliance

Semester 6  FS 2029 · 12 ECTS

  IS Auditing and Compliance                        Specialisation   6 ECTS
  DT Module 4                                       Specialisation   6 ECTS

Semester 7  HS 2029 · 12 ECTS

  Cybersecurity Management                          Specialisation   6 ECTS
  Data Protection and Privacy                       Specialisation   6 ECTS

Semester 8  FS 2030 · 12 ECTS

  DT Module 5                                       Specialisation   6 ECTS
  DT Module 6                                       Specialisation   6 ECTS

Possible careers:

  • Cybersecurity Consultant
  • IS and IT Consultant
  • Compliance Officer
  • IS and IT Auditor

❯❯ Choose Digital Trust as your specialisation? (y/n): y

✅ Specialisation set to Digital Trust
```

Your plan holds one specialisation. Picking a different one later asks before replacing it:

```
❯❯ Replace Digital Trust with Business Analytics and Data Science? (y/n): n

🔒 Kept Digital Trust
```

### Step 7: Plan electives

Electives must add up to exactly 12 ECTS, at most 6 ECTS per semester, in any semester from 2 to 8 where the elective is taught (HS = autumn = odd semesters, FS = spring = even ones). First pick a category, then an elective, then its semester; only semesters in its term with room are offered. You can't pick the same elective twice (✓ marks the ones you have). With no electives yet, the menu only offers `1. Add an elective` and shows `⚠️ No electives selected yet`.

```
---------------------------------------------------------------------------
                              Plan electives
---------------------------------------------------------------------------
              12 ECTS in total, at most 6 ECTS per semester.
        Any semester from 2 to 8 in the elective's term (HS or FS).
                        Swap one if it doesn't fit.

Selected: 6/12 ECTS

  German Basic A1                                   S3 · HS 2027     3 ECTS
  Italian A1                                        S5 · HS 2028     3 ECTS

 1. Add an elective
 2. Move an elective
 3. Remove an elective
 0. Back
00. Main menu

❯❯ Choose an option (0-3): 1

 1. Languages (13)
 2. Technology (19)
 3. Business and Management (7)
 4. Job Reflection (2)
 5. Society and Culture (11)
 0. Back
00. Main menu

❯❯ Choose an option (0-5): 1

                                                      ECTS  Term   Campus
 1. Chinese Basic Communication A1                    3     HS/FS  OL WI
 ...
 5. German Basic A1 ✓                                 3     HS/FS  OL
 6. Italian A1 ✓                                      3     HS/FS  BS WI
 ...
10. Spanish A1                                        3     HS/FS  BS OL WI
 ...
13. Spanish intensive course A1/A2                    6     FS     OL WI
 0. Back
00. Main menu

❯❯ Choose an option (0-13): 10

In which semester would you like to take Spanish A1 (HS/FS)?

 1. Semester 2                                             FS 2027   year 1
 2. Semester 3                                             HS 2027   year 2
 3. Semester 4                                             FS 2028   year 2
 ...
 0. Back
00. Main menu

❯❯ Choose an option (0-7): 3

✅ Added Spanish A1  S4 · FS 2028

⏳ Electives [#########---]  9/12 ECTS
```

When an elective doesn't fit, the app says why and offers to swap it for one you already have (`n` keeps your plan as it is):

```
❯❯ Choose an option (0-13): 13

❗️ Only 3 ECTS left, that would make 15/12 ECTS

❯❯ Swap it for one of your electives? (y/n): y

Which elective would you like to swap for Spanish intensive course
A1/A2?

 1. German Basic A1                                 S3 · HS 2027     3 ECTS
 2. Spanish A1                                      S4 · FS 2028     3 ECTS
 3. Italian A1                                      S5 · HS 2028     3 ECTS
 0. Back
00. Main menu

❯❯ Choose an option (0-3): 2

In which semester would you like to take Spanish intensive course
A1/A2 (FS)?

 1. Semester 2                                             FS 2027   year 1
 2. Semester 4                                             FS 2028   year 2
 3. Semester 6                                             FS 2029   year 3
 4. Semester 8                                             FS 2030   year 4
 0. Back
00. Main menu

❯❯ Choose an option (0-4): 2

✅ Swapped electives
   - Spanish A1                       S4 · FS 2028
   + Spanish intensive course A1/A2   S4 · FS 2028

💯 Electives [############]  12/12 ECTS
```

**Move** puts an elective in another semester with room. Pick the elective first, then its new semester:

```
❯❯ Choose an option (0-3): 2

---------------------------------------------------------------------------
                             Move an elective
---------------------------------------------------------------------------
                Pick an elective and a new semester for it

 1. Spanish A1                                      S4 · FS 2028     3 ECTS
 2. Italian A1                                      S5 · HS 2028     3 ECTS
 0. Back
00. Main menu

❯❯ Choose an option (0-2): 1

In which semester would you like to take Spanish A1 (HS/FS)?

 1. Semester 2                                             FS 2027   year 1
 2. Semester 3                                             HS 2027   year 2
 3. Semester 5                                             HS 2028   year 3
 ...
 0. Back
00. Main menu

❯❯ Choose an option (0-6): 2

✅ Moved Spanish A1  S4 · FS 2028  ──→  S3 · HS 2027

⏳ Electives [######------]  6/12 ECTS
```

**Remove** takes an elective out of the plan straight away:

```
❯❯ Choose an option (0-3): 3

---------------------------------------------------------------------------
                            Remove an elective
---------------------------------------------------------------------------

Selected: 6/12 ECTS

 1. Spanish A1                                      S3 · HS 2027     3 ECTS
 2. Italian A1                                      S5 · HS 2028     3 ECTS
 0. Back
00. Main menu

❯❯ Choose an option (0-2): 1

✅ Removed Spanish A1  S3 · HS 2027

⏳ Electives [###---------]  3/12 ECTS
```

### Step 8: Save plan

Saves your plan to `my_plan.json` so it's there next time you start the app (Step 2).

```
❯❯ Choose an option (0-2): 2

✅ Plan saved to my_plan.json
```

### Step 9: Exit

If you changed something since the last save, the app offers to save first. Then it shows where your plan stands.

```
❯❯ Choose an option (0-2): 0

❯❯ You have unsaved changes. Save now? (y/n): y

✅ Plan saved to my_plan.json

---------------------------------------------------------------------------

                             Your plan so far

                       Specialisation  Digital Trust
                       Electives       12/12 ECTS
                       Degree          180/180 ECTS

                  Thanks for using the BIT Study Planner
                  Good luck with your studies at FHNW 🍀

---------------------------------------------------------------------------
```

> **Note:** Electives come from the FHNW module descriptions (HS26 and FS27): regular BIT courses, language courses. The official rule allows 2, 3, 5 or 6 ECTS; some values here are from the old curriculum and are rounded to 3/6 pending the source data. Specialisation modules are placeholders following the module overview (6 modules × 6 ECTS = 36 ECTS: two in autumn, semester 7, and four in spring, semesters 6 and 8) and are marked `"provisional": true` in `data/specialisations.json`; the official lists are expected early 2027.

## Sources

- FHNW module descriptions: https://modulbeschreibungen.webapps.fhnw.ch/
- FHNW Bachelor in Business Information Technology: https://www.fhnw.ch/en/business/degree-programmes/offerings/programmes/bachelor-in-business-information-technology

## Use of AI

studienplanung is not AI generated and every member can explain their own code. In the context of the project, AI was used mainly as a coding companion tool for brainstorming on ideas, debugging, linting and code reviewing.

## License

© 2026 Angelica Bertalli, Thalita dos Reis, Hugo Antero. All rights reserved.
The source is public for assessment in the FHNW Programming Foundations module. No permission is granted to use, copy, modify or distribute it.
