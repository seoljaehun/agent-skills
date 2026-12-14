# IDs, links, and updates

Rules that let documents point to each other precisely and keep other documents intact when one is edited.

## ID rules

| Prefix | Meaning | Prefix | Meaning |
| --- | --- | --- | --- |
| `FR` | Functional requirement | `RQ` | Research question |
| `NFR` | Quality requirement | `H` | Hypothesis |
| `CON` | Constraint | `EXP` | Experiment |
| `DEC` | Decision | `MET` | Metric |

- **Only project-doc items get IDs.** Feature-doc items are numbered lists without IDs; point to them elsewhere by path and section, e.g. `docs/features/export.md §2`. Per-feature IDs would collide and only add more to manage.
- Format: `PREFIX-number`, with 3 or more digits (e.g. `FR-001`). Within a project, each ID has exactly one meaning.
- `FR-001` and similar IDs in the templates are examples. When adding items, find the last number in existing documents and use the next one.
- Never renumber existing IDs, because other documents point to them by number. Do not delete an item you drop; change its status to `Superseded` and note the replacing ID, if any.
- If the project already has its own ID scheme, use it. Report conflicts to the user; do not change IDs on your own.

## Definition and reference notation

An ID is "defined" in one place and only "referenced" everywhere else. The validation script uses this distinction to find duplicates.

- **Define** an ID only in the item's source-of-truth document. Three forms count as definitions: a plain-text ID in the first table column, a line like `- ID: EXP-001`, and a heading like `## DEC-001 — Title`.
- **Refer** to an ID with a link using the real relative path: `[FR-001](requirements.md)` in the same folder, `[FR-001](../docs/requirements.md)` from `study/`, `[FR-001](../requirements.md)` from `docs/features/`. Within the same document, a bare ID is fine (e.g. `RQ-001` in the hypothesis table). But a plain-text ID in a table's first column counts as a definition, so when another document's ID goes in a first column, use a link.
- When pointing from outside the documents (another tool's output, a conversation, an issue), use **path + ID**, e.g. `docs/requirements.md FR-001`. Other tools may use the same `FR-001` format, so an ID alone does not say which document it belongs to. For items without an ID, such as architecture components and contracts, use path + section, e.g. `docs/architecture.md §Cross-component contracts`.
- Do not link to IDs or files that do not exist.

## Relationships

Link only where needed.

- Requirement → the project goal it serves
- Research question (RQ) → hypothesis (H) → experiment (EXP) → metric (MET)
- Decision (DEC) → the requirements, structure, and experiments it affects
- Feature doc → the project IDs the feature follows

## Update rules

Where to edit depends on the kind of change.

| Change | Handling |
| --- | --- |
| Feature detail | Edit only the feature doc. The external feature tool's documents are edited on that tool's side. Do not touch project docs |
| Direction (the project's goals, scope, or structure change) | Add a new DEC; if it replaces an earlier DEC, change that one to `Superseded`. In affected documents, edit only the sentences that state the current state |
| Value or content of a project item (the direction holds; only a requirement, constraint, contract, experiment item, or roadmap progress changes) | Edit the item in place and update its source. Keep the ID if the meaning is the same; if the meaning changes, mark the old item `Superseded` and create a new ID. If the change was chosen by comparing alternatives, add a DEC too |
| Promotion (a feature detail that other features must now follow too) | Move it to project docs and leave only a link in the feature doc. For an external feature tool's documents, only point out where to edit. If it is a direction or structure decision, add a DEC as well |
| Big-picture change needed during Stage 2 | Stop writing the feature doc and say so. Once approved, fix project docs first, then return to the feature doc |

## Update procedure

1. First read the whole document to change, and every other document that references its IDs.
2. Classify the change with the table above, and change only the items and sentences in the requested scope. Do not rewrite unrelated parts.
3. If other documents may be affected, do not edit them silently, and do not claim they changed. Report the documents that may be affected and the decisions needed.
   If existing project docs contain feature details, propose moving them to feature docs; do not move them without approval.
4. Compare before and after saving to check for missing IDs, headings, or links and for unintended changes. If any, restore them or confirm with the user.
5. Report the result in three groups:
   - **Changed:** what changed and why
   - **Kept:** what you confirmed is unaffected
   - **Needs review:** other documents or IDs that may be affected
6. Update the `Updated` date in the header. Do not delete or move other files, and do not commit automatically.
