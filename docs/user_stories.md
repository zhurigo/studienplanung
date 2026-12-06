# studienplanung — User Stories

**Team:** Angelica Bertalli (`angio-eng`), Thalita dos Reis (`ThalitadosReis`), Hugo Antero (`zhurigo`)

Each team member implements three user stories. Every story follows the template
_As a ⟨role⟩, I want ⟨goal⟩, so that ⟨benefit⟩_ and has at least one acceptance criterion.

Acceptance criteria are written as _Given ⟨situation⟩, when ⟨action⟩, then ⟨expected result⟩_.

| #   | Owner    | Area           | Course criteria shown         |
| --- | -------- | -------------- | ----------------------------- |
| 1   | Angelica | Browse         | Interactive, file reading     |
| 2   | Angelica | Browse         | Interactive, input validation |
| 3   | Angelica | Browse         | Interactive, file reading     |
| 4   | Thalita  | Plan           | Input validation              |
| 5   | Thalita  | Plan           | Input validation              |
| 6   | Thalita  | Plan           | Input validation              |
| 7   | Hugo     | Check and save | Data validation               |
| 8   | Hugo     | Check and save | File writing and reading      |
| 9   | Hugo     | Check and save | Interactive                   |

## Angelica — Browse

### US1: See modules per semester

> As a student, I want to see all modules per semester so that I know what's coming.

**Acceptance criteria**

- **AC1** — _Happy path: the degree plan is shown, grouped by semester_
  - **Given** the modules are loaded from `data/`
  - **When** I choose "View degree plan" from the main menu
  - **Then** I can see all modules sorted by semester (1 to 8) with their name, group and ECTS
- **AC2** — _Data comes from the file_
  - **Given** `data/modules.json` is missing or contains invalid data
  - **When** I start the app
  - **Then** I see an error message with the file name and the app stops

### US2: Filter modules by group

> As a student, I want to filter modules by group (e.g. Information Technology) so that I see where my ECTS come from.

**Acceptance criteria**

- **AC1** — _Happy path: a valid group number is entered_
  - **Given** I chose "1. Filter" on the degree plan
  - **When** I choose 4 (IT)
  - **Then** I only see the IT modules with their semester and ECTS
- **AC2** — _Invalid input: a number outside the menu, or text instead of a number_
  - **Given** I chose "1. Filter" on the degree plan
  - **When** I enter a wrong number (e.g. `9`) or text (e.g. `abc`)
  - **Then** I see the message "Please enter a number from 0 to 7" and I can try again
- **AC3**
  - **Given** I chose "1. Filter" on the degree plan
  - **When** I press Enter without typing anything
  - **Then** I see "Please enter a number from 0 to 7" and I can try again; `0` returns to the degree plan and `00` to the main menu

### US3: Explore the specialisations

> As a student, I want to explore the three specialisations so that I can compare them.

**Acceptance criteria**

- **AC1** — _Happy path: the user picks a specialisation_
  - **Given** I am in "Specialisation"
  - **When** I choose `3`
  - **Then** I can see the Digital Trust specialisation with its ECTS, semesters, modules and career options
- **AC2** — _Invalid input: a number outside 0-3_
  - **Given** I am in "Specialisation"
  - **When** I enter a number that is not between 0 and 3, or I enter text
  - **Then** the app shows "Please enter a number from 0 to 3" and asks me to try again
- **AC3** — _Going back: the user enters 0_
  - **Given** I am in "Specialisation"
  - **When** I enter `0`
  - **Then** I go back to the degree plan; `00` goes to the main menu

## Thalita — Plan

### US4: Choose a specialisation

> As a student, I want to choose one specialisation and have it stored in my plan, so that I can plan my electives around it.

**Acceptance criteria**

- **AC1**
  - **Given** I haven't picked a specialisation yet
  - **When** I type `3` in "Specialisation", see the details and answer `y` to "Choose Digital Trust as your specialisation? (y/n):"
  - **Then** Digital Trust is stored in my plan, and the next time I open "Specialisation" it is marked as my current choice
- **AC2**
  - **Given** I'm in "Specialisation"
  - **When** I type something wrong, like a word or an option that is not available, e.g. `5`
  - **Then** the app will tell me to enter a number from 0 to 3 and let me try again, and nothing in my plan changes
- **AC3**
  - **Given** I already picked a specialisation, e.g. Digital Trust
  - **When** I pick a different one
  - **Then** it asks me first if I really want to replace it: `n` keeps Digital Trust, `y` swaps it for the new one

### US5: Pick electives with an ECTS counter

> As a student, I want to pick electives with an ECTS counter so that I don't go over 12.

**Acceptance criteria**

- **AC1**
  - **Given** I have 6 of 12 ECTS of electives so far
  - **When** I add a 3-ECTS elective, e.g. Spanish A1, and pick a semester for it
  - **Then** it is added and the counter goes up to 9/12
- **AC2**
  - **Given** I have 9 of 12 ECTS
  - **When** I try to add a 6-ECTS elective
  - **Then** the app doesn't add it and shows me why: "Only 3 ECTS left, that would make 15/12 ECTS", then offers to swap it for one of my electives (US6 AC4). The counter stays at 9/12
- **AC3**
  - **Given** I'm looking at the electives in a category
  - **When** I type a number that isn't on the list or pick one I already have
  - **Then** the app tells me what's wrong and doesn't add anything

### US6: Remove or swap an elective

> As a student, I want to remove or swap an elective so that I can change my plan.

Swapping is done by removing an elective and adding another in its place — there is no separate "swap" action. When a new elective doesn't fit, the app also offers to swap it straight away for one already in the plan.

**Acceptance criteria**

- **AC1**
  - **Given** I have Spanish A1 (3 ECTS) in my plan and I'm at 6/12
  - **When** I remove Spanish A1
  - **Then** it is removed from my plan and the counter will update to 3/12
- **AC2**
  - **Given** I don't have any electives yet
  - **When** I choose "3. Electives" on the degree plan
  - **Then** "Plan electives" only offers "1. Add an elective" and shows "No electives selected yet"; Move and Remove appear once I have an elective
- **AC3**
  - **Given** I have Spanish A1 (3 ECTS) in my plan and I'm at 9/12
  - **When** I swap Spanish A1 for the Spanish intensive course A1/A2 (6 ECTS) by removing it and adding the intensive course
  - **Then** Spanish A1 is replaced by the intensive course and the counter goes up to 12/12
- **AC4**
  - **Given** I have Spanish A1 (3 ECTS) in my plan and I'm at 9/12
  - **When** I try to add the Spanish intensive course A1/A2 (6 ECTS), answer `y` to "Swap it for one of your electives? (y/n):", pick Spanish A1 and then a free semester
  - **Then** Spanish A1 is replaced by the intensive course and the counter goes up to 12/12; `n` keeps my plan as it was

## Hugo — Check and save

### US7: Check my plan

> As a student, I want the app to check my current plan (built in the app or loaded from `my_plan.json`) and warn me about problems, so that I can fix them before I finalise my plan.

**Acceptance criteria**

- **AC1** — _Valid plan: everything is filled in and consistent_
  - **Given** a current plan with a known specialisation, 12/12 elective ECTS and no duplicate electives
  - **When** I open the degree plan
  - **Then** the app shows no warnings and confirms "Your plan is complete (180/180 ECTS)"
- **AC2** — _Missing pieces: no specialisation, or fewer than 12 elective ECTS_
  - **Given** a current plan with no specialisation and 9/12 elective ECTS
  - **When** I open the degree plan
  - **Then** the app prints one line per problem, e.g. "No specialisation chosen" and "Electives: 9/12 ECTS — 3 ECTS missing"
- **AC3** — _Unknown ids: `my_plan.json` was hand-edited to an id that is not in `data/`_
  - **Given** a current plan that references a specialisation id or an elective id not present in the data files
  - **When** I open the degree plan
  - **Then** each unknown id is reported as a warning (e.g. "Unknown elective id: LANG-XX") and the app continues without crashing
- **AC4** — _Duplicates and over-limit: the plan lists the same elective twice, or more than 12 elective ECTS_
  - **Given** a current plan with one elective listed twice, or 15/12 elective ECTS
  - **When** I open the degree plan
  - **Then** the app warns "Elective listed twice: Spanish A1" and/or "Electives: 15/12 ECTS — 3 ECTS over the limit"

### US8: Save and load my plan

> As a student, I want to save and load my plan so that it is there next time.

**Acceptance criteria**

- **AC1** — _Save: the user saves_
  - **Given** I have chosen the specialisation "Digital Trust" (id `DT`) and two electives
  - **When** I choose "Save plan"
  - **Then** the app writes `my_plan.json` containing the specialisation id, the ids of both electives and the semester picked for each, and confirms "Plan saved to my_plan.json"
- **AC2** — _Load: the app starts and a saved plan exists_
  - **Given** a valid `my_plan.json` exists from a previous session
  - **When** I start the app and answer `y` to "A saved plan was found. Load it? (y/n):"
  - **Then** my specialisation and electives are restored and shown: "✅ Plan loaded", then the specialisation, the elective ECTS (e.g. "Electives: 6/12 ECTS") and each elective with its semester
- **AC3** — _Error case: no saved file yet, or the file is damaged_
  - **Given** there is no `my_plan.json`, or the file exists but is damaged or unreadable
  - **When** I start the app
  - **Then** a missing file starts quietly with an empty plan, a damaged file shows "Could not read my_plan.json — starting with an empty plan", and the app continues without crashing in either case. A file that is not valid JSON counts as damaged, and so does a file with an elective that has no semester from 2 to 8; a file that is valid JSON but contains unknown ids still loads, and US7 reports the problem
- **AC4** — _Unsaved changes on exit: the user quits with changes not yet saved_
  - **Given** I have changed my plan since the last save and choose "Exit"
  - **When** I am asked "You have unsaved changes. Save now? (y/n):"
  - **Then** `y` saves the plan and exits, `n` exits without saving, and the prompt is not shown at all if there is nothing unsaved

### US9: Progress towards 180 ECTS

> As a student, I want to see how far my plan is towards the 180 ECTS of the degree, so that I can see at a glance how much is still open.

The progress line sits on the degree plan screen (main menu "1. View degree plan"), right under the plan and above the plan check (US7). It counts the compulsory modules, the specialisation as one 36-ECTS block once one is chosen, and the chosen electives.

**Acceptance criteria**

- **AC1** — _Layout: a bar, the ECTS so far and a percentage_
  - **Given** an empty plan (no specialisation, no electives)
  - **When** I open the degree plan
  - **Then** the line reads "Total [##############------] 132/180 ECTS (73%)": only the compulsory modules count so far
- **AC2** — _Rounded down: the bar and the percentage never round up_
  - **Given** the specialisation "Digital Trust" and 9/12 elective ECTS (177 ECTS)
  - **When** I open the degree plan
  - **Then** the line reads "Total [###################-] 177/180 ECTS (98%)": 98.3% shows as 98%, and the 20-character bar holds 19 `#`
- **AC3** — _Reacts to changes: the line follows the current plan_
  - **Given** I have just added, removed or moved an elective, or chosen a specialisation
  - **When** I am back on the degree plan
  - **Then** the line already shows the new total, without saving first; a complete plan reads "Total [####################] 180/180 ECTS (100%)"
- **AC4** — _No specialisation yet: the line still shows_
  - **Given** a plan with 9/12 elective ECTS but no specialisation chosen
  - **When** I open the degree plan
  - **Then** the line reads "Total [###############-----] 141/180 ECTS (78%)", and the plan check (US7) says "No specialisation chosen"
- **AC5** — _Over 180: a hand-edited `my_plan.json` with too many electives_
  - **Given** a loaded plan with a specialisation and 15/12 elective ECTS (183 ECTS)
  - **When** I open the degree plan
  - **Then** the line reads "Total [####################] 183/180 ECTS (101%)": the bar never gets longer than 20 characters, and US7 warns "Electives: 15/12 ECTS — 3 ECTS over the limit"
