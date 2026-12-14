# Run details

Every run follows the start check, reading, duplication, and question rules in SKILL.md. Below are only the parts that differ by run.

## Constitution

- **Input:** Write development principles on how work is done (quality, testing, review, safety checks, reproducibility). Where a principle depends on docflow requirements, constraints, or contracts, point to them by path + ID instead of copying.
- **Update:** After a big-picture change in docflow, run "update the constitution".
- **For the user to check:**
  - Do the principles agree with docflow?
  - Are project constraints referenced rather than copied?

## Run A: specification

- **Precondition:** A constitution exists.
- **Input:** Build the feature description passed to specify from: (1) the feature in `docs/roadmap.md`, (2) the project items to follow (path + ID), (3) a kickoff brief or kickoff file the user gave (see "User input" in SKILL.md). If the requested feature is not in the roadmap, tell the user to add it to the roadmap with docflow Update, and stop. Handle the "Decide before starting" items of (3) first in clarify.
- **Steps:** specify → clarify. With "lite", specify only.
- **Stop:** at the end of the run (after clarify, or after specify with "lite"). If a "lite" run ends with `[NEEDS CLARIFICATION]` markers in the spec or "Decide before starting" items still open, list them and propose "Rerun from clarify".
- **For the user to check:**
  - Does the spec stay within the docflow scope?
  - Were no `Open` items filled in arbitrarily?
  - Are docflow items referenced by path + ID rather than restated?

## Run B: design

- **Precondition:** The current feature's spec is up to date.
- **Input:** Pass to plan, by path + ID, the architecture's cross-component contracts, quality requirements (NFR), constraints (CON), related DECs, and the experiment design if relevant.
- **Steps:** plan → checklist → tasks → analyze. With "lite", plan → tasks.
- **Stop:**
  - If an Open item that blocks the design appears during plan, stop there and ask.
  - At the end of the run (after analyze, or after tasks with "lite"). Group analyze findings by severity and name the step to fix. Do not fix them automatically.
  - The analyze report is not saved to a file, so put unresolved severe (CRITICAL, HIGH, etc.) findings under Waiting in the stop checkpoint. Run C in a later session checks them there.
- **For the user to check:**
  - Does the design agree with docflow decisions?
  - Has the handling of each analyze finding been decided?
  - Have the non-blocking Open items been answered? If an answer changes the design, rerun from plan.

## Run C: implementation

- **Requests:**
  - "Run C": the next unchecked task.
  - "Run C: T012" or "Run C: T012–T015": the named tasks.
  - "Run C: phase 2": the named task phase.
  - "Run C: implement": all remaining tasks. No converge.
- **Pre-start check** (every request, for the tasks in scope): if any of these exist, do not start; report and ask.
  - Open items that block these tasks
  - Unchecked earlier tasks that these tasks depend on
  - Stale outputs
  - Unresolved severe (CRITICAL, HIGH, etc.) analyze findings (including Waiting in Run B's stop checkpoint)
- **Steps:** implement, limited to the scope. Pass the scope to implement; if it cannot be limited, follow its instructions for the tasks in scope only.
- **Commits:** Propose at the stop. For "Run C: implement", if the user approved per-phase commits when requesting it, commit at the end of each task phase.
- **Stop:** When the scope is done. If a problem requires changing the design or the big picture, stop immediately and report an impact analysis.
- **Wrap-up:** When all tasks are checked, suggest "Converge". The roadmap's progress column (`docs/roadmap.md`) belongs to docflow; if it needs updating, only point to a docflow Update.
- **For the user to check:**
  - Test results
  - Scope of the diff
  - Decisions made during implementation

## Converge

- **Precondition:** converge is installed. If not, say so and stop.
- **Steps:** converge only.
- **Stop:** At its report. If it adds tasks, list them and stop; do not implement them. The user assigns them with Run C.
- **For the user to check:**
  - Convergence report
  - Added tasks

## Rerun

- "Rerun from <step>" redoes that step through the end of its run. Example: from plan means plan → checklist → tasks → analyze.
- When rerunning tasks for a feature with implemented tasks, keep those tasks checked in the new `tasks.md`. If tasks rewrites the file, note the checked tasks before the rerun, check the same tasks again afterwards, and report any that do not match. Otherwise Run C would redo finished work.
- Do not cross run boundaries. If A was rerun after a spec change, only point out that B must be rerun too.
- Decide whether to rerun an existing feature or start a new one by "Update or new feature" in SKILL.md.

## Checkpoints

Append a short entry to `progress.md` in the active feature folder. Skip it when there is no active feature.

- **When:** at every run stop, at the end of every task phase, when abandoning an attempt, right before asking the user a question, and right after the user answers one. Skip questions inside a Spec Kit step that records its own answers (clarify records them in the spec).
- **What:** only what is recorded nowhere else. Do not list changed files, finished tasks, or spec and plan decisions; git, tasks, and the Spec Kit documents hold them.
- **Format:** 3–6 lines per entry, using the fields below; omit empty ones. New entries go at the bottom. Commit it together with the work.

```markdown
## <YYYY-MM-DD HH:MM, system time> · <agent> · <run and step or task phase>
- State: <where work stands; last commit hash; intent of uncommitted work>
- Decided: <small decisions and reasons; answers to earlier Waiting questions>
- Failed: <abandoned attempts and why>
- Waiting: <questions for the user, with recommendations>
- Next: <the next step; current hypothesis; known failing tests>
```

## Status and Resume

- **Status:** Report the active feature, which step outputs exist and when they were modified, stale outputs, task progress (by checked items), and the next run. Change nothing.
- **Resume:** Do Status, then:
  1. Read the latest `progress.md` entries and every Waiting question not answered in a later entry.
  2. Check recent commits, `git status`, and a summary of uncommitted changes.
  3. Mark uncommitted changes that no entry explains as unexplained, and inspect them before anything else.
  4. Report where work stopped (run and step), the next step, waiting questions, and cautions (failed attempts, failing tests).
  5. After approval, ask the waiting questions first, then continue the interrupted run from where it stopped, under its usual rules and stops.
- **When Resume comes with another request** (e.g. at session start, Resume followed by Run C): give a short Resume report and ask any unanswered Waiting questions first. If there are none, proceed with the user's request without asking for separate approval.
