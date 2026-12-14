---
name: spec-run
description: Use in a CLI agent with a project folder open to run the Spec Kit workflow (constitution, specify, clarify, plan, checklist, tasks, analyze, implement, converge) on top of docflow documents (docs/, study/). Use for short requests such as "write the constitution", "run A/B/C", "converge", "rerun from <step>", "status", "resume", or "impact analysis", including when switching between agents mid-project. Keywords - spec kit, speckit, spec-driven development, SDD, constitution, feature spec, implement, handoff, resume, 헌법 작성, 실행 A, 이어받기, 영향 분석.
---

# Spec Run

Decide feature details and implement them with Spec Kit, within the big picture set by docflow (`docs/`, `study/`). **How** each step works comes from the Spec Kit commands installed in the project. This skill decides only what to read, what to pass in, what to ask, and where to stop.

## Commands

| Request | Does | Details |
| --- | --- | --- |
| "Write / update the constitution" | constitution | [runs.md](references/runs.md) |
| "Run A: <feature>" (+ kickoff brief or kickoff file) | specify → clarify | runs.md |
| "Run B" | plan → checklist → tasks → analyze | runs.md |
| "Run C" / "Run C: <tasks or phase>" | pre-start check → implement the next task, the named tasks, or the named task phase | runs.md |
| "Run C: implement" | pre-start check → implement all remaining tasks | runs.md |
| "Converge" | converge only | runs.md |
| "Rerun from <step>" | that step through the end of its run | runs.md |
| "Status" | current state and the next run. Changes nothing | runs.md |
| "Resume" | restore the state left by an earlier session, propose where to continue, continue after approval | runs.md |
| "Impact analysis: <change>" | affected documents and code, and the order of fixes | [impact.md](references/impact.md) |

In this skill, a "step" is one Spec Kit command (specify, plan, etc.), and a "task phase" is a Phase in `tasks.md` (e.g. Phase 2). A "kickoff file" is a file docflow saved in `kickoff/`, and a "kickoff brief" is text in the same format that the user pastes into a request. Requests may come in any language, e.g. "헌법 작성해줘", "실행 A: gripper". Adding "lite" (e.g. "가볍게") skips clarify, checklist, and analyze.

## Start check

Check these first on every request. If something the request needs is missing, say so and stop.

1. **Spec Kit commands:** Find the step in the installed Spec Kit command or skill files (e.g. `.agents/skills/speckit-*/`, `.claude/skills/speckit-*/`, `.claude/commands/speckit.*.md`, or `.codex/prompts/speckit.*.md` in older Codex setups), read it, and follow its instructions. This skill does not replace them. If specify, plan, tasks, or implement is missing, stop; if clarify, checklist, or analyze is missing, say so and skip it.
2. **Constitution:** `.specify/memory/constitution.md`. If it lives elsewhere, use the actual location. If the file is missing, or is still the template created when Spec Kit was installed (placeholders such as `[PROJECT_NAME]` remain), treat the constitution as missing. If Run A is requested without a constitution, point to the constitution first.
3. **Active feature:** Determine it from `.specify/feature.json` or the output of the check-prerequisites script in `.specify/scripts/`. Older versions use the Git feature branch name. Do not guess. The constitution and Run A do not need one. Status and Resume report that there is none, and Impact analysis skips the current-feature target.
4. **docflow documents:** the `docs/` and `study/` folders that hold the project docs.
   - Required: `docs/project-overview.md`. Run A also needs `docs/roadmap.md`.
   - Optional: the `study/` folder. Read it if present.
   - If a required file is missing, tell the user to write it in docflow, and stop. Status and Resume do not need docflow documents.

## Reading documents

| Kind | Location | Read | Treat as |
| --- | --- | --- | --- |
| docflow | `docs/`, `study/` (excluding `docs/features/`) | All | Source of truth for the project level |
| Constitution | `.specify/memory/constitution.md` | All | Source of truth for development principles |
| Current feature | Active feature folder (default `specs/<number-name>/`) | All step outputs | Source of truth for feature details; carry over the earlier steps' outputs |
| Progress log | `progress.md` in the active feature folder | The last 3 entries and every unanswered Waiting question | Handoff state between sessions |
| Earlier features | Other folders in `specs/` | List only; read when relevant | Reference only, unless one is updated under "Update or new feature" |
| `docs/features/` | Only if present | Reference | If it covers the active feature, report the overlap with Spec Kit |
| Kickoff file | `kickoff/` | Only when the user points to it in a Run A request (including reruns) | Supporting material. Not a source of truth; never edit it |

- **Stale outputs:** Judge by git commit time, and by modification time for uncommitted files. Compare the current feature's `spec.md` → `plan.md` → `tasks.md`, and the docflow documents and constitution.
  - If a later file was modified before an earlier one (e.g. `spec.md` is newer than `plan.md`), mark the later file stale and propose rerunning from the step that produces it.
  - If docflow documents (excluding `docs/features/`) or the constitution were modified after `spec.md`, propose an impact analysis. Ignore changes limited to the roadmap's progress column.
  - Once the impact analysis is handled, or the user confirms "no impact", record that in `progress.md` and from then on consider only changes after that entry, so the same proposal is not repeated on every request.
- **Conflicts:** If sources of truth disagree, do not pick one; stop and report in the [impact.md](references/impact.md) format.
- **User input:** If the user pastes a kickoff brief or points to a kickoff file in a Run A request (including reruns), use it as input too. If both are given, the kickoff brief takes priority. If neither is given, proceed from the docflow documents and roadmap only. How it is reflected in the spec is left to Spec Kit.

## Update or new feature

- **Small change to an existing feature** (changing it or adding a little, whether it is in progress or done): update that feature's folder with "Rerun from <step>". Do not create a new folder; git keeps the history.
  - If it is not the active feature, switch to it with the user's confirmation. Switch the way Spec Kit sets the active feature (`.specify/feature.json`, a feature branch, etc.), and if there are uncommitted changes, first ask whether to commit them. Once the change is implemented (through Run C), ask whether to switch back to the original feature.
  - When rerunning specify, pass the feature folder if the command supports it (e.g. `SPECIFY_FEATURE_DIRECTORY`). If it does not, skip the part that creates a new feature (the script that creates the branch and folder) and follow the rest of its instructions to edit the existing `spec.md`.
  - Either way, before rerunning specify in an existing folder, check that `spec.md` is committed. If `spec.md` already exists, skip the step that copies the spec template and edit the existing content; copying the template would overwrite the existing spec with a blank one.
- **Project upgrade or several new features:** after adding the features to the roadmap with docflow Update, start a new feature folder with Run A, numbered by Spec Kit (`001-…`, `002-…`). Earlier folders stay as they are; the new spec refers to them where needed.
- If it is unclear which case applies, ask with a recommendation.

## Duplication rules

- Do not restate docflow items; refer to them by **path + ID**: `docs/requirements.md NFR-002`. Spec Kit documents also use IDs like `FR-001`, so always add the path to docflow items. For items without an ID (architecture contracts, etc.), use path + section: `docs/architecture.md §Cross-component contracts`. In this skill, "path + ID" includes this case.
- Copy a value only when a step must use or verify it directly (tests, tolerance checks, etc.), and add a source note: `1mm (docs/requirements.md NFR-002)`. Impact analysis uses source notes to find copies.
- The constitution holds development principles only (how work is done); where a principle depends on project requirements or constraints, it points to them by path + ID.

## Question rules

- **Ask only about feature details.** Ask 1–3 at a time, each with options (A/B/C) and a recommendation, and do not re-ask what was answered. If a Spec Kit step has its own questioning method, as clarify does, follow its question count and format.
- **When to ask:** Follow the stops for each run in [runs.md](references/runs.md). Anything that must be decided before implementation is asked at the latest in Run C's pre-start check.
- Never invent answers to `Open` items (`Open` in docflow, `[NEEDS CLARIFICATION]` markers in Spec Kit documents). The agent may decide only items the user explicitly handed to the agent (e.g. "decide this yourself"). In Run A, this includes the "Can decide during work" items of a kickoff brief or kickoff file the user provided. Report what you decided and why.
- Do not ask about or decide project-level gaps here; follow the rule below.

## Big-picture changes: back to docflow

A gap or change is project-level if it is one of these (docflow classes 1–4):

1. An externally set requirement or constraint that applies to the whole project. If the user set it but it applies to this feature only, it is a feature detail.
2. A contract that several features or components must follow together: changing one side forces a change on the other.
3. A decision that changes the project's direction or structure. Choices inside this feature are feature details.
4. A research question or hypothesis, or an experiment procedure or metric that tests them (the content of `study/`). Tests that check this feature are feature details.

If so, stop and report the impact analysis and the docflow change notice from [impact.md](references/impact.md). Never edit docflow documents directly.

Two exceptions do not stop the run.

- **Open items delegated to this feature:** a docflow `Open` item whose "who decides and when" names this feature (e.g. state message format — decided in the first feature) is asked and decided under the question rules. Put the result in the report's "docflow change notices" field. Until docflow is updated, the difference between the docflow `Open` item and the spec's decision is not a conflict.
- **Promotion:** this feature must also follow a detail already decided in an earlier feature folder (e.g. 002 also uses 001's message format). Proceed by referring to the earlier folder by path, and put a notice for the promotion (class 2) in the report's "docflow change notices" field.

## Common rules

- Do only the requested run and stop at its defined stops. Never start the next run automatically.
- Never report as done what was not run. If tests could not be run, say so.
- Propose commits and commit after approval. Do not push or delete branches. Feature branches created by Spec Kit are allowed.
- Write checkpoints to `progress.md` as described in [runs.md](references/runs.md). Sessions can end without warning, so do not wait for the end of a session.
- Never discard or revert uncommitted changes left by an earlier session.

## Report format

```markdown
## <Run> result
- Files created or changed:
- Decisions and reasons:
- Remaining questions and Open items:
- docflow change notices: none / in the impact.md format (conflicts, results of delegated Open items, promotions)
- For the user to check: <the run's checklist in runs.md>
- Commit proposal:
- Next run:
```

Follow the user's language and the project's terminology.
