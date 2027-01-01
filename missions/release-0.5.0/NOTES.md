---
mission: OPR.0.5.0
name: release-0.5.0
created: "2027-01-01"
---

# Notes - release-0.5.0

Context and observations that help the mission but do not change its `SPEC.md` contract or its
`PROGRESS.md` acceptance checklist belong here. `hyper_lore.py note --mission <dir>` appends them.

## Notes

- 2027-01-01 - mission scaffolded.
- 2027-01-01 [field-note] (agent:hyper-execute, slice OPR.0.5.0.1) render_duplex.py exit 1 has five causes but only four of them print a stderr line: a fit failure (pass: false) writes fit_report.json and returns 1 at :1011 in silence, so vocab-render must classify it by the artefact and never by a line. anchors: none
- 2027-01-01 [field-note] (agent:hyper-execute, slice OPR.0.5.0.1) The mission calls it the nine-row mapping (R-11) but §5.6 prints eleven rows — three card-text fields, seven sourcing fields and one pinned pair; nine is the provenance block, not the table, so the reference transcribes all eleven verbatim and keeps the mission name. anchors: none
- 2027-01-01 [field-note] (agent:hyper-execute, slice OPR.0.5.0.2) vocab-new: data/capacity.json has no row for the custom band, so the intake asks for grid and type_scale and requires an answer there rather than inventing a band default; every other band takes its row. anchors: none

## Lore capture

- replans: <filled by the lead at mission close>
- stories: <STORY ids proposed by the scribe, or none>
