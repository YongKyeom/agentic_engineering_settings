# Install and use on macOS, Windows, WSL, or Linux

Install or copy the entire `presentation-templates` folder to the skill location of the agent you run. Keep references and nested assets together. The skill's guides and preview are local files. The skill does not require any of the external design skills in [the reference list](sources.md).

For existing clients on macOS or WSL/Linux, copy `skills/presentation-templates/` from the repository into the matching directory below. Run the client and install the skill on the same side of the Windows/WSL boundary.

| Client | Skill directory |
|---|---|
| Codex | `$CODEX_HOME/skills` when configured, otherwise `~/.codex/skills` |
| Claude Code | `$CLAUDE_CONFIG_DIR/skills` when configured, otherwise `~/.claude/skills` |
| Antigravity CLI | `$ANTIGRAVITY_CLI_CONFIG_DIR/skills` when configured, otherwise `~/.gemini/config/skills` |
| Antigravity desktop | `~/.gemini/antigravity/skills` in the desktop client's environment |

After checking that `presentation-templates` is available, move the superseded `dark-theme-pdf` folder out of the client's skill directory if it was installed from this repository. Keep any local customizations in the moved copy. The [saved dark preset](dark-magenta.md) is now part of `presentation-templates`.

## Preview without a build

Open [`preview.html`](../assets/preview.html) in a normal browser, keeping [`palettes.css`](../assets/palettes.css) next to it. No server, account, or network is needed. On WSL without a desktop browser, open the same file and stylesheet from Windows. Hold the main claim and evidence constant while comparing palette, density, or arrangement. Record the accepted choices in the working deck or its brief.

## Slidev PDF

For the common starter, copy `slides.md`, `style.css`, `palettes.css`, and `package.json` into the deck project. Copy `charts.md` if you want the example charts. For the [legacy preset](dark-magenta.md), copy only its own directory and keep its `images/` subdirectory. Run these commands in the deck project. The supplied starters pin Slidev `53.5.2`, which requires Node.js `22.22.0` or newer.

```sh
npm install
npm exec playwright install chromium
npm run build
```

`npm run build` writes `slides.pdf` to the deck project. For an interactive preview, start `npm run dev` in another terminal and open the reported address. In WSL, run the commands inside the Linux distribution and keep the deck and Node install in the WSL filesystem. The export uses headless Chromium. If the distribution lacks Chromium libraries, use `npm exec playwright install --with-deps chromium` on a supported Linux distribution with permission to install OS packages. [Playwright platform requirements](https://playwright.dev/docs/intro#system-requirements) and [browser installation](https://playwright.dev/docs/browsers).

From the same project, export the standalone chart examples with `npm exec -- slidev export charts.md --output charts.pdf`.

For system diagrams, copy [architecture.md](../assets/slidev/architecture.md) into the same project and run `npm exec -- slidev export architecture.md --output architecture.pdf`.

Choose the cover layout in the first frontmatter of `slides.md`. The default is `class: pt-page pt-cover`. Add `pt-cover-talk` for the centered talk cover. Either cover works with either value of `colorSchema`.

Use an installed Korean font available to the rendering environment. Pretendard is preferred; the starter has local Korean font fallbacks. Install an approved Korean font inside the WSL distribution when rendering there. A font installed in Windows alone does not guarantee that Linux Chromium can use it. Verify the PDF visually rather than relying only on successful text extraction.

## Native PPTX

The three `.pptx` starters are ready to open or copy. Building a new deck from a copy uses the separate `pptx` skill. Use PowerPoint when available to check actual presentation behavior and editability, or LibreOffice for preview. Check Korean fonts, wrapping, and data labels on the machine that will present the slides. If the preview uses fallback glyphs, confirm the font in its rendering environment before changing the deck.

For maintainers, generate draft files from the [generator](../assets/pptx/build-starters.cjs) and [palette values](../assets/palettes.json). Make a working copy of `assets/` so that the generator can read the palette from its parent directory. Run these commands in its `pptx/` subdirectory.

```sh
npm install --no-save --no-package-lock pptxgenjs@4.0.1
node build-starters.cjs
```

The commands write `light-draft.pptx`, `dark-draft.pptx`, and `warm-draft.pptx`. After regenerating, check the visible text, native table, and four chart workbooks in PowerPoint before replacing a starter. The shipped starters can be used directly on any platform that can open PPTX.

The [16:9 comparison brief](../assets/pptx/comparison-brief.pptx) is also ready to copy. Its optional [Python generator](../assets/pptx/build-comparison-brief.py) declares its dependency inline and runs with `uv run build-comparison-brief.py` from a working copy of `assets/pptx/`.

The [architecture deck](../assets/pptx/architecture.pptx) includes six editable PowerPoint diagrams and three Slidev preview sheets. Each preview links to the corresponding editable slide. When moving a participant, realign its lifeline and message arrows.

To rebuild the six editable diagrams alone, run `uv run build-comparison-brief.py --architecture diagrams.pptx`. To include the preview sheets, export [architecture.md](../assets/slidev/architecture.md) in the three [palettes](palettes.md) as `light.pdf`, `dark.pdf`, and `warm.pdf`. In the working copy of `assets/pptx/`, place the PDFs in a `previews/` folder and run the following commands with Poppler installed. Each PDF supplies six 1920 × 1080 previews in slide order.

```sh
pdftoppm -scale-to 1920 -png previews/light.pdf previews/light
pdftoppm -scale-to 1920 -png previews/dark.pdf previews/dark
pdftoppm -scale-to 1920 -png previews/warm.pdf previews/warm
uv run build-comparison-brief.py --architecture --previews previews architecture.pptx
```
