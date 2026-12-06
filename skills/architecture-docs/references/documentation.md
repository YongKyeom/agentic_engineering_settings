# Architecture documentation: views, structure, and maintenance

Use this reference when creating a substantial architecture document, deciding where details belong, or reviewing drift. Choose the relevant sections; this is not a required inventory or a fixed methodology.

## Reader and document boundary

- The main architecture document should explain what the system does, what lies inside/outside it, and how a representative request or data item moves through major components. Show public API/CLI/event entry points, external interfaces, major ownership boundaries, and material state or data flows where applicable.
- A subsystem document explains its internal components, contracts, execution and state transitions, and material failure cases at the level needed by its maintainers. Keep shared contracts in the shared subsystem document and link from domain-specific documents.
- Prefer one file until a subsystem has a coherent independent responsibility, a distinct reader, or a sufficiently independent change cycle. Different diagram views are normally sections of the same document, not separate files.
- The system description is not a replacement for development rules, a work plan, a handoff, API reference, or an ADR. Summarize relevant context and link to its maintained source. Never turn a design proposal into an implementation claim.

A small project may need only `docs/architecture.md`. A complex service could use:

```text
docs/
├── architecture.md              # Whole system / public API view
└── architecture/
    └── agentic-architecture.md  # Internal agent runtime design, if present
```

Only add domain-specific detail documents when the individual domains actually need independent documentation. For example, topology, handoff, state, tool execution, and recovery can be sections of `agentic-architecture.md` rather than five files. Honor existing names and locations. Do not manufacture an agent subsystem for a non-agent project.

## Choose architectural views

| Reader's question | View | Evidence to look for |
| --- | --- | --- |
| What is inside the system, and who interacts with it? | Context and interfaces | Entry points, public API contracts, external integration adapters |
| Which components own which responsibilities? | Component and dependency | Runtime composition, module contracts, imports checked against actual wiring |
| What happens for a request or job? | Runtime | Handler/call path, branches, async boundaries, tests or traces |
| Who owns state, and when does it change? | State and persistence | State schema, transitions, writes, checkpoint/transaction boundaries |
| Where do data and artifacts come from or go? | Data | Schemas, transformations, repositories, storage ownership |
| Where and how is the system executed? | Deployment and operations | Manifests, configuration, startup, resource and network boundaries |
| What happens when a dependency fails or a request is rejected? | Failure and recovery | Error paths, retries, idempotency, rollback, cancellation, authorization |
| What prevents unauthorized access or unintended writes? | Trust and security | Authentication, authorization, approval, validation, enforcement points |

Include only views that clarify the architecture at the chosen level. A complex agent system may need handoff, control ownership, interrupt/resume, tool authority, checkpointing, and failure flows in a shared design document. A data/ML system may need data lineage, preprocessing, training/inference separation, model artifacts, and versioning. A frontend may need component ownership, client state and network interactions. These are prompts for analysis, not claims about any project.

## Optional document skeleton

Adapt or omit sections; use the project's language and existing headings. For the main document, keep internal detail concise and link to the relevant subsystem only where it exists.

```markdown
# Architecture

## Overview
Purpose, scope, current implementation or proposed design, and relevant constraints.

## System context
External users/systems, entry points, trust and system boundaries.

## Components
Major responsibilities and dependencies; a diagram or table as appropriate.

## Runtime and data flow
Representative end-to-end paths, material branches, conditions, and failures.

## State and external interfaces
State ownership, contracts, persistence, and key integration boundaries if relevant.

## Deployment and operations
Relevant runtime/deployment configuration, observability, and limits if known.

## Related documents and decisions
Links to existing detail documents, ADRs, and maintained contracts.
```

## Evidence and change maintenance

- Base factual descriptions on the relevant revision of code, configuration, contracts, and tests. A requirement or ADR establishes intent; it does not prove that code is deployed or executed. A test establishes behavior only within its tested conditions.
- When important, identify implemented, configuration-dependent, planned, proposed, and unknown behavior. Indicate conditional paths with the actual condition. Do not label a component as implemented from a directory name or stub alone.
- Keep stable source paths/symbols near major non-obvious claims and record version or revision where needed for an audit. Avoid sensitive data and excessive line citations that become stale with every refactor.
- For updates, compare the relevant diff or current code to existing text and diagrams. Trace changed callers, wiring, contracts and state boundaries as needed. A pure internal refactor may require no architecture change. Update high-level views only when the high-level contract, boundary, or flow changes; keep the details with their owner.
- If documents disagree, identify which claims and which authority differ. Report material drift, including evidence, impact, and uncertainty. Avoid treating an intentionally omitted internal detail as drift without a reason it matters to the intended reader.
- Check existing navigation, affected links, terminology, status labels, and descriptions alongside their diagrams. Report actual verification, not an implied runtime or deployment guarantee.
