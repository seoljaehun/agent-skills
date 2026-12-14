# {{Project name}} — Architecture

> Document status: {{Draft/Final}}
> Updated: {{YYYY-MM-DD}}
> Sources: {{conversation or document sources}}

## Components

| Component | Responsibility | Inputs and outputs | Related requirements | Status |
| --- | --- | --- | --- | --- |
| {{component}} | {{role}} | {{input → output}} | {{requirement ID links}} | {{status}} |

## Data and control flow

{{normal flow between components and rules for failures and exceptions}}

## Cross-component contracts

| Contract | Value or where defined | Components that follow it | Status | Source |
| --- | --- | --- | --- | --- |
| {{interface, data format, unit, or shared value}} | {{a value that rarely changes, or the file or document that defines it}} | {{components}} | {{status}} | {{source}} |

## External dependencies

| Dependency | Purpose | Version and compatibility | Status |
| --- | --- | --- | --- |
| {{only libraries, tools, or devices fixed by a decision}} | {{reason}} | {{conditions}} | {{status}} |

## Risks and open items

- {{assumptions to verify, risks, who decides and when}}
