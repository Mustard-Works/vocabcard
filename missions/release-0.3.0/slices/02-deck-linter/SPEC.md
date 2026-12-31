---
id: OPR.0.3.0.2
slice: 02-deck-linter
mission: release-0.3.0
status: active
stage: wip
verified: "2026-12-31 against scaffold (hyper_scope slice create)"
created: "2026-12-31"
intent: "Ask the questions the schema and the validator cannot \u2014 is the provenance filled, does each licence and id match its source, does every approved card still hash to its seal, and does each week fill its sheets \u2014 and answer with one sorted line per defect and an exit code a caller can act on."
depends_on: [OPR.0.3.0.1]
hacf_schema: 1
hacf_type: MiniPRD
hacf_status: compiled
node_id: deck_linter
parent: vocabcard
hacf_touches: [plugins/vocabcard/skills/vocab-core/scripts/lint.py, tests/test_lint.py]
hacf_oracle: [[uv, run, pytest, tests/test_lint.py]]
lore_refs: []
hacf_legacy_source: null
hacf_legacy_order: null
---

# MiniPRD: v0.3.0 deck linter — provenance, licence, id pairing, hash and per-week page arithmetic

## Intent

Ask the questions the schema and the validator cannot — is the provenance filled, does each licence and id match its source, does every approved card still hash to its seal, and does each week fill its sheets — and answer with one sorted line per defect and an exit code a caller can act on.

## Covers

US4, US5, US6, US7

## 1. The Confidence Mandate

**Score: 10/10.** Every rule has one decidable clause in mission §5.7, the required-non-empty set and the id/source pairing are named rather than blanket, the licence rule is stated against `example_source` and not against the licence string, and the loader and digest are imported rather than reimplemented — so the two classes the draft got wrong (the provenance false positive on every fetch-built card, and the unsatisfiable `agent_draft` licence rule) cannot be re-introduced by a reading. The remaining judgement is whether the warning set is complete enough to be useful without becoming noise; the proof lints a real fetch-shaped deck and requires silence.

## Mini-requirements

1. `lint.py <deck.yaml> [--allow-draft] [--strict]` loads the deck through `validate.py`'s `load_deck` imported from the script's own directory with `importlib.util.spec_from_file_location`, so the 1 MiB cap, the 1000-alias cap, strict UTF-8 and duplicate-key refusal are the same rules in both tools; a loader failure prints validate's one-line message and exits 1. A document that loads but is not deck-shaped (no `cards` list, a card without a `provenance` object) exits 1 with exactly `(document): not a deck lint can read; run validate.py first`.
2. Errors, one per defect, exit 1: an `approval_hash` null without `--allow-draft`; a present hash that is not the recomputed digest; a required provenance string empty after `strip()`; a `definition_license` that is not `CC-BY-SA-4.0`; an `example_license` that contradicts `example_source`; an `example_id` that contradicts `example_source`; a duplicate `n`.
3. The required-non-empty set is exactly `definition_source`, `definition_dump_date`, `definition_url`, `definition_license`, `example_source`, `example_license`. `example_id` must be a non-empty string for `tatoeba-cc0` and `oewn-2026` and `null` for `wiktionary` and `agent_draft`. `modifications` is checked only when `modified` is true. Nothing else in `provenance` is required to be non-empty, and a card shaped like `fetch_word.py`'s output (`example_id: null`, `modifications: ""`, `modified: false`) is clean.
4. Licence comparison case-folds and strips both sides and expects the SPDX literal (`CC-BY-SA-4.0`); the diagnostic names that form and rejects the prose spelling. Required by source: `wiktionary → CC-BY-SA-4.0`, `tatoeba-cc0 → CC0-1.0`, `oewn-2026 → CC-BY-4.0`; for `agent_draft`, `example_license` must equal the deck's `source_policy.license`. There is no "agent_draft must not claim a third-party licence" clause: `example_source` is the discriminator, never the licence string.
5. Warnings, exit 0 without `--strict`: an `agent_draft` example on an unapproved card; a non-ascending `n`; and, per teaching week, a card count that is not an exact multiple of `print.cards_per_page`, naming the week and the orphan slots. Deck-global page arithmetic is not used.
6. Exit codes: 0 clean or warnings without `--strict`; 1 any error; 2 usage; **3** no errors with at least one warning under `--strict`. `definition_license` of `GPL-3.0` and of `CC BY-SA 4.0` in prose both fail with the SPDX form named.
7. The digest is `approval_hash.py`'s function, loaded from the script's own directory the same way — one canonical form, never two.
8. Output: errors in `validate.py`'s `path: message` shape sorted by `(path, message)`, warnings prefixed `warning: ` and sorted after errors, every line escaped to one terminal line with the same `escape_message` rule, and a clean deck printing nothing.
9. `tests/test_lint.py` covers the fourteen cases of mission §5.8, inline only, including the cross-module round trip and both identity assertions.
10. No other product file changes; no schema pass is added; no dependency is added.

## 3. Implementation Plan (Task List)

- [ ] Load `validate.load_deck` and `approval_hash`'s digest by path; write the not-a-deck line and the loader-failure mapping.
- [ ] Implement the seven error rules with their exact diagnostics.
- [ ] Implement the three warning rules, including per-week page arithmetic.
- [ ] Implement the output ordering, escaping and the four exit codes.
- [ ] Write the fourteen test cases, including `--write` → `lint` and both `__code__` identity assertions.
- [ ] Run `uv run pytest tests/test_lint.py`.
- [ ] Run the proof commands and paste their output.

## 4. The Negative Space (Constraints)

- **DO NOT** run a JSON Schema pass, or write a second deck loader or a second canonical form; import both.
- **DO NOT** require `example_id` or `modifications` unconditionally — that rule fails every card a clean v0.2.0 build produces.
- **DO NOT** key the licence rule on the licence string to decide whether an example is synthetic; key it on `example_source`.
- **DO NOT** compute page fill across the whole deck when a week is the unit a sheet prints.
- **DO NOT** collapse the warning and error exit codes: 3 exists so a caller can tell them apart.
- **DO NOT** print anything for a clean deck, and never emit a traceback for a malformed one.

## Proof contract

- [ ] `uv run pytest tests/test_lint.py` exits 0 with every case named in the output.
- [ ] The cross-module round trip: `approval_hash.py --write` then `lint.py` on one commented deck exits 0, with the transcript pasted.
- [ ] `lint.digest.__code__ is approval_hash.digest.__code__` and `lint.load_deck.__code__ is validate.load_deck.__code__` both assert true; the assertion output is pasted.
- [ ] Zero false positives on a real-shaped deck: a two-card `deck.yaml` assembled from `fetch_word.py --db .cache/index.sqlite --word plant` (candidates 0 and 1, `--allow-draft`) lints with exit 0 and prints nothing; the command, the deck and the empty output are pasted.
- [ ] One character edited in an approved definition exits 1 with `hash_mismatch` naming the card (transcript pasted).
- [ ] A duplicate YAML key and a deck over the 1 MiB cap each exit 1 with validate's one-line message and no traceback (transcript pasted).
- [ ] Per-week page arithmetic: a two-week deck of 5 and 5 cards at `cards_per_page: 4` draws one warning naming each week and its orphans, and `--strict` exits 3 while an error still exits 1 (transcript pasted).

## Source material

- `missions/release-0.3.0/SPEC.md` §5.7, §5.8, §5.12 (R-04, R-05, R-06, R-16, R-17, R-18, R-25, R-26, R-27), §6
- `plugins/vocabcard/skills/vocab-core/scripts/validate.py` (loader, caps, `escape_message`, error shape)
- `plugins/vocabcard/skills/vocab-core/schemas/deck.schema.json` (`provenance`, `week`, `print.cards_per_page`)
- `spec/active/RedTeam_Report.md` §11, §12; `DATA_ATTRIBUTION.md:11`, `:15`

## Intent visual

N/A — non-visual slice.

## Status

- compiled

## Dependencies

- OPR.0.3.0.1
