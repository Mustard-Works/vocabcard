---
id: OPR.0.5.0.5
slice: 05-review-routing
mission: release-0.5.0
status: active
stage: wip
verified: "2027-01-01 against scaffold (hyper_scope slice create)"
created: "2027-01-01"
intent: "Write the review skill: validate then lint --strict, no edit ever, failures routed by field class, and an exit 3 presented as a decision rather than a pass."
depends_on: [OPR.0.5.0.4]
hacf_schema: 1
hacf_type: MiniPRD
hacf_status: executed
node_id: skill_chain
parent: vocabcard
hacf_touches: [plugins/vocabcard/skills/vocab-review/SKILL.md]
hacf_oracle: null
lore_refs: []
hacf_legacy_source: null
hacf_legacy_order: null
---

# MiniPRD: v0.5.0 `vocab-review` — refuse, never repair, and route by field class

## Intent

Write the review skill: `validate.py` then `lint.py --strict`, no edit ever, each failure routed to the skill that owns the field class, and an exit 3 presented as a decision the human makes rather than a pass.

## Covers

US5

## 1. The Confidence Mandate

**Score: 9/10.** The routing rule is decidable from the diagnostic's own path — `provenance.*` versus card text — which is all review has, and the corrected lint table was measured by the red team (`n_ascending` and page fill are warnings; exit 1 is errors only). The withheld point is exit 3: it is the ordinary end state for a deck whose card count is not a multiple of `cards_per_page`, so the skill's hardest job is making the warning readable rather than routine.

## Mini-requirements

1. YAML frontmatter: `name: vocab-review`, a `description` naming schema and lint checking with no edits.
2. Run `validate.py` first. On exit 0, run `lint.py --strict`. Never the other order, never a script that writes.
3. On `validate.py` exit 1, report each `path: message` line verbatim and route by **field class**: every `cards[i].provenance.*` error goes to `vocab-fetch`; every card text error (`word`, `part_of_speech`, `definition`, `example_sentence`) goes to `vocab-draft`; a card-level error with no field, or one that cannot be attributed, goes to `vocab-draft` because that is where a human can see and fix it. State that review never infers whether a value was transcribed or edited — no artefact records that.
4. On `lint.py` exit 1, name the errors exactly as SuperPRD §5.7 lists them — provenance, licence, seal (`not approved` or `hash_mismatch`), duplicate `n`, a document that will not load — and route provenance to `vocab-fetch`, the rest to `vocab-draft`.
5. On `lint.py` exit 3, present the three warnings — an unapproved `agent_draft` example, `n` not ascending, a week's page fill — as a decision for the human: fix (which re-enters `vocab-draft` for text or `vocab-fetch` for provenance) or accept and re-run without `--strict`.
6. State that exit 3 is the **normal** end state for any deck whose card count is not a multiple of `cards_per_page`, quote the shape of the message (`week W: N cards leave M empty slot(s) at cards_per_page=P`), and say what "recorded" means: the acceptance is the human's word and this run's output, not a field — the deck has none, and this version adds none.
7. Never edit a card, never run `approval_hash.py`, never produce a file.
8. Hand to `vocab-render` on a clean run (exit 0 on both scripts, or an accepted exit 3 re-run without `--strict`), and to `vocab-draft` or `vocab-fetch` on a failure.
9. Treat a usage exit (2) from either script as an installation fault: quote it and send it to the operator.
10. No other file changes.

## 3. Implementation Plan (Task List)

- [x] Write the frontmatter and the "nothing is written here" statement.
- [x] Write the validate-then-lint order with both invocations.
- [x] Write the field-class routing table for `validate.py` diagnostics.
- [x] Write the corrected lint exit-1 and exit-3 tables with their three warnings.
- [x] Write the G4 decision and what "recorded" means.
- [x] Write the two handoffs.
- [x] Run review on the walk's deck at three moments — a clean deck, a deck with an edited sealed card, a deck with a short last week — and paste all three transcripts.

## 4. The Negative Space (Constraints)

- **DO NOT** edit a card, a hash or a file.
- **DO NOT** guess whether a value was transcribed or edited; route by field class and say so.
- **DO NOT** present exit 3 as a failure or as a pass; it is a decision.
- **DO NOT** run `lint.py` before `validate.py`, or run `lint.py --strict` twice to "confirm" a warning.
- **DO NOT** claim the acceptance is recorded in the deck; it is not.
- **DO NOT** re-implement any check `validate.py` or `lint.py` already performs.

## Proof contract

- [x] The frontmatter parses, `name` matches the directory, `description` is non-empty — pasted.
- [x] A clean deck's review run is pasted with both exit codes.
- [x] A `provenance.*` error and a card text error are shown routed to different skills from their paths alone — both diagnostics and both routes pasted.
- [x] A sealed deck with one edited definition produces `lint.py --strict` exit 1 (`hash_mismatch`) routed to `vocab-draft` — pasted.
- [x] The walk's short last week produces `lint.py --strict` exit 3 with the page-fill warning, presented as a G4 decision and re-run without `--strict` to exit 0 — pasted.
- [x] `n` out of order is shown as a warning (`n_ascending`), not an error — pasted.

## Source material

- `spec/active/Draft_PRD.md` §§5.4, 5.5, 5.7
- `spec/active/RedTeam_Report_v0.5.0.md` R-05, R-07, R-08
- `plugins/vocabcard/skills/vocab-core/scripts/validate.py`, `lint.py`
- `missions/release-0.5.0/SPEC.md` §5.4, §5.5, §5.7

## Intent visual

N/A — a diagnostics contract.

## Status

- compiled

## Dependencies

- OPR.0.5.0.4
