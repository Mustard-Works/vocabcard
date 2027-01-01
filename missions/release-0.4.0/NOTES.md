---
mission: OPR.0.4.0
name: release-0.4.0
created: "2026-12-31"
---

# Notes - release-0.4.0

Context and observations that help the mission but do not change its `SPEC.md` contract or its
`PROGRESS.md` acceptance checklist belong here. `hyper_lore.py note --mission <dir>` appends them.

## Notes

- 2026-12-31 - mission scaffolded.
- 2027-01-01 [field-note] (agent:hyper-execute, slice OPR.0.4.0.1) The dark palette is not in §5.5: it names color and mono only, so theme-dark's five tokens were chosen in this build (paper #121212, ink #ece6da, muted #a79e90, cut #4a443b, accent #7fc7ae) and are screen-only per R-03. anchors: none
- 2027-01-01 [field-note] (agent:hyper-execute, slice OPR.0.4.0.1) The four @font-face blocks live in card_sheet.html rather than styles.css because each src is built from the renderer-time $font_base; styles.css stays a static file the renderer can inline. anchors: none
- 2027-01-01 [field-note] (agent:hyper-execute, slice OPR.0.4.0.1) Measured worst-case colophon: with a 45-character title the reserved left zone is 315px and the credit zone 447px; the credit set wraps to two 6pt lines only when --colophon-lh tightens to 1.0, leaving 24.33px (0.253in) above the page edge — the 0.25in unprintable margin is the binding constraint on the band, not its 0.44in height. anchors: none
- 2027-01-01 [field-note] (agent:hyper-execute, slice OPR.0.4.0.1) A .cut-h/.cut-band 1px border sits wholly above its anchor line: with bottom: var(--band-h) the band rule occupies y 1012.77–1013.76px on Letter, so a geometry assertion should compare the border box bottom with the 0.44in boundary, and the band-top stroke scan must tolerate 1px above it. anchors: none
- 2027-01-01 [field-note] (agent:hyper-execute, slice OPR.0.4.0.1) tests/test_render_duplex.py is registered under render_templates (this slice's hacf_touches) although mission §5.12 assigns it to duplex_renderer; slice 02's ensure-node --from-spec will skip the shared path with a warning rather than take it. anchors: none
- 2027-01-01 [field-note] (agent:hyper-execute, slice OPR.0.4.0.2) card_sheet.html's header comment lists its placeholders with a $ sigil, so filling the raw fragment expands $cells and $font_base inside that comment: the written document carried every page's cell markup twice (8 front cells for a 2x2, 16 data-card attributes for 4 cards). The renderer now strips the fragment's <!-- ... --> blocks before substitution; the templates stay untouched. anchors: none
- 2027-01-01 [field-note] (agent:hyper-execute, slice OPR.0.4.0.2) A Chromium page box is quantised to 1/300in whatever unit the @page size is written in: 210x297mm (and 595.28pt, and 8.2677in) all come out 594.95996x841.91998pt, while Letter and px/pt sizes are exact. Case 14 therefore asserts the A4 box to 0.5pt and prints the observed value; the A4 cell still measures 105.00 x 142.91mm, so the sheet is the paper the deck asked for - the page box is 0.11mm short of nominal. anchors: none
- 2027-01-01 [field-note] (agent:hyper-execute, slice OPR.0.4.0.2) The 6pt colophon needs --colophon-lh 1.0, not the stylesheet default 1.15: slice 01 measured the worst-case credit pair clearing the 0.25in unprintable margin by 24.33px at 1.0, and at 1.15 the two lines still fit the 0.44in band (so colophon_overflow_px is 0) but sit only 0.228in above the page edge. The renderer pins the token in its own document skeleton, which is a renderer decision and leaves styles.css as slice 01 built it. anchors: none
- 2027-01-01 [field-note] (agent:hyper-execute, slice OPR.0.4.0.2) Two renders of the same deck on this machine wrote byte-identical PDFs (0 differing bytes of a 85047-byte file) and identical fit_report.json bytes, since the report is timestamp-free and the browser path, build and four font digests are pinned. R-09 still says byte-identity is not claimed; the observation is evidence, not a promise. anchors: none
- 2027-01-01 [field-note] (agent:hyper-execute, slice OPR.0.4.0.2) R-15's browser gate is checked inside each test body rather than in a pytest fixture: a fixture refusal is reported as a setup ERROR, while the body check makes each browser-backed case FAIL, which is what the contract says. The structural no-install test parses the renderer with ast and asserts its single subprocess call is chromium --version. anchors: none
- 2027-01-01 [field-note] (agent:hyper-execute, slice OPR.0.4.0.5) R-18 clearance: a luma threshold of 8 (0-255, against the computed paper colour) reproduces the OPR.0.4.0.2 audit's |delta-RGB| sum > 24 edge exactly at the worst case — 0.2422in, 23.250px above the Letter page edge, build 1223 — so the ink reading and the audit's measurement agree. anchors: none
- 2027-01-01 [field-note] (agent:hyper-execute, slice OPR.0.4.0.5) R-18 matrix: all six bands read the same clearance for a given page size (0.2422in Letter, 0.2526in A4) — the colophon is 6pt in every scale, so page size is the only variable; A4 reads higher (safer) because its narrower credit zone wraps the last line with no descender sitting on the lowest row. The worst cell is any Letter band. anchors: none
- 2027-01-01 [field-note] (agent:hyper-execute, slice OPR.0.4.0.5) R-18 independence is real and reachable: a verbatim long licence wraps the credit zone to three 6pt lines that still fit the 0.44in band (colophon_overflow_px 0) while the lowest ink sits at 0.1615in, so pass goes false and exit 1 on clearance alone. anchors: none
- 2027-01-01 [field-note] (agent:hyper-execute, slice OPR.0.4.0.5) R-18 box vs ink, measured together on k-2 Letter: element box bottom 0.2534in, last line box bottom 0.2430in, lowest painted ink 0.2422in — the ink sits 0.0011in below the line box and 0.0112in below the box the slice-01 test asserts. anchors: none
- 2027-01-01 [field-note] (agent:hyper-execute, slice OPR.0.4.0.3) R-16 is measured on k-2 Letter: the definition alone carries 398 chars and the example alone 728, but rendered together a 1-char definition carries 643 and from 369 chars of definition not even a one-character example fits — the 0.13in def-gap plus one line overflows. The two maxima summed (1,126) overstate the pair by 75%, so anything that adds them is wrong. anchors: OPR.0.4.0.3, R-16, capacity.json
- 2027-01-01 [field-note] (agent:hyper-execute, slice OPR.0.4.0.3) bands 6-8 and 9-12 are the same layout (2x4 standard) on the same page and measure identically to the character (351 / 639, same 11 sampled points); they stay two rows because the mission names two band/layout pairs, and the duplicate is a fact about the table, not a copy error. anchors: OPR.0.4.0.3, capacity.json
- 2027-01-01 [field-note] (agent:hyper-execute, slice OPR.0.4.0.3) the candidate rule shape A (floors 3/4 words, 240-char shared budget) refuses 962 of 73,204 senses (1.31%) at every band, because its text tests never read the layout, while the physical floor is 34-41 senses (0.05-0.06%); at k-2 the rule costs 28x what cannot fit, so the constants are a design choice, not a fit requirement. anchors: OPR.0.4.0.3, US10, R-16
- 2027-01-01 [field-note] (agent:hyper-execute, slice OPR.0.4.0.3) example_chars 0 in the pairs curve means the example is absent, not empty: even a 1-char example overflows there because the empty .ex plus the def-gap is over the cell. Measuring the isolated definition maximum with the sibling element present would have shortened every top point; it is measured with the sibling absent, as the contract words it. anchors: OPR.0.4.0.3, capacity.json, R-16
- 2027-01-01 [field-note] (agent:hyper-execute, slice OPR.0.4.0.4) Grid prose direction is fixed by the artifacts, not a chat line: mission SPEC §5.3, R-07, ADR-0046, the handoff ("cols x rows"), render_duplex.parse_grid ((columns, rows), columns=2) and styles.css (repeat(var(--cols))) all make C-columns-by-R-rows the truth, so deck.schema.json follows the renderer. A mid-turn note that called the renderer the inversion contradicts every one of those and would, if followed, need the renderer changed — a replan, not prose. anchors: none
- 2027-01-01 [field-note] (agent:hyper-resolve, slice OPR.0.4.0.6) Grid direction is settled in numbers, not letters: slice 04 followed R-07's "C columns × R rows" token faithfully and still read 2x6 as 6 columns by 2 rows, so slice 06 requires both deck.schema.json strings to read "a 2xN value means 2 columns by N rows" (capacity N x 2) and pins that order in the schema suite and against parse_grid. Slice 04 stays audited and untouched; R-19 supersedes its prescription. anchors: none
- 2027-01-01 [field-note] (agent:hyper-execute, slice OPR.0.4.0.6) The two direction pins are deliberately literal: the schema pin asserts the verbatim clause "a 2xN value means 2 columns by N rows" in both strings and "N x 2", and the renderer pin derives the expected order from parse_grid ((2, N)) and asserts the prose carries it, so editing the prose alone or the parser alone fails one suite. The literal clause also means a future grid family whose first number is not 2 fails by design - the enum is 2xN only. After the sweep, the sole remaining rows-first line in the repo is slice 04 mission slice row OPR.0.4.0.4, generated from its audited frontmatter and left verbatim under R-19. anchors: none

## At close: what is built, what is held

**The text-budget rule is not built.** Slice `03`'s rule half (items 3–5) is gated on the owner's
open decision `qitem-20261231235447-9dd3070328573fd5` — shared budget with floors (recommended),
fixed split, or separate caps. No floor, shared budget or per-field maximum exists in the product,
and the gated rule case was not written. The renderer enforces the **fit gate** only: a card that
overflows its cell fails the run. Anything that describes v0.4.0 as enforcing a text budget is wrong.

**The owner's question is a purpose question, not a constant.** The choice decides whether the rule
exists to prevent clipping or to impose a house style. The measured numbers put the two purposes far
apart: the candidate shape (floors 3/4 words, a 240-character shared budget) refuses **962 of 73,204
senses (1.31%)** at every band, while only **34–41 senses (0.05–0.06%, roughly 37)** cannot fit at
all. At `k-2` the rule costs 28× what cannot fit. That gap is the question the owner is answering.

**The candidate's flat 962 is by construction, not measurement.** None of its three tests reads the
band — the definition floor counts definition words, the example floor counts example words, the
shared budget compares `definition_chars + example_chars` — so its per-band refusal count is the same
number repeated six times. It is reported as one number, never as six findings, and it is not a
capacity figure.

**The definition length is OPEN; the example's 4–18-token window is SETTLED.** The window comes from
v0.3.0 §5.3 and test case 11. The definition has no chosen length; the measured distributions
(median 10 words, p95 19 words / 104 characters over 73,204 senses) are evidence, not a decision. A
fixed per-field cap is a different shape, withheld: the schema and the linter carry no cap.

**Two record corrections this version owes.**

- The grid prose was corrected only on the **second** attempt. `98c34bd` swapped one inversion for
  another — it kept the letter token "RxC", which binds R to the first number, so `2x6` still read
  rows-first while `print.grid` read columns-first — and the audit (`01c0966`) caught it. The R-19
  replan (`b986672`) stated the rule in numbers, "a `2xN` value means 2 columns by N rows", and the
  fix (`7c392e0`) passed audit at `5071d06`.
- The `friend` card figure is **513 characters / 95 words**. The mockup's overlong definition is 95
  words at 20pt in a 4.25 x 5.28in cell; the 95-word reading is part of the figure wherever it
  appears, not a detail behind the character count.

## Lore capture

- replans: 2
- stories: STORY-0011, STORY-0012
