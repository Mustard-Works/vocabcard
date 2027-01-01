---
id: OPR.0.4.0.2
slice: 02-render-engine
mission: release-0.4.0
status: active
stage: wip
verified: "2026-12-31 against scaffold (hyper_scope slice create)"
created: "2026-12-31"
intent: "Drive the sheet from a deck: resolve a cached Chromium, write a self-contained HTML, gate the four faces, measure every card top-aligned and the colophon, apply the pass gate, and print the duplex PDF and fit report while refusing a dark run, an unapproved card and the named layout preconditions."
depends_on: [OPR.0.4.0.1]
hacf_schema: 1
hacf_type: MiniPRD
hacf_status: executed
node_id: duplex_renderer
parent: vocabcard
hacf_touches: [plugins/vocabcard/skills/vocab-core/scripts/render_duplex.py, tests/test_render_duplex.py]
hacf_oracle: [[uv, run, pytest, tests/test_render_duplex.py, "-k", "not split and not capacity"]]
lore_refs: []
hacf_legacy_source: null
hacf_legacy_order: null
---

# MiniPRD: v0.4.0 render engine — load, mirror, measure, gate and print a self-contained sheet

## Intent

Drive the sheet from an approved deck: resolve a cached Chromium, fill the template, write a self-contained HTML, gate the four faces, measure every card top-aligned and the colophon, apply the pass gate, and print the duplex PDF and `fit_report.json` — refusing a dark print run, an unapproved card and the named layout preconditions with one line each.

## Covers

US1, US2, US3, US4, US5, US6, US7, US8, US9

## 1. The Confidence Mandate

**Score: 9/10.** Every contract this slice builds is stated in mission §5.3–§5.10 and rests on the mockup's measured 201px, the four measured faces and the cached build 1223. The 9, not 10, is the measurement's browser dependence: the 201px, the page geometry and the colophon fit are measured in one Chromium build, and the report pins the browser and font digests precisely because a different engine measures different numbers (R-09/R-13). The split rule is slice `03`'s; this slice writes the report's `split` block with `applied: false` and leaves the rule to that slice.

## Mini-requirements

1. **CLI and deck load.** `python3 …/render_duplex.py <deck.yaml> --out <dir> [--preview <n>] [--chromium <path>]`. The deck is loaded through `validate.py`'s `load_deck` (imported by path, one loader) and its `print.page_size`, `grid`, `cards_per_page`, `type_scale`, `theme`, `title`, `grade_band` and `source_policy.license` are read; there is no geometry override flag.
2. **Named preconditions (R-11)**, each exit 1 with one stderr line and nothing written: `cards` empty; `grid` not parsable as `2xN`; `cards_per_page > 2×N`; a card whose `example_sentence` is empty. A card whose `approval_hash` is null exits 1 naming the first such card; `--preview <n>` is the only path that renders one (US9).
3. **Layout and mirroring (US1, §5.4).** `front_cell(r,c,columns)` and `back_cell(r,c,columns)` are pure functions; fronts fill row-major and backs mirror only the cell position; text is never glyph-mirrored; the colophon and cut lines are identical on both pages. A sheet is exactly two pages, so the total is always even (US2).
4. **Browser resolution (R-13).** In order `--chromium`, `$PLAYWRIGHT_CHROMIUM`, the cached Playwright builds under `~/Library/Caches/ms-playwright` (or `$PLAYWRIGHT_BROWSERS_PATH`). Parse the build number as an integer; prefer `chromium_headless_shell-*` on a tie; exit 1 naming the searched directory when none exists; never run `playwright install`. Pin the chosen path, build and `--version` in the report.
5. **Self-contained HTML and the four-face gate (R-01, R-06, US8).** Fill `card_sheet.html` per page, inline `styles.css`, rewrite every `@font-face` `src` to an absolute `file://` URL, and write `<deck>.html` first. Load **that written file**, collect `document.fonts`, require one entry per `(family, weight, style)` — Atkinson 400, Atkinson 700, Source Serif 4 roman, Source Serif 4 italic — each `status === "loaded"`, and compare a measured string's width to the generic fallback so an undeclared family is caught; exit 1 naming the missing entry and its `src`.
6. **Measurement, decide, print (US3, US4, R-08).** Apply a measurement class that top-aligns every back cell; compute `overflow_px = ceil(max(0, scrollHeight−clientHeight, scrollWidth−clientWidth))` for each cell; add `overlong` to any overflowing cell and re-measure; the reported number is the top-aligned measurement (201 for the mockup's long card, not 100). The PDF is `page.pdf(prefer_css_page_size=True, print_background=True)` at page geometry.
7. **The colophon (US5, R-02, R-04, R-05).** Fill `$colophon_left` as `VOCABCARD · <title> · <band> · <week(s)> · <n> cards` and `$colophon_right` as `CC BY-SA 4.0 — https://creativecommons.org/licenses/by-sa/4.0/` (or the deck's licence verbatim when it differs) plus the derived credits: Wiktionary contributors via kaikki.org always; Open English WordNet team and Princeton WordNet when any card's `example_source` is `oewn-2026`; Tatoeba contributors (CC0 1.0) when any card is `tatoeba-cc0`. Measure the band's content against the 0.44in band and record `colophon_overflow_px`; a non-zero value fails the run.
8. **`fit_report.json` (R-09, US3).** The §5.6 shape: `schema`, `deck`, geometry, `browser`, `browser_version`, `fonts` (four digests), `split` (`applied: false` here), `cards` with `overflow_px`/`definition_chars`/`example_chars`/`back_row`/`back_col`, `max_overflow_px`, `colophon_overflow_px`, `pass`; sorted keys, no timestamp. `pass` is true only when every `overflow_px` and `colophon_overflow_px` are 0, `pages` is even, and every card appears once; a false `pass` exits 1 after the PDF and report are written.
9. **The dark run (R-03, US6).** `theme: dark` on a print request exits 2 with the one §5.5 line and writes only `<deck>.html` (dark theme) — no PDF, no fit report.
10. **The preview (R-12, US6).** `--preview <n>` renders the card in its print cell, writes `preview-card-<n>.png` as the whole sheet at device scale 2, exits 0 even when the card overflows (the report entry records it), writes no `fit_report.json`, and renders a null-hash card. An `n` outside the deck exits 1 naming the range.
11. **Tests (cases 1–15 of §5.11, except the split/table cases).** Browser-backed cases fail rather than skip when no cached browser exists unless `VOCABCARD_ALLOW_NO_BROWSER=1`, and the skip report names each skipped case (R-15).
12. No other product file changes; no dependency is added.

## 3. Implementation Plan (Task List)

- [x] Write the loader, the pure `front_cell`/`back_cell`, and the named preconditions with their exit-1 lines.
- [x] Write the browser resolution with integer build ordering and the no-install rule.
- [x] Write the template fill, the CSS inlining and the absolute `file://` font rewrite; write `<deck>.html` first.
- [x] Write the four-face status gate and the width probe.
- [x] Write the top-aligned measurement, the `overlong` print class, and the PDF call.
- [x] Write the colophon derivation, the full-URL rendering and the colophon measurement.
- [x] Write `fit_report.json`, the pass gate and the exit codes.
- [x] Write the dark refusal and the preview path.
- [x] Write test cases 1–15 and run `uv run pytest tests/test_render_duplex.py -k "not split and not capacity"`.
- [x] Reproduce the mockup through the renderer and paste the page size, page count, cell geometry and 201px overflow.

## 4. The Negative Space (Constraints)

- **DO NOT** re-run the schema validator or the linter inside the renderer; the preconditions above are layout guard-rails, not a schema re-validation.
- **DO NOT** measure a temp copy in the plugin tree; measure and print from the written `<deck>.html` (R-06).
- **DO NOT** measure while a back cell is centred; top-align before the first measurement (R-08).
- **DO NOT** report the first, centred measurement as `overflow_px`.
- **DO NOT** claim PDF byte-identity or record a timestamp in the report; record `browser`, `browser_version` and the four font digests instead (R-09).
- **DO NOT** silently substitute colour or mono for a dark deck; exit 2 and write only the HTML (R-03).
- **DO NOT** run `playwright install` or download a browser or font.
- **DO NOT** let `document.fonts.check()` stand alone as the font gate; require the four statuses and the width probe (R-01).
- **DO NOT** implement the split rule or a per-field cap here; the report's `split.applied` is `false` and slice `03` owns the rule.
- **DO NOT** ellipsize or truncate the colophon; measure it and fail the run if it cannot print.

## Proof contract

- [x] `uv run pytest tests/test_render_duplex.py -k "not split and not capacity"` exits 0, every case named in the output.
- [x] The mockup reproduction: the k-2 2x2 Letter sheet is 2 pages at 612x792pt, the cell is 4.25x5.28in and `max_overflow_px` is **201** on the long card — the page size, page count, cell geometry and report pasted.
- [x] The written `<deck>.html` opens from a `tmp_path` `--out` and its four faces report `loaded` there; the stylesheet is inlined and the font URLs are absolute `file://` — pasted.
- [x] A `theme: dark` run exits 2 with the one line and the `--out` listing is exactly `<deck>.html`; a dark `--preview 2` writes the PNG and no `fit_report.json` — pasted.
- [x] The browser resolution picks build 1223 over a `chromium-999` fixture, records the path and version, and a bogus `--chromium` exits 1 with one line and no traceback — pasted.
- [x] The font gate exits 1 for each of the four deleted files in turn and for an undeclared family, and reports all four `loaded` on the real tree — pasted.
- [x] The report is `vocabcard.fit/v1`, sorted, timestamp-free, and carries `browser`, `browser_version`, four font digests, `split`, `colophon_overflow_px` — pasted.
- [x] The colophon prints the title, week, full `https://` URL and the derived credits for a deck with one `oewn-2026` and one `tatoeba-cc0` example; `pdftotext` pasted and `colophon_overflow_px` 0.
- [x] `approval_hash: null` exits 1 naming the card; `--preview` of it succeeds — pasted.
- [x] The suite reports each browser-backed case as failed, not skipped, when `VOCABCARD_ALLOW_NO_BROWSER` is unset and no browser is found — pasted.

## Source material

- `missions/release-0.4.0/SPEC.md` §5.3, §5.4, §5.6, §5.8, §5.9, §5.10, §5.11, §5.13 (R-01, R-03, R-04, R-05, R-06, R-08, R-09, R-11, R-12, R-13, R-15), §6
- `plugins/vocabcard/skills/vocab-core/scripts/validate.py` (`load_deck`, the pinned loader)
- `plugins/vocabcard/skills/vocab-core/schemas/deck.schema.json`
- `docs/handoff/v0.4.0/mockup/sheet-k2-letter-2x2.html` and `.pdf`
- `spec/active/RedTeam_Report_v0.4.0.md` R-01, R-03, R-04, R-05, R-06, R-08, R-09, R-11, R-12, R-13, R-15

## Intent visual

N/A — non-visual slice; the visual evidence is the printed sheet and the pasted geometry/report.

## Status

- compiled

## Dependencies

- OPR.0.4.0.1
