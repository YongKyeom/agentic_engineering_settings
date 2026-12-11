# Lightweight Data Visualization

Read this reference when creating or editing quantitative charts in Mermaid.
Keep charts editable and inline in Markdown unless another format is requested.

## Applicability

Use Mermaid for small, self-contained charts that communicate a clear
quantitative message without requiring a dedicated visualization pipeline.

Typical use cases:

- Traffic, latency, throughput, and resource usage trends.
- Model performance and benchmark comparisons.
- Training and evaluation metric summaries.
- Token usage, operating costs, and budget composition.
- Actual versus target or baseline comparisons.
- Simple multidimensional evaluations and weighted flows.

Mermaid is not a general-purpose plotting library. Prefer Matplotlib,
Seaborn, Plotly, or another suitable tool for:

- Dense or high-frequency time-series visualization.
- Distribution plots, histograms, box plots, violin plots, and KDE.
- General scatter plots, correlation matrices, and statistical heatmaps.
- Confidence intervals, error bars, and uncertainty bands.
- Logarithmic, dual-axis, or specialized coordinate systems.
- Complex stacked/grouped charts or multi-panel figures.
- Interactive dashboards and exploratory data analysis.
- Publication-quality research figures requiring precise visual control.

If readers primarily need exact values, prefer a table. If rendering is
unavailable or unnecessary, consider a compact ASCII chart.

Preserve an explicitly requested visualization format. Explain material
limitations instead of silently changing the deliverable.

## Chart selection

| Question | Chart | Mermaid syntax |
| --- | --- | --- |
| How does a value change over time? | Line | `xychart` / `xychart-beta` |
| How do categories compare? | Bar | `xychart` / `xychart-beta` |
| How do actual and reference values compare? | Mixed bar/line | `xychart` / `xychart-beta` |
| How is a meaningful total composed? | Pie | `pie` |
| How do items compare across two dimensions? | Quadrant | `quadrantChart` |
| How do profiles compare across common dimensions? | Radar | `radar-beta` |
| Where does a measurable quantity flow? | Sankey | `sankey` / `sankey-beta` |

Choose the simplest chart that communicates the intended message.
Do not create multiple charts for the same information without a reason.

Diagram names, configuration options, legends, and data-label support
vary across Mermaid versions and host integrations. Use syntax supported
by the destination renderer.

## Data integrity

- Use supplied or verified data. Clearly identify illustrative examples.
- Preserve units, category order, time intervals, and metric definitions.
- Ensure each XY series has the same number of values as its category axis.
- Use chronological order for time series and meaningful order for categories.
- Distinguish missing values from zero; do not invent replacement values.
- Do not imply equal elapsed time for irregularly spaced dates.
- Use a zero baseline for bar comparisons where appropriate.
- For line charts, select a meaningful range without hiding observations
  or exaggerating small changes.
- Use the same scale and units for directly comparable charts.
- Do not combine incompatible units on a single axis.
- Make normalization, aggregation, filtering, and rounding explicit.

## Visual design

### Information hierarchy

- Give each chart one primary analytical purpose.
- Use a concise, descriptive title and meaningful axis labels with units.
- Keep labels short without making their meaning ambiguous.
- Distinguish the primary series from baselines and secondary comparisons.
- Use legends or nearby captions when series cannot be identified directly.
- Avoid decorative elements that do not improve interpretation.

### Color and contrast

- Preserve the project's established theme and semantic colors.
- Prefer the host's default theme when no customization is needed.
- Use a consistent, restrained palette across related charts.
- Use distinct colors for different series, not arbitrary colors for every value.
- Keep comparable series colors consistent across charts.
- Reserve warning colors for meaningful failures, risks, or thresholds.
- Do not rely on red/green or color alone to communicate meaning.
- Check text, axes, plots, backgrounds, and legends in the intended theme.
- Do not force a fixed background or theme that breaks light/dark readability.

An optional starting palette:

| Role | Example color |
| --- | --- |
| Primary series | `#2563EB` |
| Secondary series | `#0D9488` |
| Reference or baseline | `#64748B` |
| Additional comparison | `#7C3AED` |
| Attention or threshold | `#D97706` |
| Error or failure | `#DC2626` |

These colors are suggestions, not universal contrast guarantees.
Adapt them to the renderer, background, and project conventions.

### Layout and information density

- Prefer vertical bars for short category labels.
- Consider horizontal bars for long labels or ranked comparisons.
- Use a wider canvas for time-series and category comparisons.
- Use a balanced or square canvas for quadrant and radar charts.
- Leave enough space for axis labels, titles, legends, and data labels.
- Keep font sizes readable at the actual document width.
- Avoid excessive label rotation, overlapping text, or unnecessary whitespace.
- Prefer simplifying or splitting a chart over shrinking it to fit.

Practical starting points for Markdown:

| Chart | Suggested information density |
| --- | --- |
| Line | Around 5–20 points per series, 1–3 series |
| Bar | Around 3–10 categories, 1–3 series |
| Mixed | Around 3–10 categories, 2 comparable series |
| Pie | Around 2–6 slices |
| Quadrant | Around 4–10 labeled points |
| Radar | Around 3–8 dimensions, 1–3 profiles |
| Sankey | A few stages and a small set of readable flows |

These are readability heuristics, not syntax limits or mandatory thresholds.
Use the actual data, label lengths, and destination width to decide.

If the data exceeds a readable density, use an explicitly justified
aggregation, a focused subset, multiple complementary views, a table,
or a dedicated plotting tool. Preserve access to the full data.

## Examples

All values below are illustrative.

### Line chart

Use for ordered trends. Use equally spaced observations for a categorical
time axis.

```mermaid
xychart-beta
    title "Daily request volume"
    x-axis ["12/01", "12/02", "12/03", "12/04", "12/05"]
    y-axis "Requests" 0 --> 500
    line [120, 180, 150, 310, 420]
```

### Bar chart

Use for comparisons between categories. Keep the baseline and unit
consistent across categories.

```mermaid
xychart-beta
    title "Model accuracy"
    x-axis ["Model A", "Model B", "Model C"]
    y-axis "Accuracy (%)" 0 --> 100
    bar [72, 85, 91]
```

### Horizontal bar chart

Prefer horizontal orientation when category labels are long.

```mermaid
xychart-beta horizontal
    title "Average latency by operation"
    x-axis ["Intent classification", "Tool execution", "Response generation"]
    y-axis "Latency (ms)" 0 --> 2000
    bar [320, 1450, 850]
```

### Mixed bar and line chart

Use only when both series share a meaningful scale and unit.

The example below uses bars for actual values and a line for the target.

```mermaid
---
config:
  xyChart:
    width: 720
    height: 400
  themeVariables:
    xyChart:
      plotColorPalette: "#2563EB, #64748B"
---
xychart-beta
    title "Actual versus target throughput"
    x-axis ["Mon", "Tue", "Wed", "Thu", "Fri"]
    y-axis "Requests/s" 0 --> 500
    bar [220, 310, 280, 350, 420]
    line [300, 300, 300, 300, 300]
```

XY plot colors are assigned in plot declaration order.
Named series and native legends depend on renderer support.
When unavailable, identify the series by chart type and color in a caption.
Do not invent unsupported legend syntax or simulate a secondary axis.

### Pie chart

Use for non-overlapping parts of a meaningful whole.
Use positive values with consistent units.

```mermaid
pie showData
    title Operating cost distribution (%)
    "Inference" : 65
    "Infrastructure" : 20
    "Database" : 10
    "Other" : 5
```

Do not use a pie chart for independent accuracy scores, overlapping groups,
negative quantities, or unrelated metrics. Prefer bars when precise
comparison between similarly sized categories matters.

### Quadrant chart

Use for a small set of items compared across two defined dimensions.

```mermaid
quadrantChart
    title Performance and cost efficiency
    x-axis Low efficiency --> High efficiency
    y-axis Low performance --> High performance
    quadrant-1 Preferred
    quadrant-2 Performance focused
    quadrant-3 Reconsider
    quadrant-4 Efficiency focused
    Model A: [0.30, 0.85]
    Model B: [0.80, 0.75]
    Model C: [0.55, 0.45]
```

Coordinates use a normalized scale from 0 to 1.
Explain how scores were derived, what the midpoint means, and whether
higher values are preferable. Do not invent normalized scores or
interpret quadrant positions as statistically established clusters.

### Radar chart

Use for a compact profile comparison across dimensions with a meaningful
common scale and direction.

```mermaid
radar-beta
    axis acc["Accuracy"], spd["Speed"], eff["Efficiency"], rel["Reliability"]
    curve a["Model A"]{90, 65, 70, 85}
    curve b["Model B"]{80, 90, 85, 78}
    min 0
    max 100
```

Explain normalization when comparing heterogeneous metrics.
Avoid excessive profiles, inconsistent metric directions, and conclusions
based solely on polygon area.

### Sankey diagram

Use for quantities moving between categories or stages.
The example represents request counts.

```mermaid
sankey-beta

Incoming,Processed,850
Incoming,Rejected,150
Processed,Successful,800
Processed,Failed,50
```

Use three fields per record: source, target, and value.
Maintain consistent units and verify flow conservation where the domain
requires it. Explain losses or additional inputs instead of inventing links.

## Configuration and compatibility

For XY charts, supported Mermaid versions may expose settings such as:

- `xyChart.width` and `xyChart.height`
- `xyChart.chartOrientation`
- `xyChart.titleFontSize`
- `xyChart.xAxis.labelFontSize`
- `xyChart.yAxis.labelFontSize`
- `xyChart.showDataLabel`
- `themeVariables.xyChart.plotColorPalette`

For pie charts, theme variables such as `pie1`, `pie2`, and `pie3`
can control slice colors in supported renderers.

Use these settings only when they solve a concrete presentation problem.
Prefer supported diagram frontmatter and avoid unnecessary CSS overrides.
Do not change global renderer configuration, security settings, or install
new packages solely to display a lightweight chart.

Recent Mermaid versions use `xychart` and `sankey`; older integrations
may expect `xychart-beta` and `sankey-beta`.
Radar charts and newer options such as data labels, named plots,
native legends, and custom layouts require compatible versions.

Consult the relevant official documentation when using version-sensitive
features. A successful render in one host does not guarantee compatibility
with another host.

## Verification

Before delivering or updating a chart:

1. Compare values, ordering, units, and series against the source data.
2. Check that the chart type and scale support the intended interpretation.
3. Check labels, legends, colors, and series identification.
4. Render with an available compatible tool or destination preview.
5. Inspect clipping, overlap, contrast, and readability at the intended size.
6. Correct the chart or choose a more appropriate representation when needed.

Use the existing `scripts/validate_mermaid.py` for batch rendering
checks of inline Markdown charts when local Mermaid CLI is available.

Do not treat syntax validation or successful rendering as proof of data
accuracy or visual quality. Report checks that could not be performed.

Do not require external MCP servers, online rendering services, or
standalone image exports for Markdown charts.

## Official references

- [XY Chart](https://mermaid.js.org/syntax/xyChart.html)
- [Pie Chart](https://mermaid.js.org/syntax/pie.html)
- [Quadrant Chart](https://mermaid.js.org/syntax/quadrantChart.html)
- [Radar Chart](https://mermaid.js.org/syntax/radar.html)
- [Sankey Diagram](https://mermaid.js.org/syntax/sankey.html)
- [Theme Configuration](https://mermaid.js.org/config/theming.html)
