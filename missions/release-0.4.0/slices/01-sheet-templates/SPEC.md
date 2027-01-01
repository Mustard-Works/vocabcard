---
id: OPR.0.4.0.1
slice: 01-sheet-templates
mission: release-0.4.0
status: active
stage: wip
verified: "2026-12-31 against scaffold (hyper_scope slice create)"
created: "2026-12-31"
intent: "Build the sheet DOM and stylesheet: page and cell geometry, N-row cut lines, the four bundled faces, three themes and five type scales, and a two-zone colophon that wraps the credit set instead of ellipsizing the deck identification."
depends_on: []
hacf_schema: 1
hacf_type: MiniPRD
hacf_status: executed
node_id: render_templates
parent: vocabcard
hacf_touches: [plugins/vocabcard/skills/vocab-core/templates/card_sheet.html, plugins/vocabcard/skills/vocab-core/templates/styles.css, tests/test_render_duplex.py]
hacf_oracle: [[uv, run, pytest, tests/test_render_duplex.py, "-k", template]]
lore_refs: []
hacf_legacy_source: null
hacf_legacy_order: null
---

# MiniPRD: v0.4.0 sheet templates — geometry, the four faces, the cut lines and a colophon that prints the obligation

## Intent

Build the sheet's DOM and stylesheet — page and cell geometry, the N-row cut lines, the four bundled faces, the three themes and five type scales, and a colophon whose fixed zones wrap the credit set inside the 0.44in band instead of ellipsizing the deck's identification.

## Covers

US5, US7

## 1. The Confidence Mandate

**Score: 9/10.** Every geometry value is measured in the mockup and promoted to §5.5's token table, and every colophon fix is one of the red team's own measured repairs (R-02, R-04, R-05, R-10). The one thing this slice cannot settle on paper is whether the worst-case credit set (a deck title, the full URL, Wiktionary/kaikki.org, OEWN/Princeton and Tatoeba) fits the 0.44in band above the 0.25in unprintable margin at 6pt — the red team measured 299.5px against 245.7px of slack and says the band affords a second line, so the proof renders the worst case and measures it; if no wrap fits, the slice fails and the mission is re-planned rather than the obligation being weakened.

## Mini-requirements

1. `templates/card_sheet.html` is a one-page `<section class="sheet $theme_class $scale_class">` fragment with exactly these `string.Template` placeholders and no logic: `$theme_class`, `$scale_class`, `$cells`, `$cut_h_lines`, `$colophon_left`, `$colophon_right`, `$font_base`. It contains the grid container, the front/back cell markup is supplied through `$cells`, the cut-line elements (`.cut-v`, `$cut_h_lines` as `.cut-h` divs, `.cut-band`), and the colophon structure. The renderer wraps it in the document skeleton; the template test uses the same skeleton.
2. `templates/styles.css` implements §5.5's token table as custom properties on `:root` (`--cell-pad`, `--band-h`, `--def-gap`, `--word-tracking`, `--front-wrap`, `--colophon-pad`, `--colophon-lh`, `--colophon-align`, `--hair`) and the §5.3 geometry: `.sheet` at the page size, `.grid` above the band, `.cell` padding `--cell-pad` with `overflow: hidden`, `.cut-v` at 50%, `.cut-h` positioned by the renderer at `y = k·H/N` for `k = 1 … N−1`, and `.cut-band` at `bottom: var(--band-h)`.
3. **One stroke on the band's top edge.** The band's top rule is the dashed `.cut-band` only; the mockup's solid `0.5pt` `.colophon { border-top }` is **not** reproduced. The dashed cut line is the single stroke there (R-10).
4. **Four `@font-face` blocks.** Atkinson Hyperlegible 400 and 700 (normal), Source Serif 4 roman (`font-weight: 200 900`, normal) and Source Serif 4 italic (`font-weight: 200 900`, italic), each `font-display: block`, each `src` built from `$font_base` so the renderer can rewrite it to an absolute `file://` base (R-06). No webfont request.
5. **Themes and scales.** `theme-color`, `theme-mono` and `theme-dark` are body-level classes setting `--paper`, `--ink`, `--muted`, `--cut` and `--accent` per §5.5; `scale-extra-large` … `scale-compact` set `--word-size`, `--def-size` and `--ex-size` from §5.5's table. The card cell styles: word at `--word-size`/700/line-height 1.0/`letter-spacing: var(--word-tracking)`/`overflow-wrap: var(--front-wrap)`; definition at `--def-size`/line-height 1.32/`hyphens: auto`; example at `--ex-size` italic/line-height 1.35; `.back-cell` with `gap: var(--def-gap)`; `.back-cell.overlong` top-aligns and clips the tail.
6. **The colophon is two fixed zones and never ellipsizes the identification (R-02, R-04, R-05).**
   - Left `$colophon_left`: `VOCABCARD` wordmark in the accent, then the deck title, the grade band, the week(s) and the card count, rendered `VOCABCARD · <title> · <band> · <week(s)> · <n> cards`. It is `flex: 0 0 auto`, `white-space: nowrap`, and carries **no** `overflow: hidden` and **no** `text-overflow: ellipsis`.
   - Right `$colophon_right`: the full `https://creativecommons.org/licenses/by-sa/4.0/` URL (or the deck's licence verbatim when it differs) and the derived credits, rendered `CC BY-SA 4.0 — https://… · definitions: Wiktionary contributors via kaikki.org[ · examples: …]`. It is `flex: 1 1 auto`, `min-width: 0`, `white-space: normal`, and wraps to as many 6pt lines as the band affords; the wrapped line may tighten `--colophon-lh` toward 1.0 to fit. It never runs past the band.
   - The band is `0.44in`, `align-items: var(--colophon-align)`, `padding: var(--colophon-pad)`, and its text's lower edge must clear 0.25in above the page edge.
7. **No ellipsis anywhere in the colophon.** The slice proves the left zone's `scrollWidth == clientWidth` for a worst-case title, and the whole colophon's measured overflow is 0.
8. `tests/test_render_duplex.py` gains the template cases (named `template_*`): a fixed k-2 2x2 Letter sample with four words and the mockup's long definition, filled into `card_sheet.html` and `styles.css` by the test itself, loaded in the cached Chromium at print media, with the same minimal document skeleton the renderer uses. The template tests do **not** import `render_duplex.py`.
9. No other product file changes; no dependency is added.

## 3. Implementation Plan (Task List)

- [ ] Write `styles.css`: the token table, the sheet/grid/cell geometry, `.cut-v`/`.cut-h`/`.cut-band`, the card type, and the colophon's two-zone wrap.
- [ ] Write `card_sheet.html` as the one-page fragment with the seven placeholders and no logic.
- [ ] Add the three theme classes and five scale classes; assert their computed token values differ.
- [ ] Add the four `@font-face` blocks wired to `$font_base`.
- [ ] Write the `template_*` test cases: render the sample, assert geometry, cut count, no-ellipsis, colophon fit, the four faces from a `file://` base, and `pdftotext` contains every mandated string.
- [ ] Run `uv run pytest tests/test_render_duplex.py -k template` and paste the output.
- [ ] Render the worst-case colophon (title + all credits) and paste `colophon_overflow_px`, the left zone's `scrollWidth`/`clientWidth`, and the `pdftotext` extraction.

## 4. The Negative Space (Constraints)

- **DO NOT** reproduce the mockup's solid `0.5pt` colophon `border-top`; the band's top edge carries the one dashed cut line (R-10).
- **DO NOT** put `overflow: hidden`, `text-overflow: ellipsis` or `white-space: nowrap` on the credit zone; it wraps inside the band.
- **DO NOT** put `text-overflow: ellipsis` on the identification zone; it is reserved and never truncated (R-02).
- **DO NOT** hard-code the deck title, week, band or credits into the template; they arrive through `$colophon_left`/`$colophon_right`.
- **DO NOT** put any logic in `card_sheet.html`; it is a `string.Template` fragment.
- **DO NOT** import `render_duplex.py` from the template tests; they load the template and stylesheet directly.
- **DO NOT** use a webfont URL, a network request or an absolute font path baked into `styles.css`; the base is `$font_base`.
- **DO NOT** change the page size, the 0.44in band, the 0.18in cell padding or the 0.75pt cut stroke the mockup measured.

## Proof contract

- [ ] `uv run pytest tests/test_render_duplex.py -k template` exits 0, every `template_*` case named in the output.
- [ ] The rendered sample is exactly 816x1056 CSS px per page at Letter, the cell is 4.25x5.28in with 0.18in padding, and a 2x2 sheet has one `.cut-h`; the 2x3, 2x4, 2x5 and 2x6 samples have 2, 3, 4 and 5 — the numbers pasted.
- [ ] The worst-case colophon (a long deck title plus the full URL plus Wiktionary/kaikki.org plus OEWN/Princeton plus Tatoeba) measures `colophon_overflow_px == 0` inside the 0.44in band, the left zone's `scrollWidth == clientWidth`, and `pdftotext` of the sample PDF prints the title, the week, the full `https://` URL and every credit — all pasted.
- [ ] The four faces report `loaded` from the `file://` `$font_base`; the four `@font-face` blocks name Atkinson 400/700 and Source Serif 4 roman/italic — pasted.
- [ ] The three themes and five scales set different computed `--paper`/`--accent`/`--word-size` values, asserted and pasted.
- [ ] The band's top edge carries exactly one dashed stroke and no solid border, asserted and pasted.

## Source material

- `missions/release-0.4.0/SPEC.md` §5.3, §5.5, §5.7, §5.13 (R-02, R-04, R-05, R-10), §6
- `docs/handoff/v0.4.0/mockup/sheet-k2-letter-2x2.html` (the measured token block and colophon)
- `spec/active/RedTeam_Report_v0.4.0.md` R-02, R-04, R-05, R-10
- `plugins/vocabcard/skills/vocab-core/fonts/` and `DATA_ATTRIBUTION.md` (the four faces and their digests)

## Intent visual

N/A — the sheet is type, rules and whitespace; the visual evidence is the mockup and the pasted geometry/`pdftotext` proof.

## Status

- compiled

## Dependencies

- (none)
