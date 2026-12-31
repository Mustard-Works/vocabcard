---
id: OPR.0.4.0.4
slice: 04-schema-grid-prose
mission: release-0.4.0
status: active
stage: wip
verified: "2026-12-31 against scaffold (hyper_scope slice create)"
created: "2026-12-31"
intent: "Correct the two deck.schema.json print.grid description strings so the contract of record says a RxC grid is C columns by R rows, matching the handoff and the renderer, with no field, enum or invariant change."
depends_on: []
hacf_schema: 1
hacf_type: MiniPRD
hacf_status: compiled
node_id: deck_schema
parent: vocabcard
hacf_touches: [plugins/vocabcard/skills/vocab-core/schemas/deck.schema.json]
hacf_oracle: [[uv, run, pytest, tests/test_schema.py]]
lore_refs: []
hacf_legacy_source: null
hacf_legacy_order: null
---

# MiniPRD: v0.4.0 schema grid prose — say columns-by-rows where the renderer builds columns-by-rows

## Intent

Correct the two `print.grid` description strings in `deck.schema.json` so the contract of record says a `RxC` grid is C columns by R rows, matching the handoff and the renderer, with no field, enum or invariant change.

## Covers

none: this slice corrects a contract-of-record description; it delivers no user story of its own, and every story it protects is delivered by slices `01`–`03`.

## 1. The Confidence Mandate

**Score: 10/10.** The defect is measured (red-team R-07): the schema says "R rows by C columns" and the renderer builds "2 columns by N rows", and the capacity arithmetic is identical either way, so no invariant moves. The correction is prose in two `description` strings; the compatibility policy at `schema:4` is untouched, and the existing schema suite proves no field or enum changed.

## Mini-requirements

1. The schema's top-level `description` currently says "an RxC value means **R rows by C columns** of card slots (2x6 = 12 slots)". Reword the grid clause to "an RxC value means **C columns by R rows** of card slots (2x6 = 12 slots)".
2. The `print.grid` property's `description` currently says "Physical card grid on the page: RxC rows by columns, so capacity is R x C slots." Reword to "Physical card grid on the page: RxC columns by rows, so capacity is C x R slots."
3. **Nothing else changes.** No field, no enum value, no `required` entry, no `additionalProperties`, no invariant, no `$id`, no `$schema`, and no compatibility policy. The `cards_per_page` description's "rows x columns" parenthetical is capacity-symmetric (`2x6` = 12 either way) and is left as written so the change is exactly the two directional strings R-07 names.
4. `validate.py`'s `cards_per_page_within_grid_capacity` invariant is unaffected and still passes for all five grids and both page sizes; the schema suite is the gate.
5. No other file changes.

## 3. Implementation Plan (Task List)

- [ ] Reword the top-level `description` grid clause to "C columns by R rows".
- [ ] Reword the `print.grid` description to "RxC columns by rows, so capacity is C x R slots".
- [ ] Confirm the JSON parses and the diff touches only the two strings.
- [ ] Run `uv run pytest tests/test_schema.py` and paste the output.
- [ ] Paste the before/after strings and the schema's capacity invariant still passing.

## 4. The Negative Space (Constraints)

- **DO NOT** add, remove or rename a field, enum value, `required` entry, `additionalProperties` key or invariant.
- **DO NOT** touch the schema's compatibility policy sentence.
- **DO NOT** change a `.json` value the validator reads; only the two `description` strings change.
- **DO NOT** change `validate.py`, `lint.py` or any other product file.
- **DO NOT** restate the grid as rows-by-columns anywhere else in the schema to "balance" the correction; the two strings are the whole change.

## Proof contract

- [ ] The two `description` strings read "C columns by R rows" and "RxC columns by rows, so capacity is C x R slots"; both before and after pasted.
- [ ] `git diff -- plugins/vocabcard/skills/vocab-core/schemas/deck.schema.json` shows only those two string changes and no other key — pasted.
- [ ] `uv run pytest tests/test_schema.py` exits 0, including the five-grid acceptance and the capacity invariant — output pasted.
- [ ] The JSON parses (`python3 -m json.tool`) and the schema's `$id`, `required`, enums and invariants are unchanged — pasted.

## Source material

- `missions/release-0.4.0/SPEC.md` §5.3, §5.13 (R-07), §6
- `plugins/vocabcard/skills/vocab-core/schemas/deck.schema.json` (`description`, `print.grid.description`, `cards_per_page`)
- `docs/handoff/v0.4.0.md` "Supported grids (cols x rows)"
- `spec/active/RedTeam_Report_v0.4.0.md` R-07

## Intent visual

N/A — non-visual slice.

## Status

- compiled

## Dependencies

- (none)
