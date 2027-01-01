---
id: OPR.0.6.0.2
slice: 02-starter-deck-inputs
mission: release-0.6.0
status: done
stage: wip
verified: "2027-01-01 against scaffold (hyper_scope slice create)"
created: "2027-01-01"
intent: "Author the six-band 196-word starter list the handoff cites but which does not exist, with every named reference's licence read and recorded before use, and close the seven skill files that still tell a human no length rule exists \u2014 including the order that puts the rule before the seal."
depends_on: [OPR.0.6.0.1]
hacf_schema: 1
hacf_type: MiniPRD
hacf_status: audited
node_id: starter_decks
parent: vocabcard
hacf_touches: ["plugins/vocabcard/skills/vocab-core/wordlists/**", plugins/vocabcard/skills/vocab-core/SKILL.md, plugins/vocabcard/skills/vocab-draft/SKILL.md, plugins/vocabcard/skills/vocab-fetch/SKILL.md, plugins/vocabcard/skills/vocab-new/SKILL.md, plugins/vocabcard/skills/vocab-render/SKILL.md, plugins/vocabcard/skills/vocab-review/SKILL.md, plugins/vocabcard/skills/vocab-restyle/SKILL.md, REUSE.toml]
hacf_oracle: null
lore_refs: []
hacf_legacy_source: null
hacf_legacy_order: null
---

# MiniPRD: v0.6.0 slice 2 — the starter inputs: the 196-word list, the licence record, and the six skill edits

## Intent

Author the six-band starter word list the handoff cites but which does not exist, with the licence of every named reference read and recorded before use, and close the seven skill files that still tell a human no length rule exists — including the per-deck order that puts the rule before the seal.

## Covers

US8, US9, US10

## 1. The Confidence Mandate

**Score: 9/10.** The skill edits are a grep-and-replace against sentences this mission quotes line by line (§5.8), and the list's licence position is a recorded read rather than a claim. The withheld point is the selection itself: a word can fail to resolve or to comply, and this slice replaces it at authoring time. If a band cannot reach its count from a band-appropriate register, that is the lead's decision, not a silent shrink.

## Mini-requirements

1. **Read the licences before writing a word.** For each third-party reference the handoff names — Dolch, NGSL, NAWL, Octanove — read only the licence statement or landing page, and record in `wordlists/README.md`: the reference, what was read, the date, and the verdict. A share-alike, non-commercial or unidentified list is **not** used as a source of text and is not committed; the project's own selection is written from the band's register.
2. Create `wordlists/vocabcard-example-decks.yaml`: six named bands, one word per entry, the counts 20/24/32/32/40/48, a provenance header saying the selection is project-authored and how it was made.
3. Deduplicate across bands: each word appears in exactly one band. Of the three the handoff names, **`empirical` and `corroborate`** are in the staged index and are assigned once each; **`cogent` is not** — `disambiguate.py` returns `found: false` for it, verified against `.cache/index.sqlite` (0 rows in `senses`, 0 in `words`) — so it is **dropped once and recorded** in the README with that measurement. It is not replaced here: choosing a substitute is a selection decision, not a paperwork one.
4. **Lock the list only when all 196 resolve and comply.** For every word, run `fetch_word.py` and `disambiguate.py`, then check the selected gloss and example against the rule at the band's measured layout — `lint.py`'s own function, not a re-description of it. A failing word is replaced and the replacement re-run; a word is never silently dropped. Paste the run summary (196 words, per-band pass counts) into the proof.
5. State in the README that `disambiguate.py` emits `grade_signal: none`, so the gloss does not vary by band; the band-scoped part of the check is the budget.
6. `vocab-core/SKILL.md` §7: replace "The definition length is open, and the text budget is unassigned" with the rule — the four tests, the constants table's home in `lint.py`, `budget_unmeasured` as an error, and the exit codes. In §2, document `capacity.json`'s new per-row evidence key beside the curve.
7. `vocab-draft/SKILL.md` `:19`: amend "Draft never lints, renders or restyles" to "never renders or restyles; it runs `lint.py --allow-draft` before each sign-off, so no human is asked to approve text the rule refuses".
8. `vocab-draft/SKILL.md` `:108–112` and `:440`: replace the "no length rule exists / do not shorten a definition that looks long" text with the rule and the three routes in cost order (a different word, another gloss, a human edit); state that the skill never asks for a length and quotes the linter's number instead.
9. `vocab-fetch/SKILL.md` `:334` and `vocab-new/SKILL.md` `:205`: replace "That budget is unassigned" with the linter's number as the only gate, adding that fetch never discards a word for the length of its gloss.
10. `vocab-render/SKILL.md` `:282–284`: replace "There is no length rule and no budget here" with the rule that gates before the renderer, the fit gate as the physical gate, and the statement that a card over the budget never arrives.
11. Add the **starter-deck batch sign-off** paragraph to `vocab-draft`: for starter decks only, the deck is presented as one batch **before the seal** — the cards as text, per-card previews (`render_duplex.py --preview N`), and the nine provenance fields **reachable from the presentation** (the deck file and the artefact that prints them are named, not transcribed) — signed off once, then `validate.py` exit 0 → `lint.py` → `approval_hash.py --write`, and only then the sheet and its `fit_report.json`. Say that reachable is not transcribed, and that the sheet cannot precede the seal. Personal decks keep the weekly rounds. State the human-edit licence reading the mission adopts (§5.6) beside the edit path.
12. `vocab-review/SKILL.md`: route the four **card-text** classes — `definition_sentences`, `definition_floor`, `example_floor`, `shared_budget` — to `vocab-draft`; route **`budget_unmeasured` to `vocab-restyle`**, because it is a `print.block` class whose remedy is a measured grid or type scale, not a card's text. State that `lint.py --strict` is G4 and that a rule line at G4 on a sealed deck is a defect whose remedy is `--write --re-approve` after a new sign-off.
13. `REUSE.toml`: one new block annotating `wordlists/**` as `CC-BY-SA-4.0`. `examples/**` is already annotated; do not duplicate it.
14. Create the `starter_decks` ledger node through `hyper_ledger.py` covering `plugins/vocabcard/skills/vocab-core/wordlists/**` and `examples/**`, and paste the command and its output.

15. `vocab-restyle/SKILL.md:201` — the **tenth** §5.8 edit, numbered last so the requirement numbers this audit cites keep their meaning. The sentence *"There is no length budget and no per-field cap, here or anywhere in the chain"* is false now: replace it with the rule that exists in `lint.py` and gates a card's text **before** the renderer, with the fit gate as the only physical gate and `capacity.json`'s per-field maxima still a secondary measurement that is never a budget (§2 of that file). Add that a restyle onto a pair the table never measured now makes `lint.py` refuse the deck (`budget_unmeasured`), so a restyle cites a measured pair or expects a refusal. **Do not touch lines 196–199**: they describe `capacity.json`'s rows and remain true.

## 3. Implementation Plan (Task List)

- [x] Read the four licence statements and write the table into `wordlists/README.md`.
- [x] Draft the 196 words band by band and dedupe across bands.
- [x] Run `fetch_word.py` + `disambiguate.py` + the rule over every word; replace failures and re-run.
- [x] Paste the per-band pass summary into `PROOF.md`.
- [x] Edit the six `SKILL.md` files' length sentences (nine edits, §5.8 of the mission).
- [x] Edit `vocab-restyle/SKILL.md:201` — the tenth §5.8 edit — and re-run the grep with both wordings.
- [x] Add the starter-deck batch sign-off paragraph and the human-edit licence reading to `vocab-draft`.
- [x] Add the routing and G4-must-be-silent text to `vocab-review`.
- [x] Add the `wordlists/**` block to `REUSE.toml` and run `uvx --with charset-normalizer reuse lint`.
- [x] Create the `starter_decks` node and paste the ledger output.

## 4. The Negative Space (Constraints)

- **DO NOT** commit any third-party list text, or assert a licence that was not read.
- **DO NOT** use a share-alike or unidentified list as a source of the selection.
- **DO NOT** drop a word silently; replace it and re-run.
- **DO NOT** invent a constant or re-describe the rule in prose: the skills cite `lint.py`, they do not restate it as a gate.
- **DO NOT** make `vocab-draft` run `lint.py --strict`; that is G4's.
- **DO NOT** let a skill ask the human for a definition or example length.
- **DO NOT** duplicate the `examples/**` REUSE block.
- **DO NOT** change the deck schema, a deck, or any script.

## Proof contract

- [x] The licence table: reference, what was read, date, verdict — and the sentence saying no third-party text was copied.
- [x] `wordlists/vocabcard-example-decks.yaml` with 196 words in six bands; a count pasted from the file.
- [x] The per-band resolution run: 20/24/32/32/40/48 passing words, pasted, after the replacements.
- [x] A grep over `plugins/vocabcard/skills/*/SKILL.md` for **all three** wordings — "unassigned", "no length rule" and "no length budget" — returning nothing the rule contradicts, pasted. The earlier run carried only the first two and passed while `vocab-restyle:201` still denied the rule.
- [x] The ten quoted edits, before and after, with file and line — including `vocab-restyle:201`.
- [x] The starter-deck batch sign-off paragraph, quoted, and the human-edit licence reading beside it.
- [x] `reuse lint` output showing the `wordlists/**` block and no finding.
- [x] The `starter_decks` node creation command and its ledger output.

## Source material

- `missions/release-0.6.0/SPEC.md` §5.6–§5.8 and §5.9 (R-03, R-10, R-14, R-15)
- `plugins/vocabcard/skills/{vocab-core,vocab-draft,vocab-fetch,vocab-new,vocab-render,vocab-review}/SKILL.md`
- `plugins/vocabcard/skills/vocab-core/scripts/{fetch_word.py,disambiguate.py,lint.py}`
- `REUSE.toml`; `docs/handoff/v0.6.0.md` (the bands and the counts)
- `docs/handoff/VocabCard_Living_Master_Plan.md` (the claim about generated seed lists, which is false)

## Intent visual

N/A — a word list, a licence record and six prose edits.

## Status

- compiled

## Dependencies

- OPR.0.6.0.1
