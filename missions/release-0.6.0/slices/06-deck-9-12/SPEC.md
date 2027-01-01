---
id: OPR.0.6.0.6
slice: 06-deck-9-12
mission: release-0.6.0
status: active
stage: wip
verified: "2027-01-01 against scaffold (hyper_scope slice create)"
created: "2027-01-01"
intent: "Build the 9-12 starter deck: 32 words on a 2x4 grid at standard, 8 cards a page over 4 weeks, each card fetched and ranked, the deck shown for one batch sign-off, sealed, and silent under the text-budget rule."
depends_on: [OPR.0.6.0.2]
hacf_schema: 1
hacf_type: MiniPRD
hacf_status: executed
node_id: starter_decks
parent: vocabcard
hacf_touches: ["plugins/vocabcard/skills/vocab-core/examples/9-12/**"]
hacf_oracle: null
lore_refs: []
hacf_legacy_source: null
hacf_legacy_order: null
---

# MiniPRD: v0.6.0 slice 06 — the 9-12 starter deck

## Intent

Build the 9-12 starter deck: 32 words from the committed list on 2x4 at standard, 4 weeks of 8 cards a page, each card fetched and ranked, the whole deck shown for one batch sign-off, sealed, and silent under the text-budget rule at B=309.

## Covers

US7, US9

## 1. The Confidence Mandate

**Score: 9/10.** The layout, the count and the week division are fixed by the handoff and divide exactly (32 = 4 × 8), so no `page_fill` warning fires; the rule's number for this layout is measured, and slice 1 shipped it. The withheld point is the text itself: a word whose selected gloss or example fails the rule at B=309 is replaced from the list, and the deck is never padded with a word that does not comply.

## Mini-requirements

1. Take the 32 9-12 words from `wordlists/vocabcard-example-decks.yaml`. They are already locked, so a replacement here is an escalation to the lead, not a silent edit.
2. `fetch_word.py` then `disambiguate.py` for each word: one card per word, the ranker's selected sense, all nine provenance fields filled, no placeholder.
3. Fill any empty `example_sentence` through the chain's existing path — the bounded placeholder, then `vocab-draft` — never by drafting a definition and never by truncating one.
4. **Run `lint.py --allow-draft` before the deck is shown.** Every card must pass `definition_sentences`, `definition_floor`, `example_floor` and `shared_budget` at B=309; a failing card routes to a different word, another gloss, or a human edit, and is re-linted before it joins the batch. This is the order slice 1 and slice 2 fixed: the human approves text the rule already accepts.
5. Present the deck as **one batch, before the seal** — the only point at which the owner can still change the text. The batch carries the cards **as text** and **as per-card rendered previews** (`render_duplex.py --preview N`, the only render an unsealed deck permits), and every card's nine provenance fields must be **reachable from the presentation**: the presentation names the deck file and the artefact that prints the fields, rather than transcribing all nine inline.
   **Reachable is not the same as transcribed, and a presentation that points at nothing has shown nothing.** This requirement was failed once by a batch that carried the cards as text with no provenance and no previews attached, and a README that then said otherwise. The sign-off is the owner's, and it is quoted verbatim in the proof.
6. After the sign-off: `validate.py` exit 0, then `approval_hash.py --write` (no `--re-approve` on a first seal), then a verify run showing every card's hash is non-null.
7. G4 through `vocab-review` — `validate.py`, then `lint.py --strict` — **must be silent**. A rule line here is a defect and stops the slice; it is not patched by editing text after the seal.
8. Render one sheet and confirm `fit_report.json` `pass: true`, with no card above B=309; paste the report's summary and the widest card's character total.
9. Write `examples/9-12/README.md`: the list's source, the licence line, the batch sign-off date, and the sentence that the budget expresses "this text fits the cell", not "this is 9-12 language".
10. No other file changes. A defect found in a script, the schema or a shared skill is a finding to the lead, not an edit in this slice.

## 3. Implementation Plan (Task List)

- [x] Fetch and rank the 32 words; paste the per-band sense and example counts.
- [x] Run `lint.py --allow-draft`; route every refused card; re-run until silent.
- [x] Render the per-card previews **before** the sign-off and attach them to the batch presentation; render the sheet **after** the seal, and paste both where the proof looks.
- [x] Present the batch and record the owner's sign-off verbatim.
- [x] `validate.py` → `approval_hash.py --write` → verify; paste all three outputs.
- [x] Run `lint.py --strict` at G4; paste the silent run.
- [x] Render at 100%; paste `fit_report.json`'s `pass` and the per-card margins.
- [x] Write `examples/9-12/README.md`.

## 4. The Negative Space (Constraints)

- **DO NOT** shorten, truncate or restyle a definition or example to make it fit; refuse the card and route it.
- **DO NOT** change `type_scale`, the grid or the theme to make a card fit.
- **DO NOT** seal a card the rule refuses, or seal before the batch sign-off.
- **DO NOT** add a card that did not come from the locked list to reach 32.
- **DO NOT** run `lint.py --strict` anywhere but G4.
- **DO NOT** edit the word list, a script, the schema or a skill in this slice.

## Proof contract

- [x] `validate.py examples/9-12/deck.yaml` exit 0, pasted.
- [x] `lint.py --allow-draft` before the sign-off and `lint.py --strict` after the seal — both pasted, the second silent.
- [x] The owner's batch sign-off, quoted verbatim, with its queue or transcript reference — and the previews that preceded it, by path, so a reader can see what the owner was shown.
- [x] `approval_hash.py --write` output: 32 cards stamped, and the verify run showing 32 non-null hashes.
- [x] `fit_report.json` `pass: true` for the rendered sheet, with the widest card's character total beside B=309.
- [x] `examples/9-12/README.md`, quoted, with its licence line and its "fits the cell, not 9-12 language" sentence.

## Source material

- `missions/release-0.6.0/SPEC.md` §5.5, §5.7 and §5.9 (the order, the decks, the decisions)
- `plugins/vocabcard/skills/vocab-core/wordlists/vocabcard-example-decks.yaml`
- `plugins/vocabcard/skills/vocab-core/scripts/` — `fetch_word.py`, `disambiguate.py`, `validate.py`, `lint.py`, `approval_hash.py`, `render_duplex.py`
- `docs/handoff/v0.6.0.md` (this deck's grid, count and weeks)

## Intent visual

N/A — the printed sheet is the artefact; the proof carries the renderer's report, not an image.

## Status

- compiled

## Dependencies

- OPR.0.6.0.2
