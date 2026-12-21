# Color roles and local variants

Choose color after the content and layout are clear. Selection order: explicit user branding, the existing deck, then a suitable palette. Copy logos and brand assets only from a user-authorized source. Keep old material intact when using it as a reference.

## Color roles

| Token | Where to use it |
|---|---|
| `background` and `surface` | Slide canvas and table, card, or note surfaces. Keep surface boundaries readable in every palette. |
| `text` and `muted` | Main text and supporting metadata. Captions and meaningful comparison conditions still need legible contrast. |
| `heading` and `accent` | Slide titles and deliberate emphasis such as the main finding, a key value, or an active stage. |
| `series` and `alert` | Comparison or secondary data series, and material errors or exceptions. Use direct labels, shape, line style, or signed values so the meaning also survives grayscale. |
| `border` | Subtle separators and tables. Important boundaries can use the foreground or a thicker stroke. |
| `tableHeader` and `tableHeaderText` | Neutral header fill and contrasting centered text. Use the series color on selected result values. |
| `font` | Preferred Korean-capable typeface. Prefer an available installed font or an approved equivalent; verify substitution and line wraps on the output machine. |

The [palette values](../assets/palettes.json) are the shared editable reference. The [stylesheet](../assets/palettes.css) pins the same values for the browser preview and [the Slidev copy](../assets/slidev/palettes.css). PowerPoint starter colors are mapped from the same palette data.

- **화이트·네이비:** White canvas with dark text, navy emphasis, and teal comparison. Useful for evidence-heavy reports and research decks. A school or organization accent can replace navy without changing dimensions or typography.
- **다크·마젠타:** Near-black canvas, high contrast body text, magenta emphasis, and teal comparison. This palette can use the same report or research layouts. The saved [dark-magenta style](dark-magenta.md) also preserves a particular set of components and decorations.
- **아이보리·테라코타:** A warm paper background, terracotta emphasis, and a muted green secondary series. Useful for public talks, speaker introductions, and printed summaries. The palette also works with the common technical layouts.

Choose the palette in the HTML comparison. In the common Slidev starter, `colorSchema: light` and `colorSchema: dark` select the light and dark palettes. For the warm palette, use `colorSchema: light` and add `pt-warm` to the first slide's class and the class in `defaults`. The PPTX starters share the same content and layout, so choose the file with the palette you need. For a custom brand, adjust the token values in the project copy. The PPTX theme provides matching swatches for new elements, and the supplied elements use explicit RGB values to render consistently. To recolor existing elements, change their colors directly or update the palette and regenerate a fresh starter. Check the actual output after changing a palette. Recheck inherited label and axis colors in diagrams, exported images, equations, and chart legends.
