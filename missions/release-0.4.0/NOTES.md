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

## Lore capture

- replans: <filled by the lead at mission close>
- stories: <STORY ids proposed by the scribe, or none>
