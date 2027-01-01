---
id: OPR.0.5.0.2
slice: 02-intake
mission: release-0.5.0
status: done
stage: wip
verified: "2027-01-01 against scaffold (hyper_scope slice create)"
created: "2027-01-01"
intent: "Write the intake skill: eight answers plus a stated default table produce a deck header with all twelve required values and a words.txt, with every default quoted back."
depends_on: [OPR.0.5.0.1]
hacf_schema: 1
hacf_type: MiniPRD
hacf_status: audited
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
6. Quote the derived or defaulted values back to the user at the end — seven on the default path, fewer when the user answers `grid` or `type_scale` (a `custom` deck leaves five) or offers a description or a word-list name — and offer to change any of them.
7. For `theme: dark`, say once, here, that the deck will preview on screen and cannot be printed, and offer `color` or `mono` instead.
8. State that a header-only deck is **not admissible** to `validate.py` — the schema requires at least one card — so the user is not surprised by the first refusal, and say that `lint.py` only reads a deck the validator accepted, so it stays silent on this one rather than refusing it.
9. Hand to `vocab-fetch` by name and state that no script runs in this skill.
10. No other file changes.

## 3. Implementation Plan (Task List)

- [x] Write the frontmatter and the "no script runs here" statement.
- [x] Write the eight questions in order with their accepted answers and defaults.
- [x] Read the band rows from `data/capacity.json` and write them as the grid and type-scale defaults.
- [x] Write the header default table, one row per header value, with its source.
- [x] Write the write-the-files section: the deck header, `cards: []`, `words.txt`.
- [x] Write the quote-back section and the dark warning.
- [x] Run the intake on a `k-2` example and paste the deck it produces.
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
- [x] The header the skill writes for a `k-2` intake carries all twelve required values, pasted as YAML, with `cards_per_page: 4` derived from `grid: 2x2` (invariant 2 holds) and the defaults quoted back — seven here, because every default was accepted — pasted.
- [x] `words.txt` is written one word per line in the order given — pasted.
- [x] `validate.py` on the header-only deck exits 1 and names the missing cards, pasted, showing the "not admissible" state the skill states is real.
- [x] The dark warning is present in the body verbatim and names both printable themes — pasted.
- [x] The body names `vocab-fetch` as the single successor — pasted.

## Replan (R-14, 2026-12-31)

**A prose correction after a verified build.** The audit of this slice passed the build (close-out
`263a053`, proof `proof/02-qa.md`, verdict PASS) and found three sentences in the prescribed text that
do not survive a run of the script they name. It routed them to the lead rather than failing the build,
because none of them breaks a mini-requirement's intent or a proof item. This replan changes those
sentences and their copies in the skill; it changes no ruling, no code, no test, no touch and no
oracle, and it reopens no owner decision.

- **F1 — the linter does not refuse a header-only deck.** Item 8 said the deck was "not admissible to
  `validate.py` or `lint.py`", and the skill turned that into "the linter refuses it for the same
  reason". Measured with the shipped scripts on the §4 header-only deck: `validate.py` exits **1** with
  `cards: [] should be non-empty`, and `lint.py` exits **0** printing nothing, with and without
  `--strict`. `lint.py` runs after the validator and does not repeat it (`lint.py:21`), so it only
  reads a deck the validator accepted. Item 8 and the skill's §7 now state that division and why it
  exists, so a reader does not conclude the linter is broken.
- **F2 — "exactly seven" is the default path's count, not a universal.** The skill's §5 said it quotes
  back "exactly seven" values as though every deck had seven defaults. A `custom` deck has the user
  typing `grid` and `type_scale` — `data/capacity.json` carries six rows and no `custom` row — leaving
  five, and naming a word list instead of pasting words, or offering a description, lowers it again.
  The table of seven sources stays; item 6 and the skill's §5 now state the count as the default
  path's, and the skill's intro and §8 no longer say "seven" either.
- **F3 — the ten-word example is not the walk's answers.** The skill's §4 called its ten-word example
  "the walk's `k-2` answers", and the mission's walk (§5.10 check 6, slice 08) is a **three-word** deck.
  The example demonstrates the format correctly; the label did not. The skill now calls it a `k-2`
  intake and says the list length changes only `words.txt`; item 3's task and proof item 2 no longer
  call the example the walk's, so no copy of the claim survives.

**Measured this replan** (read-only, the §4 header-only deck re-created verbatim under `/tmp`):
`.venv/bin/python plugins/vocabcard/skills/vocab-core/scripts/validate.py <deck>` → rc 1, `cards: []
should be non-empty`; `…/lint.py <deck>` → rc 0, no output; `…/lint.py <deck> --strict` → rc 0, no
output. `data/capacity.json`'s `rows` is six entries — `k-2`, `3-5`, `6-8`, `9-12`, `college`, `gre` —
with no `custom` row.

**What changed in the seed.** `## Mini-requirements` items 6 and 8; the task-list item that ran the
intake; `## Proof contract` item 2; this section; `## Source material`; `## Status`. The skill it
touches, `plugins/vocabcard/skills/vocab-new/SKILL.md`, changes §4's label, §5's count, §7's lint
sentence and the two "seven" mentions in its intro and §8 — nothing else. Slice 02 only: its id,
`depends_on` (`OPR.0.5.0.1`), `hacf_touches`, `hacf_oracle` and its audited build are unchanged, and
slices 01 and 03–08, the product scripts, the schema and the ledger are untouched.

## Source material

- `spec/active/Draft_PRD.md` §§5.3, 5.4, 5.5
- `spec/active/RedTeam_Report_v0.5.0.md` R-03
- `plugins/vocabcard/skills/vocab-core/schemas/deck.schema.json`, `data/capacity.json`
- `missions/release-0.5.0/SPEC.md` §5.4
- `missions/release-0.5.0/slices/02-intake/proof/02-qa.md` (the audit's PASS, findings 1–3); close-out commit `263a053`; the lead's replan row `qitem-20270101020359-e0e8c8be`
- `plugins/vocabcard/skills/vocab-core/scripts/lint.py` (`:21`, "it runs after `validate.py` and does not repeat it"), `validate.py`, `data/capacity.json` (six rows, no `custom` row)

## Intent visual

N/A — a conversation contract.

## Status

- compiled
- replan R-14 (2026-12-31): three prose sentences corrected after the audit's PASS — `lint.py` is not the linter that refuses a header-only deck, "seven" is the default path's count, and the ten-word example is not the walk's; no requirement's intent, code, touch or oracle changed

## Dependencies

- OPR.0.5.0.1
