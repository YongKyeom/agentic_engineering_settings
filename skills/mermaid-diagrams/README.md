# Mermaid Diagrams

Create and edit text-based diagrams and lightweight quantitative charts for software, process, and technical documentation. The skill selects a view or chart for the user's question, preserves existing visualizations during focused edits, and checks the actual rendering when tools are available.

Examples:

- “Show this retry flow as a Mermaid sequence diagram.”
- “Add the timeout branch to this flowchart and keep its styling.”
- “Create an ERD from these tables; leave unknown cardinalities marked.”
- “Export this Mermaid diagram as SVG for the architecture document.”
- “Visualize daily API traffic as a Mermaid line chart.”
- “Compare model evaluation metrics using a bar chart.”
- “Show operating cost composition as a pie chart.”
- “Improve chart colors, labels, and layout while preserving the data.”

[SKILL.md](SKILL.md) contains the workflow and routes to focused syntax references. References cover flowcharts, sequences, classes, ERDs, C4, infrastructure architecture, lightweight charts, configuration, and export. They are loaded as needed rather than as a single tutorial.

For quantitative visualization, see [Charts](references/charts.md) for chart selection, applicability, data integrity, color, layout, and renderer compatibility. Use dedicated plotting tools for complex statistical graphics or publication-quality figures.

Rendering support depends on the destination's Mermaid version and configuration. Keep editable source with any requested exports and distinguish syntax checks from visual inspection. The skill does not require a full architecture hierarchy or additional diagrams for every documentation task.

See the [Mermaid documentation](https://mermaid.js.org/) for version-specific features and the [Mermaid CLI](https://github.com/mermaid-js/mermaid-cli) for local rendering.

## Batch validation

Keep Mermaid inline in Markdown by default; export images only for a requested deliverable or temporary inspection. With Python 3.10+ and an existing Mermaid CLI (`mmdc`) on PATH, run:

```sh
python3 /path/to/mermaid-diagrams/scripts/validate_mermaid.py docs/architecture.md
```

Use one or more Markdown files or directories. The [validator](scripts/validate_mermaid.py) checks top-level fences, reports file and line, applies a per-render timeout, and removes temporary render files. It does not install tools or call an external rendering API. Inspect nested/host-specific Markdown and visual quality separately. Exit 0 means all discovered blocks rendered (or no blocks found), 1 means failure, and 2 means unavailable rendering or invalid arguments. `SKIP` is not `PASS`.

To run its dependency-free tests from the skill directory:

```sh
python3 -m unittest discover -s tests -v
```
