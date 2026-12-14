# Impact analysis

When a setting or decision changes, find which documents and code must be fixed. **The analysis itself changes nothing.**

## When

- When the user requests "Impact analysis: <change>"
- Automatically, when a run stops because of a docflow conflict or a changed setting

## Procedure

1. **Classify:** Decide whether the change is project-level (docflow classes 1–4) or a feature detail.
2. **Search:** In the targets below, find related IDs, path + ID source notes, terms, and sections.
3. **Report:** Use the format below.
4. **Act:** Carry out only what the user approves.

## Targets and handling

| Target | Look for | Handling |
| --- | --- | --- |
| docflow (`docs/`, `study/`) | Related IDs, sections, sentences | Report only, in the docflow change notice format below |
| Constitution | Related principles | Propose changes. Update the constitution after approval |
| Current feature's step outputs (spec, plan, tasks, etc.; not `progress.md`) | IDs, source notes, related sections | Name the places to fix. Recommend rerunning from the earliest affected step. Propose direct edits only for minor wording |
| Earlier features | The same IDs and source notes | Mark possible impact only. If content was moved to docflow by a promotion, propose a wording edit that replaces it with a path + ID reference |
| Code | File paths listed in tasks | List possibly affected files only. No deep code analysis |

## Order of fixes

- **Project-level:** docflow Update (by the user, in docflow) → constitution update (if needed) → rerun from the earliest affected step
- **Feature detail:** rerun from the earliest affected step
- Whether to update the affected feature or start a new one follows "Update or new feature" in SKILL.md.

## Report format

```markdown
## Impact analysis: <change>
- Class: project-level (class 1/2/3/4) / feature detail

| Target | Location | Needed change | Handling |
| --- | --- | --- | --- |

- Order of fixes: 1. … 2. …
```

## docflow change notice

For a project-level change, write this for each docflow item:

```markdown
## docflow change needed
- Location: <file, section or ID>
- Current: <current sentence>
- Proposed: <the change>
- Reason: <the problem found>
- Class: <1/2/3/4>
- DEC needed: <yes/no>
- After applying: <whether the constitution needs updating, "rerun from <step>">
```
