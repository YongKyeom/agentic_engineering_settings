# Architecture visualization

Choose the representation that communicates the relationship most clearly for the intended reader and host. ASCII and Mermaid are both first-class formats; use either even when both render correctly. Do not duplicate a view in both unless there is a specific accessibility or delivery need.

## Choose a representation

| Question or constraint | Useful default, not a mandate |
| --- | --- |
| Directory or ownership hierarchy | ASCII/Unicode tree |
| Simple topology, pipeline, or state/data layout | ASCII/Unicode boxes or compact flow |
| System boundaries and component dependencies | ASCII/Unicode or Mermaid flowchart |
| Many participants, ordering, async calls, or alternatives | Mermaid sequence or flowchart; a compact ASCII flow if clearer |
| Material state transitions | Mermaid state diagram or a small labeled text flow |
| Entity relationships and cardinalities | Mermaid ERD or a table |
| Responsibility, contracts, conditions, and comparisons | Table or prose |

For Mermaid, apply the `mermaid-diagrams` skill and its relevant syntax or layout reference; do not reproduce its guidance here. Consider target renderer and version, logical grouping, labeled edges, semantic styling, and light/dark readability. Never rely on a successful local render as proof of layout or factual quality.

## ASCII and Unicode diagrams

Use fenced `text` blocks with spaces and monospace alignment. Pure ASCII is portable; Unicode box-drawing can be more readable when the destination handles the characters correctly. Preserve the user's chosen variant. Avoid tabs and wide, crowded diagrams. Check column widths in the actual destination: CJK characters, emoji, and some Unicode characters may have different display widths from their character counts. Move long labels outside boxes or use compact stable English identifiers plus a local-language legend when that helps alignment.

A tree represents containment or ownership, not calls. Make that meaning clear:

```text
Application
├── API
├── Agent Runtime
│   ├── Routing
│   ├── Execution
│   └── State Management
└── Integration Adapters
```

Pure ASCII topology (arrows are request dispatch):

```text
+--------+   +---------+   +---------+
| Client |-->| API     |-->| Runtime |
+--------+   +---------+   +----+----+
                                |
                     +----------+----------+
                     v                     v
                +---------+           +---------+
                | Tool A  |           | Tool B  |
                +---------+           +---------+
```

This is a generic illustrative topology, not evidence that both tools execute. Label actual selection conditions or ordering when they matter.

Unicode boxes (a logical boundary, with an external dependency):

```text
           Client
              │ request
              ▼
┌───────────────────────────┐
│ Application               │
│                           │
│   ┌───────────────────┐   │
│   │ API / Entry Point │   │
│   └─────────┬─────────┘   │
│             ▼             │
│   ┌───────────────────┐   │
│   │ Runtime           │   │
│   └─────────┬─────────┘   │
└─────────────┼─────────────┘
              │ read/write
              ▼
         State Store
```

Simple linear data flow:

```text
Input -> Validate -> Transform -> Persist
            |
            +-- invalid --> Reject
```

These patterns are illustrative. Replace their labels and relationships with the actual system's evidence. Do not import their business rules or treat containment as execution order.

## Quality checks for any format

- Start with the reader's question and choose a single level of abstraction. Group related elements; draw boundaries and material external dependencies explicitly.
- Use arrows with meaningful directions and labels where needed (request, event, data, control, dependency). Do not imply an invocation from a mere import or a guaranteed order from a list. Show conditions, exceptional paths, and status only where they help understanding.
- Prefer short stable names, appropriate line length and whitespace, and an obvious reading order. Keep diagram labels consistent with surrounding text. Add a legend only if encoding needs one; never rely on color alone.
- If the diagram becomes dense, simplify it or split into views within the same document before creating new files. Use a different representation if it is more legible.
- Inspect ASCII alignment and widths in the destination when possible. Inspect Mermaid's rendered labels, overlap, arrow direction, crossings, clipping, and contrast with a compatible existing tool. When the destination cannot be checked, state that limitation. Keep editable text as the canonical source and avoid unrequested exports.
