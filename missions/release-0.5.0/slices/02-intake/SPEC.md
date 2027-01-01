---
id: OPR.0.5.0.2
slice: 02-intake
mission: release-0.5.0
status: active
stage: wip
verified: "2027-01-01 against scaffold (hyper_scope slice create)"
created: "2027-01-01"
intent: "Write the intake skill: eight answers plus a stated default table produce a deck header with all twelve required values and a words.txt, with every default quoted back."
depends_on: [OPR.0.5.0.1]
hacf_schema: 1
hacf_type: MiniPRD
hacf_status: executed
node_id: skill_chain
parent: vocabcard
hacf_touches: [plugins/vocabcard/skills/vocab-new/SKILL.md]
hacf_oracle: null
lore_refs: []
hacf_legacy_source: null
hacf_legacy_order: null
---

# MiniPRD: v0.5.0 `vocab-new` — eight answers and a stated default table

## Intent

Write the intake skill: eight questions plus one stated default table produce a deck header carrying all twelve required values and a `words.txt`, with every default quoted back to the user so none is invented on their behalf.

## Covers

US1

## 1. The Confidence Mandate

**Score: 9/10.** The twelve header values are fixed by `deck.schema.json` and their sources are settled in SuperPRD §5.4; the band's default grid and type scale are rows in the committed `data/capacity.json`, so the defaults are read rather than chosen. The withheld point is that no script runs here, so the header's correctness is proved by `validate.py` afterwards rather than by the skill — which is exactly what the proof pastes.

## Mini-requirements

1. YAML frontmatter: `name: vocab-new`, a `description` naming intake and the deck header it writes.
2. Ask, one at a time and in this order, in plain language: grade band (`k-2`, `3-5`, `6-8`, `9-12`, `college`, `gre`, `custom`); the deck title; the words (a pasted list, or the band's seed list named as its source); page size (`letter`/`a4`, default `letter`); grid (`2x2` … `2x6`, default the band's row in `data/capacity.json`); theme (`color`/`mono`/`dark`, default `color`); type scale (default the band's row in `data/capacity.json`); and one permission question — may this deck carry agent-drafted example sentences? — which has **no default**.
3. Write the header default table of SuperPRD §5.4 into the skill verbatim, so every value has a stated source: six asked, `title` asked, `description` empty unless offered, `print.cards_per_page` derived as the grid's capacity (2 × N), `source_policy.primary_wordlist` from the user (default `user-supplied`), `source_policy.license` `CC-BY-SA-4.0` because the deck republishes Wiktionary text, `source_policy.dictionary_source` `Wiktionary (kaikki.org Wiktextract)`.
4. State that `cards_per_page` is derived from the grid and is the only value that changes a later week's arithmetic, and that the user may lower it — the skill then re-states the derivation rather than leaving it implicit.
5. Write `deck.yaml` with the header block and `cards: []`, and `words.txt` with one word per line in the order given (the format `index_kaikki.py --words` accepts).
6. Quote the seven derived or defaulted values back to the user at the end, and offer to change any of them.
7. For `theme: dark`, say once, here, that the deck will preview on screen and cannot be printed, and offer `color` or `mono` instead.
8. State that a header-only deck is **not admissible** to `validate.py` or `lint.py` — the schema requires at least one card — so the user is not surprised by the first refusal.
9. Hand to `vocab-fetch` by name and state that no script runs in this skill.
10. No other file changes.

## 3. Implementation Plan (Task List)

- [x] Write the frontmatter and the "no script runs here" statement.
- [x] Write the eight questions in order with their accepted answers and defaults.
- [x] Read the band rows from `data/capacity.json` and write them as the grid and type-scale defaults.
- [x] Write the header default table, one row per header value, with its source.
- [x] Write the write-the-files section: the deck header, `cards: []`, `words.txt`.
- [x] Write the quote-back section and the dark warning.
- [x] Run the intake against the walk's k-2 answers and paste the deck it produces.
- [x] Run `validate.py` on that header-only deck and paste the refusal, to show the inadmissible state is stated and real.

## 4. The Negative Space (Constraints)

- **DO NOT** invent a header value the table does not cover; if a value is missing the table is wrong and the slice stops.
- **DO NOT** default `allow_agent_draft_examples`; it is a permission question and must be answered.
- **DO NOT** run any script, including `validate.py` — this skill writes the header and nothing else.
- **DO NOT** write a seed word list or a starter deck; the words are the user's, and seed lists are v0.6.0.
- **DO NOT** let the user believe a dark deck will print.
- **DO NOT** write `approval_hash`, `n`, `week` or any card.

## Proof contract

- [x] The frontmatter parses, `name` matches the directory, `description` is non-empty — pasted.
- [x] The header the skill writes for the walk's `k-2` answers carries all twelve required values, pasted as YAML, with `cards_per_page: 4` derived from `grid: 2x2` (invariant 2 holds) and the seven defaults quoted back — pasted.
- [x] `words.txt` is written one word per line in the order given — pasted.
- [x] `validate.py` on the header-only deck exits 1 and names the missing cards, pasted, showing the "not admissible" state the skill states is real.
- [x] The dark warning is present in the body verbatim and names both printable themes — pasted.
- [x] The body names `vocab-fetch` as the single successor — pasted.

## Source material

- `spec/active/Draft_PRD.md` §§5.3, 5.4, 5.5
- `spec/active/RedTeam_Report_v0.5.0.md` R-03
- `plugins/vocabcard/skills/vocab-core/schemas/deck.schema.json`, `data/capacity.json`
- `missions/release-0.5.0/SPEC.md` §5.4

## Intent visual

N/A — a conversation contract.

## Status

- compiled

## Dependencies

- OPR.0.5.0.1
