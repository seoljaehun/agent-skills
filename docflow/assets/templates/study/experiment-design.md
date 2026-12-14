# {{Experiment title}} — Experiment Design

> Document status: {{Draft/Final}}
> Updated: {{YYYY-MM-DD}}
> Sources: {{conversation or document sources}}

## Identification

- ID: EXP-001
- Hypotheses tested: {{hypothesis ID links}}
- Related requirements: {{requirement ID links, or none}}
- Purpose: {{which difference is tested and why}}
- Status: {{status}}

## Setup and comparison

- Environment: {{simulator, hardware, dataset}}
- Treatment: {{method}}
- Comparison (baseline): {{method}}
- Conditions held equal: {{time, training budget, initial state, etc.}}

## Variables

| Type | Item | Value or range / status |
| --- | --- | --- |
| Independent | {{condition varied}} | {{value, or Open}} |
| Dependent | {{observed quantity}} | {{metric ID}} |
| Controlled | {{fixed condition}} | {{value, or Open}} |

## Procedure and reproducibility

- Repetitions and rationale: {{count and why}}
- Seeds and reset: {{seeding method, how the initial state is reset}}
- Data splits: {{train/validation/test separation and leakage prevention, or why not applicable}}
- Procedure: {{reproducible steps}}
- Recorded data: {{values, units, environment info to save, including failed runs}}

## Metrics and criteria

| ID | Definition | Unit | Aggregation and better direction | Success criterion |
| --- | --- | --- | --- | --- |
| MET-001 | {{what is measured and how}} | {{unit}} | {{mean, max, etc.; higher or lower is better}} | {{criterion, or Open}} |

- Confirmatory analysis: {{pre-set decision rules}}
- Exploratory analysis: {{what may be examined afterwards; kept separate from confirmatory}}

## Exceptions and safety

- Exclusions, missing data, failed runs: {{keep them in the denominator and record reasons}}
- Stopping conditions: {{termination rules for safety, budget, errors}}
- Plan changes: {{record what changed, why, and which comparisons it affects}}

## Open items

- {{item — who decides and when, or none}}
