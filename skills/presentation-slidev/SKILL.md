---
name: presentation-slidev
description: Create or revise Slidev presentations for technical talks, research, and demos, and verify the exported PDF. Use for Slidev Markdown, existing Slidev decks, or PDF slides with code, diagrams, or equations. For native PowerPoint authoring use the pptx skill.
---

# Presentation with Slidev

Use the existing deck's theme, layout conventions, and dependencies as the starting point. Apply a branded theme when the user provides one. When the user wants a reusable slide design or the saved dark-magenta style, use `presentation-templates` for the palette, layouts, and starter.

## Find the project and its tools

- In an existing project, inspect the Markdown entry, imported `src:` files, package scripts, lockfile, and local Slidev version. `slides.md` is the default entry; update imported sources where appropriate. Reuse the project's package manager and scripts.
- For a new deck, work in the chosen starter or use the official scaffold (`pnpm create slidev` for pnpm). Check the CLI's Node requirement for a new deck. Slidev `53.5.2` requires Node `>=22.22.0`. Existing decks follow their pinned version's requirements.
- PDF export needs the project's `playwright-chromium` dependency and a usable Chromium executable. Follow the existing project setup first. If a system browser is already available, a supported export can select it with `--executable-path`. Check `slidev export --help` through the project's CLI before using version-dependent flags.

## Author and preview

1. Use the audience, duration, deliverable, and constraints already known. Ask only when a missing decision changes the deck.
2. Keep one main message per slide. Use Slidev layouts, Markdown, and Vue components where helpful. Keep speaker notes in comments and use the established project conventions for citations, images, code, and diagrams.
3. Preview changed slides and their relevant click states. Check readability, Korean text wrapping, chart labels, equations, and contrast. If a table, diagram, or code block is too dense, split the material or change the layout, then resize the affected component if needed.
4. Read the relevant [Slidev references](references/slidev.md) when using click animations, imports, dense layouts, or non-PDF exports.

## Export and verify

- Run the project's PDF export script. When there is no script, run the local CLI, for example `pnpm exec slidev export slides.md --output slides.pdf`. Use `--range` to iterate on affected slides, then export the full deck for delivery. Include intermediate click steps only when requested or necessary to understand the PDF.
- Inspect the actual PDF at slide size using an available PDF or image viewer. Check page count, overflow, spacing, images, equations, text extraction when relevant, and whether important content survives the transition from preview to export.
- Write deliverables to the requested location. Keep sources editable. Start a separate output when revising a locked, signed, or submitted artifact unless the user explicitly asks to update it.
- Use Anthropic's `pptx` skill for a new editable PowerPoint presentation or for editing an existing PowerPoint deck. For explicitly requested conversion of an existing Slidev deck, see [export formats](references/slidev.md#export-formats).

The project and preview workflow incorporates the [official Slidev agent skill](https://github.com/slidevjs/slidev/blob/v53.5.2/skills/slidev/SKILL.md). Use the upstream references for details that depend on the deck's version.
