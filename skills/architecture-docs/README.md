# Architecture Docs

Create, update, and audit Markdown architecture documentation grounded in requirements and implementation. Keep a high-level system/API view and split only genuinely complex subsystems into linked detail documents.

Examples:

- “Document the current system architecture from the API entry points and actual runtime wiring.”
- “Update only the architecture descriptions affected by this change.”
- “Audit the Agent handoff and checkpoint design against the current implementation; do not edit files.”
- “Explain this module hierarchy using a readable ASCII diagram in chat.”

By default, write `docs/architecture.md`; add detail documents under `docs/architecture/` only when justified. Preserve project-specific paths and document roles. Use ASCII/Unicode, Mermaid, tables, or prose according to the reader's needs. No new renderer, MCP server, or image export is required.

[SKILL.md](SKILL.md) defines the workflow. [Documentation](references/documentation.md) covers views, organization, and maintenance. [Visualization](references/visualization.md) covers format selection and text diagrams. For Mermaid, apply the existing `mermaid-diagrams` skill rather than duplicating its syntax and rendering guidance.

The workflow draws inspiration from [design-doc-mermaid](https://github.com/SpillwaveSolutions/design-doc-mermaid) (code-based documentation and verification); it is an independently written skill, not an installation or copy of that package.
