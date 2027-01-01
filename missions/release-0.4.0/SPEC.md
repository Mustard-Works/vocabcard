---
id: OPR.0.4.0
mission: release-0.4.0
stage: wip
verified: "2026-12-31 against the 15 v0.4.0 findings, the owner's capacity direction and the red team's measurements in Chromium build 1223; amended 2027-01-01 with R-17 (the A4 page box is quantised) and R-18 (the colophon's painted-ink clearance), both from the OPR.0.4.0.2 audit"
created: "2026-12-31"
intent: "Turn an approved deck into a duplex-ready printable sheet: front words in Atkinson Hyperlegible, backs in Source Serif 4 in mirrored cell order for flip-on-long-edge, dashed cut lines, a per-card fit report that gates the print, and a colophon carrying the deck, week and the licences it owes."
depends_on: []
hacf_schema: 1
hacf_type: SuperPRD
hacf_status: compiled
node_id: null
lore_refs: []
hacf_source: {draft: spec/active/Draft_PRD.md}
---

# SuperPRD: v0.4.0 — Duplex PDF Renderer, Fit Report & Colophon

## Intent

Turn an approved deck into a duplex-ready printable sheet: front words in Atkinson Hyperlegible, backs in Source Serif 4 in mirrored cell order for flip-on-long-edge, dashed cut lines, a per-card fit report that gates the print, a measured paired capacity table with a split rule whose shape the owner has still to choose, and a colophon carrying the deck, its title, the week and every credit and licence the sheet owes.

## 1. Introduction & Goals

**Problem.** v0.3.0 gives a deck a seal but no paper. Four things are missing between a linter-clean deck and a classroom:

1. **A sheet.** Nothing turns `deck.yaml` into a PDF. The cards must come out duplex-ready: printed flip-on-long-edge, cut once, and assembled so each definition lands behind its own word.
2. **A gate before ink.** A definition can be longer than its card. Today that is invisible until the teacher has printed thirty sheets and finds clipped text. The renderer must measure every card and refuse to call the deck printable when one does not fit.
3. **An obligation on paper.** Wiktionary text is CC-BY-SA 4.0 and the supplement examples carry their own licences. Attribution that exists only in a repository file does not travel with the sheet. The colophon that carries it must be able to print the whole credit set — the design brief measured it at 299.5px against 245.7px of slack (red-team R-02), so the band is redesigned to wrap rather than to ellipsize the deck's own identification.
4. **A capacity the deck author can see.** The layout's real text capacity is currently guessed. The owner asked for it measured: six rows, definition and example, per band, by rendering and detecting overflow; a split rule with per-field floors so a three-word definition cannot sit beside a two-hundred-character example; and a plain statement that a fixed per-field cap is a different shape from a shared budget and that the fixed-cap question is withheld. The lead's replan of 2026-12-31 corrects *how* the capacity is measured — a matched definition/example pair per band, not each field in isolation (R-16) — and holds the rule shape open on the owner's decision `qitem-20261231235447-9dd3070328573fd5`.

**Solution (v0.4.0).** One script, two templates, one test module and one measured evidence file:

1. `render_duplex.py` loads a deck, lays out the cards on the deck's page size and grid, measures every card and the colophon, applies the split rule once the owner has chosen its shape (R-16), and drives headless Chromium to write a PDF (two pages per sheet), a self-contained HTML, and `fit_report.json`.
2. `templates/card_sheet.html` and `templates/styles.css` hold the sheet: geometry, the two faces, the cut lines, the colophon and the three themes.
3. `tests/test_render_duplex.py` proves the parity rule, the page counts and sizes, the fit gate, the dark refusal, the colophon's credit derivation and print fit, the four-face font gate, the self-contained HTML, and the split rule.
4. `data/capacity.json` is the measured six-row paired capacity evidence — the curve the split rule is cited beside, not a rule and not a ratio.

**Primary inputs and outputs.**

| | |
|---|---|
| Input | One approved `deck.yaml`; the bundled faces under `plugins/vocabcard/skills/vocab-core/fonts/`; a locally cached Chromium |
| Output | `<out>/<deck>.pdf` (2 pages per sheet), `<out>/<deck>.html` (self-contained), `<out>/fit_report.json`, and on request `<out>/preview-card-<n>.png` |

**The value loop.** A deck is built and sealed → `render_duplex.py deck.yaml --out build/` writes the sheet, the HTML and the report → the report's `pass` decides whether the CLI exits 0 → the user prints double-sided, flip on long edge, at 100% scale, and cuts along the dashed lines. The physical print test is the owner's, on the first real sheet (§2).

**Deliberate absence.** v0.4.0 prints. It wraps no skill, builds no starter decks, adds no schema field, and never calls the network — not for data, not for a browser, not for a font. It does not fix a per-field character cap: that shape is withheld pending the owner's word and appears in neither the schema nor the linter (§5.7, §6). It also builds no split-rule shape until the owner answers the open shape question (§5.7, R-16).

**Owner decisions carried into this draft.** These are not re-opened:

1. **The dark theme is screen-only.** Printed output is **colour and mono** only. A print request for a dark deck **refuses** with one stated reason naming the two print themes; it never silently renders in colour or mono instead. Dark stays supported for the single-card preview and for the HTML the toolchain shows, and the fit report still measures a dark card at page geometry so a preview cannot hide an overflow that print would hit (§5.8, §5.10).
2. **The v1.0.0 physical print test is a k-2 sheet** — US Letter, 2x2, largest type. The mockup in `docs/handoff/v0.4.0/mockup/` is that exact geometry, so the sheet the owner approves now is the sheet the owner prints later (§5.3).
3. **Starter decks ship the seed word lists as-is.** The renderer takes whatever cards the deck holds; nothing in it requires an owner-supplied list (§5.8).
4. **Capacity is measured, and the split is a choice and still open.** The owner's direction of 2026-12-31: render six band/layout rows and detect overflow, so the real definition and example character capacity at each band's font size is evidence rather than assumption; apply a split rule with per-field floors so a degenerate pair is impossible; and keep a fixed per-field cap out of the schema and the linter, as a different shape the owner has not chosen (§5.7, US10). The lead's replan of 2026-12-31 corrects the measurement to a matched definition/example pair per band (R-16), and the rule shape itself waits on the owner's open decision `qitem-20261231235447-9dd3070328573fd5` — shared budget with floors (recommended), fixed split, or separate caps — so items 3–5 of slice `03` are gated.
5. **Fonts are Atkinson Hyperlegible 1.006** on the fronts and **Source Serif 4 4.004** on the backs, both SIL OFL 1.1, already fetched, verified and installed with their licence texts (§5.1). Python floor 3.10, 3.12 also supported; `uv` with a committed `uv.lock`; every gate through `uv run`.

## 2. Confidence Mandate

**Confidence in this plan: 10 of 10.** All fifteen findings of the v0.4.0 red-team report have a decision in §5.13, grouped into eight trade-offs; the owner's capacity direction is a ninth decision, carried as US10 and slice `03`, and its measurement is corrected by R-16. The P0 (R-02) is decided by changing the colophon layout to carry the obligation and by gating the colophon like a card — not by deferring the licence question. **One owner question is open:** the split rule's shape, `qitem-20261231235447-9dd3070328573fd5` (shared budget with floors, recommended; fixed split; separate caps). The plan does not pre-empt it: the measurement half of slice `03` proceeds and items 3–5 are gated.

The audit of `OPR.0.4.0.2` added three readings this draft now carries: **R-09** stands and is stated as unstable evidence, not a guarantee; **R-17** makes the A4 page box a 0.5pt tolerance because the engine quantises it (594.95996x841.91998pt from every unit), with the measured cell as the binding measure; and **R-18** measures the colophon's clearance to painted ink, records it, and gates it at a 0.20in floor rather than the 0.25in driver default — the auditor's ruling that 0.0078in inside 0.25in is not a print failure, so the sheet is not designed to fail for it.

What the 10 does **not** buy, stated so nobody reads it as more:

- **The physical print is the owner's.** Nothing here speaks to scissor tolerance, printer skew or edge clipping; the first real k-2 Letter 2x2 sheet at 100% decides it (§8).
- **All browser measurements are one build.** The 201px overflow, the colophon capacities and the six-row capacity table are measured in the cached Chromium build 1223 on macOS arm64; a different engine measures different numbers, which is why the report pins the browser and the font digests (§5.6, R-09/R-13). That includes the page box itself: build 1223 writes A4 as 594.95996x841.91998pt, 0.32pt short of nominal, because it quantises page boxes to 1/300in (R-17).
- **The split rule is a choice, not a measured curve, and its cost is measured separately.** The capacity table's primary measurement is a matched definition/example **pair** per band — a curve of how long the example can be as the definition grows — because the two fields share the cell's height and wrapping is not additive (R-16). The curve measures what is *possible*; it does not choose the constants. The shared budget is a conservative choice recorded in the report, cited beside the curve, and before its constants are proposed as settled the slice applies the candidate rule to the real 73,204-sense index and reports how many cards change, how many are refused per band, the length distributions before and after, and — the judgeability number — how many senses cannot fit at full budget under the most favourable split (§5.7).
- **A fixed per-field cap is withheld.** It is a different shape from a shared budget; the schema and the linter carry no cap and will not until the owner chooses one (§5.7, §6).

Settled and sourced — not reopened: the frozen deck schema and its four invariants; the licence set (code MIT, Wiktionary text CC-BY-SA 4.0, Tatoeba CC0-1.0, OEWN CC-BY-4.0 with two-party attribution); the bundled faces and their OFL texts; the v0.3.0 seal and linter contracts; the mockup's geometry; Python 3.10 floor and 3.12 also supported.

## 3. Scope

### In scope — v0.4.0 only

- `plugins/vocabcard/skills/vocab-core/scripts/render_duplex.py`
- `plugins/vocabcard/skills/vocab-core/templates/card_sheet.html`
- `plugins/vocabcard/skills/vocab-core/templates/styles.css`
- `plugins/vocabcard/skills/vocab-core/data/capacity.json` — the measured six-row capacity evidence (owner direction 4)
- `tests/test_render_duplex.py`
- `tests/test_schema.py` — one added case pinning the grid direction (R-19)
- One prose correction to `plugins/vocabcard/skills/vocab-core/schemas/deck.schema.json`: both `print.grid` description strings restated in numbers — "a `2xN` value means 2 columns by N rows", capacity `N x 2` — and pinned by a test in each suite (R-07, R-19, slice `06`). No field, enum or invariant changes; the compatibility policy is untouched.
- New ledger nodes for the renderer and its templates (`duplex_renderer`, `render_templates`); the schema correction reviews the existing `deck_schema` node.

The fonts and their licence texts are **already installed** by this stage (§5.1); v0.4.0 consumes them and does not fetch anything.

### Out of scope

- **The 7-skill chain** — v0.5.0. `render_duplex.py` is a script with a CLI and a JSON report.
- **Starter decks and word lists** — v0.6.0.
- **CI, README, CHANGELOG, tags** — v1.0.0.
- **Printing a dark deck.** Refused by design (§5.8); not a limitation to work around.
- **Any schema field, enum or invariant change.** Only the two prose descriptions named above are corrected.
- **A fixed per-field character cap** — withheld pending the owner's word; not built into the schema, the linter or the renderer (§5.7).
- **Any image, logo or decorative asset.** The sheet is type, rules and whitespace.
- **PDF/A, PDF/X or colour management.** A consumer sheet, not a press job.
- **A browser, font or data download at build or render time.**

## 4. User Stories (Atomic)

- **US1 — Each definition lands behind its own word.** As a teacher, I want each definition on the back of its own word after a long-edge flip. **Acceptance:** for every grid, the back page's cell at row r, column c holds the front's card at row r, column (C−1−c); the parity is proven as a pure function over all five grids and as a DOM assertion on the rendered HTML. **P0.**
- **US2 — Print at 100% without rescaling.** As a user, I want every page to be the paper my deck asked for: 612x792pt on Letter exactly, and A4 within **0.5pt** of nominal 595.28x841.89pt — 594.95996x841.91998pt as Chromium build 1223 writes it — with the A4 2x2 cell measuring 105.00 x 142.91mm, a sheet of 2 pages, and an even total for every deck and grid. A page box more than 0.5pt from nominal fails (R-17). **P0.**
- **US3 — Know an overflow before printing.** As a user, I want `fit_report.json` to record `overflow_px` per card; `pass` is true only when every card is 0; the CLI exits 1 when `pass` is false, after writing both artefacts. **P0.**
- **US4 — A too-long card is obvious.** As a user, I want an over-long card top-aligned so the loss falls on the tail, clipped at the cut line in the PDF, and named in the report; the sheet is never silently shrunk or rewritten. **P1.**
- **US5 — The sheet's obligations are met on paper.** As a licence holder, I want the colophon to print the deck title, week(s), the full CC BY-SA 4.0 URL, and exactly the credits the deck's own provenance calls for; a deck with no OEWN example credits no OEWN; the band must fit the whole credit set without ellipsizing the deck's identification; and its painted ink must clear the stated 0.20in bottom floor, with the measured clearance in the report for me to check against my printer. **P0.**
- **US6 — A dark deck is never printed by surprise.** As the person, I want a print run on `theme: dark` to exit 2 with one line naming `color` and `mono`, writing the self-contained HTML and nothing else (no PDF, no fit report); `--preview` still renders and measures the card at page geometry. **P0.**
- **US7 — My theme and type scale are honoured.** As a deck author, I want `print.theme` and `print.type_scale` from the deck to decide the sheet; the band's default scale is not re-imposed. **P1.**
- **US8 — A silent font fallback is impossible.** As a maintainer, I want the renderer to require the four faces the sheet uses — Atkinson 400 and 700, Source Serif roman and italic — each with status `loaded`, to catch an undeclared family by glyph width, and to exit 1 naming the missing face and its `src`. **P0.**
- **US9 — Unapproved text never prints.** As a reviewer, I want any card whose `approval_hash` is null to exit 1 naming the first such card; `--preview <n>` is the only path that renders an unapproved card. **P0.**
- **US10 — Capacity is measured, the split is a stated choice, and the rule's cost is measured.** As a deck author, I want the real definition and example character capacity of each band's layout measured by rendering and overflow detection, a split rule with per-field floors so a three-word definition beside a two-hundred-character example is impossible, and the rule's cost on real cards reported before it is settled. **Acceptance:** a committed six-row table (`k-2` 2x2, `3-5` 2x3, `6-8` 2x4, `9-12` 2x4, `college` 2x5, `gre` 2x6) records, per row, the measured **paired curve** — how long the example can be as the definition grows, the two fields rendered together at that band's font sizes, the `k-2` curve in full and the other five sampled and named — with the browser build and font digests, and keeps the isolated definition and example maxima only as a secondary figure labelled not a budget; the split rule, once the owner has chosen its shape (R-16), refuses a card below a per-field floor or above the shared budget, naming the field and the rule; the report records the per-field character counts and the applied floors and budget; **before the constants are proposed as settled, the proof applies the candidate rule to the real 73,204-sense index and reports (a) cards changed versus no rule, (b) refusals at each band, (c) the definition and example length distributions before and after, and (d) how many senses cannot fit at full budget under the most favourable split**; the mission states that the paired curve and the isolated maxima measure what each layout can physically carry and do **not** choose the constants, endorses **no** definition/example ratio, says in one paragraph that the **definition length is OPEN** while the **example's 4–18-token window is SETTLED**, and says that a fixed per-field cap is a different shape withheld pending the owner. **P0.**

## 5. Technical Specifications

### 5.1 Starting point (measured)

- **Base commit:** the red-team inputs were measured at `5dd9a46` on `feature/v0.3.0` (`docs: v0.4.0 Draft PRD, the two OFL fonts, and a k-2 mockup`); v0.3.0 is mid-build and continued to commit while this resolve ran (`e294bb1` at mission creation), so this version touches none of its mission, slices or scripts.
- **Ledger:** 12 nodes — `vocabcard`, `plugin_manifests`, `deck_schema`, `deck_validator`, `project_dependencies`, `reuse_licensing`, `lexical_index`, `word_lookup`, `lexical_contract_tests`, `approval_hash`, `deck_linter`, `sense_ranker`. `deck_schema` is `needs_review`; the five new v0.4.0 paths are unmapped.
- **Blast radius, measured:**
  `python3 .agents/scripts/hyper_ledger.py impact --files plugins/vocabcard/skills/vocab-core/scripts/render_duplex.py,plugins/vocabcard/skills/vocab-core/templates/card_sheet.html,plugins/vocabcard/skills/vocab-core/templates/styles.css,plugins/vocabcard/skills/vocab-core/data/capacity.json,tests/test_render_duplex.py`
  → `nodes: []`, `blast_radius: []`, `unmapped:` all five. Every v0.4.0 file except the schema is new; `deck.schema.json` maps to `deck_schema`. Code-graph backend is `none`, so this measurement is the authority.
- **Fonts installed by this stage** under `plugins/vocabcard/skills/vocab-core/fonts/`, each family with its `OFL.txt`: `atkinson-hyperlegible/` Regular, Bold, Italic, BoldItalic — version 1.006, Braille Institute; `source-serif-4/` `SourceSerif4-VF.ttf` and `SourceSerif4-Italic-VF.ttf` — version 4.004, Adobe, variable axes `wght 200–900`, `opsz 8–60`. Digests, upstream URLs and fetch date are in `DATA_ATTRIBUTION.md`; `REUSE.toml` annotates each family `OFL-1.1` and `LICENSES/OFL-1.1.txt` holds the canonical text.
- **The mockup, measured:** `docs/handoff/v0.4.0/mockup/sheet-k2-letter-2x2.html` renders both faces confirmed loaded, two 816x1056 CSS-px sheets, a 4.25x5.28in cell, and a deliberately long definition measuring **201 px of overflow** in the bottom-left back cell. `sheet-k2-letter-2x2-front.png`, `-back.png` and a 2-page 612x792pt `sheet-k2-letter-2x2.pdf` sit beside it. The mockup is evidence, not product code.
- **Runtime available:** `playwright` 1.66.1 and `pillow` 12.3.0 are installed in the dev group; Chrome for Testing 148.0.7778.96 (build 1223) is cached under `~/Library/Caches/ms-playwright/`. `playwright` 1.66.1 expects build 1260, so `launch()` with defaults fails (§5.9).
- **Gate mode:** `interactive`.

### 5.2 File inventory (exactly what v0.4.0 creates or edits)

| Path | Purpose |
|---|---|
| `plugins/vocabcard/skills/vocab-core/scripts/render_duplex.py` | Deck to sheet: layout, Chromium, PDF, self-contained HTML, fit report, split rule, preview (§5.3–§5.10) |
| `plugins/vocabcard/skills/vocab-core/templates/card_sheet.html` | The sheet's DOM: two pages, the cell loop, the colophon |
| `plugins/vocabcard/skills/vocab-core/templates/styles.css` | Geometry, faces, themes, cut lines, type scale, colophon zones |
| `plugins/vocabcard/skills/vocab-core/data/capacity.json` | The measured six-row paired capacity evidence; the `k-2` pair curve in full, the other five sampled, isolated maxima secondary and not a budget (US10, R-16) |
| `tests/test_render_duplex.py` | Parity, page geometry, fit gate, split rule, dark refusal, credits, colophon print fit, fonts, HTML — and the prose/`parse_grid` direction pin (R-19) |
| `tests/test_schema.py` | The schema suite gains one case: both grid description strings state the same reading in numbers (R-19) |
| `plugins/vocabcard/skills/vocab-core/schemas/deck.schema.json` | Both `print.grid` description strings state the numbers, 2 columns by N rows (R-07, R-19); nothing else |

No other product file. `pyproject.toml` and `uv.lock` are unchanged: every dependency is already there.

### 5.3 Geometry

- **Page.** `letter` 8.5x11in (612x792pt); `a4` 210x297mm, nominal 595.28x841.89pt. Portrait, no scaling. `@page { size: <size>; margin: 0 }` and `prefer_css_page_size` on the PDF.
- **The page box is quantised, so the A4 contract is a tolerance, not an equality (R-17).** Chromium build 1223's PDF writer emits page boxes on a 1/300in grid, and 210mm and 297mm are not multiples of it: the A4 sheet comes out **594.95996 x 841.91998pt** — 0.32pt (0.113mm) short in width and 0.03pt long in height — written identically as `210mm 297mm`, `595.28pt 841.89pt`, `8.2677in 11.6929in` and `793.7px 1122.5px`. Letter is exact (612.00000 x 792.00000pt). The contract is therefore: **Letter exact, A4 within 0.5pt of nominal on each dimension**, with the sheet's *cell* as the binding measure — the A4 2x2 cell measures **105.00 x 142.91mm**, which is the paper the deck asked for. "Exactly 595.28x841.89pt" is unsatisfiable on this engine and is not required; a page box more than 0.5pt from nominal is a geometry-gate failure (cases 3 and 14, §5.11).
- **Grid.** `print.grid` is a `2xN` value, and it is stated in **numbers**: **a `2xN` value means 2 columns by N rows** — the first number is the column count (always 2 in this enum), the second the row count. Columns-first is the reading this version builds: the handoff labels the family "cols x rows", and every useful card is at least 4in wide, which only two columns on portrait paper can give. The `OPR.0.4.0.4` audit measured it on all ten layouts: `parse_grid` returns `(columns, rows)` with `columns` fixed at 2, the cell is 4.25in on Letter and 4.13in on A4, and cards are placed row-major. Both `deck.schema.json` description strings now carry that clause and name the capacity as `N x 2` (R-19, slice `06`); the capacity arithmetic (`2x6` = 12 slots) is identical either way, so no invariant changes. Slice `04` had replaced one inversion with another — its letter token bound the column count to the second number, so its string read `2x6` as "6 columns by 2 rows" — and the wording it left is superseded.
- **Colophon band.** 0.44in at the foot of every page, outside the cut area. It is wider than a plain footer on purpose: the attribution is an obligation, and its **painted ink** must clear the stated **0.20in** bottom floor (R-18). The band is measured like a card — an overflowing colophon fails the run — and its clearance to the page edge is measured and recorded separately (§5.7).
- **Card area.** Page height minus the band; the grid fills it. Letter 2x2 gives 4.25x5.28in cells.
- **Cell padding.** **0.18in** on every side, the contract's registration allowance. Content is never placed in the padding.
- **Cut lines.** One dashed stroke, 0.75pt (1 CSS px at 96 dpi), colour from the theme: between the two columns down the full card area, **and between each pair of rows** at `y = k·H/N` for `k = 1 … N−1` where `H` is the card-area height and `N` the row count — so a 2x2 has one horizontal cut, a 2x6 five — and along the band's top edge. That band rule is the **only** stroke there: the mockup's solid `0.5pt` colophon `border-top` duplicates the dashed `cut-band` at the same y and is dropped (R-10). **Nothing is drawn on the paper edge**: the sheet tiles edge to edge, so the paper edge is the card's outer edge and a perimeter stroke would be a stroke on nothing. The consequence — a printer margin wider than 0.18in clips the outermost sliver of a card — is the physical print test's question (§7).
- **Blank slots.** `cards_per_page` may be below capacity. Cells fill row-major; unused cells are empty, still bounded by the same cut lines, so geometry never depends on the card count.

### 5.4 The mirroring algorithm

```
cells per page  = columns * rows          # columns is always 2
front_cell (r, c) -> card index  r * columns + c
back_cell  (r, c) -> card index  r * columns + (columns - 1 - c)
```

- For `columns = 2`: front row `[c1, c2]` becomes back row `[c2, c1]`, for every row, on every grid and both page sizes.
- **Only the cell's position mirrors.** Card text is never glyph-mirrored: a definition is printed upright, in the cell that a long-edge flip puts behind its word. Page furniture — the colophon, the cut lines, the band rule — is **not** mirrored and is identical on both pages.
- Worked example, k-2 2x2, cards `plant, river, garden, friend`: front `[plant river / garden friend]`, back `[river plant / friend garden]`. That is the mockup, and it is the geometry of the v1.0.0 print test.
- A front page is emitted only when the sheet has at least one card; a back page is always emitted for a sheet with a front page, so a sheet is exactly two pages and the total is always even.

### 5.5 Themes, type scale and the stylesheet token table

- **Print themes: `color` and `mono`.**
  - `color`: warm paper `#FFFDF7`, ink `#1B1B1B`, muted `#6D6459`, cut lines `#B9B1A6`, accent `#24604F` for the wordmark and the licence line.
  - `mono`: pure `#FFFFFF` paper, `#000000` ink, cut lines `#000000` at 40% (a dashed grey that survives a mono laser), no accent; the wordmark is plain black caps.
- **`dark` is screen-only.** `--out` on a deck whose `print.theme` is `dark` exits 2 with exactly one stderr line:
  `render_duplex.py: deck theme "dark" is screen-only; print themes are color and mono; use --preview <n> for a dark card`
  and writes the self-contained `<deck>.html` in the dark theme and nothing else — no PDF, no fit report (§5.8, R-03). `--preview <n>` renders a dark card normally and the fit report measures it (§5.10).
- **The type scale**, in points, is a fixed table; `print.type_scale` selects a column and the band's default is what the deck-writing step puts there, not something the renderer re-imposes:

  | scale | word (Atkinson 700) | definition (Source Serif 400) | example (Source Serif italic) |
  |---|---|---|---|
  | `extra-large` | 64 | 20 | 15 |
  | `large` | 52 | 17 | 13 |
  | `standard` | 44 | 14 | 11 |
  | `compact-medium` | 36 | 12 | 9.5 |
  | `compact` | 30 | 10.5 | 8.5 |

  The colophon is 6pt Atkinson in every scale; where the credit zone wraps, the second line is set no larger than the first and the wrapped pair must fit the band with its **painted ink** no lower than the **0.20in** clearance floor (`COLOPHON_CLEARANCE_FLOOR_IN = 0.20`, R-18); the worst case measures **0.2422in at the pinned line-height 1.0** on build 1223, recorded in `fit_report.json` for a reader to check against their own printer (§5.7, slice `05`). Line heights: word 1.0, definition 1.32, example 1.35. Definitions and examples hyphenate (`hyphens: auto` with `lang="en"`), because a flashcard column is narrow and a ragged edge costs lines.
- **The stylesheet's constants are a token table (R-10).** The mockup carries geometry and type values the contract did not; they are promoted into `styles.css` as named custom properties and listed here so the sheet is derivable from the PRD and the mockup is evidence, not the only source:

  | Token | Value | Where it applies |
  |---|---|---|
  | `--cell-pad` | `0.18in` | every cell's inner padding |
  | `--band-h` | `0.44in` | the colophon band's height |
  | `--def-gap` | `0.13in` | the gap between a definition and its example |
  | `--word-tracking` | `-0.02em` | the headword's letter-spacing |
  | `--front-wrap` | `anywhere` | the headword's `overflow-wrap` |
  | `--colophon-pad` | `0.02in 0.18in 0` | the colophon's padding |
  | `--colophon-lh` | `1.15` | the colophon's line-height (the wrapped credit line may tighten to `1.0` to fit) |
  | `--colophon-align` | `flex-start` | the colophon's cross-axis alignment |
  | `--hair` | `1px` | the cut stroke (0.75pt at 96 dpi) |

  The horizontal cut-line count for `N` rows is `N−1` at `y = k·H/N` (§5.3); the band's top rule is the one dashed stroke, with no solid duplicate (R-10).
- **The faces.** Fronts and colophon: Atkinson Hyperlegible (`font-display: block`). Backs: Source Serif 4 with `font-optical-sizing: auto`, so the `opsz` axis tracks the size. Both are local files, never a webfont request. The bundled files are used **unmodified**: no static instance is pinned from the variable faces, no subset is cut for redistribution, and no face is renamed (R-14, §6).

### 5.6 The fit report, the pass gate and the auditable fields

```
python3 plugins/vocabcard/skills/vocab-core/scripts/render_duplex.py <deck.yaml> --out <dir> \
    [--preview <n>] [--chromium <path>]
```

- **What is measured.** For every card, in the rendered page at CSS px (device scale 1), the cell's content box against its contents:

  ```
  overflow_px = ceil(max(0, scrollHeight - clientHeight, scrollWidth - clientWidth))
  ```

  Width is included because a single unbreakable token can overrun a narrow cell.
- **Measured top-aligned, in one state (R-08).** A centred flex container overflows symmetrically and the top half is not part of the scrollable overflow area, so measuring while centred reports half the true overflow (100 vs 201 on the mockup's long card). The renderer applies a **measurement class** to every back cell that top-aligns it before the first measurement, so the first and second passes see the same geometry and `overflow_px` is the true number (201 for the mockup's card). The `overlong` class is then applied to any overflowing cell for the print, which clips the tail at the cut line; it changes no number because the cell was already top-aligned.
- **Measure, then decide, then print.** The renderer loads the self-contained HTML (§5.9), measures every cell, applies the split rule (§5.7), adds the `overlong` class to any cell that overflows, re-measures, and only then writes the PDF.
- **`fit_report.json`** — no timestamp, keys sorted, deterministic for one machine and one browser (R-09):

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
    "browser": "<absolute executable path>",
    "browser_version": "<the resolved build/version string>",
    "fonts": {"atkinson-regular": "<sha256>", "atkinson-bold": "<sha256>",
              "source-serif-roman": "<sha256>", "source-serif-italic": "<sha256>"},
    "split": {"floors": {"definition_words": 0, "example_words": 0},
              "budget_chars": 0, "applied": true},
    "cards": [
      {"n": 1, "sheet": 1, "row": 0, "col": 0, "back_row": 0, "back_col": 1,
       "overflow_px": 0, "definition_chars": 0, "example_chars": 0,
       "split_violations": []}
    ],
    "max_overflow_px": 0,
    "colophon_overflow_px": 0,
    "colophon_clearance_in": 0.2422,
    "colophon_clearance_floor_in": 0.2,
    "pass": true
  }
  ```

  `cards` is in deck order. `back_row`/`back_col` are where the back prints, so the parity is readable from the report itself. `browser`, `browser_version` and the four font digests make an overflow number auditable across a cache change (R-09); they are already collected for the proof, so recording them costs nothing. `colophon_overflow_px` is the band's own *fit* measurement (§5.7); a non-zero value fails the run. `colophon_clearance_in` is the band's *edge* measurement — the lowest painted ink of the colophon, in inches above the page's bottom edge, rounded to 4 decimal places — and `colophon_clearance_floor_in` is the floor the code reads (0.20). Both sit at the top level beside `colophon_overflow_px`, so a reader can compare the sheet's clearance with their own printer's margin without trusting a sentence.
- **The pass gate.** `pass` is true only when every `overflow_px` is 0, `colophon_overflow_px` is 0, `colophon_clearance_in` is at or above `colophon_clearance_floor_in`, every card's `split_violations` is empty, `pages` is even, and every card appears exactly once. A false `pass` exits 1 **after** the PDF and report are written, so the user can look at the failing sheet; the exit code is what a skill or CI reads.
- **What it does not do.** It never shrinks type, rewrites text, drops a card or re-flows the grid to make a card fit. A deck that does not fit has a text problem; the renderer reports it and stops.
- **What the PDF is not.** Byte-identity between two renders is **not claimed**: two renders of one page differ in exactly the two Skia timestamp bytes (no `/ID`, producer `Skia/PDF m148`). "Reproduces the mockup" means page size, page count, cell geometry and `max_overflow_px` — not a byte diff; `--preview` PNGs inherit the same rule (R-09).

### 5.7 Capacity evidence, the split rule, and the withheld cap

The owner's direction of 2026-12-31 asks for three things, each kept distinct:

1. **A six-row capacity table, measured not assumed (US10).** For each band/layout pair — `k-2` 2x2 / `extra-large`, `3-5` 2x3 / `large`, `6-8` 2x4 / `standard`, `9-12` 2x4 / `standard`, `college` 2x5 / `compact-medium`, `gre` 2x6 / `compact` — the renderer measures, by rendering a **matched definition/example pair** in that layout at that band's definition and example sizes and detecting overflow, **how long the example can be as the definition grows**. The fields are siblings in one `.back-cell` (slice `01`) with a fixed height, `--def-gap` and `overflow: hidden`, at different type sizes and line-heights: what they share is **height**, and wrapping is not additive, because the example re-flows at its own size. Two maxima measured in isolation therefore cannot be added into a budget, and the **paired curve** is the primary evidence. The result is committed as `data/capacity.json`: one row per band, with `band`, `grid`, `type_scale`, `definition_pt`, `example_pt`, `pairs` (the curve of `definition_chars` → the longest `example_chars` that fits beside it), `curve` (`full` for `k-2`, `sampled: <definition lengths>` for the other five), the **secondary** isolated maxima `definition_capacity_chars` and `example_capacity_chars`, `browser`, `browser_version` and the font digests. The `k-2` curve runs in full from a one-word definition to the band's isolated `definition_capacity_chars`; the other five bands are sampled at points the row names. The isolated maxima are labelled in the file as **not a budget**. Every capacity is a measurement in the pinned Chromium build, not a constant. `custom` has no fixed band/layout pair and is measured on demand, not tabled.
2. **A split rule with per-field floors (US10) — the shape is gated on the owner's open decision.** The fit gate refuses a card whose definition or example is below its **per-field floor** (a minimum word count for each field) or whose combined characters exceed the **shared budget** (`definition_chars + example_chars ≤ budget`), naming the field and the rule in `split_violations`. The floors and the budget are **choices** recorded in `fit_report.json` (`split.floors`, `split.budget_chars`), not values the renderer derives from the curve at run time. A three-word definition beside a two-hundred-character example is refused both ways under the recommended shape: the definition fails its floor, and the pair exceeds the shared budget. The floors and budget are set conservatively against the measured curve and proven by a test — the exact constants are the slice's build decision, recorded in its proof. **The shape is not yet chosen:** the owner's decision `qitem-20261231235447-9dd3070328573fd5` (*shared budget with floors*, *fixed split*, or *separate caps*) is open, the recommendation resembles the first, and a recommendation is not the decision. Slice `03` builds no rule shape until it is answered; a fixed split (B) or separate caps (C) replans items 3–5 before they are built.
3. **Two shapes, and one is withheld.** A **fixed per-field cap** ("definition ≤ D characters; example ≤ E characters", each independent) and a **shared budget with floors** ("definition and example draw from one combined bound, each above a floor") are different shapes. For the recommended shape, v0.4.0 builds the **shared budget with floors** and **withholds the fixed per-field cap**: no cap is added to `deck.schema.json`, no cap is added to `lint.py`, and the renderer applies no per-field maximum. The fixed-cap question waits for the owner's word (§6); if the owner chooses the separate-caps option, that is a new decision and a schema/linter change, replanned before it is built, not a renderer tweak.
4. **The rule is judged by its consequences, not by the table (owner + advisor direction, 2026-12-31).** A split rule is a policy, so it is validated by what it does to real cards, not by the capacity table. Before its constants are proposed as settled, the slice's proof applies the **candidate** rule — the recommended shape with provisional constants the proof names — read-only to the real staged index and reports, over all 73,204 senses: (a) how many cards change versus no rule at all; (b) how many are refused outright at each band; (c) the definition and example length distributions before and after; and (d) most important, **how many senses cannot fit at full budget under the most favourable split** — the words the product simply cannot carry at that band however the budget is spent. (d) is the number that makes the rule judgeable: a rule refusing 2% is a design choice, one refusing 30% is a product problem, and the geometry table does not tell you which you are buying. The candidate constants are not settled until that measurement is reported and the lead has it.

**The table is evidence, and the artefact must say so.** The paired curve and the isolated maxima measure **what each layout can physically carry**; they **do not choose the constants**. The floors and the shared budget are a **stated choice**, cited beside the curve, and neither `capacity.json` nor `fit_report.json` may present a measured curve as a rule the owner approved. `capacity.json` carries a `note` stating this, and the slice proof quotes it. **The definition length is OPEN** — the build has no definition-length rule, and it stays open until the owner answers the shape question — while **the example's 4–18-token window is SETTLED**, fixed in v0.3.0's spec and tested; the same paragraph says both, so a reader who finds one field open does not reopen work that is done. As **measurement evidence, not a decision and not the owner's instruction**, the definition field over the real 73,204-sense index measures a median of **10 words**, p95 **19 words / 104 characters**, **96.3% ≤20 words**, **97.3% ≤120 characters**, with **92** senses carrying two glosses — run read-only against `.cache/index.sqlite` on 2026-12-31 and cited with that provenance.

**The colophon is gated in two readings (R-18).** The first is *fit*: `colophon_overflow_px` is the band's content against the 0.44in band, and a non-zero value fails the run. This is what turns the R-02 licence obligation from a hope into a gate: a deck whose title and credit set cannot print is refused, not silently ellipsized. The second is *clearance to the paper edge*, which the fit reading says nothing about: the renderer rasterises each page's band strip at device scale 4, finds the lowest row carrying ink — a glyph pixel, not the text's line box — and records `colophon_clearance_in` beside `colophon_clearance_floor_in = 0.20`; the run fails only when the measured clearance is below that floor, with one line naming the measured value and the floor.

**Measured, and the floor's evidence.** On the cached **build 1223**, the worst-case credit set (a 45-character title, the full CC BY-SA 4.0 URL and all three derived credits, wrapping to two 6pt lines) puts its lowest painted ink at **23.250px = 0.2422in** above the page edge at the pinned line-height 1.0, and **22.250px = 0.2318in** at the stylesheet's 1.15. The **0.2534in (24.328px)** slice `01`'s test asserts is the colophon *element's box* bottom; the glyphs' own descent reaches 1.08px below it, so the box is not the ink. **`0.25in` is not the floor and a run does not fail for sitting inside it.** The manufacturer-documented bottom margins the slice's evidence cites are **0.16–0.17in**: Brother HL-5470DW 0.16in (4.23mm) top and bottom in PCL and 0.16in on all four edges in BR-Script3, and HL-1650/1670N 0.17in (4.2mm). `0.25in` and `0.5in` are *driver* clip-region defaults (generic PPDs ship an 18pt/0.25in side margin and a 36pt/0.5in bottom), not hardware limits. The floor is therefore **0.20in (5.08mm)** — 0.03in above the widest documented hardware margin and 0.0422in below the measured worst case — so the gate refuses a colophon a common laser would clip without refusing the sheet the design actually produces. The slice's proof re-cites those figures with their sources; if it finds documented hardware bottom margins above 0.20in on a common printer, it stops and hands the floor to the lead rather than moving it. A printer whose clip really is 0.25in shaves **0.0078in (0.198mm)** off the descenders of the last 6pt line: no glyph lost, no word lost, which is why the auditor's ruling was "not a print failure" and why the report prints the reading instead of the contract failing. The matrix — every band and both page sizes — and the failing direction are slice `05`'s proof.

### 5.8 The CLI, the deck, and what it refuses

- **The deck is authoritative.** `print.page_size`, `grid`, `cards_per_page`, `type_scale` and `theme` are read from the deck. There is no override flag for geometry: a second source of truth for a physical layout is how a sheet and its deck drift apart.
- **Unapproved text never prints.** A card with `approval_hash: null` exits 1 naming the first such card; `--preview <n>` is the only path that renders one. The renderer does not re-run the linter and does not re-validate the schema: its entry precondition is a deck v0.3.0 already cleared.
- **The renderer's own preconditions are named refusals (R-11).** Because the renderer is a CLI a user runs by hand and does not re-validate the schema, the four inputs that would otherwise reach layout undefined each exit 1 with one line: `cards` is empty; `grid` does not parse as `2xN`; `cards_per_page` exceeds `2×N`; a card's `example_sentence` is empty. These are layout guard-rails, not a schema re-validation: they exist because an eight-card deck on four slots is an `IndexError` or a silently dropped card, and an empty deck passes the `pages` even test on zero cards.
- **The seed word lists.** Whatever cards the deck holds are printed in deck order (`n` ascending). Nothing asks for an owner-supplied list, and a deck of any size works.
- **Exit codes:** 0 printed and `pass` true; 1 a deck, browser, font, fit or split failure, an overflowing colophon, or a colophon clearance below the 0.20in floor; 2 usage, including the dark print refusal.
- **Outputs** in `--out`, created if absent: `<deck-stem>.pdf`, `<deck-stem>.html` (self-contained, §5.9), `fit_report.json`, and for a preview `preview-card-<n>.png`.
- **The dark run writes the HTML and nothing else (R-03).** A `theme: dark` print request exits 2 with the one stderr line and writes `<deck-stem>.html` in the dark theme — no PDF, no fit report. US6, §5.5 and test 6 say this in one sentence, and test 6 asserts the directory contains exactly the HTML file. This resolves the contradiction between §5.8's "the HTML is written for every run" and US-006's "nothing is written": the user still gets something to look at, and no ink is committed.

### 5.9 The browser, the self-contained HTML and the four-face gate

- **Never download.** The renderer resolves Chromium in this order: `--chromium <path>`, `$PLAYWRIGHT_CHROMIUM`, then the cached Playwright build under `~/Library/Caches/ms-playwright` (or `$PLAYWRIGHT_BROWSERS_PATH`). If none is found it exits 1 naming the directory it searched; it never runs `playwright install`.
- **The build is chosen by integer, not by name (R-13).** The build number is parsed as an integer from `chromium_headless_shell-<n>` / `chromium-<n>`; on a tie between the two prefixes `chromium_headless_shell-*` wins; the chosen path, build and `--version` string are pinned in `fit_report.json`. Lexicographic comparison would let `chromium-999` outrank `chromium-1223`, and an mtime sort would let a cache touch reorder the pick.
- **Why the explicit path is required here, not merely tidy.** `playwright` 1.66.1 expects browser build 1260; the machine caches build 1223 (Chrome for Testing 148.0.7778.96). `chromium.launch()` with defaults fails outright.
- **The written HTML is self-contained (R-06).** The renderer writes `<deck-stem>.html` with `styles.css` **inlined** and every `@font-face` `src` rewritten to an absolute `file://` URL resolved at run time, so the file opens from any `--out` and finds its faces. The fit report and the PDF are produced from **that exact written document**, not a temp copy in the plugin tree — otherwise the report describes a document the user does not have. A test opens the written HTML from a `tmp_path` `--out` and asserts the four faces are `loaded` there.
- **The font gate checks four faces and an undeclared family (R-01).** Before writing anything, the renderer collects `document.fonts` and requires one entry per `(family, weight, style)` the sheet uses — Atkinson 400, Atkinson 700, Source Serif 4 roman, Source Serif 4 italic — each `status === "loaded"`, and exits 1 naming the missing entry and its `src`. It also measures a known string and compares its width to the generic fallback, so a `font-family` token that names no declared family (a typo, an omitted `@font-face` block) is caught even though `document.fonts.check()` returns true for it. A structural test deletes each of the four files in turn and asserts a distinct exit 1.

### 5.10 The single-card preview

```
python3 …/render_duplex.py <deck.yaml> --out <dir> --preview <n>
```

- Renders **one card** on a sheet of the deck's page size and grid, in the deck's theme (dark allowed), and writes `preview-card-<n>.png` at device scale 2.
- The PNG is **the sheet at the card's print cell** (816x1056 at Letter, scale 2), not a crop to the card (R-12).
- The card occupies **its print cell**, not a free-floating box, and the fit report measures it against that cell's geometry. A dark preview therefore cannot hide an overflow that a colour print would hit.
- A preview **exits 0 when the PNG is written**, even if the card overflows — the report entry records the overflow, and the preview is the diagnostic path, not the gate (R-12). It writes **no `fit_report.json`**, so it cannot overwrite a print run's report. It does not write a PDF and does not require the card to be approved; it is the one path that renders a null-hash card. Its report entry is the same shape as a print run's.
- `--preview` with an `n` that is not in the deck exits 1 naming the deck's `n` range.

### 5.11 Test plan (`tests/test_render_duplex.py`)

Cases build their deck inline in `tmp_path`; no fixture deck is read. The renderer is imported by path for the pure geometry, and called as a process where the CLI contract is the point. **Browser-backed cases fail rather than skip when no cached browser exists (R-15):** the suite exits non-zero naming what could not run unless `VOCABCARD_ALLOW_NO_BROWSER=1` is set, and then the skip report names each skipped case. "Skipped, not failed" is the v0.2.0 20-word gate again; this version makes the browser gate the exception.

| # | Case | Expectation |
|---|---|---|
| 1 | `back_cell(r, c, columns)` pure function, every grid, every cell | Holds `r*C + (C-1-c)`; for C=2 row `[c1,c2]` maps to `[c2,c1]` |
| 2 | Deck of 4, 5 and 9 cards at `cards_per_page` 4 | 1, 2 and 3 sheets; pages 2, 4, 6; last sheet's blanks are empty cells |
| 3 | PDF page count and size, all 5 grids x both page sizes | Every page 612.00000x792.00000pt (Letter) or within 0.5pt of 595.28x841.89pt (A4: observed 594.95996x841.91998, R-17); total even; cut-line count `N−1` |
| 4 | A definition that overflows | `overflow_px > 0`, `pass: false`, exit 1, PDF and report still written |
| 5 | A deck that fits | Every `overflow_px` 0, `pass: true`, exit 0 |
| 6 | `theme: dark` print run | Exit 2, one line naming `color` and `mono`, `set(os.listdir(out)) == {"<deck>.html"}` — no PDF, no report (R-03) |
| 7 | `theme: dark` with `--preview 2` | Exit 0, PNG written as the sheet at the card's cell, no `fit_report.json` (R-12); an over-long dark card reports `overflow_px > 0` |
| 8 | Credits and the printed colophon | A deck with only Wiktionary examples credits no OEWN and no Tatoeba; adding one `oewn-2026` and one `tatoeba-cc0` card adds both credits; the deck prints, `pdftotext` shows the title, week, full `https://` URL and every credit, `colophon_overflow_px` is 0 and the clearance is at or above the 0.20in floor (R-02, R-04, R-05, R-18) |
| 9 | `approval_hash: null` on a card | Exit 1 naming that card; `--preview` of the same card succeeds |
| 10 | Font gate | A stylesheet whose font path is broken exits 1 naming the face; deleting each of the four files in turn exits 1; an undeclared family is caught by the width probe; the real path reports all four faces `loaded` (R-01) |
| 11 | Browser resolution | A bogus `--chromium` path exits 1 with one line and no traceback; integer ordering picks 1223 over 999; `playwright install` is never invoked (structural: no such call in the source) (R-13) |
| 12 | Report shape | `vocabcard.fit/v1`, sorted keys, no timestamp, `back_row`/`back_col`, `browser`, `browser_version`, four font digests, `split`, `colophon_overflow_px`, `colophon_clearance_in`, `colophon_clearance_floor_in` (R-09, R-18) |
| 13 | Parity wiring | The rendered HTML's back cells carry `data-card` in mirrored order (DOM assertion through the same browser) |
| 14 | A4 geometry | The page box is within 0.5pt of nominal (observed 594.95996x841.91998pt, R-17); the 2x2 cell is 105.00 x 142.91mm |
| 15 | Self-contained HTML | The written HTML opens from a `tmp_path` `--out` and its four faces report `loaded` there; the stylesheet is inlined and the font URLs are absolute `file://` (R-06) |
| 16 | Split rule — gated with items 3–5 on `qitem-20261231235447-9dd3070328573fd5` | A three-word definition beside a two-hundred-character example is refused with `definition_words` and `budget_chars` named; a balanced pair passes; the floors and budget are recorded in the report; no per-field maximum exists (US10, R-16) |
| 17 | Capacity table | `data/capacity.json` parses to six band rows, each capacity an integer measured in the pinned browser; the `k-2` pair curve is `full` and the other five name their sampled definition lengths; the isolated maxima are labelled not a budget; the `note` states the curve measures what is possible and does not choose the constants, and endorses no ratio (US10, R-16) |
| 18 | Colophon painted-ink clearance (R-18) | `fit_report.json` carries `colophon_clearance_in` and `colophon_clearance_floor_in`; the worst-case credit set measures ≥ the 0.20in floor and `pass` is true; a credit set that wraps to three 6pt lines measures below the floor, `pass` is false, exit 1, and one stderr line names the measured value and the floor; the measurement reads the lowest painted glyph, not the element box, and the fit reading stays independent (a band that fits can still fail clearance, and vice versa) |

### 5.12 Blast radius and execution checklist

1. Add nodes `duplex_renderer` (`scripts/render_duplex.py`, `tests/test_render_duplex.py`, `data/capacity.json`) and `render_templates` (`templates/**`); `member_of: [vocabcard]`; `duplex_renderer.depends_on: [deck_schema, approval_hash]`; `render_templates.depends_on: [deck_schema]`. The schema correction reviews `deck_schema`.
2. Build `styles.css` from §5.5's token table, then `card_sheet.html`, then `render_duplex.py`.
3. Reproduce the mockup through the renderer: the k-2 2x2 Letter sheet must match `docs/handoff/v0.4.0/mockup/` at the same geometry, with the same 201 px overflow on the long card (page size, page count, cell geometry and `max_overflow_px`, not a byte diff).
4. Measure the six-row **paired** capacity table and commit `data/capacity.json` — the `k-2` curve in full, the other five sampled and named, the isolated maxima secondary and labelled not a budget; set the split rule's floors and budget conservatively and record them **once the owner has chosen the shape** (gated, R-16).
5. Record the browser path, its `--version`, the font digests and the fit report in the slice proof.
6. Correct both `print.grid` description strings in `deck.schema.json` (slice `06`, R-19): state the numbers ("a `2xN` value means 2 columns by N rows"), make the two strings agree, and pin the direction with a test in each suite; nothing else in the schema changes.
7. Measure the colophon's painted-ink clearance, record it in the fit report beside the 0.20in floor, and gate a run only below that floor — across every band and both page sizes (slice `05`, R-18). Assert the A4 page box to the 0.5pt tolerance, printing the observed value (R-17).
8. Do not touch `spec/compiled/architecture.yml` by hand; the ledger script is the only writer.

### 5.13 Trade-off log — every finding, decided

| ID | Sev | Group | Decision | Decided by | Where |
|---|---|---|---|---|---|
| R-01 | P1 | D2 | **The font gate checks four faces and an undeclared family.** Collect `document.fonts`, require one entry per (family, weight, style) the sheet uses — Atkinson 400, Atkinson 700, Source Serif 4 roman and italic — each `status === "loaded"`, and exit 1 naming the missing entry and its `src`; add a measurement whose width is compared to the generic fallback so an undeclared family is caught. Test 10 deletes each of the four files in turn. | resolve | §5.9, US8, §5.11 |
| R-02 | **P0** | D1 | **The colophon carries the obligation by layout and the band is gated.** Fixed left/right zones: the left holds the wordmark, the deck title, the band, the week(s) and the count and is never ellipsized; the right holds the full CC BY-SA URL and the credits and wraps to a second line inside the 0.44in band (tightening the wrapped line-height if needed); the band is measured and a non-zero `colophon_overflow_px` fails the run. Test 8 prints a deck with one `oewn-2026` and one `tatoeba-cc0` example and asserts every mandated string is in the extracted PDF text. **No owner question is raised:** the licence fixes *what* must print, the layout change makes it print, and the gate makes it true for every deck. The alternatives the lead named — a second credit panel, or a credits card in the deck — remain available if the lead prefers them, but are not needed to discharge the obligation. | resolve | §5.7, §5.5, US5, §5.11 |
| R-03 | P1 | D3 | **A dark run writes the self-contained HTML and nothing else.** Exit 2 with the one line; no PDF, no fit report; US6, §5.5 and test 6 amended, and test 6 asserts the directory holds exactly `<deck>.html`. §5.8's "the HTML is written for every run" survives; US-006's "nothing is written" becomes "no PDF and no fit report". | resolve | US6, §5.5, §5.8, §5.11 |
| R-04 | P1 | D1 | **The deck title prints.** The left zone begins `VOCABCARD · <title> · <band> · <week(s)> · <n> cards`; `SPEC.md:88` and the schema's "printed as given" become true; the title enters the colophon's width and fit budget. | resolve | §5.7, US5, §5.11 |
| R-05 | P1 | D1 | **The licence line is derived from the deck, and the full URL prints.** The renderer renders `source_policy.license` to its full `https://` URL for the known CC licences and prints any other value verbatim; per-card licence compatibility stays `lint.py`'s invariant (v0.3.0 §5.7), stated where it lives; the scheme-less URL is gone. The renderer does not re-litigate licences — it prints the deck-level claim the linter checked. | resolve | §5.7, §5.8, US5 |
| R-06 | P1 | D2 | **The written HTML is self-contained and is the measured document.** The renderer inlines `styles.css`, rewrites every `@font-face` `src` to an absolute `file://` URL, writes `<deck>.html` first, and produces the fit report and the PDF from that exact file. Test 15 opens it from a `tmp_path` `--out` and asserts the four faces load. | resolve | §5.9, §5.11 |
| R-07 | P1 | D5 | **The grid is columns-by-rows, and the schema prose states it in numbers.** `print.grid` is a `2xN` value: **2 columns by N rows** — the first number is the column count, the second the row count. Both `deck.schema.json` description strings carry that clause and name the capacity as `N x 2` (prose only — no field, enum or invariant; the compatibility policy is untouched), delivered by slice `06` after the audit measured that slice `04`'s prescribed letter token still bound the column count to the second number (R-19). The draft's "owed paperwork" step stays dropped. | resolve | §5.3, §5.12, slice `06`, R-19 |
| R-08 | P2 | D4 | **Measure top-aligned, in one state.** Every back cell is top-aligned by a measurement class before the first measurement, so both passes see the same geometry and `overflow_px` is the true number (201, not 100). §5.6 states the single state; the `overlong` class only clips the tail for print and changes no number. | resolve | §5.6, US3, US4 |
| R-09 | P2 | D4 | **The report is auditable, not byte-identical.** PDF byte-identity is not claimed; reproduction means page size, page count, cell geometry and `max_overflow_px`; `fit_report.json` gains `browser`, `browser_version` and the four font digests; `--preview` PNGs inherit the rule. **The observation is unstable, which is why it pins nothing:** the builder's own `prove.log` recorded 2 differing bytes of an 85,047-byte file, the `OPR.0.4.0.2` audit's two runs differed by 0, and the mechanism is the two Skia timestamp bytes the report cannot control. A later reader must not treat "0 differing bytes" as a guarantee; no test asserts it. | resolve | §5.6, §5.11, NOTES |
| R-10 | P2 | D6 | **The stylesheet's constants are a token table and the band has one stroke.** The missing values become §5.5's token table; the horizontal cut arithmetic for `N` rows is given (`N−1` at `y = k·H/N`); the mockup's solid `0.5pt` colophon border is dropped so the band's top edge carries only the dashed cut line. | resolve | §5.5, §5.3 |
| R-11 | P2 | D3 | **The renderer's preconditions are named refusals.** Empty `cards`, an unparsable `grid`, `cards_per_page > 2×N`, and an empty `example_sentence` each exit 1 with one line. They are layout guard-rails, not a schema re-validation; the existing null-`approval_hash` refusal stays. | resolve | §5.8, US3 |
| R-12 | P2 | D3 | **The preview's contract is stated.** It exits 0 when the PNG is written (the report entry records the overflow), writes no `fit_report.json`, and the PNG is the sheet at the card's print cell. | resolve | §5.10, US6 |
| R-13 | P2 | D4 | **The Chromium build is chosen by integer and pinned.** Parse the build number as an integer, prefer `chromium_headless_shell-*` on a tie, and record the chosen path, build and version in `fit_report.json`. | resolve | §5.9, §5.11 |
| R-14 | P2 | D7 | **The bundled faces are used unmodified.** No static instance is pinned from the variable faces, no subset is cut for redistribution, and no face is renamed; the renderer embeds only its own unmodified subsets; the OFL owes no text on the sheet, recorded so a builder does not print one. | resolve | §5.5, §6 |
| R-15 | P2 | D8 | **The browser gate fails rather than skips.** Browser-backed cases exit non-zero when no cached browser exists unless `VOCABCARD_ALLOW_NO_BROWSER=1` opts out, and the skip report names each skipped case. | resolve | §5.11, §8 |
| OR-1 | **Owner** | D9 | **Capacity is measured and the split is a choice; the fixed cap is withheld, and the shape is the owner's to pick.** The owner directed six measured band/layout rows by rendering and overflow detection, a split rule with per-field floors and a shared budget so a three-word definition beside a two-hundred-character example is impossible, and a plain statement that a fixed per-field cap is a different shape withheld pending the owner's word. The owner's direction resembles the shared budget with floors (recommended), but the shape is an **open decision** — `qitem-20261231235447-9dd3070328573fd5` — and not pre-empted here; for that recommended shape the schema and the linter carry no cap. The measurement is corrected by **R-16**: a matched definition/example pair per band, not each field alone, with the curve as evidence and the constants a stated choice. **The rule is validated by its consequences, not the table:** before its constants are settled, the proof applies the candidate rule to the real 73,204-sense index and reports cards changed, per-band refusals, length distributions before and after, and — the judgeability number — how many senses cannot fit at full budget under the most favourable split. | owner + advisor (relayed 2026-12-31) | §5.7, US10, §6, §8, slice `03` |
| R-16 | P1 | D9 | **Measure matched definition/example pairs per band; the curve is evidence, the floors and budget are a stated choice, and the rule shape is gated.** In slice `01` the definition and example are siblings in one `.back-cell` with a fixed height, `--def-gap` and `overflow: hidden`, at different type sizes and line-heights: what they share is **height**, and wrapping is not additive, so two maxima measured in isolation cannot be added into a budget. `capacity.json`'s primary measurement becomes the **paired curve** — the longest example that fits as the definition grows — with the `k-2` curve recorded in full and the other five sampled and named; the isolated maxima remain only as a secondary figure labelled not a budget. The curve and the maxima measure what is physically possible and **do not choose the constants**; the floors and the shared budget are a stated choice cited beside the curve. The **definition length is OPEN** pending the owner's answer, while the **example's 4–18-token window is SETTLED** — v0.3.0's spec and test 11. The `96.3% ≤20 words`, `97.3% ≤120 characters`, `median 10 words` figures — p95 **19 words / 104 characters** over 73,204 senses, **92** carrying two glosses — are **read-only evidence against `.cache/index.sqlite` on 2026-12-31**, not a decision. Slice `03` items 3–5 are **gated** on `qitem-20261231235447-9dd3070328573fd5`. | resolve (replan) | §5.7, §5.11, §5.14, US10, §6, §8, slice `03` |
| R-17 | P2 | D4 | **The A4 page box is a tolerance, not an equality.** Chromium build 1223 quantises the page box to 1/300in and writes 210x297mm as **594.95996x841.91998pt** from every unit (`210mm 297mm`, `595.28pt 841.89pt`, `8.2677in 11.6929in`, `793.7px 1122.5px`) — 0.32pt short in width, 0.03pt long in height — while Letter is exact. The contract becomes: Letter exact, **A4 within 0.5pt of nominal on each dimension**, with the measured **cell (105.00 x 142.91mm)** as the binding measure; cases 3 and 14 assert the tolerance and print the observed box, and the prose no longer states an unsatisfiable equality. This was a **spec defect, not a build defect**: the audit measured it four ways and the test already asserted 0.5pt. | resolve (audit finding) | §2, §5.3, §5.11, US2, §8, §6 |
| R-18 | P1 | D1 | **The colophon's clearance is measured to painted ink, recorded, and gated at a 0.20in floor — not at the 0.25in driver default.** The renderer rasterises the band strip at device scale 4, finds the lowest glyph pixel, and writes `colophon_clearance_in` beside `colophon_clearance_floor_in = 0.20`; `pass` is false only below the floor, with one line naming the measured value and the floor. The worst case measures **0.2422in** at the pinned line-height 1.0 (0.2318in at 1.15); the 0.2534in figure slice `01` asserts is the element box, 1.08px above the lowest ink. The floor rests on manufacturer-documented hardware bottom margins of **0.16–0.17in** (Brother HL-5470DW, HL-1650/1670N); 0.25in is a driver default clip region, and a printer whose clip really is 0.25in shaves 0.0078in (0.198mm) off the descenders of the last 6pt line — no glyph, no word lost. **The auditor's ruling governs: 0.0078in inside 0.25in is not a print failure, so the slice does not fail the run for it.** The proof tables every band and both page sizes and shows the gate failing below the floor. | resolve (audit finding) | §5.3, §5.5, §5.6, §5.7, §5.11, US2, US5, §6, §7, §8, slice `05` |
| R-19 | P1 | D5 | **The grid reading is stated in numbers, and a test in each suite pins it.** The `OPR.0.4.0.4` audit measured all ten layouts: the renderer builds **2 columns by N rows** every time (`parse_grid` → `(columns, rows)` with `columns` fixed at 2; cell 4.25in Letter, 4.13in A4; cards row-major). Slice `04`, following R-07's "C columns × R rows" as written, swapped one inversion for another: its letter token binds R to the first number, so `2x6` still read "6 columns by 2 rows", and its top-level string then contradicted the `print.grid` string, which reads columns-first positionally. The wording therefore states the numbers — **"a `2xN` value means 2 columns by N rows", capacity `N x 2`** — in both strings, with no letter standing for an axis; slice `06` adds the pins: the schema suite asserts the two strings agree and carry no letter token (`2x6`'s first number is the column count on every enum member), the renderer suite asserts the prose and `parse_grid` name the same order on all five grids. The build was faithful to the prescription, so this is a **spec defect, not a build defect**; slice `04` stays untouched as the audited record of what was prescribed and built, and its mission slice row (generated from that slice's frontmatter) is left verbatim. | resolve (audit finding) | §5.2, §5.3, §5.12, slice `06` |

### 5.14 Owed paperwork and carry-forwards

**Owed paperwork — recorded here, not done by this mission:**

| Item | What is stale | What is owed |
|---|---|---|
| `docs/handoff/v0.4.0.md` | It says "Supported grids (cols x rows)" with no note that `cards_per_page` fills row-major and that the schema's prose disagreed until R-07 | Add one line pointing at the corrected schema and §5.3 |
| `docs/handoff/VocabCard_Living_Master_Plan.md`, `VocabCard_Master_Handoff.md` | Both still describe "Python 3.9+" for the runtime floor | Change to 3.10 (carried from v0.3.0) |

**Carry-forwards — named so the next version inherits them:**

1. **The split rule's constants are a choice, and its cost is measured, not assumed.** The six-row table's primary measurement is a matched definition/example pair — the `k-2` curve in full, five bands sampled — because the two fields share the cell's height and wrapping is not additive (R-16). The curve measures what is possible; it does not choose the constants, and the floors and budget are a stated choice cited beside it. The consequence measurement on the real index (cards changed, per-band refusals, length distributions, and senses that cannot fit under the most favourable split) is what makes the rule judgeable. The rule shape itself waits on the owner's open decision; until it is answered, items 3–5 of slice `03` are gated, and until the rule is built the fit gate's real overflow measurement is the backstop.
2. **A fixed per-field cap is withheld.** Under the recommended shape, US10 builds the shared budget with floors only, and the shape itself is gated on the owner's open decision (R-16). If the owner later chooses a fixed cap or separate caps, it is a new decision with its own measurement, and it would be a schema/linter change, not a renderer tweak.
3. **The capacity table is browser- and font-bound.** Its numbers are measured in build 1223 with the four bundled digests; a cache change or a font version bump re-measures it, which is why the table records both.
4. **No per-sense example choice.** The renderer prints the example the deck carries; whether that sentence illustrates the selected sense is v0.3.0's recorded limitation, not this version's.
5. **The colophon's credit set is deck-level.** Every definition is credited to Wiktionary via kaikki.org because every v0.4.0 definition is Wiktionary-derived; author-written definitions (v0.5.0) would need the credit set to follow `definition_source`.
6. **The physical print is the owner's.** Nothing here speaks to scissor tolerance, printer skew or edge clipping.
7. **The colophon's clearance is measured, not asserted safe.** The report records the lowest painted ink (0.2422in worst case at the pinned 1.0) and the 0.20in floor it is judged against, so a reader can compare it with their own printer. A driver whose clip region is 0.25in or 0.5in can clip the descenders of the last 6pt line or more; the gate refuses below 0.20in and the owner's physical print is the check (R-18).

## 6. Negative Constraints

- **DO NOT** print a `dark` deck. Refuse with one line naming `color` and `mono`; never substitute. Write the HTML and nothing else.
- **DO NOT** download a browser, a font or any data at build or render time.
- **DO NOT** let a font fall back silently: a missing face is an error, not a Times sheet, and an undeclared family is an error too.
- **DO NOT** shrink type, truncate text, drop a card or re-flow the grid to make a card fit. Report it.
- **DO NOT** mirror glyphs. Only the cell's position mirrors; text prints upright.
- **DO NOT** mirror the colophon, the cut lines or the band rule.
- **DO NOT** draw a cut line on the paper edge, or add a page margin the deck did not ask for.
- **DO NOT** draw a second stroke on the band's top edge: the dashed cut line is the only one (R-10).
- **DO NOT** fail a print run merely because the colophon's painted ink sits inside the 0.25in driver default. The floor is `COLOPHON_CLEARANCE_FLOOR_IN = 0.20` (R-18); the measured clearance is recorded in the report and the run fails only below that floor.
- **DO NOT** assert the A4 page box equals 595.28x841.89pt. The engine quantises it to 594.95996x841.91998pt; assert 0.5pt and print the observed value (R-17).
- **DO NOT** ellipsize the deck's identification to make the credits fit. Reserve the left zone, wrap the right, and fail the run if the whole colophon cannot print (R-02).
- **DO NOT** add a geometry override flag: the deck is the single source of truth for the sheet.
- **DO NOT** re-run the schema validator or the linter inside the renderer; its precondition is a cleared deck, and unapproved cards are refused, not re-litigated.
- **DO NOT** print attribution as boilerplate. Credit what the deck's provenance actually contains, and print the full licence URL.
- **DO NOT** build a fixed per-field character cap into `deck.schema.json`, `lint.py` or the renderer. The fixed-cap question is withheld pending the owner's word (US10, OR-1).
- **DO NOT** present `capacity.json`'s paired curve as a choice the owner approved, or its isolated maxima as a measured definition/example ratio, or let `fit_report.json` imply either. The curve measures what is possible; the floors and budget are a separate choice (R-16).
- **DO NOT** add `definition_capacity_chars` and `example_capacity_chars` into a budget: both are one field with the other absent, and wrapping is not additive.
- **DO NOT** build the split-rule shape (items 3–5 of slice `03`) before `qitem-20261231235447-9dd3070328573fd5` is answered; the recommendation is not the decision.
- **DO NOT** treat the fit report as advisory. `pass: false` is exit 1.
- **DO NOT** instance, subset for redistribution or rename the bundled faces; embed only the renderer's unmodified subsets (R-14).
- **DO NOT** cite any PROPOSED lore node as a constraint; none is approved.

## 7. Risks & Mitigation

| Risk | Impact | Mitigation |
|---|---|---|
| A printer's unprintable margin exceeds the 0.18in cell padding. | The outer sliver of an edge card is clipped. | Edge-to-edge tiling is the contract; the owner's physical print decides, and the fix is one constant (cell padding). The colophon band's painted ink is measured and gated at 0.20in, and the reading is in the report so a reader can compare it with their printer (R-18); a printer whose clip is wider than the measured clearance clips the band's descenders and the report says so. |
| The colophon cannot print the whole credit set for some deck. | The licence obligation is unmet on paper. | The band wraps, the left is reserved, and `colophon_overflow_px` fails the run; test 8 prints the worst case and reads the PDF text. |
| Registration skew on a duplex flip. | A back sits slightly off its front. | 0.18in padding, centred content, and the flip-on-long-edge rule stated as an algorithm; the owner's print test is the check. |
| A silent font fallback, or an undeclared family. | The sheet prints in Times and looks plausible. | The four-face status gate plus the width probe (§5.9); test 10 deletes each file and uses an undeclared family. |
| Chrome's CSS layout differs from the printed page. | The report says it fits; the page clips. | Measurement and PDF share one page box and one browser; the report is measured top-aligned at page geometry, and the mockup's 201 px overflow is reproduced as a PDF of the same size. |
| The cached browser build changes or disappears. | The renderer cannot start, or measures a different engine. | Integer build ordering, an explicit path, and `browser`/`browser_version` in the report; a missing browser fails the suite (R-15). |
| The colophon's second line does not fit at 6pt. | The credit set clips or pushes the band. | The wrapped line may tighten its line-height; the band is measured and the test is the proof; if no fit exists the run fails rather than ellipsizing. |
| The split rule over-refuses a good card. | A legitimate deck is blocked. | The floors and budget are recorded in the report and set conservatively; the overflow measurement, not the split rule, is the ink gate; the constants are a named carry-forward. |
| A deck's theme is `dark` and the user expects a PDF. | A refused run looks broken. | Exit 2 with one sentence naming the two print themes and the `--preview` route; the run writes the HTML so there is something to look at. |
| Credits drift from the deck's provenance. | A sheet over-claims or under-claims attribution. | Credits are derived from `example_source` values present on the deck and the licence from `source_policy.license`, tested both ways (case 8). |
| A very large deck. | Slow render, large PDF. | One sheet per two pages, streamed by page rather than one giant DOM; a 196-card deck is 49 sheets, recorded in the proof. |

## 8. Success Metrics

| Metric | Threshold | Command |
|---|---|---|
| Renderer contract suite | 100% pass, inline decks only; browser-backed cases fail rather than skip unless `VOCABCARD_ALLOW_NO_BROWSER=1` | `uv run pytest tests/test_render_duplex.py` |
| Parity on all grids | Front `[c1,c2]` maps to back `[c2,c1]` on every row | cases 1 and 13 |
| Page geometry | 612x792pt exact on Letter; A4 within 0.5pt of nominal (observed 594.95996x841.91998pt), even totals, `N−1` horizontal cuts | cases 3 and 14 |
| Colophon clearance | Painted ink ≥ the 0.20in floor at every band and both page sizes; `colophon_clearance_in` and the floor recorded in the report; a below-floor set exits 1 naming both | case 18, slice `05` proof |
| Fit gate | `pass: false` exits 1; `pass: true` exits 0 | cases 4 and 5 |
| Dark refusal | Exit 2, one line, exactly the HTML written | case 6 |
| Colophon print | Title, week, full `https://` URL and every credit present in `pdftotext`; `colophon_overflow_px` 0 | case 8 |
| Colophon fit | A deck with one `oewn-2026` and one `tatoeba-cc0` example prints without ellipsizing the identification | case 8, slice `01` proof |
| Font gate | Four faces `loaded`; each deleted file and an undeclared family exit 1 | case 10 |
| Self-contained HTML | The written HTML loads its four faces from a `tmp_path` `--out` | case 15 |
| Split rule — gated on `qitem-20261231235447-9dd3070328573fd5` | A three-word definition beside a two-hundred-character example is refused; floors and budget recorded | case 16, once the shape is chosen (R-16) |
| Split rule cost, on the real index | Over all 73,204 senses: (a) cards changed vs no rule; (b) refused per band; (c) definition and example length distributions before and after; (d) senses that cannot fit at full budget under the most favourable split — reported before the constants are proposed as settled | slice `03` proof, quoting the read-only index computation |
| Capacity table | Six rows, every capacity an integer measured in the pinned browser; the `k-2` pair curve in full and the other five sampled and named; isolated maxima labelled not a budget; the note states the measurement does not choose the constants | case 17, slice `03` proof |
| Mockup reproduction | The renderer's k-2 2x2 Letter sheet matches the mockup's page size, page count, cell geometry and 201 px overflow | §5.12 step 3, quoted in the slice proof |
| Physical print | The owner's own k-2 Letter 2x2 sheet — largest type — aligns within scissor tolerance at 100% | owner's print, v1.0.0; never substituted by a digital proof |

## Slices

<!-- BEGIN HACF GENERATED: slices -->
| id | slice | intent |
|---|---|---|
| OPR.0.4.0.1 | slices/01-sheet-templates | Build the sheet DOM and stylesheet: page and cell geometry, N-row cut lines, the four bundled faces, three themes and five type scales, and a two-zone colophon that wraps the credit set instead of ellipsizing the deck identification. |
| OPR.0.4.0.2 | slices/02-render-engine | Drive the sheet from a deck: resolve a cached Chromium, write a self-contained HTML, gate the four faces, measure every card top-aligned and the colophon, apply the pass gate, and print the duplex PDF and fit report while refusing a dark run, an unapproved card and the named layout preconditions. |
| OPR.0.4.0.3 | slices/03-capacity-and-split-rule | Measure matched definition/example text pairs per band into a six-row evidence table whose paired curve shows what each layout can physically carry, state the floors and shared budget as the owner-gated rule choice cited beside that curve, and report the candidate rule's cost over the real 73,204-sense index. |
| OPR.0.4.0.4 | slices/04-schema-grid-prose | Correct the two deck.schema.json print.grid description strings so the contract of record says a RxC grid is C columns by R rows, matching the handoff and the renderer, with no field, enum or invariant change. |
| OPR.0.4.0.5 | slices/05-colophon-clearance | Measure the colophon's painted-ink clearance to the page edge for the worst-case credit set at every band and both page sizes, record it in the fit report beside the floor the code reads, and fail a run only below that evidence-based floor. |
| OPR.0.4.0.6 | slices/06-schema-grid-wording | Correct the two deck.schema.json print.grid description strings so both state the reading in numbers — a 2xN value means 2 columns by N rows, capacity N x 2 — matching the renderer on all five grids, and pin the direction with a test in each suite, with no field, enum or invariant change. |
<!-- END HACF GENERATED: slices -->

## Status

- compiled
