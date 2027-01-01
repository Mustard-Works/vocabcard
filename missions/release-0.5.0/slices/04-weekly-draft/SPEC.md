---
id: OPR.0.5.0.4
slice: 04-weekly-draft
mission: release-0.5.0
status: active
stage: wip
verified: "2027-01-01 against scaffold (hyper_scope slice create)"
created: "2027-01-01"
intent: "Write the human gate: weekly rounds with per-card sign-off, the one agent-authored example over a placeholder, and a seal permitted only by a validate run that ran and exited 0."
depends_on: [OPR.0.5.0.3]
hacf_schema: 1
hacf_type: MiniPRD
hacf_status: executed
node_id: skill_chain
parent: vocabcard
hacf_touches: [plugins/vocabcard/skills/vocab-draft/SKILL.md]
hacf_oracle: null
lore_refs: []
hacf_legacy_source: null
hacf_legacy_order: null
---

# MiniPRD: v0.5.0 `vocab-draft` — the human gate and the fail-closed seal

## Intent

Write the human gate: weekly rounds with a per-card sign-off, the one agent-authored example sentence written only over a placeholder, and a seal permitted only by a `validate.py` run that ran and exited 0.

## Covers

US4

## 1. The Confidence Mandate

**Score: 9/10.** The seal's two invocations and the gate's fail-closed wording are settled in SuperPRD §5.4 and §5.11 (R-01, R-02), and every measurement they rest on — `--write` failing after an edit, `--re-approve` re-stamping, the seal accepting an empty `example_sentence` — was taken on this branch. The withheld point is that the gate is prose: `approval_hash.py` does not validate, so the proof must paste the refusal rather than assert it, and the script fix that would make it structural is a change to a v0.3.0-owned script that cannot be made in place — owed, not done, and carried by queue row `qitem-20270101014346-49c08c983d3a8c94` (SuperPRD §5.6).

## Mini-requirements

1. YAML frontmatter: `name: vocab-draft`, a `description` naming the weekly approval rounds and the seal.
2. One week per round. For each card show `word`, `definition`, `example_sentence`, the nine provenance fields, and — where the rank document recorded a tie — `selected.tie` and `selected.margin`, so the human sees a proposal rather than a verdict.
3. Accept edits to `definition` and `example_sentence`. State that these are the only two fields this skill writes by hand, and that every other value is transcription or the seal's.
4. Write an agent-draft example only over a card whose `example_sentence` is empty and whose `example_source` is `agent_draft`, and only when `source_policy.allow_agent_draft_examples` is `true`. Such a sentence keeps `example_source: agent_draft`, `example_id: null` and the deck's `source_policy.license`.
5. **The seal gate.** Before any seal, run `validate.py`. Only a run that **ran and exited 0** permits the seal. Write the refusal explicitly: a non-zero exit, a usage exit (2), a kill or signal code, a timeout, a missing or unimportable script, and a deck that will not load each refuse the seal, and the skill quotes whatever the run produced — or the fact that it produced nothing — together with its exit code.
6. Run `approval_hash.py --write` for a first seal (no card carries a hash) and `approval_hash.py --write --re-approve` when a round edited a card that already carried one. State that both invocations belong to this skill alone, that `--re-approve` runs only after G3's explicit sign-off on the **new** text, and that `--re-approve` without `--write` is exit 2 so the flags never travel apart.
7. State the parsing contract: the exit code is the verdict; stderr's `card N: stamped` and `card N: re-approved <old> -> <new>` lines are the record of what changed; stdout's status word is the state **before** writing and is never read as the result. `cards[i]` is the 0-based path and `card N` the 1-based position, so reports to the human use `i + 1`.
8. Refuse to seal while any card's `example_sentence` is empty, and say that a placeholder is unsealable by design.
9. State the enforcement gap in plain words: `approval_hash.py` does not validate the deck; the gate is the chain's; making the seal call the validator is a v0.3.0-owned script change, owed and not done.
10. Hand to `vocab-review`. No other file changes.

## 3. Implementation Plan (Task List)

- [x] Write the frontmatter and the round structure.
- [x] Write the card presentation, including the tie and margin.
- [x] Write the edit rules and the agent-draft sentence rule.
- [x] Write the seal gate with its fail-closed list and the quoting rule.
- [x] Write the two seal invocations and their moments.
- [x] Write the parsing contract and the 0-based/1-based note.
- [x] Write the enforcement-gap paragraph.
- [x] Run the walk's draft round and paste the sign-off transcript, the gate's outcome and the seal's output.
- [x] Exercise the three refusals the proof contract names and paste each transcript.

## 4. The Negative Space (Constraints)

- **DO NOT** run the seal in a round where the human has not signed off every card the round presents.
- **DO NOT** run `--re-approve` before G3 has shown the new text, or without `--write`.
- **DO NOT** treat a validate that did not run as a pass; there is no "probably fine".
- **DO NOT** author a definition, a sense, a licence or a layout value.
- **DO NOT** write an agent-draft sentence when `allow_agent_draft_examples` is `false`, or over a card that already has text.
- **DO NOT** read stdout's status word as the seal's result.
- **DO NOT** describe the seal as validating the schema; it does not.

## Proof contract

- [x] The frontmatter parses, `name` matches the directory, `description` is non-empty — pasted.
- [x] The walk's draft round is pasted: the per-card presentation, the sign-offs, the `validate.py` run and its exit code, then the first seal's `--write` output.
- [x] **The unsealable case is pasted as output, not as a sentence**: a deck carrying an unfilled placeholder, the gate's refusal of `approval_hash.py --write` with the invocation, its exit code and the message quoted from the transcript.
- [x] The gate's fail-closed path is pasted once: a `validate.py` invocation that cannot run (a missing path), the refusal, the exit code and the message.
- [x] `approval_hash.py --write` run directly on that placeholder deck exits 0 and stamps it — pasted, showing the gap the mission records.
- [x] A sealed deck with one edited definition: `--write` exits 1 and writes nothing; after the sign-off, `--write --re-approve` exits 0 and stderr's `re-approved <old> -> <new>` line is pasted.
- [x] `--re-approve` without `--write` is shown as exit 2 — pasted.

## Source material

- `spec/active/Draft_PRD.md` §§5.3, 5.4, 5.5, 5.7
- `spec/active/RedTeam_Report_v0.5.0.md` R-01, R-02, R-09, R-10
- `plugins/vocabcard/skills/vocab-core/scripts/approval_hash.py`, `validate.py`
- `missions/release-0.5.0/SPEC.md` §5.4, §5.6, §5.11

## Intent visual

N/A — a conversation and gate contract.

## Status

- compiled

## Dependencies

- OPR.0.5.0.3
