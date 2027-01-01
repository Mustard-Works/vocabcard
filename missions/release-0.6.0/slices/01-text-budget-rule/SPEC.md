---
id: OPR.0.6.0.1
slice: 01-text-budget-rule
mission: release-0.6.0
status: active
stage: wip
verified: "2027-01-01 against scaffold (hyper_scope slice create)"
created: "2027-01-01"
intent: "Put the text-budget rule in lint.py \u2014 the four tests, the per-band constants keyed by (grid, type_scale) and the counting rules \u2014 make the renderer's split term fail from the same function object, and record the densified capacity evidence and the evidence run."
depends_on: []
hacf_schema: 1
hacf_type: MiniPRD
hacf_status: executed
node_id: deck_linter
parent: vocabcard
hacf_touches: [plugins/vocabcard/skills/vocab-core/scripts/lint.py, plugins/vocabcard/skills/vocab-core/scripts/render_duplex.py, plugins/vocabcard/skills/vocab-core/data/capacity.json, tests/test_lint.py, tests/test_render_duplex.py]
hacf_oracle: null
lore_refs: []
hacf_legacy_source: null
hacf_legacy_order: null
---

# MiniPRD: v0.6.0 slice 1 — the text-budget rule in `lint.py`, and the renderer's real split term

## Intent

Put the text-budget rule in `lint.py` — the four tests, the per-band constant table keyed by `(grid, type_scale)`, and the counting rules, each as an error that names the rule — make `render_duplex.py`'s split term fail from the same function object, and record the densified capacity curves and the evidence run beside the table.

## Covers

US1, US2, US3, US4, US5, US6

## 1. The Confidence Mandate

**Score: 9/10.** The rule's units, thresholds, evidence and cost are measured and decided (§5.1–§5.3 of the mission), the renderer's contract is pinned by an identity test rather than a claim, and the constant is the owner's: a **four-word minimum** on the definition (`qitem-20270101033638-0f54922a84088905`, `definition-floor: "a"`). Nothing in this slice waits on a decision. A slice that writes `368`, `280`, `308`, a three-word floor, a definition maximum, or any other number of its own choosing is out of contract.

## Mini-requirements

1. **Quote the owner's answer first.** Write the R-01 floor answer, verbatim, with its queue row id (`qitem-20270101033638-0f54922a84088905`, `definition-floor: "a"` → a four-word minimum), at the head of `PROOF.md` before the first line of code. The six maxima are not a separate choice — they are the measured minima and apply either way. This slice does not wait on the seed-list question, which gates slices 2–8.
2. `lint.py` gains `definition_sentences`: split on runs of `.` `!` `?` `…` followed by whitespace or end of text; every non-empty segment is one sentence; no terminator is one sentence; a trailing terminator creates no empty sentence; more than two is an error.
3. `lint.py` gains `definition_floor`: `definition.strip()` must carry at least one character; a whitespace-only definition is an error (the schema's `minLength: 1` admits `" "`).
4. `lint.py` gains `example_floor`: `len(example_sentence.strip().split()) < 4` is an error — whitespace words, the count `disambiguate.py:494` uses for the 4–18 window, **not** `disambiguate.tokenize`; a comment names the two counts and why the floor uses the window's.
5. `lint.py` gains `shared_budget`: `len(definition) + len(example_sentence) > B` is an error naming the band's maximum, where `B` is looked up by the deck's `(print.grid, print.type_scale)` in one exported table — k-2 369, 3-5 281, 6-8 309, 9-12 309, college 293, gre 278 (the exact minima of the dense curves, recorded in `capacity.json` as evidence).
6. `lint.py` gains `definition_min_words`: a **four-word minimum** on the definition, counted in whitespace words like `example_floor`, with its message naming the minimum. This is the owner's constant (`definition-floor: "a"`), the mirror of the example's four-word floor, and the smallest minimum that forbids a three-word definition. A definition **maximum** is not the remedy (a maximum cannot forbid a short definition beside a long example) and must not be built in its place.
7. `lint.py` gains `budget_unmeasured` as an **error** (exit 1) when the deck's `(grid, type_scale)` names no measured pair, with a message naming the five measured pairs; and `budget_page_unmeasured` as a **warning** when `page_size` is not the measured Letter. The exit code stays 0 / 1 / 2 as today.
8. `lint.py` exports one function object (`split_rule`) that returns the rule failures for one card, plus the constant table, and documents the counting rules in the module docstring and in the rule table.
9. `render_duplex.py` imports `lint.py` by path (the `validate.py` pattern), fills each card's `split_violations` from `lint.split_rule`, and writes `split.applied: true`, `split.budget_chars: B`, `split.floors: {"definition_chars": 1, "example_words": 4}` and `split.rule: "text_budget_v1"`; the pass-gate term at line 890 can now fail.
10. `capacity.json` carries, per band row, the densified paired curve at every integer definition length and the row's exact minimum paired total as evidence; a docstring or `README`-level note says the curve is evidence and the constants are a stated choice in `lint.py`.
11. `tests/test_lint.py` covers: three sentences fail / two pass / a trailing stop passes; an abbreviation splits and is refused; `He said "go." Then he left.` is one sentence (the named limitation); `"A language."` passes `definition_floor` **and fails `definition_min_words`** (it is a two-word definition, which the owner's floor refuses — the test pins both rules so neither is mistaken for the other); `" "` fails `definition_floor`; a three-word definition fails `definition_min_words` and a four-word one passes; three words fail `example_floor` and four pass; the **tokenizer-parity** table proves the floor's count equals the window's on hyphen, apostrophe and punctuation cases; a pair at `B` passes and one character over fails naming the band; the same pair under another layout uses that layout's number; a custom band on a measured pair gets the number; an unmeasured pair fails exactly one `budget_unmeasured` error and no other rule line; an A4 deck yields `budget_page_unmeasured`. **Move the inline fixture's header** from `2x2 / large` to `2x2 / extra-large` (the measured k-2 pair) so the three silence assertions stay true.
12. `tests/test_render_duplex.py` covers: a card over the maximum makes the report's `pass` false with the rule named; `render.split_rule is lint.split_rule`; `split.floors` and `split.budget_chars` carry the rule's units; case 16 (the split rule, gated in v0.4.0) is written now; never-truncate at `:430` stays green; an unimportable rule module produces a named message, not a traceback.
13. Regenerate the refusal evidence with the shipped constant set (`DEFINITION_FLOOR_WORDS = 1` in the proof copy of `propose_budget.py`), paste the log into `PROOF.md`, and state the command beside the table on all three denominators **and the predicate that produces each**, in the words of mission §5.2 — including the 127 senses whose `examples_json` is `[{}]` and are therefore not buildable, and the 18,919 / 484 figure a base that counts them produces. The archived `propose.log` (floor = 4, 1,303 refusals) stays as the older run and is cited as such, never as this table's own.
14. Write the compatibility note in the slice's `PROOF.md`: the five new error classes; no committed deck exists; the fixture's pair and the edit it needed; a previously sealed deck is re-sealable per changed card only, through `validate.py` then `approval_hash.py --write --re-approve`.
15. Add one `qitem` for the carry-forward of R-10 — `definition_license` has no value that records a human-authored definition — with the reading the mission adopts, and name the row in the proof. Do not change `deck.schema.json`.

## 3. Implementation Plan (Task List)

- [x] Quote the owner's floor answer with its row id into `PROOF.md`, then write the constants it names.
- [x] Densify the five sampled curves into `capacity.json` and record each row's exact minimum paired total.
- [x] Add the four tests to `lint.py` with the exported function object and the constant table.
- [x] Add `budget_unmeasured` as an error and `budget_page_unmeasured` as a warning; keep 0/1/2.
- [x] Wire `render_duplex.py` to the exported function; fill the `split` block in the rule's units.
- [x] Write the `test_lint.py` cases, including the tokenizer-parity table and the fixture-pair move.
- [x] Write the `test_render_duplex.py` cases, including the object-identity assertion.
- [x] Regenerate the evidence log and paste it, with the command and the three denominators.
- [x] Run both suites and paste the summaries; run the fixture deck and paste `lint.py` exit 0.
- [x] Write the compatibility note and the R-10 carry-forward row.

## 4. The Negative Space (Constraints)

- **DO NOT** write any constant the owner did not choose: the six measured maxima and the four-word definition minimum, and nothing else.
- **DO NOT** count the example floor with `disambiguate.tokenize`.
- **DO NOT** treat `budget_unmeasured` as a warning, or let an unmeasured deck pass as gated.
- **DO NOT** duplicate the table in the renderer; the test asserts object identity.
- **DO NOT** tighten the sentence regex for the closing-quote case; it is a named limitation.
- **DO NOT** derive the constants from `capacity.json` at run time.
- **DO NOT** change `deck.schema.json`, `print.type_scale` or the theme.
- **DO NOT** build a definition **maximum** as the R-01 remedy; only a minimum touches a three-word definition beside a long example.
- **DO NOT** edit `tests/test_render_duplex.py`'s never-truncate assertion or any passing assertion outside the fixture header.

## Proof contract

- [x] The owner's floor answer, verbatim, with its queue row id, at the head of `PROOF.md`.
- [x] `python3 -m pytest tests/test_lint.py tests/test_render_duplex.py` — pasted summary, no failures.
- [x] A paste of `lint.py` on the fixture deck (exit 0) and on six probe decks: a three-sentence definition, a whitespace-only definition, a three-word definition, a three-word example, a pair one character over its band, and an unmeasured layout — each exit 1 naming its rule.
- [x] The regenerated refusal log, with the exact command, the constant set and the predicate behind each denominator, reproducing the mission's §5.2 table — and the 127-excluded / 18,919 / 484 reconciliation run.
- [x] The densified `capacity.json` row count and each band's exact minimum paired total, quoted from the file.
- [x] `render.split_rule is lint.split_rule` — the assertion, quoted, and its pass.
- [x] The compatibility note (US6) and the R-10 carry-forward `qitem` id.

## Source material

- `missions/release-0.6.0/SPEC.md` §5.1–§5.5 and §5.9 (the decisions this slice executes)
- `plugins/vocabcard/skills/vocab-core/scripts/{lint.py,render_duplex.py,disambiguate.py,approval_hash.py}`
- `plugins/vocabcard/skills/vocab-core/data/capacity.json`
- `~/.hacf/vocabcard-hacf/data/proof/v0.6.0-draft/{densify_curves.py,propose_budget.py,dense_curves.json,propose.log}`
- `missions/release-0.4.0/slices/03-capacity-and-split-rule/PROOF.md` (the paired curve and the physical floor)

## Intent visual

N/A — a linter rule and a report contract; the rendered decks' sheets are the proof, in slices 3–8.

## Status

- compiled

## Dependencies

- (none)
