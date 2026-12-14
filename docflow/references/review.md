# Review

## Checklist

Check before saving documents, and in Review mode.

```text
- [ ] Sources: every confirmed item has a conversation or file source. No invented numbers, tools, references, or results.
- [ ] Status: Confirmed/Proposed/Open/Assumed/Superseded are accurate. Nothing assumed is written as agreed.
- [ ] Lifespan: project docs contain no feature details or tuning values, and no progress outside the roadmap. Each item sits where the classification puts it.
- [ ] Duplication: each fact is in one place. Reasons for project-level decisions are only in DECs. The same caveats are not repeated.
- [ ] Current state: no change-history wording such as "changed from A to B".
- [ ] Decidability: acceptance criteria, success criteria, and metrics can decide pass or fail, and have units.
- [ ] Consistency: goals, scope, terms, and numbers agree across documents. IDs and links point to real definitions.
- [ ] Roadmap: each phase has feature names in English slug form in its "Features" column.
- [ ] Research (if any): hypotheses have falsification conditions. Comparisons are fair. No results or conclusions written in advance.
- [ ] Scope: no claim of having produced or run code, task lists, or experiment results.
- [ ] Update (if any): unrelated content, IDs, and links are unchanged. The impact is reported.
- [ ] Ready to start (feature docs and kickoff files only): Open items that block the start are marked, and the conditions needed to start are decided.
```

**Reader test.** For important documents, ask: "Could someone who never saw this conversation read only these documents and start work?" Think of 3–5 questions such a reader would ask, and look for the answers in the documents. If subagents are available, give only the documents to a fresh instance with no context and have it answer the same questions. Where answers are wrong or missing, fill the gap.

## End of Stage 1

When Stage 1 is finished, briefly show these two things:

- **Classification check table:** only the items for which it was unclear whether they belong in project docs or feature docs, so the user can correct the classification.

  | Item | Class (1–5) | Where | Reason |
  | --- | --- | --- | --- |

- **Parked details:** feature details the user mentioned during Stage 1. Pass them on unchanged to Stage 2 or the kickoff file.

## Grades

| Grade | Meaning | Next step |
| --- | --- | --- |
| `PASS` | No issues at the requested maturity (Draft/Final) | Mention remaining Open items separately |
| `WARNING` | Issues that do not block work: uncertain sources, ambiguous wording, parts that could not be checked | Report and proceed. Ask only about items that need a new decision |
| `BLOCKED` | Issues that prevent progress: required decisions conflict; a Final document lacks goal, success, or safety criteria; sources or access are missing | State what is blocked and which decisions are needed, then stop |

A Draft that marks its Open items accurately does not get a WARNING just for having them. Document quality and readiness to start can be graded separately, e.g. `Content (Draft): PASS / Ready to start: BLOCKED — success criteria undecided`.

## Automated check

If Python can be run, run this skill's validation script by its **absolute path**, passing every saved document. The skill folder is the directory containing this skill's `SKILL.md`. Do not assume the current working directory is the skill folder.

```bash
python <skill-dir>/scripts/validate_documents.py --project-root <project-dir> --check-ids docs/requirements.md study/experiment-design.md
```

- Requires Python 3.9+. If `python` is not available, find the actual executable, such as `python3`. No extra packages are needed.
- The script checks form only: whether headings exist, whether unfilled `{{...}}` slots remain, whether relative links are broken, and whether IDs are defined twice or referenced without a definition. See `--help` for options.
- Report script results and content review results separately. A script PASS does not mean the content is right.
- If the script could not be run, state why and what you checked by hand.
