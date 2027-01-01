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

## Lore capture

- replans: <filled by the lead at mission close>
- stories: <STORY ids proposed by the scribe, or none>
