---
name: architecture-docs
description: Create, update, or audit software architecture documentation from requirements, code, configuration, and existing records. Use for system-level or subsystem architecture, API and runtime flows, component boundaries, dependencies, architecture drift, or ASCII explanations of software structure. For a standalone Mermaid diagram, use mermaid-diagrams instead.
---

# Architecture Docs

Maintain architecture documentation that lets readers understand the system before inspecting implementation details. Use Markdown as the default source of truth for the description; the actual code and contracts establish implemented behavior.

## Scope and mode

- Follow the requested audience, scope, language, format, and project rules. Use the smallest applicable workflow; a chat-only or single ASCII diagram request does not require a new document or a whole-repository audit.
- **Create:** document the requested design or existing system from available evidence. Distinguish proposed design from implementation.
- **Update:** inspect the existing documents and relevant changes; edit only affected descriptions, diagrams, and links. If architecture has not changed, do not rewrite the document.
- **Audit:** compare documentation with implementation and contracts. Report actionable discrepancies with document location, code or contract evidence, impact, and uncertainty. Read-only unless fixes are requested.
- Do not modify implementation, reorganize unrelated documents, record new decisions, install tools, or commit merely because this skill is selected. Follow the authorized scope.

## Document location and hierarchy

1. Use the user's explicit destination, then applicable project conventions, then the existing architecture document and directory. Respect an established custom location such as `docs/agentic-architecture/`.
2. Otherwise, use `docs/architecture.md` as the main system architecture document. Start with a single Markdown file.
3. For complex subsystems that justify independent reading or maintenance, add linked detail documents under `docs/architecture/`. Choose filenames by subsystem or domain, not by a mandatory list of views. Do not create a directory just to match an example.
4. Keep the main document at system/API level: boundaries, external dependencies, major internal responsibilities, end-to-end request and data flow, and links to details. Detail documents own subsystem-specific design. Do not duplicate the same detailed narrative or diagram across levels.
5. Inspect the role of existing files before writing. Never overwrite design or development rules with a system description. If the intended path is occupied by such rules, preserve them and resolve the collision under existing project conventions or with the user. Do not rename or migrate files without appropriate authority.
6. Update affected documentation indexes and relative links when adding or relocating documents. Honor Git tracking policies; do not link a shared document to an untracked Plan or Handoff.

## Workflow

1. Establish the question, intended reader, mode, existing documents, and scope. Read the relevant project instructions and authoritative requirements or decisions first; ask only for missing decisions that materially change the work.
2. Trace the relevant implementation: entry points, runtime assembly, public interfaces, component ownership, actual call paths, state/data stores, external integrations, configuration and deployment when applicable. Use tests and observed execution as supporting evidence; imports and directory names alone do not prove runtime behavior. For design-only work, use the approved requirements and mark unverified details.
3. Extract the boundaries, contracts, dependencies, normal flows, and material conditions, failure paths, and security boundaries. Separate implemented behavior, configuration-dependent behavior, planned or proposed design, and unknowns. If intent and implementation disagree, surface the discrepancy rather than silently treating either as proof of the other.
4. Select only the views and formats needed to answer the reader's questions. Read [documentation.md](references/documentation.md) for the document structure, view selection, or maintenance examples; read [visualization.md](references/visualization.md) for ASCII, Unicode, or mixed visualization guidance.
5. Write or update the relevant document. Preserve useful terminology, existing sections and diagram IDs, and link to the applicable ADR rather than copying its rationale. Keep source anchors for important non-obvious claims (stable file paths and symbols where useful); avoid references that expose secrets or unnecessary line-number churn.
6. Verify the affected descriptions and diagrams against evidence. Check relative links, boundaries, arrow meanings, alignment, readability, and consistency between the main and detail documents. For Mermaid, render using existing compatible tools when available; distinguish source checks, successful rendering, visual inspection, and verified runtime behavior. Report unavailable checks and material unknowns.

## Visualization and skill composition

- ASCII/Unicode text diagrams and Mermaid are equally valid choices. Choose according to meaning, reader, width, and actual readability, not a preference for one syntax. A table or prose may be clearer than either.
- Preserve an existing or explicitly requested format. Use `mermaid-diagrams` when Mermaid is selected; consult its relevant instructions if available. For ASCII or Unicode diagrams, use the visualization reference directly.
- Keep diagrams inline in Markdown code fences. Create standalone diagram files, PNG/SVG/PDF/HTML, or other exports only when requested or required by the destination. Do not require MCP, external rendering services, automatic package installation, or a specific model or agent.
- Use `writing-clearly-and-concisely` for document structure and wording as applicable. Use `decision-record` only when a durable technical decision needs to be recorded within the task's authority. Do not force a skill chain or create a separate ADR for every architecture description.

## Completion

For an edit, report the changed paths, material scope or design assumptions, and checks actually performed. For an audit, report findings in priority order with evidence and the review limits; do not invent drift or rewrite documents just to make a change. A document should be useful without reading every related file; follow detail links only when needed.
