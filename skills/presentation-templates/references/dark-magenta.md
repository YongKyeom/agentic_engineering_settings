# Legacy dark-magenta Slidev preset

This preset comes from the former `dark-theme-pdf` skill. Use it when a deck should match that older style's centered cover, near-black gradient canvas, magenta title underlines, and card and callout components. For a new deck in dark colors, use the common starter with its dark palette.

Copy all files from the [legacy Slidev preset](../assets/slidev/legacy-dark-magenta/slides.md) directory into a presentation project and follow `presentation-slidev`. Replace the template title, author, organization, numbers, and image placeholders with supplied material. Remove unused sample pages. Keep the title, caption contrast, alignment and display width consistent.

| Purpose | Pattern |
|---|---|
| Cover or divider | `layout: center` with `.eyebrow` and `.author`; use `.divider` with `.dtitle` for left-aligned section breaks |
| Body or agenda | `.slide-body` after the ordinary slide title; for `two-cols` use `::right::` and keep the built-in grid |
| Comparison and large numbers | `.card` with `.num` and `.lbl`, or a two-column `.card` grid |
| Evidence or warning | `.callout`, `.caption`, verified source link with `.src` |
| Simple diagram or checklist | `.diagram` / `.dnode` or `.checklist` / `.item` / `.cb` |
| Wide chart, equation, or screenshot | `.shot` and `.caption`. Use a non-cropping layout for wide figures. |

The legacy preset uses relative `./images/` paths and keeps the Markdown configuration in its starter. Preserve this when editing an existing deck. For a new equation or Mermaid diagram, a pre-rendered light-background figure is the reliable starting point because thin lines and labels can disappear on dark slides. A chart designed for the dark canvas can be used after checking its contrast, axes, and labels at actual size. In an editable PPTX, rebuild evidence as native shapes or tables where the presenter needs to edit it. Use figures for material that requires faithful reproduction, and keep source labels separate.
