---
intent: 'Turn an approved deck into a duplex-ready printable sheet: front words in Atkinson Hyperlegible, backs in Source Serif 4 in mirrored cell order for flip-on-long-edge, dashed cut lines, a per-card fit report that gates the print, and a colophon carrying the deck, week and the licences it owes.'
hacf_schema: 1
hacf_type: SuperPRD
hacf_status: draft
lore_refs: []
---

# SuperPRD: v0.4.0 — Duplex PDF Renderer, Fit Report & Attribution

## 1. Introduction and Goals

**Problem.** v0.3.0 gives a deck a seal but no paper. Three things are missing between a linter-clean
deck and a classroom:

1. **A sheet.** Nothing turns `deck.yaml` into a PDF. The cards must come out duplex-ready: printed
   flip-on-long-edge, cut once, and assembled so each definition lands behind its own word.
2. **A gate before ink.** A definition can be longer than its card. Today that is invisible until the
   teacher has printed thirty sheets and finds clipped text. The renderer must measure every card and
   refuse to call the deck printable when one does not fit.
3. **An obligation on paper.** Wiktionary text is CC-BY-SA 4.0 and the supplement examples carry their
   own licences. Attribution that exists only in a repository file does not travel with the sheet.

**Solution (v0.4.0).** One script, two templates and one test module:

1. `render_duplex.py` loads a deck, lays out the cards on the deck's page size and grid, and drives
   headless Chromium to write a PDF (two pages per sheet), the filled HTML, and `fit_report.json`.
2. `templates/card_sheet.html` and `templates/styles.css` hold the sheet: geometry, the two faces, the
   cut lines, the colophon and the three themes.
3. `tests/test_render_duplex.py` proves the parity rule, the page counts and sizes, the fit gate, the
   dark refusal and the colophon's credit derivation.

**Primary inputs and outputs.**

| | |
|---|---|
| Input | One approved `deck.yaml`; the bundled faces under `plugins/vocabcard/skills/vocab-core/fonts/`; a locally cached Chromium |
| Output | `<out>/<deck>.pdf` (2 pages per sheet), `<out>/<deck>.html`, `<out>/fit_report.json`, and on request `<out>/preview-card-<n>.png` |

**The value loop.** A deck is built and sealed → `render_duplex.py deck.yaml --out build/` writes the
sheet, the HTML and the report → the report's `pass` decides whether the CLI exits 0 → the user prints
double-sided, flip on long edge, at 100% scale, and cuts along the dashed lines. The physical print
test is the owner's, on the first real sheet (§2).

**Deliberate absence.** v0.4.0 prints. It wraps no skill, builds no starter decks, adds no schema field,
and never calls the network — not for data, not for a browser, not for a font.

**Owner decisions carried into this draft.** Three were given for this version and are not re-opened:

1. **The dark theme is screen-only.** Printed output is **colour and mono** only. A print request for a
   dark deck **refuses** with one stated reason naming the two print themes — it never silently renders
   in colour or mono instead, because the user would print thirty cards before noticing. Dark stays
   supported for the single-card preview and for the HTML the toolchain shows, and the fit report still
   measures a dark card at page geometry so a preview cannot hide an overflow that print would hit
   (§5.5, §5.10).
2. **The v1.0.0 physical print test is a k-2 sheet** — US Letter, 2x2, largest type. The mockup in
   `docs/handoff/v0.4.0/mockup/` is that exact geometry, so the sheet the owner approves now is the
   sheet he prints later (§5.3).
3. **Starter decks ship the seed word lists as-is.** The renderer takes whatever cards the deck holds;
   nothing in it requires an owner-supplied list (§5.8).

**Also settled, not re-asked.** Fonts are **Atkinson Hyperlegible 1.006** on the fronts and **Source
Serif 4 4.004** on the backs, both SIL OFL 1.1, already fetched, verified and installed with their
licence texts (§5.1). Python floor 3.10, 3.12 also supported; `uv` with a committed `uv.lock`; every
gate through `uv run`. The Python floor for CI is v1.0.0's work, not this version's.

## 2. Confidence Mandate

**Confidence in this draft: 9 of 10.** The geometry, the mirroring algorithm, the fit contract, the
theme rules and the test matrix are specified precisely enough to build and to attack. Three items are
proof obligations rather than open design questions:

- **The printer's unprintable margin is unknown.** Cards tile edge to edge and the 0.18in cell padding
  is the registration allowance the contract names. Whether a given printer clips the outer edge is
  measured by the owner's physical print on the first real sheet — the reason that test exists and may
  not be substituted. If it clips, the fix is one constant (the cell padding), not the layout (§7).
- **Chromium is cached, not fetched.** The environment has Chrome for Testing 148.0.7778.96 (Playwright
  build 1223) while the installed `playwright` 1.66.1 expects build 1260, so `launch()` with defaults
  fails. The renderer therefore resolves a cached executable explicitly and never downloads (§5.9).
- **Font fallback is silent unless checked.** A wrong relative font path prints in Times and looks
  plausible. The renderer asserts both faces loaded before it prints anything (§5.9).

Everything else is settled by the deck schema, the v0.3.0 mission, the SPEC and the mockup measured in
§5.1. The one open question in the project — v0.3.0's content gate for explicit glosses — is **not a
v0.4.0 question**: the renderer prints what the linter cleared.

## 3. Scope

### In scope — v0.4.0 only

- `plugins/vocabcard/skills/vocab-core/scripts/render_duplex.py`
- `plugins/vocabcard/skills/vocab-core/templates/card_sheet.html`
- `plugins/vocabcard/skills/vocab-core/templates/styles.css`
- `tests/test_render_duplex.py`
- New ledger nodes for the renderer and its templates (`duplex_renderer`, `render_templates`)

The fonts and their licence texts are **already installed** by this stage (§5.1); v0.4.0 consumes them
and does not fetch anything.

### Out of scope

- **The 7-skill chain** — v0.5.0. `render_duplex.py` is a script with a CLI and a JSON report.
- **Starter decks and word lists** — v0.6.0.
- **CI, README, CHANGELOG, tags** — v1.0.0.
- **Printing a dark deck.** Refused by design (§5.5); not a limitation to work around.
- **Any schema change.** No new field, enum or invariant.
- **Any image, logo or decorative asset.** The sheet is type, rules and whitespace.
- **PDF/A, PDF/X or colour management.** A consumer sheet, not a press job.
- **A browser, font or data download at build or render time.**

## 4. User Stories (Atomic)

| ID | User Story | Acceptance Criteria | Priority |
|---|---|---|---|
| US-001 | As a teacher, I want each definition on the back of its own word after a long-edge flip. | For every grid, the back page's cell at row r, column c holds the front's card at row r, column (C−1−c); the parity is proven as a pure function over all five grids and as a DOM assertion on the rendered HTML. | P0 |
| US-002 | As a user, I want to print at 100% without rescaling. | Every page is exactly 612x792pt (Letter) or 595.28x841.89pt (A4); a sheet is 2 pages; total pages are even for every deck and grid. | P0 |
| US-003 | As a user, I want to know an overflow before I print. | `fit_report.json` records `overflow_px` per card; `pass` is true only when every card is 0; the CLI exits 1 when `pass` is false, after writing both artefacts. | P0 |
| US-004 | As a user, I want a too-long card to be obvious. | An over-long card is top-aligned so the loss falls on the tail, is clipped at the cut line in the PDF, and is named in the report; the sheet is never silently shrunk or rewritten. | P1 |
| US-005 | As a licence holder, I want the sheet's obligations met on paper. | The colophon prints deck title, week(s), the CC BY-SA 4.0 URL, and exactly the credits the deck's own provenance calls for; a deck with no OEWN example credits no OEWN. | P0 |
| US-006 | As the person, I want a dark deck never printed by surprise. | A print run on `theme: dark` exits 2 with one line naming `color` and `mono`; nothing is written; `--preview` still renders and measures the card at page geometry. | P0 |
| US-007 | As a deck author, I want my theme and type scale honoured. | `print.theme` and `print.type_scale` from the deck decide the sheet; the band's default scale is not re-imposed. | P1 |
| US-008 | As a maintainer, I want a silent font fallback to be impossible. | The renderer asserts both faces loaded in the page and exits 1 naming the missing face rather than printing in a fallback. | P0 |
| US-009 | As a reviewer, I want unapproved text never to print. | Any card whose `approval_hash` is null exits 1 naming the first such card; `--preview <n>` is the only path that renders an unapproved card. | P0 |

## 5. Technical Specifications

### 5.1 Starting point (measured)

- **Base commit:** `967cd44` on `feature/v0.3.0` (`docs: red team pass 2 on the option-A ranker`).
  v0.3.0 is mid-build; this version does not touch its mission, slices or scripts.
- **Ledger:** 11 nodes — `vocabcard`, `plugin_manifests`, `deck_schema`, `deck_validator`,
  `project_dependencies`, `reuse_licensing`, `lexical_index`, `word_lookup`, `lexical_contract_tests`,
  `approval_hash`, `deck_linter`.
- **Blast radius, measured:**
  `python3 .agents/scripts/hyper_ledger.py impact --files plugins/vocabcard/skills/vocab-core/scripts/render_duplex.py,plugins/vocabcard/skills/vocab-core/templates/card_sheet.html,plugins/vocabcard/skills/vocab-core/templates/styles.css,tests/test_render_duplex.py`
  → `nodes: []`, `blast_radius: []`, `unmapped:` all four. Every v0.4.0 file is new; execute adds the
  nodes and edits none. Code-graph backend is `none`, so this measurement is the authority.
- **Fonts installed by this stage** under `plugins/vocabcard/skills/vocab-core/fonts/`, each family with
  its `OFL.txt`:
  `atkinson-hyperlegible/` Regular, Bold, Italic, BoldItalic — version 1.006, Braille Institute;
  `source-serif-4/` `SourceSerif4-VF.ttf` and `SourceSerif4-Italic-VF.ttf` — version 4.004, Adobe,
  variable axes `wght 200–900`, `opsz 8–60`. Digests, upstream URLs and fetch date are in
  `DATA_ATTRIBUTION.md`; `REUSE.toml` annotates each family `OFL-1.1` and `LICENSES/OFL-1.1.txt` holds
  the canonical text. `uvx --from 'reuse[charset-normalizer]' reuse lint` reports 371/371 files with
  copyright and licence, `OFL-1.1` in use, and only the v0.1.0 allow-list's three texts unused.
- **The mockup, measured:** `docs/handoff/v0.4.0/mockup/sheet-k2-letter-2x2.html` renders both faces
  confirmed loaded (`document.fonts.check`), two 816x1056 CSS-px sheets, a 4.25x5.28in cell, and a
  deliberately long definition measuring **201 px of overflow** in the bottom-left back cell.
  `sheet-k2-letter-2x2-front.png`, `-back.png` and a 2-page 612x792pt `sheet-k2-letter-2x2.pdf` sit
  beside it. The mockup is evidence, not product code.
- **Runtime available:** `playwright` 1.66.1 and `pillow` 12.3.0 are installed in the dev group;
  Chrome for Testing 148.0.7778.96 (build 1223) is cached under
  `~/Library/Caches/ms-playwright/`.

### 5.2 File inventory (exactly what v0.4.0 creates)

| Path | Purpose |
|---|---|
| `plugins/vocabcard/skills/vocab-core/scripts/render_duplex.py` | Deck to sheet: layout, Chromium, PDF, HTML, fit report, preview (§5.3–§5.10) |
| `plugins/vocabcard/skills/vocab-core/templates/card_sheet.html` | The sheet's DOM: two pages, the cell loop, the colophon |
| `plugins/vocabcard/skills/vocab-core/templates/styles.css` | Geometry, faces, themes, cut lines, type scale |
| `tests/test_render_duplex.py` | Parity, page geometry, fit gate, dark refusal, credits, fonts |

No other product file. `pyproject.toml` and `uv.lock` are unchanged: every dependency is already there.

### 5.3 Geometry

- **Page.** `letter` 8.5x11in (612x792pt); `a4` 210x297mm (595.28x841.89pt). Portrait, no scaling.
  `@page { size: <size>; margin: 0 }` and `prefer_css_page_size` on the PDF.
- **Grid.** `print.grid` is a `2xN` value: **2 columns by N rows**. Columns-first is the reading this
  version builds: the handoff labels the family "cols x rows", and every useful card is at least 4in
  wide, which only two columns on portrait paper can give. The deck schema's prose says "R rows by C
  columns"; the capacity arithmetic (`2x6` = 12 slots) is identical either way, so no invariant changes.
  The prose is owed paperwork (§5.12), not a second interpretation.
- **Colophon band.** 0.44in at the foot of every page, outside the cut area. It is wider than a plain
  footer on purpose: the attribution is an obligation, and its text must clear a printer's ~0.25in
  unprintable bottom margin. Measured in the mockup: the text's lower edge sits **0.314in** above the
  page edge while the band's rule sits at 0.44in.
- **Card area.** Page height minus the band; the grid fills it. Letter 2x2 gives 4.25x5.28in cells.
- **Cell padding.** **0.18in** on every side, the contract's registration allowance. Content is never
  placed in the padding.
- **Cut lines.** One dashed stroke, 0.75pt (1 CSS px at 96 dpi), colour from the theme: between the two
  columns down the full card area, between each pair of rows, and along the band's top edge. **Nothing
  is drawn on the paper edge**: the sheet tiles edge to edge, so the paper edge is the card's outer
  edge and a perimeter stroke would be a stroke on nothing. The consequence — a printer margin wider
  than 0.18in clips the outermost sliver of a card — is the physical print test's question (§7).
- **Blank slots.** `cards_per_page` may be below capacity. Cells fill row-major; unused cells are
  empty, still bounded by the same cut lines, so geometry never depends on the card count.

### 5.4 The mirroring algorithm

Stated once, as an index map, and implemented once:

```
cells per page  = columns * rows          # columns is always 2
front_cell (r, c) -> card index  r * columns + c
back_cell  (r, c) -> card index  r * columns + (columns - 1 - c)
```

- For `columns = 2`: front row `[c1, c2]` becomes back row `[c2, c1]`, for every row, on every grid and
  both page sizes.
- **Only the cell's position mirrors.** Card text is never glyph-mirrored: a definition is printed
  upright, in the cell that a long-edge flip puts behind its word. Page furniture — the colophon, the
  cut lines, the band rule — is **not** mirrored and is identical on both pages.
- Worked example, k-2 2x2, cards `plant, river, garden, friend`: front `[plant river / garden friend]`,
  back `[river plant / friend garden]`. That is the mockup, and it is the geometry of the v1.0.0 print
  test.
- A front page is emitted only when the sheet has at least one card; a back page is always emitted for a
  sheet with a front page, so a sheet is always exactly two pages and the total is always even.

### 5.5 Themes and type scale

- **Print themes: `color` and `mono`.**
  - `color`: warm paper `#FFFDF7`, ink `#1B1B1B`, muted `#6D6459`, cut lines `#B9B1A6`, accent `#24604F`
    for the colophon rule and wordmark.
  - `mono`: pure `#FFFFFF` paper, `#000000` ink, cut lines `#000000` at 40% (a dashed grey that survives
    a mono laser), no accent; the wordmark is plain black caps.
- **`dark` is screen-only.** `--out` on a deck whose `print.theme` is `dark` exits 2 with exactly one
  stderr line:
  `render_duplex.py: deck theme "dark" is screen-only; print themes are color and mono; use --preview <n> for a dark card`
  and writes nothing. The reason is stated for the user, not just enforced: a dark sheet costs a great
  deal of ink and mis-registers visibly on a duplex flip. `--preview <n>` renders a dark card normally
  and the fit report measures it (§5.10).
- **The type scale**, in points, is a fixed table; `print.type_scale` selects a column and the band's
  default is what the deck-writing step puts there, not something the renderer re-imposes:

  | scale | word (Atkinson 700) | definition (Source Serif 400) | example (Source Serif italic) |
  |---|---|---|---|
  | `extra-large` | 64 | 20 | 15 |
  | `large` | 52 | 17 | 13 |
  | `standard` | 44 | 14 | 11 |
  | `compact-medium` | 36 | 12 | 9.5 |
  | `compact` | 30 | 10.5 | 8.5 |

  The colophon is 6pt Atkinson in every scale. Line heights: word 1.0, definition 1.32, example 1.35.
  Definitions and examples hyphenate (`hyphens: auto` with `lang="en"`), because a flashcard column is
  narrow and a ragged edge costs lines.
- **The faces.** Fronts and colophon: Atkinson Hyperlegible (`font-display: block`). Backs: Source Serif
  4 with `font-optical-sizing: auto`, so the `opsz` axis tracks the size. Both are local files, never a
  webfont request.

### 5.6 The fit report

```
python3 plugins/vocabcard/skills/vocab-core/scripts/render_duplex.py <deck.yaml> --out <dir> \
    [--preview <n>] [--chromium <path>]
```

- **What is measured.** For every card, in the rendered page at CSS px (device scale 1), the cell's
  content box against its contents:

  ```
  overflow_px = ceil(max(0, scrollHeight - clientHeight, scrollWidth - clientWidth))
  ```

  Width is included because a single unbreakable token can overrun a narrow cell.
- **Measure, then decide, then print.** The renderer loads the filled HTML, measures every cell, adds
  the `overlong` class to any cell that overflows so the clip falls on the tail rather than the start,
  re-measures, and only then writes the PDF. The reported number is the post-adjustment measurement.
- **`fit_report.json`** — deterministic, no timestamp, keys sorted:

  ```json
  {
    "schema": "vocabcard.fit/v1",
    "deck": "<path as given>",
    "page_size": "letter",
    "grid": "2x2",
    "cards_per_page": 4,
    "type_scale": "extra-large",
    "theme": "color",
    "sheets": 1,
    "pages": 2,
    "cards": [
      {"n": 1, "sheet": 1, "row": 0, "col": 0, "back_row": 0, "back_col": 1, "overflow_px": 0}
    ],
    "max_overflow_px": 0,
    "pass": true
  }
  ```

  `cards` is in deck order. `back_row`/`back_col` are where the back prints, so the parity is readable
  from the report itself rather than only from a test.
- **The pass gate.** `pass` is true only when every `overflow_px` is 0 **and** `pages` is even **and**
  every card appears exactly once. A false `pass` exits 1 **after** the PDF and report are written, so
  the user can look at the failing sheet; the exit code is what a skill or CI reads.
- **What it does not do.** It never shrinks type, rewrites text, drops a card or re-flows the grid to
  make a card fit. A deck that does not fit has a text problem; the renderer reports it and stops.

### 5.7 The colophon and the attribution it owes

- **Placement.** One band at the foot of every page, not mirrored, never cut. Left: `VOCABCARD` wordmark
  in the accent, the band, the week(s), and the card count. Right: the CC BY-SA 4.0 URL and the credits.
- **Week(s).** A sheet prints the week of its cards; when a sheet spans weeks it prints the range
  (`Weeks 2–3`). A deck is not forced onto week boundaries — the sheet break is by card count, and the
  "one sheet, one week" habit is the author's to keep.
- **Credits are derived, not boilerplate.** From the cards actually on the deck:
  - every deck credits **Wiktionary contributors**, because every definition is Wiktionary-derived, and
    credits **kaikki.org** as the extraction;
  - **Open English WordNet team and Princeton WordNet** appear only when at least one card's
    `example_source` is `oewn-2026`;
  - **Tatoeba contributors (CC0 1.0, courtesy credit)** appear only when at least one card's
    `example_source` is `tatoeba-cc0`;
  - an `agent_draft` example adds no third-party credit; the deck's own licence covers it.
- **The licence line.** The full URL `https://creativecommons.org/licenses/by-sa/4.0/` prints in the
  band; the deck's `source_policy.license` is printed verbatim when it differs.
- **The obligation it discharges.** Attribution travels with the sheet, not only with the repository.
  `DATA_ATTRIBUTION.md` stays the record of *why*; the band is the record *on the paper*.

### 5.8 The CLI, the deck and what it refuses

- **The deck is authoritative.** `print.page_size`, `grid`, `cards_per_page`, `type_scale` and `theme`
  are read from the deck. There is no override flag for geometry: a second source of truth for a
  physical layout is how a sheet and its deck drift apart.
- **Unapproved text never prints.** A card with `approval_hash: null` exits 1 naming the first such
  card; `--preview <n>` is the only path that renders one. The renderer does not re-run the linter and
  does not re-validate the schema: its entry precondition is a deck v0.3.0 already cleared.
- **The seed word lists.** Whatever cards the deck holds are printed in deck order (`n` ascending).
  Nothing asks for an owner-supplied list, and a deck of any size works.
- **Exit codes:** 0 printed and `pass` true; 1 a deck, browser, font or fit failure; 2 usage, including
  the dark print refusal.
- **Outputs** in `--out`, created if absent: `<deck-stem>.pdf`, `<deck-stem>.html`, `fit_report.json`,
  and for a preview `preview-card-<n>.png`. The HTML is written for every run, in the deck's own theme
  (dark included), because the toolchain and the user both need something to look at.

### 5.9 The browser and the fonts

- **Never download.** The renderer resolves Chromium in this order: `--chromium <path>`,
  `$PLAYWRIGHT_CHROMIUM`, then the newest `chromium_headless_shell-*` or `chromium-*` build under the
  Playwright cache (`~/Library/Caches/ms-playwright` on macOS, `$PLAYWRIGHT_BROWSERS_PATH` when set).
  If none is found it exits 1 naming the directory it searched; it never runs `playwright install`.
- **Why the explicit path is required here, not merely tidy.** `playwright` 1.66.1 expects browser
  build 1260; the machine caches build 1223 (Chrome for Testing 148.0.7778.96). `chromium.launch()`
  with defaults fails outright. The proof records the executable path and its `--version` string.
- **Fonts are local files.** `@font-face` points at the bundled TTFs by a path relative to
  `styles.css`; no webfont request is made and no font is fetched at render time.
- **The font check is a gate.** Before writing anything, the renderer asserts
  `document.fonts.check()` for both faces and that both report `loaded`; a miss exits 1 naming the face
  and the path it tried. A silent fallback to Times is the failure mode this exists to prevent.

### 5.10 The single-card preview

```
python3 …/render_duplex.py <deck.yaml> --out <dir> --preview <n>
```

- Renders **one card** on a sheet of the deck's page size and grid, in the deck's theme (dark allowed),
  and writes `preview-card-<n>.png` at device scale 2.
- The card occupies **its print cell**, not a free-floating box, and the fit report measures it against
  that cell's geometry. A dark preview therefore cannot hide an overflow that a colour print would hit.
- A preview does not write a PDF and does not require the card to be approved; it is the one path that
  renders a null-hash card. Its report entry is the same shape as a print run's.
- `--preview` with an `n` that is not in the deck exits 1 naming the deck's `n` range.

### 5.11 Test plan (`tests/test_render_duplex.py`)

Cases build their deck inline in `tmp_path`; no fixture deck is read. The renderer is imported by path
for the pure geometry, and called as a process where the CLI contract is the point. Chromium-backed
cases are marked and skipped only when no cached browser exists; the parity and geometry cases run
without a browser.

| # | Case | Expectation |
|---|---|---|
| 1 | `back_cell(r, c, columns)` pure function, every grid, every cell | Holds `r*C + (C-1-c)`; for C=2 row `[c1,c2]` maps to `[c2,c1]` |
| 2 | Deck of 4, 5 and 9 cards at `cards_per_page` 4 | 1, 2 and 3 sheets; pages 2, 4, 6; last sheet's blanks are empty cells |
| 3 | PDF page count and size, all 5 grids x both page sizes | Every page exactly 612x792pt or 595.28x841.89pt; total even |
| 4 | A definition that overflows | `overflow_px > 0`, `pass: false`, exit 1, PDF and report still written |
| 5 | A deck that fits | Every `overflow_px` 0, `pass: true`, exit 0 |
| 6 | `theme: dark` print run | Exit 2, one line naming `color` and `mono`, no output file |
| 7 | `theme: dark` with `--preview 2` | PNG written, card measured at page geometry; an over-long dark card reports `overflow_px > 0` |
| 8 | Credits | A deck with only Wiktionary examples credits no OEWN and no Tatoeba; adding one `oewn-2026` card adds both WordNet credits |
| 9 | `approval_hash: null` on a card | Exit 1 naming that card; `--preview` of the same card succeeds |
| 10 | Font gate | A stylesheet whose font path is broken exits 1 naming the face; the real path reports both faces `loaded` |
| 11 | Browser resolution | A bogus `--chromium` path exits 1 with one line and no traceback; `playwright install` is never invoked (structural: no such call in the source) |
| 12 | Report shape | `vocabcard.fit/v1`, sorted keys, no timestamp, `back_row`/`back_col` present per card |
| 13 | Parity wiring | The rendered HTML's back cells carry `data-card` in mirrored order (DOM assertion through the same browser) |
| 14 | A4 geometry | 595.28x841.89pt pages; the 2x2 cell is 105 x 142.91mm |

### 5.12 Blast radius and execution checklist

1. Add nodes `duplex_renderer` (`scripts/render_duplex.py`, `tests/test_render_duplex.py`) and
   `render_templates` (`templates/**`); `member_of: [vocabcard]`;
   `duplex_renderer.depends_on: [deck_schema, approval_hash]`; `render_templates.depends_on: [deck_schema]`.
2. Build `styles.css` from the mockup's token block, then `card_sheet.html`, then `render_duplex.py`.
3. Reproduce the mockup through the renderer: the k-2 2x2 Letter sheet must match
   `docs/handoff/v0.4.0/mockup/` at the same geometry, with the same 201 px overflow on the long card.
4. Record the browser path, its `--version`, the font digests and the fit report in the slice proof.
5. Owed paperwork, carried not fixed here: `deck.schema.json`'s prose says "R rows by C columns" where
   this version builds columns by rows (§5.3). One sentence, no behaviour change.
6. Do not touch `spec/compiled/architecture.yml` by hand; the ledger script is the only writer.

### 5.13 Dependencies

Runtime: `playwright` 1.66.1 (already in the dev group) driving the cached Chromium, `ruamel.yaml` for
the deck, and the stdlib (`json`, `pathlib`, `subprocess` never needed). `pillow` is installed but not
required by this version's tests. No new dependency, no network call at runtime.

## 6. Negative Constraints

- **DO NOT** print a `dark` deck. Refuse with one line naming `color` and `mono`; never substitute.
- **DO NOT** download a browser, a font or any data at build or render time.
- **DO NOT** let a font fall back silently: a missing face is an error, not a Times sheet.
- **DO NOT** shrink type, truncate text, drop a card or re-flow the grid to make a card fit. Report it.
- **DO NOT** mirror glyphs. Only the cell's position mirrors; text prints upright.
- **DO NOT** mirror the colophon, the cut lines or the band rule.
- **DO NOT** draw a cut line on the paper edge, or add a page margin the deck did not ask for.
- **DO NOT** add a geometry override flag: the deck is the single source of truth for the sheet.
- **DO NOT** re-run the schema validator or the linter inside the renderer; its precondition is a
  cleared deck, and unapproved cards are refused, not re-litigated.
- **DO NOT** print attribution as boilerplate. Credit what the deck's provenance actually contains.
- **DO NOT** treat the fit report as advisory. `pass: false` is exit 1.
- **DO NOT** cite any PROPOSED lore node as a constraint; none is approved.

## 7. Risks and Mitigation

| Risk | Impact | Mitigation |
|---|---|---|
| A printer's unprintable margin exceeds the 0.18in cell padding. | The outer sliver of an edge card is clipped. | Edge-to-edge tiling is the contract; the owner's physical print decides, and the fix is one constant (cell padding). The colophon band is already sized so the attribution survives a 0.25in margin. |
| Registration skew on a duplex flip. | A back sits slightly off its front. | 0.18in padding, centred content, and the flip-on-long-edge rule stated as an algorithm; the owner's print test is the check. |
| A silent font fallback. | The sheet prints in Times and looks plausible. | `document.fonts.check` for both faces before anything is written (§5.9). |
| Chrome's CSS layout differs from the printed page. | The report says it fits; the page clips. | Measurement and PDF share one page box (`@page`, `prefer_css_page_size`, no margin) and one browser; the report is measured at page geometry, and the mockup's 201 px overflow was reproduced as a PDF of the same size. |
| The cached browser build changes or disappears. | The renderer cannot start. | Explicit resolution order plus a one-line failure naming the directory; the proof records the path and version used. |
| A deck's theme is `dark` and the user expects a PDF. | A refused run looks broken. | Exit 2 with one sentence naming the two print themes and the `--preview` route; a refused run writes nothing, so the message is the whole output. |
| Credits drift from the deck's provenance. | A sheet over-claims or under-claims attribution. | Credits are derived from `example_source` values present on the deck, tested both ways (case 8). |
| A very large deck. | Slow render, large PDF. | One sheet per two pages, streamed by page rather than one giant DOM; a 196-card deck is 49 sheets, recorded in the proof. |

## 8. Success Metrics

| Metric | Threshold | Command |
|---|---|---|
| Renderer contract suite | 100% pass, inline decks only | `uv run pytest tests/test_render_duplex.py` |
| Parity on all grids | Front `[c1,c2]` maps to back `[c2,c1]` on every row | cases 1 and 13 |
| Page geometry | Exact 612x792pt / 595.28x841.89pt, even totals | case 3 |
| Fit gate | `pass: false` exits 1; `pass: true` exits 0 | cases 4 and 5 |
| Dark refusal | Exit 2, one line, no file | case 6 |
| Mockup reproduction | The renderer's k-2 2x2 Letter sheet matches `docs/handoff/v0.4.0/mockup/` geometry and the 201 px overflow | §5.12 step 3, quoted in the slice proof |
| Physical print | The owner's own k-2 Letter 2x2 sheet — largest type — aligns within scissor tolerance at 100% | owner's print, v1.0.0; never substituted by a digital proof. The SPEC's separate Letter 2x4 metric stays v1.0.0's and is not changed here |
