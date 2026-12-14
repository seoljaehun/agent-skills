---
name: docflow
description: Use when turning idea discussions, conversations, decisions, or existing files into long-lived project and research documents in Markdown — project overview, requirements, architecture, decision records, roadmap, research questions and hypotheses, experiment design, evaluation plan — or when updating or reviewing them. Also use for feature docs when no external feature tool is used, and for kickoff files for a feature or experiment. Keywords - project docs, PRD, design doc, ADR, research plan, feature brief, 프로젝트 문서, 요구사항, 연구 계획, 실험 설계.
---

# DocFlow

This skill writes **long-lived documents** that stay valid until the project ends. They hold what does not change after one feature is built: goals, scope, constraints, overall structure, direction decisions, research plans. Details needed only to build one feature (behavior, values, internal design) do not go here; they go to **feature docs**. Every document must let a person or AI who never saw this conversation read it and start work.

## Terms

| Term | Meaning |
| --- | --- |
| Project docs | Every document in `docs/` and `study/` except feature docs. The main output of this skill; a project keeps exactly one set |
| Feature doc | A document with the details of one feature. With an external feature tool, that tool's documents; otherwise this skill's `docs/features/<feature-slug>.md` |
| External feature tool | A separate tool for feature specs, design, and task breakdown (e.g. Spec Kit) |
| Parked details | Feature details the user mentions during Stage 1. They are not written into project docs; keep them in the conversation and show them at the end of Stage 1 |
| Classification | The five questions that decide whether content goes in project docs (see "Classification" below) |
| Promotion candidate | An item kept in a feature doc for now that may move to project docs if other features must also follow it |
| Kickoff file | A short supporting document consulted when starting one feature or experiment. Not a source of truth |

## Scope

- In scope: writing project docs (Create), partial edits to existing documents (Update), document review (Review), feature docs (optional), kickoff files.
- Out of scope: code, task lists, actual experiment results or analysis. Say so if asked.

## Workflow (Create)

Go from the big picture to details. Do not write feature docs (Stage 2) before project docs (Stage 1) are finished. Switching back and forth between the two confuses both the user and the documents.

```text
- [ ] 1. Mode and sources
- [ ] 2. Stage 1, project docs: ask → write → review → save
- [ ] 3. Gate: decide where feature details are handled
- [ ] 4. Stage 2, feature docs (only with the feature template): per feature, ask → write → review → save
```

1. **Mode and sources.**
   - Decide whether the request is Create, Update, Review, or Kickoff file. If it is not Create, follow "Mode notes" below. Follow any document types or count the user named.
   - Use only the current conversation, attachments, and files you may read. Never write as if you read past conversations or files you cannot see.
   - If documents already exist, read them in full first and follow their terms, IDs, and structure. If project docs already exist and only a feature doc is requested, reading them replaces Stage 1; go to Stage 2. If the feature needs big-picture content that is missing, say so.
2. **Stage 1: project docs.**
   - Pick only the documents needed from the "Document set" table below. For a broad request such as "write the project docs", propose the list with reasons and confirm first. For several or long documents, also confirm the section outline first.
   - **Ask only about what belongs in project docs:** goals, scope, constraints, structure, decisions, research hypotheses, or success criteria that are missing or in conflict. Ask 1–3 questions at a time, each with options (A/B/C) and a recommendation. For decisions with real trade-offs, show 2–3 alternatives with pros and cons. Do not ask about minor matters such as wording or table layout; settle them with sensible defaults. Do not re-ask what was answered.
   - If the user mentions feature details, do not ask about them or write them into documents; keep them as **parked details**.
   - Write only content that falls under classes 1–4 of the classification. Follow the per-document rules in [doc-guide.md](references/doc-guide.md), and use the [templates](assets/templates/) as the skeleton, filling in the `{{...}}` slots. Delete template sections that have no content for this project instead of leaving them empty. The exception is any section whose title includes "open items": keep it, and write "none" if it is empty. Where doc-guide.md sets its own rule (e.g. experiment design items), follow that rule.
   - Review with [review.md](references/review.md), then save after the user approves. At the end of Stage 1, show the parked details and the classification check table (the items whose classification was unclear).
3. **Gate.** Decide whether feature details go to an external feature tool or to this skill's feature template. If it is not decided, ask; if the user already said, do not ask. With an external feature tool, save kickoff files for all features, including those not starting soon, and finish this skill's work. This is because parked details exist only in this conversation. If the user needs no feature docs for now, finish here.
4. **Stage 2: feature docs.** Write one `docs/features/<feature-slug>.md` per feature. Start from the parked details; at this stage, ask about feature details. If a big-picture decision that the project docs lack turns out to be needed, stop and say so. Once the user approves, fix the project docs first, then return to the feature doc. After saving a feature doc, link it in the roadmap's Features column.

Save only after showing the draft or the changes and getting approval. If the user already allowed saving right away, save within that scope and summarize the result.

## Classification: does it go in project docs?

Ask from the top and stop at the first "yes".

1. **Is it an externally set requirement or constraint that applies to the whole project?** → project docs, including the value.
   - This covers goals set by the user, safety, hardware, runtime environment, and the like.
   - If the user set it but it applies to one feature only, it is class 5.
2. **Is it a contract that several features or components must follow together?** → project docs.
   - A contract means changing one side forces a change on the other (e.g. units, coordinate frames, message formats between modules). Two features that happen to use the same value do not form a contract; keep the value in each feature doc.
   - If it is a contract but the value may be tuned during implementation, write in project docs only the contract and where the value is defined (e.g. `control_rate_hz` in `config/control.yaml`); keep the value itself in that one place. That way, changing the value does not require editing the docs.
3. **Is it a decision that would change the project's direction or structure?** → decision record (DEC).
   - This covers decisions chosen by comparing alternatives.
   - A choice inside one feature is class 5.
4. **Is it a research question, a hypothesis, or an experiment procedure or metric that tests them?** → `study/` docs.
   - A test procedure that checks one feature is class 5.
5. **None of the above** → feature docs.

When unclear:
- Judge by the present. Do not move something into project docs only because it might be shared later.
- If you cannot tell whether a value is a requirement that must hold or a tuning value that may change, ask the user in Stage 1.
- If it is still unclear, keep it in the feature doc marked as a promotion candidate. Safety-related items go in project docs instead.

For how the same value can belong in different places depending on its role, see the classification examples in [doc-guide.md](references/doc-guide.md).

## Core principles

- **Project-level only.** Project docs contain classes 1–4 only. Never invent numbers, tools, references, or results.
- **Mark status.** Give one status to each item that has a status slot in its template. Even where there is no status slot, write an undecided value as `Open`. Mark each whole document `Draft` or `Final` in its header.
  - `Confirmed`: decided by the user
  - `Proposed`: suggested, but the user has not decided yet
  - `Open`: not decided yet; note who decides and when
  - `Assumed`: a minor choice the user left to you; never present it as agreed
  - `Superseded`: dropped or replaced; keep it and link the replacement, if any
- **One fact, one place.** If the same content is written in several documents, every edit must touch all of them, and missing one creates a contradiction. Elsewhere, use only an ID or link, plus a one-line summary if needed. Reasons for project-level decisions live only in DECs. Do not repeat the same caveats in every document.
- **Current state only.** Do not write change history such as "changed from A to B". Git keeps what changed; DECs keep why. Documents that hold only what is valid now do not confuse readers.
- **Short and decidable.** Keep sentences short, and write criteria that decide pass or fail. Use one term per concept. For wording that cannot be judged, such as "fast", ask for a criterion or mark it `Open`.
- **Cite sources.** Give a source for every confirmed item, e.g. `2026-03-02 conversation decision`, `notes/meeting.md §2`.
- **Keep plans and results apart.** Do not write hypotheses or expected benefits as results. Pre-experiment documents contain no measurements or conclusions.
- **Surface conflicts.** If a new remark differs from something already confirmed, do not silently overwrite it; show the conflict and confirm.
- **Report truthfully.** Report only paths you actually saved. If you cannot write files, give the draft in the response.

## Document set

| Path | Contains | Use when |
| --- | --- | --- |
| `docs/project-overview.md` | Purpose, users, project success criteria, scope and non-scope | Always |
| `docs/requirements.md` | Requirements, quality criteria, and constraints shared by several features | There are shared requirements or constraints. If there are only a few, add a "Shared requirements and constraints" section to the overview, in the same table format with IDs |
| `docs/architecture.md` | Overall structure, component responsibilities, contracts between components | The structure is decided |
| `docs/decisions.md` | Direction and structure decisions (DECs): context, alternatives, decision, consequences | Create it at the first direction decision |
| `docs/roadmap.md` | Per roadmap phase: goal, done criteria, features, progress | Always. If there is only one piece of work, make a single phase. Among project docs, progress is written only here |
| `study/research-overview.md` | Research questions, hypotheses, falsification conditions | There are research questions |
| `study/experiment-design.md` | Experiment procedure, metrics | Experiments are defined in advance |
| `study/evaluation.md` | Metrics shared by several experiments | By default, part of the experiment design |
| `docs/features/<feature-slug>.md` | Details of one feature | In Stage 2, only without an external feature tool |

Project docs are never recreated for an upgrade; the one set keeps being edited. For several independent experiments, use `study/experiments/<experiment-slug>/experiment-design.md`. If the project already has path conventions, follow them.

## Mode notes

- **Review:** Report only; do not edit files. For each issue, give the location (file and section, or ID), grade (WARNING or BLOCKED), reason, and suggested fix, and end with an overall verdict (PASS/WARNING/BLOCKED). The grades are defined in [review.md](references/review.md). Edit only when the user asks.
- **Update:** Follow the update rules and procedure in [ids-and-updates.md](references/ids-and-updates.md). Keep editing the one file for the same purpose; do not create copies such as `-v2.md`.
- **Kickoff file:** For each feature or experiment, write it from the [template](assets/templates/kickoff/kickoff.md) and save it as `kickoff/<feature-slug>.md`. Do not put it in `docs/`. When redoing a feature's kickoff file, edit that file instead of making a copy. Do not assume any specific tool or workflow.

## Response

Show only what is needed: the document list and reasons, questions, the content or a change summary, and review results. Follow the user's language and the project's terminology.
