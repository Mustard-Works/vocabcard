---
id: OPR.0.5.0.3
slice: 03-word-to-card
mission: release-0.5.0
status: done
stage: wip
verified: "2027-01-01 against scaffold (hyper_scope slice create)"
created: "2027-01-01"
intent: "Write the fetch skill: one card per resolved word by the nine-row mapping, two refusal classes each with its remedy, and the bounded placeholder for an exampleless word."
depends_on: [OPR.0.5.0.1, OPR.0.5.0.2]
hacf_schema: 1
hacf_type: MiniPRD
hacf_status: audited
node_id: skill_chain
parent: vocabcard
hacf_touches: [plugins/vocabcard/skills/vocab-fetch/SKILL.md]
hacf_oracle: null
lore_refs: []
hacf_legacy_source: null
hacf_legacy_order: null
---

# MiniPRD: v0.5.0 `vocab-fetch` — words into cards, by the nine-row mapping

## Intent

Write the fetch skill: one card per resolved word transcribed by the nine-row mapping, two refusal classes each with its own remedy, a re-ask on misuse, and the bounded placeholder for a word the fallback left exampleless.

## Covers

US2, US3

## 1. The Confidence Mandate

**Score: 9/10.** Every command is a shipped CLI whose flags are pinned in SuperPRD §5.1, the card mapping is a settled table (§5.6), and both refusal classes were measured by the red team from `disambiguate.py`'s own `refusal_line`. The withheld point is the placeholder's legality: it is written only when the deck's `allow_agent_draft_examples` is true, and the deck it leaves is deliberately not yet printable — a state the proof must show rather than describe.

## Mini-requirements

1. YAML frontmatter: `name: vocab-fetch`, a `description` naming word-to-card build and the provenance it carries.
2. Refuse to start without `.cache/index.sqlite`, naming the path it looked for and pointing at `vocab-core`'s index section. Never run the indexer.
3. State the per-word sequence exactly: `fetch_word.py --word W --db .cache/index.sqlite` → the fetch document; then `disambiguate.py --fetch - --grade-band B` → the rank document; then one card. Words are processed in `words.txt` order.
4. Build a resolved card with an example by SuperPRD §5.6's nine-row mapping: `definition` ← `definition.text`, `part_of_speech` ← `pos`, `example_sentence` ← `example.text`, the six provenance fields from `definition.*` and `example.*`, `modified: false`, `modifications: ""`.
5. Build a resolved card with **no example** as the bounded placeholder: `example_sentence: ""`, `example_source: agent_draft`, `example_id: null`, `example_license` = the deck's `source_policy.license`, definition and `pos` from the candidate. Legal only when `source_policy.allow_agent_draft_examples` is `true`; otherwise the word is a **G2 drop**, named with its reason. State plainly that the deck is deliberately schema-invalid in this window and that nothing may be printed from it.
6. Handle a refusal (`disambiguate.py` exit 1) by quoting the refusal line verbatim and listing the **fetch document's candidates with their indices** — the rank document does not exist on this path — then branching by class: a **validity** refusal (no candidate carries a definition) has no override and the word is dropped; a **content** refusal asks the human for one candidate index and re-runs `disambiguate.py --allow-flagged <chosen>`.
7. Handle `disambiguate.py` exit 2 as misuse: the chosen index was out of range or was not content-flagged. Quote the message, re-ask, never retry with a guessed index, and never classify the flags itself.
8. Handle `found: false` (exit 0) as "not found": record it, ask, and write no card.
9. Assign `n` (1…N in `words.txt` order) and `week` (`floor((i-1) / cards_per_page) + 1`), and state that both are positional, so a later removal renumbers cards in a way the seal does not notice.
10. Write `deck.yaml` once, at the end, after the human has resolved or dropped every blocked word. Never run `validate.py`, `lint.py` or `approval_hash.py`; hand to `vocab-draft`.
11. No other file changes.

## 3. Implementation Plan (Task List)

- [x] Write the frontmatter and the index precondition.
- [x] Write the per-word sequence with the exact commands and flags.
- [x] Write the nine-row mapping as a table, copied from SuperPRD §5.6.
- [x] Write the placeholder rule with its permission condition and its "not yet printable" statement.
- [x] Write the two refusal classes, the candidate list with indices, and the exit-2 re-ask.
- [x] Write the not-found branch and the `n`/`week` arithmetic.
- [x] Run the walk's three words through the sequence and paste the deck it writes, including the placeholder card.
- [x] Exercise one content refusal and one `--allow-flagged` misuse, and paste both transcripts.

## 4. The Negative Space (Constraints)

- **DO NOT** author card text; every field is one of §5.6's three categories.
- **DO NOT** write a placeholder when `allow_agent_draft_examples` is `false`.
- **DO NOT** recompute `data/content_flags.txt` or decide which candidate is flagged; the script does.
- **DO NOT** name an override index the artefacts do not supply.
- **DO NOT** run `validate.py`, `lint.py`, `approval_hash.py` or `index_kaikki.py`.
- **DO NOT** report the rank document on the refusal path; it does not exist there.
- **DO NOT** claim the deck is printable at the end of this skill.

## Proof contract

- [x] The frontmatter parses, `name` matches the directory, `description` is non-empty — pasted.
- [x] The walk's three-word deck is written and pasted, with one card carrying the placeholder's four values and the other cards carrying the nine-row mapping — pasted.
- [x] The placeholder card is shown to fail `validate.py` (exit 1 naming `example_sentence`), proving the "not yet printable" statement — pasted.
- [x] One content refusal is pasted with the script's line, the fetch candidate list with indices, and the `--allow-flagged` re-run's result.
- [x] One validity refusal is pasted with its line and the drop it forces, showing no override is offered.
- [x] One `--allow-flagged` misuse is pasted: exit 2, the message, and the re-ask — no retry with a guessed index.
- [x] `n` and `week` are shown for the three cards, and the arithmetic is pasted alongside.

## Replan (R-15, 2026-12-31)

**A prose correction after a verified build.** The audit of this slice passed the build (close-out
`8096b51`, proof `proof/03-qa.md`, verdict PASS) and named five findings for the lead; two are in the
skill this slice delivers, and none breaks a mini-requirement's intent or a proof item. This replan
corrects the two, and the mission's copies of the placeholder seam are corrected in the same pass
(R-15 in `missions/release-0.5.0/SPEC.md`). It changes no ruling, no code, no test, no touch and no
oracle, and it reopens no owner decision.

- **F1 — the ordering citation.** §8 said `lint.py` "runs *after* the validator and does not repeat it"
  and cited `vocab-core` §1, which lists the six scripts and their exit codes but does not carry the
  sentence. The fact is true and unchanged; the pointer is now `lint.py:21`, the script's own
  docstring, and the mission carries the same fact at §5.5.
- **F2 — one sample line was not the walk's.** §2 printed `apple: edition mismatch (expected
  enwiktionary, got simple-enwiktionary); continuing` beside the walk's tie line as though the three
  lines were one transcript. The message is real — observed on `6-8` and `college` — but the `k-2`
  walk's `apple` printed only the tie line. §2 now says the lines come from separate runs, not one
  deck's transcript, and names the editions each band expects.

**Measured this replan** (read-only, the walk's own deck at
`~/.hacf/vocabcard-hacf/data/proof/OPR.0.5.0.3/walk/deck.yaml`, under `.venv/bin/python`):
`validate.py <deck>` → rc 1, `cards[2].example_sentence: '' should be non-empty`; `lint.py <deck>` →
rc 1, three `approval_hash: not approved` errors plus two warnings and no mention of
`example_sentence`; `lint.py --allow-draft <deck>` → rc 0; `lint.py --strict <deck>` → rc 1. The
recorded `walk/render.err` is `render_duplex.py: card 3 has an empty example_sentence`, raised in
`require_cards` (`render_duplex.py:241`), and `walk/rank-apple.err` holds only the tie line. The fifth
finding is `measure.py` 5c's label, relabelled outside the repository and re-run 52 PASS / 0 FAIL; the
paste its Proof contract item 4 asks for is already in `proof/03-qa.md`.

**What changed in the seed.** Two paragraphs in
`plugins/vocabcard/skills/vocab-fetch/SKILL.md` (§§2, 8), this section, `## Source material` and
`## Status`. Slice 03 only: its id, `depends_on` (`OPR.0.5.0.1`, `OPR.0.5.0.2`), `hacf_touches`,
`hacf_oracle` and its audited build are unchanged, and slices 01, 02 and 04–08, the product scripts,
the schema and the ledger are untouched.

## Source material

- `spec/active/Draft_PRD.md` §§5.3, 5.4, 5.5, 5.7
- `spec/active/RedTeam_Report_v0.5.0.md` R-02, R-04, R-11
- `plugins/vocabcard/skills/vocab-core/scripts/fetch_word.py`, `disambiguate.py`, `lint.py` (`:21`, "it runs after `validate.py` and does not repeat it")
- `missions/release-0.5.0/slices/03-word-to-card/proof/03-qa.md` (the audit's PASS, findings 1–5); close-out commit `8096b51`; the lead's replan row `qitem-20270101021442-e251179c`
- `missions/release-0.5.0/SPEC.md` §5.4, §5.6

## Intent visual

N/A — a data-transcription contract.

## Status

- compiled
- replan R-15 (2026-12-31): two citation sentences corrected after the audit's PASS — §8 pointed at `vocab-core` §1 for the linter's ordering, and §2 presented three stderr shapes as one transcript when the `k-2` walk's `apple` printed only the tie line; no requirement's intent, code, touch or oracle changed

## Dependencies

- OPR.0.5.0.1
- OPR.0.5.0.2
