---
id: OPR.0.4.0.5
slice: 05-colophon-clearance
mission: release-0.4.0
status: active
stage: wip
verified: "2027-01-01 against scaffold (hyper_scope slice create)"
created: "2027-01-01"
intent: "Measure the colophon's painted-ink clearance to the page edge for the worst-case credit set at every band and both page sizes, record it in the fit report beside the floor the code reads, and fail a run only below that evidence-based floor."
depends_on: [OPR.0.4.0.2]
hacf_schema: 1
hacf_type: MiniPRD
hacf_status: compiled
node_id: duplex_renderer
parent: vocabcard
hacf_touches: [plugins/vocabcard/skills/vocab-core/scripts/render_duplex.py, tests/test_render_duplex.py]
hacf_oracle: [[uv, run, pytest, tests/test_render_duplex.py, "-k", colophon]]
lore_refs: []
hacf_legacy_source: null
hacf_legacy_order: null
---

# MiniPRD: v0.4.0 colophon clearance — measure the painted ink, record it, and gate it at a stated floor

## Intent

Measure the colophon's painted-ink clearance to the page edge for the worst-case credit set at every band and both page sizes, record it in the fit report beside the floor the code reads, and fail a run only below that evidence-based floor.

## Covers

US5

## 1. The Confidence Mandate

**Score: 9/10.** Every number this slice gates on is already measured: the audit of `OPR.0.4.0.2` rasterised the written document at device scale 4 for the worst-case credit set and found the lowest painted ink at 23.250px = **0.2422in** at the pinned line-height 1.0 (0.2318in at the stylesheet's 1.15), against the 0.2534in *element box* bottom slice `01` asserts, and it found that `UNPRINTABLE_MARGIN_IN = 0.25` is defined and never read. The 9, not the 10, is the evidence the floor rests on: the bottom-margin figures are vendor documentation for a manufacturer family, not a survey of every printer, and the painted-ink reading is bound to Chromium build 1223 like every other number in this mission. The auditor's ruling governs the shape: **0.0078in inside 0.25in is not a print failure**, so this slice measures and records the clearance and fails only below a floor it justifies, rather than failing the run for being under 0.25in.

## Mini-requirements

1. **Measure painted ink, not a box.** In the written self-contained HTML, for every page, rasterise the colophon band strip — the bottom `--band-h` (0.44in) of the page — at device scale 4, and find the **lowest row carrying ink**: a pixel whose luma differs from the theme's paper colour by more than a stated threshold (name it in the code and in the proof). Scan bottom-up, and take the *lowest* ink on the page, so a dashed cut line or a rule above the text can never be mistaken for the reading. Report it as `colophon_clearance_in = (page_height_css_px − lowest_ink_row / 4) / 96`, rounded to 4 decimal places. The element's bounding box, `scrollHeight` and the last line box are **not** the measurement; slice `01`'s 0.2534in is the box, and the glyph descent reaches 1.08px below it.
2. **Record both numbers in the fit report.** `fit_report.json` gains `colophon_clearance_in` and `colophon_clearance_floor_in` at the top level, beside `colophon_overflow_px`, sorted keys and timestamp-free as the report already is. The two readings stay independent: `colophon_overflow_px` is the band's *fit*, the clearance is its *distance from the edge*, and a band can fit while failing clearance (a three-line 6pt set) or overflow while clearing (a tall band). The report is the reader's evidence — it is what lets someone compare the sheet with their own printer instead of trusting a sentence.
3. **The floor is a number the code reads, and it replaces a dead constant.** Define `COLOPHON_CLEARANCE_FLOOR_IN = 0.20` (5.08mm) and read it in the gate and in the report. Delete the unused `UNPRINTABLE_MARGIN_IN = 0.25`; nothing may keep a constant that no code path reads.
4. **Fail only below the floor, with one line.** `pass` is false and the CLI exits 1 when `colophon_clearance_in < COLOPHON_CLEARANCE_FLOOR_IN`, after the PDF and report are written, with exactly one stderr line naming the measured value, the floor and the colophon — for example `render_duplex.py: colophon clearance 0.1570in is below the 0.20in floor (painted ink)`. A run whose ink sits between the floor and 0.25in **passes** and prints the reading: that is the correction the audit asked for, and 0.0078in inside 0.25in is not a failure. Never shrink type, truncate the colophon or re-flow the band to make a clearance pass.
5. **The measurement covers every band and both page sizes, in the proof.** Render the worst-case credit deck (a 45-character title, the full CC BY-SA 4.0 URL and the `wiktionary` + `oewn-2026` + `tatoeba-cc0` credit set, wrapping to two 6pt lines) at each of the six band/layout rows — `k-2` 2x2, `3-5` 2x3, `6-8` 2x4, `9-12` 2x4, `college` 2x5, `gre` 2x6 — on **both** page sizes, twelve renders, and table the clearance the report records for each. The colophon is 6pt in every scale, so identical readings across bands are expected and a difference is a finding; page size is the real variable (A4 is 0.1141in narrower, so its credit zone wraps at a different width). Name the worst cell.
6. **Decide 0.0078in with the evidence, and keep the decision bounded.** The proof states the floor's basis in vendor documentation — Brother HL-5470DW 0.16in (4.23mm) top and bottom in PCL and 0.16in on all four edges in BR-Script3, HL-1650/1670N 0.17in (4.2mm) — and why 0.20in follows (0.03in above the widest documented hardware margin, 0.0422in below the measured worst case). It then states the decision: the 0.0078in inside 0.25in is **acceptable**, because the affected pixels are the descenders of one 6pt line on a printer whose clip really is 0.25in, and no glyph or word is lost. If the twelve-cell matrix finds any cell **below** the floor, close the gap with the smallest change that actually raises the ink — the renderer's pinned `--colophon-lh` first, which may not go below 1.0 — and re-measure; if no line-height closes it, the band height or the reserved left zone is the change, and that is slice `01`'s geometry: **stop and hand it to the lead as a replan** rather than editing the stylesheet here.
7. **Tests (mission case 18, plus the regression the audit names).** `fit_report.json` carries both fields and the worst-case deck passes with a reading ≥ the floor; a credit set that wraps to three 6pt lines measures below the floor, `pass` is false, exit 1, one stderr line naming the measured value and the floor; the fit reading and the clearance reading are proven independent (a case where `colophon_overflow_px` is 0 and the clearance fails); the structural check asserts `COLOPHON_CLEARANCE_FLOOR_IN` is read by the gate and appears in the report, and that `UNPRINTABLE_MARGIN_IN` no longer exists in the source. The reading is stable across two runs of the same deck (the same determinism the report already claims).
8. **No other file changes.** `render_duplex.py` and `tests/test_render_duplex.py` only: no template, no `styles.css`, no schema, no font, no PDF layout change, no new dependency. Pillow is already a dev dependency and may be used to read the screenshot; if it is not importable at run time, the measurement fails loudly rather than falling back to a DOM estimate.

## 3. Implementation Plan (Task List)

- [ ] Replace `UNPRINTABLE_MARGIN_IN` with `COLOPHON_CLEARANCE_FLOOR_IN = 0.20` and read it in one place.
- [ ] Add the band-strip rasterisation and the lowest-ink scan at device scale 4, with the luma threshold named.
- [ ] Write `colophon_clearance_in` and `colophon_clearance_floor_in` into `fit_report.json` (sorted, timestamp-free).
- [ ] Add the clearance condition to `pass` and the one-line exit-1 message.
- [ ] Add the tests: report fields, passing worst case, failing three-line set, the overflow/clearance independence case, and the structural assertions.
- [ ] Run `uv run pytest tests/test_render_duplex.py -k colophon` and paste the output.
- [ ] Render the twelve-cell matrix (six bands x two page sizes) and paste the clearance table with the worst cell named.
- [ ] Paste the current worst-case reading (0.2422in expected at line-height 1.0) and the failing direction with its measured value.
- [ ] Cite the vendor margin figures with their sources, and state the 0.0078in decision.

## 4. The Negative Space (Constraints)

- **DO NOT** fail a run merely because the painted ink is inside 0.25in. The floor is 0.20in and the measured clearance is recorded for the reader (R-18).
- **DO NOT** report the element's bounding box, `scrollHeight` or a line box as the clearance; the reading is the lowest painted glyph pixel.
- **DO NOT** make the clearance gate and the overflow gate share a number or a condition; they answer different questions and both must be able to fail alone.
- **DO NOT** shrink type, truncate the credit set or re-flow the band to make a clearance pass; measure it and fail it.
- **DO NOT** edit `templates/styles.css`, `templates/card_sheet.html` or slice `01`'s geometry. A band-height change is a replan handed to the lead.
- **DO NOT** keep `UNPRINTABLE_MARGIN_IN` as a comment, a dead constant or a fallback.
- **DO NOT** add a timestamp, a wall-clock reading or a nondeterministic field to the report.
- **DO NOT** download Pillow, a browser or a font; the dev dependency is already installed and a missing browser fails rather than skips (R-15).
- **DO NOT** claim a clearance number from a different browser build without saying so; the reading belongs with `browser` and `browser_version`, as every other number in the report does.

## Proof contract

- [ ] `uv run pytest tests/test_render_duplex.py -k colophon` exits 0, every case named in the output.
- [ ] The worst-case credit set's report carries `colophon_clearance_in` ≥ 0.20 and `colophon_clearance_floor_in = 0.2`, with `pass: true`; the measured value and the observed box (0.2534in) and line box are shown side by side so the difference between box and ink is visible.
- [ ] A three-line credit set measures below the floor, `pass: false`, exit 1, and the single stderr line naming the measured value and the floor is pasted.
- [ ] The twelve-cell matrix (six bands x two page sizes) is pasted with the worst cell named, and any cell that differs across bands is explained.
- [ ] The vendor bottom-margin figures are quoted with their sources, the floor's derivation is stated, and the 0.0078in decision is written out with its reasoning.
- [ ] The structural assertions are pasted: `COLOPHON_CLEARANCE_FLOOR_IN` read by the gate and present in the report; `UNPRINTABLE_MARGIN_IN` absent from the source.
- [ ] Two runs of the same deck record the same clearance, and the report's `browser`/`browser_version` is named beside the reading.
- [ ] `git diff --stat` shows only `render_duplex.py` and `tests/test_render_duplex.py` changed.

## Source material

- `missions/release-0.4.0/SPEC.md` §5.3 (page box and colophon band), §5.5 (colophon type), §5.6 (report shape and pass gate), §5.7 (the two colophon readings and the floor's evidence), §5.11 case 18, §5.13 (R-18), §6, §7
- `missions/release-0.4.0/slices/02-render-engine/proof/02-qa.md` "The colophon clearance" — the measured table (0.2422in at 1.0, 0.2318in at 1.15, box bottom 0.2534in) and the ruling
- `plugins/vocabcard/skills/vocab-core/scripts/render_duplex.py` (`UNPRINTABLE_MARGIN_IN`, the colophon fill and measurement, `fit_report.json`, the pass gate)
- `tests/test_render_duplex.py` (the colophon and report cases this slice extends)
- Brother HL-5470DW printable area, <https://support.brother.com/g/b/faqend.aspx?c=gb&faqid=faq00000098_014&lang=en&prod=hl5470dw_us_eu_as>; HL-1650/1670N User's Guide, <https://download.brother.com/welcome/doc002121/usereng3.pdf>; the PPD `ImageableArea` defaults discussed at <https://superuser.com/questions/1026576/how-to-set-the-minimum-margin-in-cups-foomatic-driver>

## Intent visual

N/A — the evidence is a measurement table and the report, not a picture; the sheet's own look is unchanged by this slice.

## Status

- compiled

## Dependencies

- OPR.0.4.0.2
