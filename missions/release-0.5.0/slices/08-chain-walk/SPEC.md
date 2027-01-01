---
id: OPR.0.5.0.8
slice: 08-chain-walk
mission: release-0.5.0
status: active
stage: wip
verified: "2027-01-01 against scaffold (hyper_scope slice create)"
created: "2027-01-01"
intent: "Walk the finished chain end to end on the real index \u2014 three k-2 words including one exampleless card \u2014 and record the deck, diagnostics, fit report, PDF, refusals and re-seal."
depends_on: [OPR.0.5.0.1, OPR.0.5.0.2, OPR.0.5.0.3, OPR.0.5.0.4, OPR.0.5.0.5, OPR.0.5.0.6, OPR.0.5.0.7]
hacf_schema: 1
hacf_type: MiniPRD
hacf_status: compiled
node_id: skill_chain
parent: vocabcard
hacf_touches: null
hacf_oracle: null
lore_refs: []
hacf_legacy_source: null
hacf_legacy_order: null
---

# MiniPRD: v0.5.0 chain walk — the version's only end-to-end proof

## Intent

Walk the finished chain on the real index — three `k-2` words including one the fallback left exampleless — and record the deck, the diagnostics, the fit report, the PDF, the refusals and the re-seal, so the version's claim is a transcript rather than a plan.

## Covers

US8, US9

## 1. The Confidence Mandate

**Score: 9/10.** Everything the walk needs exists: seven skills written by slices 01–07, the staged `.cache/index.sqlite`, a cached Chromium and the shipped scripts. The walk is where every prediction about prose meets a script, so the score is withheld to the run: if a skill's instruction does not survive contact with the CLI, the slice fails and the mission is re-planned rather than the transcript being edited.

## Mini-requirements

1. Run the static checks of SuperPRD §5.10 over all seven files: frontmatter parses with non-empty `name` matching the directory and a non-empty `description`; each of the six step skills names exactly one successor; `vocab-core` names none and says it is not a step; every script and flag cited appears in that script's `--help`; the five render exit-1 lines match the source; `plugin.json` and `marketplace.json` parse; seven `skills/` directories exist.
2. Run the walk on the real index: `vocab-new` (three `k-2` words, `2x2`, `letter`, `color`, `extra-large`, agent-draft examples permitted) → `vocab-fetch` → `vocab-draft` → `vocab-review` → `vocab-render`, recording every command and every exit code.
3. The three words must include one whose candidate carries no example, so the placeholder path is exercised end to end rather than argued.
4. Draft fills the placeholder with one agent-authored sentence, signed off at G3; review accepts the short last week at G4 and re-runs without `--strict`; render exits 0 with an even page count and `pass: true`.
5. Record the refusal walks: a dark deck's exit 2 with its one line and its written `<deck>.html`; an over-long card returning to `vocab-draft` from `fit_report.json`; a print-block error returning to `vocab-restyle`; and the placeholder deck's `validate.py` refusal with the seal refused by draft's gate, its exit code and its message pasted.
6. Record the re-seal walk: seal, edit one definition, `--write` exits 1 writing nothing, G3 sign-off, `--write --re-approve` exits 0 with the stderr `re-approved <old> -> <new>` line.
7. Confirm no product drift: `git diff --stat` over `scripts/`, `schemas/` and `templates/` is empty.
8. Write the results to `missions/release-0.5.0/slices/08-chain-walk/proof/` and `PROOF.md`, and paste each command's output into it verbatim.
9. Change no product file. The walk creates its decks and PDFs under a build directory, not in the repository.

## 3. Implementation Plan (Task List)

- [ ] Run the static checks 1–5 and 10 and paste each output.
- [ ] Run the intake, paste the deck header it writes.
- [ ] Run fetch over the three words, including the exampleless one, and paste the deck and the drop report.
- [ ] Run the draft round, paste the sign-offs, the `validate.py` exit code and the seal's output.
- [ ] Run review, paste the exit 3 and the accepted re-run.
- [ ] Run render, paste the exit 0, the sheet count and the fit report.
- [ ] Run the dark, over-long and print-block refusals; paste each.
- [ ] Run the placeholder and re-seal walks; paste each.
- [ ] Write `PROOF.md` with every transcript and the artefact paths.

## 4. The Negative Space (Constraints)

- **DO NOT** edit a skill body to make the walk pass; a failure is a finding, and the mission is re-planned.
- **DO NOT** copy a transcript by hand — paste the command and its output.
- **DO NOT** accept a warning without recording it and the human's decision.
- **DO NOT** promote any novel output to `tests/fixtures/`; the walk's artefacts stay in the proof directory.
- **DO NOT** run the indexer or modify `.cache/index.sqlite`.
- **DO NOT** commit a deck, a PDF or a build directory into the repository.

## Proof contract

- [ ] The seven frontmatter blocks are pasted with their parsed `name` and `description`, and the directory names match.
- [ ] Each of the six step skills names exactly one successor and `vocab-core` names none, pasted.
- [ ] The script and flag coverage table is pasted with each `--help` comparison.
- [ ] The walk's deck is pasted with three cards, one carrying the agent-drafted example and its `agent_draft` provenance.
- [ ] The run's exit codes are pasted in order — `new`, `fetch`, `draft` (with `validate.py` 0 and the seal 0), `review` (3, accepted, re-run 0), `render` (0) — with the PDF's page count and `pass: true`.
- [ ] The dark refusal, the fit failure, the print-block refusal, the placeholder gate and the re-seal are each pasted with their exit codes and messages.
- [ ] `git diff --stat` over `scripts/`, `schemas/` and `templates/` is empty, pasted.

## Source material

- `missions/release-0.5.0/SPEC.md` §5.10
- all seven `plugins/vocabcard/skills/*/SKILL.md`
- `plugins/vocabcard/skills/vocab-core/scripts/*.py`, `data/capacity.json`

## Intent visual

N/A — a transcript.

## Status

- compiled

## Dependencies

- OPR.0.5.0.1
- OPR.0.5.0.2
- OPR.0.5.0.3
- OPR.0.5.0.4
- OPR.0.5.0.5
- OPR.0.5.0.6
- OPR.0.5.0.7
