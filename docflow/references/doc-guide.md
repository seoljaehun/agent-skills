# Writing guide by document

Rules for writing each document. The blank forms (templates) are in `assets/templates/` under `project/`, `study/`, and `features/`; this file says how to fill them in. Each document answers only the one question in the table below.

| Document | Question it answers | Must include | Don't (bad examples) |
| --- | --- | --- | --- |
| Project overview | What and why, for whom? | Background, goal, project success criteria, scope and non-scope, document map | Writing progress. Repeating constraints from the requirements |
| Requirements | What must every feature respect? | Functional requirements (FR), quality requirements (NFR), and constraints (CON) shared by several features; each with acceptance criteria, status, source | Adding per-feature values or behavior. Writing hypotheses as requirements |
| Architecture | How is it split and connected? | Component responsibilities, data and control flow, cross-component contracts, fixed external dependencies | Adding feature-internal design or tuning values. Writing implementation progress |
| Decision records | Why was it decided this way? | DEC ID, status, context, alternatives, decision, consequences (affected IDs) | Deleting changed decisions. Repeating reasons in other documents |
| Roadmap | In what order do we get there? | Goal, prerequisites, done criteria, features, and progress per roadmap phase | Dates without basis. Turning into a task list |
| Research overview | What are we trying to find out? | Background, research questions (RQ), hypotheses (H) with falsification conditions, expected contribution, limitations | Asserting results in advance. Citing unverified literature |
| Experiment design | How do we test it fairly? | Experiment ID (EXP), comparisons, variables, repetition count and seeds, procedure, metrics (MET), stopping and failure handling | Criteria that can be changed after the fact. Filling in result values |
| Evaluation plan | What do we judge by? | Shared metric definitions, units, aggregation, direction; fairness conditions | Criteria drifting between experiments. Unapproved target values |
| Feature doc | What exactly does this feature do, and how? | Goal and scope, project items to follow, behavior and acceptance criteria, internal design, open items, done criteria | Making new project decisions here. Mixing in other features' details |

## Classification examples

Examples of the classification in SKILL.md (classes 1–5). The same value can belong in different documents depending on its role: who set it and why.

| Item | Class | Where |
| --- | --- | --- |
| "Every screen responds within 1 second" — a shared criterion set by the user | 1 | Requirements NFR, with the value |
| A behavior of one feature set by the user (e.g. export file naming) | 5 | Feature doc |
| The same 1 second as an internal timeout chosen by the implementer | 5 | Feature doc |
| Units (mm, degrees), coordinate frames, inter-module message formats | 2, rarely changes | Architecture, with the value |
| Several modules must use the same tolerance, but its value is still being tuned | 2, tunable | Architecture holds the contract and where it is defined; the value lives in one place, e.g. a config file |
| Two features happen to choose the same value | 5 | Each feature doc |
| Choice of database or core library | 3 | Decision records |
| Choice of algorithm inside one feature | 5 | Feature doc, internal design |
| Experiment repetitions and seeds | 4 | Experiment design |
| Retry count or UI behavior of one feature | 5 | Feature doc |

## Requirements

- Write acceptance criteria so pass or fail can be decided. When there is a condition and a behavior, this pattern helps: "When `<condition>`, the system shall `<behavior>`."
- For quality requirements (NFR), give the value, unit, and measurement condition. Example: "Every export finishes within 2 seconds for 10,000 rows."
- Bad example: "Export quickly / users are satisfied" → cannot be judged. Ask for a criterion or mark it `Open`.

## Architecture

- Contracts between components (interfaces, data formats, units, values used in several places) follow class 2. Write the value for values that rarely change; for values that may be tuned during implementation, write only the contract ("these share this value") and where the value is defined.
- List only external dependencies (libraries, tools, devices) fixed by a decision. Leave out anything that can be chosen during implementation.

## Decision records

- Record only class 3 decisions (those that change the project's direction or structure). Do not use them for choices inside a feature, wording fixes, or value tuning.
- Never delete or rewrite an earlier DEC. To change one, follow the update rules in [ids-and-updates.md](ids-and-updates.md).

## Roadmap

- Write feature names in the "Features" column. These names are used as-is when starting a feature and as file and folder names, so write them short, in lowercase English with hyphens. Put a human-readable description after the name in parentheses. Example: `sim-foundation (simulation foundation and run management)`
- Decide how many features a phase needs from the size of the project.
- If it is hard to decide how to split, do not defer it as an open item; ask in Stage 1 with a recommendation.

## Research overview

- A hypothesis states an observable condition and direction, together with its falsification condition.
  - Good example: "H-001: Under condition X, method A has a higher success rate than B. Rejected if, at the same budget, there is no difference or A is lower."
  - Bad example: "Show that method A is superior." (asserts the result; no falsification condition)
- Do not cite literature you could not verify; mark the claim `source to be verified`.

## Experiment design

Decide the following **before** the experiment. Do not delete an item that does not apply; write "Not applicable — <reason>", so a deliberate omission is not mistaken for a missing item.

- Treatment and comparison (baseline), and the conditions held equal (time, training budget, initial state)
- Independent, dependent, and controlled variables
- Number of repetitions and its rationale, seeding method, reset procedure
- Data splits (train, validation, test) and leakage prevention
- Metrics (MET): definition, unit, aggregation, better direction, success criterion
- Separation of confirmatory analysis (pre-set criteria) from exploratory analysis
- Rules for exclusions, missing data, and failed runs; stopping and safety conditions
- How plan changes are recorded (what changed, why, which comparisons it affects)

For robot or hardware experiments, include safety conditions such as joint, velocity, and torque limits and termination on collision or instability.

## Feature docs

- Write one file per feature. Do not make project-level decisions here; follow the relevant project-doc items by link.
- Record decided details in full, including values. Mark undecided ones `Open` and note when they will be decided.
- Collect items that other features may also need to follow in the `Promotion candidates` section. When another feature actually must follow one, move it to project docs.
- A small change or addition to a feature, even a finished one, updates its feature doc. A project upgrade or several new features get new files in `docs/features/`; project docs are not copied but updated in place (Update). If unclear, ask.
