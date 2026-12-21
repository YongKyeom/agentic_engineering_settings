# Slidev authoring and export references

Use the project lockfile and CLI help to resolve version differences. These notes were checked against Slidev `53.5.2`.

## Authoring

- The first frontmatter block configures the deck; later blocks configure each slide. Separate slides with `---`. Change the Markdown entry or follow `src:` imports when the deck is split across files. Use HTML comments for speaker notes. [Syntax guide](https://sli.dev/guide/syntax) and [importing slides](https://sli.dev/features/importing-slides).
- Use `two-cols` with `::right::`, or JavaScript/Vue layouts as the project needs. For `v-click` and Magic Move, verify the actual click states as well as the default PDF view. [Layouts](https://sli.dev/guide/layouts) and [animations](https://sli.dev/guide/animations).
- For dense content, move secondary material to notes or an appendix, split the slide, or choose a more suitable layout. Use local `<Transform>` or Mermaid scaling for a single oversized element before considering slide-level `zoom`. [Official content fit reference](https://github.com/slidevjs/slidev/blob/v53.5.2/skills/slidev/references/layout-content-fit.md).
- Use native code highlighting, Mermaid, and KaTeX when appropriate. Preserve an existing theme's legibility rules, such as the saved dark theme's light-background figures. [Mermaid](https://sli.dev/features/mermaid) and [LaTeX](https://sli.dev/features/latex).

## Export formats

| Request | Path |
|---|---|
| Slides as PDF | Project export script or `slidev export`. Check whether the project requests click steps, a custom output path, or a particular page range. |
| Separate speaker notes PDF | `slidev export-notes` when supported by the project version. |
| Web presentation | Follow the project's build script and [hosting guide](https://sli.dev/guide/hosting). Confirm the publication destination before publishing. |
| Convert an existing Slidev deck to PowerPoint | `--format pptx` exports slide images. Version-supported `--format pptx-editable` exports editable text and shapes where possible, with image fallbacks for elements such as Mermaid SVG and KaTeX. PowerPoint may wrap fonts differently; check representative slides and verify which objects remain editable. |
| Author or edit native PowerPoint | Use `pptx`. |

When capture fails or misses content, check that the dev preview is correct, assets and fonts resolve, and Chromium is available. Use `--wait` or `--timeout` when slow rendering supports that diagnosis. Use `--range` to verify the affected slides before exporting the whole deck. [Official export options](https://sli.dev/guide/exporting).

The optional Slidev MCP can navigate to a particular slide and click step. Use a browser or the rendered artifact to check what is actually visible. [Slidev's agent workflows](https://sli.dev/guide/work-with-ai).
