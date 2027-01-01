---
id: OPR.0.4.0.3
slice: 03-capacity-and-split-rule
mission: release-0.4.0
status: done
stage: wip
verified: "2026-12-31 against scaffold (hyper_scope slice create), replanned the same day against the owner's open split-shape row"
created: "2026-12-31"
intent: "Measure matched definition/example text pairs per band into a six-row evidence table whose paired curve shows what each layout can physically carry, state the floors and shared budget as the owner-gated rule choice cited beside that curve, and report the candidate rule's cost over the real 73,204-sense index."
depends_on: [OPR.0.4.0.2]
hacf_schema: 1
hacf_type: MiniPRD
hacf_status: audited
node_id: duplex_renderer
parent: vocabcard
hacf_touches: [plugins/vocabcard/skills/vocab-core/scripts/render_duplex.py, plugins/vocabcard/skills/vocab-core/data/capacity.json, tests/test_render_duplex.py]
hacf_oracle: [[uv, run, pytest, tests/test_render_duplex.py, "-k", "split or capacity"]]
lore_refs: []
hacf_legacy_source: null
hacf_legacy_order: null
---

# MiniPRD: v0.4.0 capacity evidence and split rule — measure matched pairs per band, keep the floors and budget a stated choice, and measure the rule's cost on the real index

## Intent

Measure matched definition/example character capacity pairs per band by rendering both fields together in the band's cell and detecting overflow, record the six-row evidence with the `k-2` paired curve in full and the other five bands sampled and named, state the floors and the shared budget as the owner-gated rule choice cited beside that curve — with the definition length OPEN and the example's 4–18-token window SETTLED — and report the candidate rule's consequence over the real 73,204-sense index, including the senses no budget can carry.

## Covers

US10

## 1. The Confidence Mandate

**Score: 9/10.** The measurement mechanism is the renderer's own, proven in slice `02` (top-aligned overflow at page geometry), and the six band/layout pairs are fixed by the handoff. The 9, not 10, is deliberate: the rule's constants and its cost are not knowable until the proof renders the paired curve and applies the candidate rule to the real index, so this slice's plan commits to the *measurement*, not to a number. The four consequence figures (a)–(d) are the deliverable that makes the constants judgeable; if the lead rejects them, the constants are revised by a replan, not papered over. **The slice has two halves.** The measurement half (items 1, 2, the evidence in item 4, and items 6–7) is unblocked. The rule half (items 3–5) is **gated** on the owner's open decision `qitem-20261231235447-9dd3070328573fd5` (*"Card text budget: shared with floors (recommended), fixed split, or separate caps?"*); the recommendation resembles option A, but a recommendation is not the decision.

## Mini-requirements

1. **The six-row paired capacity table (US10, §5.7).** `data/capacity.json` holds one row for each band/layout pair — `k-2` 2x2 `extra-large`, `3-5` 2x3 `large`, `6-8` 2x4 `standard`, `9-12` 2x4 `standard`, `college` 2x5 `compact-medium`, `gre` 2x6 `compact` — with `band`, `grid`, `type_scale`, `definition_pt`, `example_pt`, `pairs`, `curve`, `definition_capacity_chars`, `example_capacity_chars`, `browser`, `browser_version` and the four font digests. Every capacity is **measured**, not assumed, and the **primary measurement is a matched definition/example pair**, not a field in isolation: the proof fills one `.back-cell` with a definition and an example **together**, at that band's definition and example sizes and the `--def-gap` gap, and walks the pair outward until the cell overflows, recording how long the example can be as the definition grows. `pairs` is that paired curve: a list of `{definition_chars, example_chars}` points, where each `example_chars` is the longest example that does not overflow beside that definition. The curve runs from the **shortest usable definition** (a one-word definition) to the **longest** (that band's isolated `definition_capacity_chars`). The `k-2` row records the curve **in full**, at every integer definition length; the other five rows are **sampled**, each names the definition lengths it measured in `curve` (`"sampled: <the measured definition lengths>"`), and `curve` reads `"full"` only for `k-2`. The example capacity is **non-increasing** in the definition length at every row, and that monotonicity is what licenses eleven sampled points; each row therefore reports its **minimum paired total** — `definition_chars + example_chars` at the curve's worst point, the largest total the band guarantees at every definition length — as one explicit number, exact on `k-2`'s full curve and bracketed from the monotonicity of the sample at the other five. `definition_capacity_chars` and `example_capacity_chars` are kept **only as a secondary, isolated maximum** per row — each field rendered alone, the other absent — and the file labels them as a measurement of one field with the other missing, **not a budget**. The two fields are siblings in one flex column with a fixed height, a gap and `overflow: hidden`, at different type sizes and line-heights; what they share is **height**, and wrapping is not additive, so the isolated maxima must never be added.
2. **The measurement is evidence, not the rule.** `data/capacity.json` carries a `note` stating, in these terms: the `pairs` curve and the isolated maxima measure **what each layout can physically carry**; they **do not choose the constants**; the floors and the shared budget are a **stated choice**, cited beside the curve and approved by the owner, not derived from it; and no ratio between `definition_capacity_chars` and `example_capacity_chars` is endorsed. `fit_report.json` records the chosen `split.floors` and `split.budget_chars` and never presents a `capacity.json` number as the rule.
3. **The split rule with per-field floors and a shared budget — GATED (US10, §5.7).** **This item and items 4 and 5 are gated on the owner's open decision `qitem-20261231235447-9dd3070328573fd5`; do not build a rule shape before it is answered.** When the owner answers, the fit gate applies two tests per card and records them in `fit_report.json` as `split`: per-field **floors** (`definition_words`, `example_words`: a minimum word count for each field) and a **shared budget** (`definition_chars + example_chars ≤ budget_chars`). A card below a floor or above the budget is refused with `split_violations` naming the field and the rule (`definition_floor`, `example_floor`, or `shared_budget`), and `pass` is false. The rule applies **no per-field maximum**. This is the shape of the recommended option A; if the owner chooses a **fixed split** (B) or **separate caps** (C), this item is replanned before it is built, because B cannot express a short definition buying a longer example and C is the shape being withdrawn.
4. **The constants are a stated choice, and one field of the pair is open.** The floors and the budget are conservative constants chosen against the measured curve, recorded in `split.floors` and `split.budget_chars`, and cited **beside** the curve; the renderer does not derive them from `capacity.json` at run time. **The definition length is OPEN:** the build has no definition-length rule, it stays open until the owner answers the shape question, and this slice's existence does not settle it. **The example's 4–18-token window is SETTLED:** it is v0.3.0's window, it is in the spec (`missions/release-0.3.0/SPEC.md` §5.3) and tested (`tests/test_disambiguate.py`, case 11), and nothing in this slice reopens it. Both statements belong in the same paragraph, so a reader who finds the definition open does not reopen work that is done. A three-word definition beside a two-hundred-character example is refused both ways under A: the definition fails `definition_floor`, and the pair exceeds `shared_budget`. As **measurement evidence, not a decision and not the owner's instruction**, the definition field over the real 73,204-sense index measures: median **10 words**, p95 **19 words / 104 characters**, **96.3% ≤20 words**, **97.3% ≤120 characters**, with **92** senses carrying two glosses — run read-only against `.cache/index.sqlite` on 2026-12-31, reproduced by the replan of the same day, and cited with that provenance. These figures inform the choice; they do not set a constant.
5. **The fixed per-field cap is withheld (OR-1, §6) — gated with items 3–4.** For the recommended shape A, no cap is added to `deck.schema.json`, none to `lint.py`, and the renderer applies no per-field maximum. The slice states in one sentence that a fixed per-field cap and a shared budget with floors are different shapes, that the fixed-cap question waits for the owner, and that items 3–4 build no rule shape until `qitem-20261231235447-9dd3070328573fd5` is answered. If the owner chooses **separate caps** (C), that is a new decision and a schema/linter change, replanned before it is built — not a renderer tweak.
6. **The candidate rule's consequence is measured on the real index (owner + advisor direction).** The proof reads `.cache/index.sqlite` **read-only** and applies the **candidate** rule — the recommended shape A with provisional constants that the proof names — at each band, to every one of the **73,204 senses** (definition plus the sense's example where present; a sense with no example is recorded separately because the example floor cannot apply). It reports, as numbers:
   - **(a)** how many cards change versus no rule at all (the overflow-only gate), over all 73,204 senses, per band and in total;
   - **(b)** how many are refused outright by the rule at each band;
   - **(c)** the definition-length and example-length distributions before and after the rule (histograms or percentiles, per band);
   - **(d)** most important — how many senses **cannot fit at full budget under the most favourable split**: rendered together in the band's own layout with the rule's floors and budget removed, these overflow the cell, so no budget can carry them. This is the product's physical floor, independent of the rule's constants.
   The gap between (b) and (d) is the rule's cost as a design choice; a rule refusing 30% when (d) is 2% is a product problem the numbers expose. The report is evidence about a candidate, not the rule: the proof reports the four figures and the lead judges them before the constants are treated as settled. **The candidate's flat refusal count is by construction, and the slice says so in those terms:** none of the candidate's three tests reads the band — the definition floor counts definition words, the example floor counts example words, the shared budget compares `definition_chars + example_chars` — so its per-band refusal count is **flat at 962 of 73,204 senses by construction, not by measurement**, and its **240-character budget sits 2.7× under the measured 643** at `k-2`. A count no test can make vary with the layout is not a capacity figure: the candidate is an **editorial rule wearing a capacity table**, and the proof reports the flat column as one number repeated six times, not six findings.
7. **The measurement is batched and read-only.** The paired curve, the table and the consequence run batch many cards per page through the renderer rather than one browser round-trip per sense; the index is opened read-only and nothing from it is committed. The run records its browser build and font digests like every other measurement (R-09).
8. `tests/test_render_duplex.py` gains case 17 now (the paired table parses to six rows, `k-2` is `full`, the other five name their sampled points, the isolated maxima are labelled not a budget, and the `note` carries the evidence-not-rule terms), inline and fast. Case 16 (the split rule) is written only when items 3–5 are unblocked and built, and is **gated with them**. The table and consequence measurements are proof runs, not unit tests.
9. No other product file changes; no dependency is added.

## 3. Implementation Plan (Task List)

- [x] Write the paired capacity measurement routine (fill one `.back-cell` with a definition and an example together, extend the pair until the cell overflows, record the longest example at each definition length) and generate `data/capacity.json` for the six rows: the `k-2` curve in full, the other five sampled and named, the isolated maxima labelled not a budget, and the `note`.
- [ ] **(GATED on `qitem-20261231235447-9dd3070328573fd5`)** Implement the split rule in the fit gate: floors, shared budget, `split_violations`, and the `split` block in the report; set `applied: true`.
- [ ] **(GATED with the rule)** Choose the floors and budget conservatively from the curve and record them.
- [x] Add case 17 now (six rows; `k-2` full and five sampled; isolated maxima labelled not a budget; the note's terms). Add case 16 (three-word definition + 200-char example refused; a balanced pair passes; no per-field maximum) **with the rule**, not before it. *(case 17 done; the case-16 half is gated with items 3–5 and is not built)*
- [x] Write the consequence proof: apply the candidate shape-A rule with named provisional constants to the real index read-only and compute (a)–(d) per band; paste the figures. This is measurement about a candidate, not the rule.
- [x] Run `uv run pytest tests/test_render_duplex.py -k "split or capacity"` and paste the output; case 16 appears only when the rule is unblocked.
- [x] State in the proof that the fixed per-field cap is withheld, that the definition length is OPEN while the example's 4–18-token window is SETTLED, and that items 3–5 remain gated on the owner's row.

## 4. The Negative Space (Constraints)

- **DO NOT** add `definition_capacity_chars` and `example_capacity_chars` into a budget, or treat either as the example's allowance: both measure one field with the other absent, and the paired curve is the only evidence of what a pair can carry.
- **DO NOT** derive the floors or the budget from `capacity.json` at run time; the curve is evidence, the rule is a choice.
- **DO NOT** add a per-field maximum to the renderer, the schema or the linter for the recommended shape (OR-1); the owner's separate-caps option is a new decision and a schema/linter change, never a renderer tweak.
- **DO NOT** present the capacity table's isolated maxima as a measured definition/example ratio, or let the paired curve be read as a choice the owner approved; the `note` says both.
- **DO NOT** build items 3–5 before `qitem-20261231235447-9dd3070328573fd5` is answered; a recommendation that resembles the owner's direction is not the decision.
- **DO NOT** count a sense with no example as a rule refusal for the example floor without saying so; record it in its own bucket.
- **DO NOT** write the index, a capacity sample or any index text into the repository; the consequence run is read-only and its numbers are the only committed output.
- **DO NOT** use an assumed capacity. A row is committed only after a render measured it in the pinned browser.
- **DO NOT** let the table or the rule shrink type, re-flow the grid or drop a card.

## Proof contract

- [x] `data/capacity.json` parses to exactly six band rows, each with a `pairs` list of `{definition_chars, example_chars}` points, a `curve` value, an integer `definition_capacity_chars` and `example_capacity_chars`, the browser build and the four font digests; `k-2` has `curve: "full"` and the other five are `sampled` with their measured definition lengths named; the isolated maxima are labelled not a budget; and its `note` states that the curve and the maxima measure what is physically possible, do not choose the constants, and endorse no ratio — file pasted.
- [x] `uv run pytest tests/test_render_duplex.py -k "split or capacity"` exits 0, with case 17 named in the output; case 16 is named only when the rule half is unblocked and built.
- [ ] **(GATED with items 3–5)** A three-word definition beside a two-hundred-character example is refused with `definition_floor` and `shared_budget` in `split_violations`; a balanced pair passes; a per-field maximum is absent from the report and from the source (a structural check) — pasted once the owner's shape is chosen and the rule is built.
- [x] The consequence run over all 73,204 senses, per band and in total, pastes (a) cards changed versus no rule, (b) refusals at each band, (c) the definition and example length distributions before and after, and (d) senses that cannot fit at full budget under the most favourable split — with the candidate constants named, the read-only command, and the browser build shown.
- [x] The gap between (b) and (d) is stated in one sentence with the numbers, so the rule's cost is visible as a choice over the physical floor.
- [x] One paragraph states that the **definition length is OPEN** and the **example's 4–18-token window is SETTLED** (spec and tested), attributes the `96.3% ≤20 words`, `97.3% ≤120 characters`, `median 10 words` figures — p95 **19 words / 104 characters**, **92** senses carrying two glosses, over 73,204 senses — as **read-only measurement against `.cache/index.sqlite` on 2026-12-31, not a decision**, and states that items 3–5 are **gated** on `qitem-20261231235447-9dd3070328573fd5` — pasted.
- [x] The slice states that a fixed per-field cap is a different shape withheld pending the owner, and a structural check shows no cap was added to `deck.schema.json` or `lint.py` — pasted.

## Source material

- `missions/release-0.4.0/SPEC.md` §5.7, §5.6, §5.13 (OR-1, R-16), §6, US10
- `plugins/vocabcard/skills/vocab-core/scripts/render_duplex.py` (the measurement, from slice `02`)
- `plugins/vocabcard/skills/vocab-core/templates/styles.css` (`--def-gap`, the `.back-cell` flex column; slice `01`)
- `plugins/vocabcard/skills/vocab-core/schemas/deck.schema.json`, `scripts/lint.py` (unchanged; the cap is absent)
- `.cache/index.sqlite` (read-only; 73,204 senses) and `DATA_ATTRIBUTION.md` (the font digests)
- `missions/release-0.3.0/SPEC.md` §5.3 and `tests/test_disambiguate.py` case 11 (the settled 4–18-token window)
- `spec/active/RedTeam_Report_v0.4.0.md` R-08 (the measurement state)
- The owner's open split-shape decision `qitem-20261231235447-9dd3070328573fd5`; the lead's replan `qitem-20270101002434-a9a3f2b4` and its trigger row `qitem-20270101001251-0eea3e4d4ee92307`

## Intent visual

N/A — the evidence is a table and a curve, not a picture.

## Status

- compiled

## Dependencies

- OPR.0.4.0.2
