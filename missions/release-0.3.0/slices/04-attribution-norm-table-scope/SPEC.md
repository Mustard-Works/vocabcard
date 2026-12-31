---
id: OPR.0.3.0.4
slice: 04-attribution-norm-table-scope
mission: release-0.3.0
status: active
stage: wip
verified: "2026-12-31 against scaffold (hyper_scope slice create)"
created: "2026-12-31"
intent: "Record in DATA_ATTRIBUTION.md that Brysbaert 2014 concreteness and SUBTLEX-US dominance are dropped from the roadmap because their licence could not be established, leaving Kuperman 2012 AoA as the only gated and unread signal."
depends_on: []
hacf_schema: 1
hacf_type: MiniPRD
hacf_status: executed
node_id: reuse_licensing
parent: vocabcard
hacf_touches: [DATA_ATTRIBUTION.md]
hacf_oracle: null
lore_refs: []
hacf_legacy_source: null
hacf_legacy_order: null
---

# MiniPRD: v0.3.0 attribution — the two dropped norm-table signals, recorded

## Intent

Record in `DATA_ATTRIBUTION.md` that Brysbaert 2014 concreteness and SUBTLEX-US dominance are dropped from the roadmap because their licence could not be established, leaving Kuperman 2012 AoA as the only gated and unread signal.

## Covers

none: it changes no product behaviour and ships no code; it is the one-line attribution record the owner's standing decision 2 requires, and its proof is the edited file and the diff.

## 1. The Confidence Mandate

**Score: 10/10.** The content is one paragraph restating a standing decision the lead carried; the only judgement is where in the file it belongs, and the file's own rule — "no licence is asserted here without a source read, and the kaikki.org entry says so in those words" — fixes the voice: the new line records a decision and a *failed* licence check, and claims no read it did not perform.

## Mini-requirements

1. `DATA_ATTRIBUTION.md` gains one short section (or one paragraph inside the existing attribution structure) recording that **Brysbaert 2014 (concreteness norms)** and **SUBTLEX-US (dominance norms)** are dropped from the VocabCard roadmap and from the accepted signal set, because their licence could not be established.
2. The same paragraph records that **Kuperman 2012 age-of-acquisition (NoRaRe, CC-BY 4.0 by the recorded check)** remains the single optional signal, is opt-in, is unbuilt, and is not read or shipped by v0.3.0; no table file is committed.
3. The paragraph states plainly that no licence statement was read for Brysbaert 2014 or SUBTLEX-US before the drop — the reason is that the licence could not be established, not that a read found it unsuitable.
4. It names the decision's provenance: the repository owner's standing decision of 2026-12-31, carried to the resolve seat by `orch-lead@vocabcard-hacf`, and the mission that records it (`missions/release-0.3.0/SPEC.md` §5.6, §5.12 D2).
5. No other file changes; no code, schema, dependency or existing attribution section is edited, reordered or reflowed.
6. `docs/handoff/v0.3.0.md` is a point-in-time record of the draft PRD and is **not** edited; the mission supersedes it.

## 3. Implementation Plan (Task List)

- [x] Read `DATA_ATTRIBUTION.md` in full and pick the section the paragraph belongs in.
- [x] Write the paragraph in the file's existing voice, naming the two dropped signals, the reason, the remaining signal and the decision's provenance.
- [x] Confirm no other line in the file changed.

## 4. The Negative Space (Constraints)

- **DO NOT** claim a licence read for Brysbaert 2014 or SUBTLEX-US; the decision rests on the licence not being established.
- **DO NOT** describe Kuperman AoA as loaded, read, shipped or required — it is opt-in, unbuilt and unreachable from v0.3.0's CLI.
- **DO NOT** commit, download or reference a data file for any norm table.
- **DO NOT** edit any other attribution section, any product code, or the historical handoff document.

## Proof contract

- [x] `git diff --stat DATA_ATTRIBUTION.md` names one file with a small insertion and no deletions, pasted.
- [x] The added paragraph is pasted verbatim.
- [x] `git status --porcelain` after the change names `DATA_ATTRIBUTION.md` and no other product path in this slice's scope.
- [x] The file still renders as the same Markdown structure: its existing `##` headings are unchanged and in the same order (`grep -n '^## '` before and after pasted).

## Source material

- `missions/release-0.3.0/SPEC.md` §1 (owner standing decisions), §5.6, §5.12 (D2)
- `DATA_ATTRIBUTION.md` (existing wording and its "no licence is asserted here without a source read" rule)
- `docs/handoff/v0.3.0.md` (the draft-era record; read only, not edited)

## Intent visual

N/A — non-visual slice.

## Status

- compiled

## Dependencies

- none
