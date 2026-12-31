---
id: OPR.0.4.0.3
slice: 03-capacity-and-split-rule
mission: release-0.4.0
status: active
stage: wip
verified: "2026-12-31 against scaffold (hyper_scope slice create)"
created: "2026-12-31"
intent: "Measure the real per-band definition and example character capacity into a six-row evidence table, apply a split rule with per-field floors and a shared budget so a degenerate pairing is impossible, and report the rule cost over the real 73,204-sense index including the senses no budget can carry."
depends_on: [OPR.0.4.0.2]
hacf_schema: 1
hacf_type: MiniPRD
hacf_status: compiled
node_id: duplex_renderer
parent: vocabcard
hacf_touches: [plugins/vocabcard/skills/vocab-core/scripts/render_duplex.py, plugins/vocabcard/skills/vocab-core/data/capacity.json, tests/test_render_duplex.py]
hacf_oracle: [[uv, run, pytest, tests/test_render_duplex.py, "-k", "split or capacity"]]
lore_refs: []
hacf_legacy_source: null
hacf_legacy_order: null
---

# MiniPRD: v0.4.0 capacity evidence and split rule — measure each band, apply a budget with floors, and measure the rule's cost on the real index

## Intent

Measure the real definition and example character capacity of each band's layout by rendering and overflow detection, record the six-row evidence, apply a split rule with per-field floors and a shared budget so a degenerate pairing is impossible, and report the rule's consequence over the real 73,204-sense index — including the senses the product cannot carry at any budget — before its constants are treated as settled.

## Covers

US10

## 1. The Confidence Mandate

**Score: 9/10.** The measurement mechanism is the renderer's own, proven in slice `02` (top-aligned overflow at page geometry), and the six band/layout pairs are fixed by the handoff. The 9, not 10, is deliberate: the rule's constants and its cost are not knowable until the proof renders the table and applies the candidate rule to the real index, so this slice's plan commits to the *measurement*, not to a number. The four consequence figures (a)–(d) are the deliverable that makes the constants judgeable; if the lead rejects them, the constants are revised by a replan, not papered over.

## Mini-requirements

1. **The six-row capacity table (US10, §5.7).** `data/capacity.json` holds one row for each band/layout pair — `k-2` 2x2 `extra-large`, `3-5` 2x3 `large`, `6-8` 2x4 `standard`, `9-12` 2x4 `standard`, `college` 2x5 `compact-medium`, `gre` 2x6 `compact` — with `band`, `grid`, `type_scale`, `definition_pt`, `example_pt`, `definition_capacity_chars`, `example_capacity_chars`, `browser`, `browser_version` and the four font digests. Every capacity is **measured**, not assumed: the proof fills a cell with text at that band's definition (or example) size, increases the length, and detects the first overflow with the renderer's own measurement. `definition_capacity_chars` and `example_capacity_chars` are each measured with **that field alone** in the cell.
2. **The table is evidence, not a ratio.** `data/capacity.json` carries a `note` stating that both fields were measured in isolation, that no definition/example combination was measured, and that no ratio between them is endorsed. Neither the file nor `fit_report.json` may present the two numbers as a split.
3. **The split rule (US10, §5.7).** The fit gate applies two tests per card and records them in `fit_report.json` as `split`: per-field **floors** (`definition_words`, `example_words`: a minimum word count for each field) and a **shared budget** (`definition_chars + example_chars ≤ budget_chars`). A card below a floor or above the budget is refused with `split_violations` naming the field and the rule (`definition_floor`, `example_floor`, or `shared_budget`), and `pass` is false. The rule applies **no per-field maximum**.
4. **The constants are a stated choice.** The floors and the budget are conservative constants chosen against the measured table and recorded in `split.floors` and `split.budget_chars`; the renderer does not derive them from `capacity.json` at run time. A three-word definition beside a two-hundred-character example is refused both ways: the definition fails `definition_floor`, and the pair exceeds `shared_budget`.
5. **The fixed per-field cap is withheld (OR-1, §6).** No cap is added to `deck.schema.json`, none to `lint.py`, and the renderer applies no per-field maximum. The slice states in one sentence that a fixed per-field cap and a shared budget with floors are different shapes and that the fixed-cap question waits for the owner.
6. **The rule's consequence is measured on the real index (owner + advisor direction).** The proof reads `.cache/index.sqlite` **read-only** and applies the candidate rule, at each band, to every one of the **73,204 senses** (definition plus the sense's example where present; a sense with no example is recorded separately because the example floor cannot apply). It reports, as numbers:
   - **(a)** how many cards change versus no rule at all (the overflow-only gate), over all 73,204 senses, per band and in total;
   - **(b)** how many are refused outright by the rule at each band;
   - **(c)** the definition-length and example-length distributions before and after the rule (histograms or percentiles, per band);
   - **(d)** most important — how many senses **cannot fit at full budget under the most favourable split**: rendered together in the band's own layout with the rule's floors and budget removed, these overflow the cell, so no budget can carry them. This is the product's physical floor, independent of the rule's constants.
   The gap between (b) and (d) is the rule's cost as a design choice; a rule refusing 30% when (d) is 2% is a product problem the numbers expose. The proof reports the four figures and the lead judges them before the constants are treated as settled.
7. **The measurement is batched and read-only.** The table and the consequence run batch many cards per page through the renderer rather than one browser round-trip per sense; the index is opened read-only and nothing from it is committed. The run records its browser build and font digests like every other measurement (R-09).
8. `tests/test_render_duplex.py` gains case 16 (the split rule) and case 17 (the table parses to six rows and its header states the isolation), both inline and fast; the table and consequence measurements are proof runs, not unit tests.
9. No other product file changes; no dependency is added.

## 3. Implementation Plan (Task List)

- [ ] Write the capacity measurement routine (render one field at increasing length in a band's cell, detect the first overflow) and generate `data/capacity.json` for the six rows, with the isolation note.
- [ ] Implement the split rule in the fit gate: floors, shared budget, `split_violations`, and the `split` block in the report; set `applied: true`.
- [ ] Choose the floors and budget conservatively from the table and record them.
- [ ] Add case 16 (three-word definition + 200-char example refused; a balanced pair passes; no per-field maximum) and case 17 (six rows; isolation note).
- [ ] Write the consequence proof: apply the candidate rule to the real index read-only and compute (a)–(d) per band; paste the figures.
- [ ] Run `uv run pytest tests/test_render_duplex.py -k "split or capacity"` and paste the output.
- [ ] State in the proof that the fixed per-field cap is withheld and appears in neither the schema nor the linter.

## 4. The Negative Space (Constraints)

- **DO NOT** derive the floors or the budget from `capacity.json` at run time; the table is evidence, the rule is a choice.
- **DO NOT** add a per-field maximum to the renderer, the schema or the linter (OR-1).
- **DO NOT** present the capacity table's two numbers as a measured definition/example ratio; the note says each field was measured alone.
- **DO NOT** count a sense with no example as a rule refusal for the example floor without saying so; record it in its own bucket.
- **DO NOT** write the index, a capacity sample or any index text into the repository; the consequence run is read-only and its numbers are the only committed output.
- **DO NOT** use an assumed capacity. A row is committed only after a render measured it in the pinned browser.
- **DO NOT** let the table or the rule shrink type, re-flow the grid or drop a card.

## Proof contract

- [ ] `data/capacity.json` parses to exactly six band rows, each with an integer `definition_capacity_chars` and `example_capacity_chars`, the browser build and the four font digests; its `note` states both fields were measured in isolation and no ratio is endorsed — file pasted.
- [ ] `uv run pytest tests/test_render_duplex.py -k "split or capacity"` exits 0, cases 16 and 17 named in the output.
- [ ] A three-word definition beside a two-hundred-character example is refused with `definition_floor` and `shared_budget` in `split_violations`; a balanced pair passes; a per-field maximum is absent from the report and from the source (a structural check) — pasted.
- [ ] The consequence run over all 73,204 senses, per band and in total, pastes (a) cards changed versus no rule, (b) refusals at each band, (c) the definition and example length distributions before and after, and (d) senses that cannot fit at full budget under the most favourable split — with the read-only command and the browser build shown.
- [ ] The gap between (b) and (d) is stated in one sentence with the numbers, so the rule's cost is visible as a choice over the physical floor.
- [ ] The slice states that a fixed per-field cap is a different shape withheld pending the owner, and a structural check shows no cap was added to `deck.schema.json` or `lint.py` — pasted.

## Source material

- `missions/release-0.4.0/SPEC.md` §5.7, §5.6, §5.13 (OR-1), §6, US10
- `plugins/vocabcard/skills/vocab-core/scripts/render_duplex.py` (the measurement, from slice `02`)
- `plugins/vocabcard/skills/vocab-core/schemas/deck.schema.json`, `scripts/lint.py` (unchanged; the cap is absent)
- `.cache/index.sqlite` (read-only; 73,204 senses) and `DATA_ATTRIBUTION.md` (the font digests)
- `spec/active/RedTeam_Report_v0.4.0.md` R-08 (the measurement state) and the owner/advisor direction of 2026-12-31

## Intent visual

N/A — the evidence is a table and four counts, not a picture.

## Status

- compiled

## Dependencies

- OPR.0.4.0.2
