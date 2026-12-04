Our app uses a layered architecture, three layers stacked on top of each other, where each only calls the layer below it. And this diagram is here to help understand how the system works.

- exposed layer is what exposes our system to the world
- middle layer is where data is treated and served up or down, depending on the direction the data is travelling
- persistence layer is what gives access to the data

Template shape of layered architecture in SWE:

```mermaid
flowchart TB
    subgraph App[Application]
        P["Presentation layer<br/>UI, controllers, API endpoints"]
        B["Business logic layer<br/>Rules, workflows, services"]
        D["Data access layer<br/>Repositories, ORM, queries"]
    end
    DB[("Database<br/>Persistent storage")]

    P -->|calls| B
    B -->|calls| D
    D -->|queries| DB
```

Layered architecture representation of studienplanung (simplified, only the main calls):

```mermaid
flowchart TB
    user(["Student at the terminal"])

    subgraph app["studienplanung"]
        subgraph exposed["Exposed layer: menus and screens"]
            direction LR
            main["main.py<br/>main menu: 1 view plan, 2 save, 0 exit"]
            screen["plan_screen.py<br/>degree plan screen<br/>1 filter, 2 specialisation, 3 electives"]
            display["display.py<br/>show_degree_plan<br/>filter_by_group"]
            choices["choices.py<br/>choose_specialisation<br/>plan_electives: add, remove, move, swap"]
            rulesui["rules.py<br/>show_plan_problems (US7)"]
            prompts["prompts.py, styling.py<br/>input, output and layout helpers"]
        end

        subgraph middle["Middle layer: business rules"]
            direction LR
            models["models.py<br/>StudentPlan<br/>choose_specialisation<br/>add_elective, remove_elective, move_elective<br/>fill_missing_semesters"]
            rules["rules.py<br/>check_plan, plan_total<br/>progress_line (US9)"]
            service["plan_service.py<br/>load_catalogue, load_saved_plan<br/>save_current_plan<br/>electives_by_category"]
        end

        subgraph persistence["Persistence layer: files"]
            direction LR
            loader["data_loader.py<br/>load_all (read only)"]
            storage["storage.py<br/>save_plan, load_plan"]
        end
    end

    subgraph files["Data: JSON files"]
        direction LR
        catalogue[("data/modules.json<br/>data/specialisations.json<br/>data/electives.json")]
        myplan[("my_plan.json")]
    end

    user -->|"types a menu number"| main
    main -->|"1 view plan"| screen
    screen --> display
    screen --> choices
    screen --> rulesui
    main & screen & display & choices & rulesui -.-> prompts
    screen -->|"progress_line"| rules
    rulesui --> rules
    choices --> models
    main -->|"app start, 2 save, 0 exit"| service
    screen -->|"electives_by_category"| service
    service -->|"fill_missing_semesters"| models
    service --> loader
    service --> storage
    loader -->|"reads"| catalogue
    storage -->|"reads and writes"| myplan
```

## Files

| File                      | Layer                           | Owner                    | What it does                                                                                                               |
| ------------------------- | ------------------------------- | ------------------------ | -------------------------------------------------------------------------------------------------------------------------- |
| `main.py`                 | Exposed                         | whole team               | Starts the app, loads the data, offers the saved plan, runs the main menu and offers to save on exit                       |
| `planner/plan_screen.py`  | Exposed                         | whole team               | The degree plan screen: the plan, the progress line and the plan check, then the menu (filter, specialisation, electives)  |
| `planner/display.py`      | Exposed                         | Angelica                 | Prints the degree plan by semester and filters the modules by group (US1–2)                                                |
| `planner/choices.py`      | Exposed                         | Thalita                  | Choosing a specialisation and adding, removing, moving and swapping electives (US4–6)                                      |
| `planner/prompts.py`      | Exposed                         | Thalita                  | Input helpers: `ask_number`, `ask_yes_no`, `ask_menu`, `pause`                                                             |
| `planner/styling.py`      | Exposed                         | Thalita                  | Colours, headers, success, warning and error messages, the app width                                                       |
| `planner/rules.py`        | Middle, plus one print function | Hugo                     | Checks the plan (US7) and works out the progress towards 180 ECTS (US9). `show_plan_problems` is the only part that prints |
| `planner/models.py`       | Middle                          | whole team, then Thalita | `Module`, `Specialisation`, `Elective` and `StudentPlan` with its own rules (max 6 elective ECTS per semester, term fits)  |
| `planner/plan_service.py` | Middle                          | Hugo                     | The way between the menus and the files: load the catalogue, load and save the plan, group the electives                   |
| `planner/data_loader.py`  | Persistence                     | Hugo                     | Reads the three JSON files into objects, read only                                                                         |
| `planner/storage.py`      | Persistence                     | Hugo                     | Writes and reads `my_plan.json`                                                                                            |
| `planner/errors.py`       | all layers                      | Hugo                     | `DataError` and `StorageError`: raised in the persistence layer, caught in `main.py`                                       |

## Example path: 2. Save plan

Saving goes through all three layers and shows how errors travel back up:

1. **Exposed:** the student types `2` in the main menu. `main.py` calls `save_current_plan(plan)`.
2. **Middle:** `plan_service.py` passes the plan on to `save_plan(plan)`. The menu never opens a file itself.
3. **Persistence:** `storage.py` turns the plan into ids (`specialisation`, `electives`, `elective_semesters`), writes them to `my_plan.json.tmp` and then swaps that file in, so a failed write never leaves a half-written `my_plan.json`.
4. **Back up:** if the write fails, `storage.py` raises `StorageError`. `main.py` catches it and shows the message with `show_error`. Otherwise it shows "Plan saved to my_plan.json" and the plan counts as saved.
