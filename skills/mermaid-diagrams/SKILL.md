---
name: mermaid-diagrams
description: Create, edit, and validate Mermaid diagrams and lightweight data visualizations, including flows, sequences, states, class models, ERDs, architecture views, line charts, bar charts, and composition charts. Use when Mermaid is requested or text-based diagrams and charts suit the explanation; preserve the user's chosen format.
---

# Mermaid Diagrams

Produce a diagram or chart that communicates the intended information clearly and remains easy to edit in its destination.

## Scope and diagram choice

- Preserve the requested notation, source file, language, and delivery format. A small edit should retain the existing diagram's structure and styling unless the requested change requires more.
- For Markdown documentation, prefer inline fenced `mermaid` blocks as the editable source. Generate standalone `.mmd` or PNG/SVG/PDF/HTML deliverables only when requested or required by the destination; use temporary files for local verification.
- Choose the view from the question being answered. An architecture request does not require a C4 hierarchy, a database schema, or a source-code audit. Use supplied facts first; inspect relevant implementation only when the requested diagram needs it.
- Keep facts, proposals, and unknowns distinct. Do not invent components, calls, cardinalities, protocols, or behavior to fill a view.
- A diagram should clarify a relationship, sequence, state, or decision. Ordinary prose or a table may be sufficient. For publication-quality research figures, use the document's scientific and layout requirements rather than treating Mermaid as the default.
- Use Mermaid charts for lightweight quantitative visualization in Markdown when the data, relationships, and required presentation fit the target renderer's capabilities. Prefer a table for exact-value lookup or a simple ASCII chart when rendering adds little value.
- Preserve actual values, units, ordering, and uncertainty. Do not fabricate, silently aggregate, normalize, interpolate, or omit data to fit a chart.
- For complex statistical graphics, dense datasets, advanced chart types, interactive dashboards, or publication-quality figures, use an appropriate visualization tool rather than forcing Mermaid.

Read only the reference needed for the chosen view:

| Question | View and reference |
| --- | --- |
| What happens next; where does a decision branch? | [Flowchart](references/flowcharts.md) |
| Who calls whom, and in what order? | [Sequence](references/sequence-diagrams.md) |
| What classes or domain concepts relate? | [Class](references/class-diagrams.md) |
| What entities and cardinalities are modeled? | [ERD](references/erd-diagrams.md) |
| What systems, applications, or components are in scope? | [C4 syntax](references/c4-diagrams.md), when that notation is useful |
| How are infrastructure resources connected? | [Architecture syntax](references/architecture-diagrams.md), when supported by the renderer |
| How should styling, layout, embedding, or export work? | [Configuration and export](references/advanced-features.md) |
| How do quantitative values trend, compare, or compose a whole? | [Charts](references/charts.md) |

For other types, consult the relevant [official syntax documentation](https://mermaid.js.org/intro/syntax-reference.html), such as [state diagrams](https://mermaid.js.org/syntax/stateDiagram.html), [Gantt](https://mermaid.js.org/syntax/gantt.html), or [git graphs](https://mermaid.js.org/syntax/gitgraph.html). Verify less familiar syntax against the renderer's version.

## Author and refine

1. Identify the intended reader, the specific question, and the target document or renderer from the request. Ask only if an unresolved choice changes the result.
2. Include the elements and relationships needed for that question. Use stable, simple IDs and readable labels; keep related diagrams' names consistent.
3. Select direction and grouping for the available page width. Shorten labels or split views when the result becomes unreadable; do not shrink text to fit an overloaded canvas. Use color and shape consistently, with labels carrying the meaning.
4. Render the changed diagram when a compatible tool or preview is available. Inspect labels, crossings, arrow direction, clipped content, contrast, and legibility at the intended size; patch and rerender affected output.
5. Return or save the requested Mermaid source and any requested export. Briefly state assumptions and the checks actually performed. Syntax validation alone does not establish visual quality or factual accuracy.

A small flowchart can start with:

```mermaid
flowchart LR
    request["Receive request"] --> valid{"Valid?"}
    valid -->|Yes| process["Process request"]
    valid -->|No| error["Return validation error"]
```

## Compatibility and verification

- Use the destination's renderer when possible. Mermaid versions, enabled diagram types, fonts, icons, configuration, and security settings differ between hosts. A successful local render does not prove the same result in GitHub, Notion, an editor, or a slide exporter.
- Prefer existing local tooling. With Mermaid CLI available, render to a temporary SVG for inspection, for example `rtk proxy mmdc -i diagram.mmd -o diagram.svg` in a temporary directory. Use the command without the RTK prefix where RTK is unavailable. Check `mmdc --help` before relying on version-specific flags. Do not require a new MCP server, external rendering service, or automatic package installation.
- If the target renderer rejects a feature, simplify while preserving meaning or propose a compatible notation. Do not silently change the requested notation. Avoid global installation or host configuration changes solely to obtain a preview.
- If rendering is unavailable, check the source against the applicable syntax and explicitly report that rendering and visual inspection were not performed. Do not claim a diagram is validated from a code block alone.

## Batch validation of Markdown

For multiple diagrams, use [scripts/validate_mermaid.py](scripts/validate_mermaid.py) with Python 3.10+ and an existing `mmdc` executable on PATH. Resolve the script path from this skill's directory; run it against only the relevant project files or directory. With RTK available, wrap the Python command in `rtk proxy`.

```sh
python3 /path/to/mermaid-diagrams/scripts/validate_mermaid.py docs/architecture.md
python3 /path/to/mermaid-diagrams/scripts/validate_mermaid.py docs/architecture/ --timeout 30
```

The script checks top-level fenced blocks, including backtick and tilde fences, ignores examples inside other code fences, and renders trusted sources to temporary SVG files that are removed afterward. It is not a full Markdown parser: inspect nested list/blockquote diagrams and other host-specific markup separately. The script does not install packages or call a rendering service; avoid external assets if offline rendering is needed. `PASS` means a local render succeeded, `FAIL` means an input or rendering error, and `SKIP` means rendering could not be performed. Exit codes: 0 = all discovered blocks rendered or none found; 1 = failure/input error; 2 = rendering unavailable (or invalid CLI arguments). Never report a skipped check or an empty scan as rendered. Separately inspect visual quality and destination compatibility.
