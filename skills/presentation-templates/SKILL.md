---
name: presentation-templates
description: Choose or preview colors and layouts for Korean technical talks, research presentations, work reports, and developer demos. Use for architecture and sequence slides, technical comparisons, polishing an AI-looking deck, preparing an HTML design comparison, or starting from the light, dark, or warm templates.
---

# Presentation Templates

Build the visual direction from the talk's material. Decide which diagram, comparison, excerpt, or demonstration the audience should remember. Give it the room it needs. Keep established branding and framing when polishing an existing deck. Use 16:9 for new decks and choose color after deciding what each page needs to show.

## Choose the visual direction

1. Use the audience and setting to decide what goes on the page. Keep live slides legible at a distance. Shared slides carry the conditions, units, sources, and limitations the reader needs to interpret the claims.
2. Choose a [layout](references/layouts.md) for each page's job. A method diagram and its reading notes can use unequal columns. Two outputs answering the same question use equal columns so the reader can trace the differences. Let the content set the title, proportions, and space.
3. Apply the deck's [palette](references/palettes.md) and keep the surrounding layout quiet. Put the strongest contrast on the result, diagram path, or excerpt the audience needs to see first. Use the [chart reference](references/charts.md) to make a comparison, trend, or contribution visible. If every page looks like the same set of panels, remove the containers and rebuild the page around its evidence.
   Set the [type hierarchy](references/typography.md) before laying out the deck. On a widescreen PowerPoint slide use 16 pt for section and figure titles, 14 pt for body text and data, 12 pt for column headers and supporting labels, and 10 pt for footnotes. Center table headers in both directions, separate columns with fine vertical rules, and right-align numeric cells. Check actual sizes across each rendered slide, including imported tables and charts.
4. Use the [local HTML comparison](assets/preview.html) when the user wants to approve a new direction. Put their material into representative pages and compare one choice at a time, such as palette, arrangement, or information density. Carry the selected choices into the deck.
5. Apply `humanizer` to drafted titles, captions, labels, and speaker notes. Keep the author's voice, factual claims, numbers, units, and uncertainty. Give the revised copy room in the layout.
6. Use the [visual editing checklist](references/visual-edit.md) on a rendered cover and two representative body pages early. Reapply it across the deck and to the final export.

## Make the deck

| Deliverable | Use |
|---|---|
| Slidev PDF | Copy the [common Slidev starter](assets/slidev/slides.md) with its CSS and package file. Follow `presentation-slidev` for dependencies, preview, export, and PDF verification. |
| Native PPTX | Use Anthropic `pptx` with the [light](assets/pptx/light-starter.pptx), [dark](assets/pptx/dark-starter.pptx), or [warm](assets/pptx/warm-starter.pptx) starter. All three have the same widescreen layout and content. Pick the result table or chart for the question being answered. Keep text, tables, diagrams, and chart data editable. |
| Read-alone technical review | Use the [comparison layouts](references/comparison-brief.md) for findings, failure analysis, paired responses, and timelines. |
| Architecture or request flow | Use [PowerPoint slides 1–6](assets/pptx/architecture.pptx) for editable diagrams and slides 7–9 to compare the three palettes. Adapt the [Slidev source](assets/slidev/architecture.md) for PDF. Preserve the boundaries, conditions, and recovery paths in the [diagram guidance](references/layouts.md#시스템-구성과-요청-흐름). |

If the user asks to match a presentation made with the former `dark-theme-pdf` skill, use the [legacy dark-magenta Slidev preset](references/dark-magenta.md). A request for dark colors can use the common Slidev starter's dark palette or the dark PPTX starter.

Copy starter files before editing. Replace the example with the actual talk's material and keep its figures, citations, and logos in the project. Follow the [portable setup and export instructions](references/platforms.md) for macOS, Windows, WSL, or Linux. Inspect the final export at slide size and check that PowerPoint text, tables, and shapes can still be edited. See [design sources](references/sources.md) for the origins of the examples and visual review workflow.
