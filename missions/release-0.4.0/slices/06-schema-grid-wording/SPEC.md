---
id: OPR.0.4.0.6
slice: 06-schema-grid-wording
mission: release-0.4.0
status: active
stage: wip
verified: "2027-01-01 against scaffold (hyper_scope slice create)"
created: "2027-01-01"
intent: "Correct the two deck.schema.json print.grid description strings so both state the reading in numbers \u2014 a 2xN value means 2 columns by N rows, capacity N x 2 \u2014 matching the renderer on all five grids, and pin the direction with a test in each suite, with no field, enum or invariant change."
depends_on: [OPR.0.4.0.4]
hacf_schema: 1
hacf_type: MiniPRD
hacf_status: executed
node_id: deck_schema
parent: vocabcard
hacf_touches: [plugins/vocabcard/skills/vocab-core/schemas/deck.schema.json, tests/test_schema.py, tests/test_render_duplex.py]
hacf_oracle: [[uv, run, pytest, tests/test_schema.py], [uv, run, pytest, tests/test_render_duplex.py, "-k", grid_direction]]
lore_refs: []
hacf_legacy_source: null
hacf_legacy_order: null
---

# MiniPRD: v0.4.0 schema grid wording — state the numbers, so both strings say columns-by-rows

## Intent

Correct the two `deck.schema.json` print.grid description strings so both state the reading in numbers — "a `2xN` value means 2 columns by N rows", capacity `N x 2` — matching the renderer on all five grids, and pin the direction with a test so a later prose edit cannot flip it back, with no field, enum or invariant change.

## Covers

none: this slice corrects a contract-of-record description that slices `01`–`03` deliver against; it delivers no user story of its own, and every story it protects is already covered by `01`–`03`.

## 1. The Confidence Mandate

**Score: 10/10.** The defect is measured rather than argued. The `OPR.0.4.0.4` audit rendered the shipping sheet on all ten layouts (five grids x Letter/A4) and found the renderer builds **2 columns by N rows** every time: `parse_grid` returns `(columns, rows)` with `columns` fixed at 2, `styles.css` sets `--cols: 2`, the cell is half the page wide (4.25in Letter, 4.13in A4), and cards 1–4 fill the first two rows row-major. Slice `04`, following the wording R-07 prescribed, then swapped one inversion for another: its top-level string keeps the letter token `RxC`, which binds R to the first number, so `2x6` still reads "6 columns by 2 rows" — while its `print.grid` string, read positionally, reads columns-first. The schema now carries two directional strings that disagree with each other.

The correction is wording plus a pin. No field, enum value, `required` entry, `additionalProperties` key, invariant, `$id`, `$schema` or compatibility-policy sentence moves; the capacity arithmetic (`2x6` = 12 slots) is identical under either reading, so no invariant is at stake. No open question, no owner decision, no browser needed for the pin.

## Mini-requirements

1. **The top-level `description`'s grid clause.** It currently reads: "grid is the physical capacity of the printed page - an RxC value means C columns by R rows of card slots (2x6 = 12 slots) - and cards_per_page is the requested placement count, so cards_per_page must be less than or equal to R x C." Reword it to: "grid is the physical capacity of the printed page - a 2xN value means 2 columns by N rows of card slots (2x6 = 12 slots; the first number is the column count, the second the row count) - and cards_per_page is the requested placement count, so cards_per_page must be less than or equal to N x 2."
2. **`print.grid`'s `description`.** It currently reads: "Physical card grid on the page: RxC columns by rows, so capacity is C x R slots." Reword it to: "Physical card grid on the page: a 2xN value means 2 columns by N rows (the first number is the column count, the second the row count), so capacity is N x 2 slots."
3. **The two strings agree, in the same order and the same numbers.** After the edit both carry the verbatim clause "a 2xN value means 2 columns by N rows", both name the capacity as `N x 2`, and neither uses a letter to stand for an axis. The rule is future-proof without letters: the first number is the column count, the second the row count, so a value with a different first number would still read correctly.
4. **A pin in the schema suite.** Add `tests/test_schema.py::test_grid_direction_prose_is_columns_first`: read the schema from `SCHEMA_PATH`; assert both `description` strings contain the clause "a 2xN value means 2 columns by N rows"; assert both contain "N x 2"; assert neither contains "RxC", "R rows by C columns", "C columns by R rows" or "rows by columns"; and assert every member of the grid enum (`2x2` … `2x6`) has 2 as its first number, so the clause is true of the whole enum. This is the test that would have failed on slice `04`'s build, because the two strings disagreed with each other.
5. **A pin in the renderer suite.** Add `tests/test_render_duplex.py::test_grid_direction_prose_matches_parse_grid`: for each of the five enum grids, assert `renderer.parse_grid(value) == (2, N)` where `N` is the token's second number, and assert the schema's two strings state that same order in numbers — so a later edit to either artifact alone fails. It imports the renderer by path and calls the pure `parse_grid`; it must launch no browser and must not sit inside the browser-gated fixture's cases, so it runs under `-k grid_direction` with no cached Chromium.
6. **Nothing else changes.** No field, no enum value, no `required` entry, no `additionalProperties` key, no invariant, no `$id`, no `$schema`, no compatibility-policy sentence, no `print.cards_per_page` description, and no other product file. The `cards_per_page` description's "(rows x columns)" parenthetical and the top-level invariant (2)'s "rows x columns of print.grid" are **capacity products**, symmetric under either reading and carrying no direction, and are left exactly as written — the change is the two directional strings and the two tests.

## 3. Implementation Plan (Task List)

- [x] Reword the top-level `description`'s grid clause to the numeric rule (item 1).
- [x] Reword `print.grid.description` to the same rule in the same order (item 2).
- [x] Confirm the JSON parses (`python3 -m json.tool`) and the diff touches only the two strings.
- [x] Add the schema-suite pin and run `uv run pytest tests/test_schema.py -q` (item 4).
- [x] Add the renderer-suite pin and run `uv run pytest tests/test_render_duplex.py -k grid_direction -q` (item 5).
- [x] Run `uv run pytest -q` and paste the full-suite result.
- [x] Paste both strings before and after, the whole `git diff`, and the structural comparison that shows `$id`, `required`, the grid enum and the four named invariants are byte-identical.

## 4. The Negative Space (Constraints)

- **DO NOT** reintroduce a letter token that stands for an axis — no "RxC", no "R rows by C columns", no "C columns by R rows". The rule is stated in numbers, because the letter token is exactly what produced two mutually contradictory strings.
- **DO NOT** "balance" the correction by adding a rows-first sentence anywhere in the schema; a second reading is the defect, not a hedge.
- **DO NOT** change any key the validator reads, the compatibility policy, the grid enum, the four named invariants, or the `print.cards_per_page` description.
- **DO NOT** change renderer behaviour, `parse_grid`'s return contract, `validate.py`, `lint.py`, the templates, the stylesheet or the fonts.
- **DO NOT** edit slice `04`'s `SPEC.md` or `PROOF.md`, or its mission slice row: they are the audited record of what was prescribed and what was built, and R-19 supersedes the prescription. This slice carries the correction.
- **DO NOT** promote any novel output; there is none here.

## Proof contract

- [x] Both strings read exactly — top-level: "… grid is the physical capacity of the printed page - a 2xN value means 2 columns by N rows of card slots (2x6 = 12 slots; the first number is the column count, the second the row count) - and cards_per_page is the requested placement count, so cards_per_page must be less than or equal to N x 2. …"; `print.grid`: "Physical card grid on the page: a 2xN value means 2 columns by N rows (the first number is the column count, the second the row count), so capacity is N x 2 slots." — before and after pasted.
- [x] `git diff -- plugins/vocabcard/skills/vocab-core/schemas/deck.schema.json` shows only those two string changes — pasted.
- [x] `uv run pytest tests/test_schema.py -q` exits 0 and includes the new prose pin — output pasted.
- [x] `uv run pytest tests/test_render_duplex.py -k grid_direction -q` exits 0 with no browser launched — output pasted.
- [x] `uv run pytest -q` exits 0 — output pasted.
- [x] The JSON parses and a structural comparison of the two revisions (parse both, replace only the two descriptions, compare) reports everything else deep-equal, including `$id`, `required`, the grid enum and the four invariants — pasted.
- [x] The two pins are shown to fail if the direction is flipped: the schema pin run against a copy of the schema with the old rows-first wording, and the renderer pin against a copy with `C columns by R rows` — the failing assertion pasted for each. (Do not leave a mutated schema in the tree.)

## Source material

- `missions/release-0.4.0/SPEC.md` §5.2, §5.3, §5.12 step 6, §5.13 (R-07, R-19)
- `missions/release-0.4.0/slices/04-schema-grid-prose/proof/04-qa.md` — the ten-layout measurement, the two strings, and the finding that they now disagree
- `plugins/vocabcard/skills/vocab-core/schemas/deck.schema.json` (`description`, `print.grid.description`, `print.cards_per_page`)
- `plugins/vocabcard/skills/vocab-core/scripts/render_duplex.py` (`parse_grid`, `(columns, rows)`, columns fixed at 2)
- `docs/handoff/v0.4.0.md` "Supported grids (cols x rows)"

## Intent visual

N/A — non-visual slice.

## Status

- compiled

## Dependencies

- `OPR.0.4.0.4` — this slice corrects the wording that slice's SPEC prescribed; it depends on that audited record, not on further work.
